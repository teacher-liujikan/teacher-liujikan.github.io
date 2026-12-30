/* ===== 主持人語音（預先錄好的片段，Built with Furedo-TTS）：一句話拆成小段，照順序接起來播 ===== */
const HostVoice = (() => {
  const TOK = /\d+(?:分鐘|層樓|號|題|秒|格|樓|層|組|年)?|[^\d。！？，、：；…—「」]+|[。！？，、：；…—「」]+/g;
  let tab = null, base = 0, raw = null, loading = null, cache = new Map(), cur = null, seq = 0;
  const dec = (ac, ab) => new Promise((ok, no) => { try { const p = ac.decodeAudioData(ab, ok, no); if (p && p.catch) p.catch(no); } catch (e) { no(e); } });
  function load() {
    if (loading) return loading;
    loading = fetch("host.pack").then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(b => {
      const n = new DataView(b).getUint32(0, true); tab = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))); base = 4 + n; raw = b;
    }).catch(() => { loading = null; });
    return loading;
  }
  function clip(ac, k) {
    if (cache.has(k)) return cache.get(k);
    const [o, l] = tab[k], p = dec(ac, raw.slice(base + o, base + o + l)).catch(() => null); cache.set(k, p); return p;
  }
  function stop(ac) { seq++; if (cur) { try { cur.gain.setTargetAtTime(0, ac ? ac.currentTime : 0, .02); } catch (e) {} const c = cur; setTimeout(() => { try { c.disconnect(); } catch (e) {} }, 300); cur = null; } }
  /* 回傳 true 代表這句話會用錄好的聲音唸；找不到任何片段就回傳 false，讓原本的「咩」接手 */
  function play(ac, dest, plain, onDur) {
    if (!tab) return false;
    const toks = String(plain).replace(/……/g, "，").replace(/\s+/g, "").match(TOK) || [], plan = [];
    for (const k of toks) { if ("。！？；".includes(k[0])) plan.push(.24); else if ("，、：…—「」".includes(k[0])) plan.push(.11); else if (tab[k]) plan.push(k); else (window.__hvMiss = window.__hvMiss || []).push(k); }
    if (!plan.some(x => typeof x === "string")) return false;
    stop(ac); const me = ++seq, out = ac.createGain(); out.gain.value = 1.15; out.connect(dest); cur = out;
    Promise.all(plan.map(x => typeof x === "string" ? clip(ac, x) : x)).then(parts => {
      if (me !== seq) return; let t = ac.currentTime + .05; const t0 = t;
      for (const p of parts) { if (typeof p === "number") { t += p; continue; } if (!p) continue; const s = ac.createBufferSource(); s.buffer = p; s.connect(out); s.start(t); t += p.duration + .02; }
      if (onDur) onDur(t - t0);
    });
    return true;
  }
  return { load, play, stop, get ready() { return !!tab; } };
})();
