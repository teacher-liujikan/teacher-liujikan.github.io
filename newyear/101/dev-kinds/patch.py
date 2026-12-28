import json,re
s=open('orig.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
ZY=open('zy.json',encoding='utf-8').read(); POLY=open('poly.json',encoding='utf-8').read(); SKM=open('skmatch.js',encoding='utf-8').read().split('if (typeof module')[0]

# ---------- CSS ----------
rep('</style>','''.kinds{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:6px 14px;margin:4px 0 2px}
.kinds .kd{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:700;color:var(--ink);background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:7px 12px;min-height:44px;cursor:pointer}
.kinds .kd input{width:22px;height:22px;flex:none;accent-color:#f0587f}.kinds .kd small{margin-left:auto;font-weight:700;color:var(--ink-soft);font-size:13px;white-space:nowrap}
.kinds .kd.off{opacity:.5;cursor:default}
#stQuiz.wr .stem{grid-template-columns:minmax(0,1fr) auto;gap:18px;place-items:center}
@media (max-aspect-ratio:1/1){#stQuiz.wr .stem{grid-template-columns:1fr}}
.wpad{width:min(54vh,44vw,520px);aspect-ratio:1;touch-action:none;user-select:none;-webkit-user-select:none}
@media (max-aspect-ratio:1/1){.wpad{width:min(46vh,84vw)}}
.wpad svg{width:100%;height:100%;display:block;touch-action:none;cursor:crosshair}
.wpad .pbg{fill:#fffdf6;stroke:#e9b949;stroke-width:12}.wpad .pgrid{stroke:#f1d9a0;stroke-width:5;stroke-dasharray:22 20;fill:none}
#padGhost path{fill:#e6dfe9}#padInk path{fill:#3d2f4d}#padInk path.auto{fill:#f0587f}
#padHint{fill:#ffb21e;opacity:0;pointer-events:none}#padHint.on{animation:padHint 1s ease-out}
@keyframes padHint{0%{opacity:0}18%{opacity:1}70%{opacity:1}100%{opacity:0}}
#padLine{fill:none;stroke:#2c7be5;stroke-width:30;stroke-linecap:round;stroke-linejoin:round;pointer-events:none}
.padBtns{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:10px}
.padBtns p{font-family:var(--sans)!important;font-weight:900!important;font-size:clamp(17px,2.2vw,24px)!important;color:var(--ink-soft)!important;min-height:1.4em}
.padBtns p.bad{color:var(--bad)!important}
.padBtns button{font-size:17px;font-weight:700;padding:8px 18px;border-radius:99px;min-height:44px}
#stQuiz.wr .stem .word{font-size:clamp(52px,9vw,104px)}#stQuiz.wr .stem .word.w3{font-size:clamp(44px,7.4vw,84px)}#stQuiz.wr .stem .word.w4{font-size:clamp(36px,6vw,68px)}
.zbox{display:inline-flex;align-items:center;vertical-align:-.08em}
.zyv{display:inline-flex;align-items:flex-end;font-family:var(--sans);font-weight:700;line-height:1;font-size:.36em;letter-spacing:0;margin-left:.12em;color:#c2356a}
.zyv .zl{display:flex;flex-direction:column;align-items:center}.zyv .zl b{display:block;font-weight:700;line-height:1.04}.zyv .zl b.yi{position:relative;color:transparent;min-width:1em}.zyv .zl b.yi::after{content:"";position:absolute;left:10%;right:10%;top:50%;height:.12em;margin-top:-.06em;border-radius:.06em;background:#c2356a}
.zyv .zl em{font-style:normal;display:block;height:.42em;line-height:.5}.zyv .zt{margin-left:-.02em;padding-bottom:.12em}
.stem .word.polyq b{font-weight:400;color:#c2356a;border-bottom:6px solid #ffd23f}
.choices.zyc button{font-family:var(--sans);font-weight:900;font-size:clamp(30px,5vw,54px);letter-spacing:.04em}
</style>''')

# ---------- HTML ----------
rep('''<option value="20">20 分鐘</option></select></label>''','''<option value="20">20 分鐘</option></select></label>
        <label>這一場出幾題（全班同一批）<select id="sCnt"><option value="0" selected>自動（看時間和範圍）</option><option value="10">10 題</option><option value="15">15 題</option><option value="20">20 題</option><option value="30">30 題</option><option value="-1">自己填題數</option></select></label>
        <label id="lbCntN" hidden>題數（5～200）<input class="txt" id="sCntN" inputmode="numeric" maxlength="3" value="12"></label>''')
rep('''      <div id="sCustomBox" hidden>''','''      <div id="sKindBox" hidden>
        <p class="note" style="margin:10px 0 2px"><b>要出哪些題型？</b>（可以複選，只會出打勾的）</p>
        <div class="kinds" id="sKinds"></div>
      </div>
      <div id="sCustomBox" hidden>''')
rep('''<div class="word" id="qWord"></div></div></div>''','''<div class="word" id="qWord"></div><div class="padBtns" id="padBtns" hidden><p id="padInfo"></p><button id="padGiveUp">不會寫，看答案</button></div></div><div class="wpad" id="qPad" hidden></div></div>''')
rep('''資料 30 天後自動刪除。© 老師媽咪／范范老師</p>''','''資料 30 天後自動刪除。筆順資料來源：教育部常用國字標準字體筆順學習網。© 老師媽咪／范范老師</p>''')

# ---------- 設定打包 ----------
rep('''c.mode || 0, c.sem || 0];''','''c.mode || 0, c.sem || 0, c.kinds || 0, c.cnt || 0];''')
rep('''sem: b.length > 25 ? b[25] : 0 };''','''sem: b.length > 25 ? b[25] : 0, kinds: b.length > 26 ? b[26] : 0, cnt: b.length > 27 ? b[27] : 0 };''')

# ---------- 資料與寫字板 ----------
rep('''function makeBank(cfg) {
  if (cfg.ed === "自訂") return customBank();''','''/* 南一 一、二年級：每個生字在語詞裡的注音（看注音寫國字用），和二年級的多音字題目。輕聲寫成「˙ㄇㄜ」。 */
const ZY = '''+ZY+''';
const POLY = '''+POLY+''';
/* 題型：老師可以勾選。沒有設定（舊的班級）＝前五種。 */
const KINDS = [[1, "word", "語詞填字（練生字）"], [2, "def", "看意思選字（練語詞的意思）"], [4, "sent", "句子填字"], [8, "fix", "改錯字（批改作業）"], [16, "boss", "四字語詞、成語填字（魔王題）"], [32, "stroke", "生字筆順（用手寫）"], [64, "write", "看注音寫國字（用手寫）"], [128, "poly", "多音字選注音"]];
const SKID = { "南一": "n", "康軒": "k", "翰林": "h" };
/* 筆順資料一課一個檔，只有用到手寫題型的班級才下載 */
function loadSk(cfg) {
  if (!((cfg.kinds || 0) & 96) || !SKID[cfg.ed]) return Promise.resolve();
  const one = n => new Promise((ok, no) => { const el = document.createElement("script"); el.src = "sk/" + SKID[cfg.ed] + cfg.gr + "-" + String(n).padStart(2, "0") + ".js"; el.onload = ok; el.onerror = () => { el.remove(); no(new Error("sk")); }; document.head.appendChild(el); });
  const ps = []; for (let n = cfg.from; n <= cfg.to; n++) ps.push(one(n).catch(() => one(n)));
  return Promise.all(ps);
}
'''+SKM+'''/* 直式注音：ㄧ 要躺平，聲調在右邊，輕聲的點在最上面 */
function zyV(z) {
  const light = z[0] === "˙", t = /[ˊˇˋ]$/.test(z) ? z.slice(-1) : "", body = z.replace(/^˙/, "").replace(/[ˊˇˋ]$/, "");
  return '<span class="zyv" aria-label="' + esc(z) + '"><span class="zl">' + (light ? "<em>˙</em>" : "") + Array.from(body).map(x => x === "ㄧ" ? '<b class="yi">ㄧ</b>' : "<b>" + x + "</b>").join("") + "</span>" + (t ? '<span class="zt">' + t + "</span>" : "") + "</span>";
}
function makeBank(cfg) {
  if (cfg.ed === "自訂") return customBank();''')

# ---------- 出題 ----------
rep('''  const chars = Array.from(list.slice(cfg.from - 1, cfg.to).join("")).filter(c => curMap[c] || two(c).length);''','''  const K = cfg.kinds || 31, book = cfg.ed + cfg.gr, zyMap = ZY[book] || {}, polyMap = POLY[book] || {}, hasSk = !!SKID[cfg.ed];
  const wordsOf = c => { const r = curMap[c]; return r ? r[1].split(" ").filter(Boolean) : two(c); };
  const defOf = (c, w, wi) => { const r = curMap[c]; if (r && (r[5] || r[6])) return ""; return (r && r[3 + wi]) || (DEFS[w] && !DEFS[w].includes(c) ? DEFS[w] : ""); };
  /* 這個字可以出哪幾種題（k：老師勾選的題型） */
  const cands = (c, k) => { const r = curMap[c], ws = wordsOf(c), o = [];
    if ((k & 8) && fixMap[c]) o.push("fix");
    if ((k & 4) && r && r[2]) o.push("sent");
    if ((k & 2) && ws.some((w, i) => defOf(c, w, i))) o.push("def");
    if ((k & 1) && ws.length) o.push("word");
    if ((k & 32) && hasSk) o.push("stroke");
    if ((k & 64) && hasSk && zyMap[c]) o.push("write");
    if ((k & 128) && polyMap[c]) o.push("poly");
    return o; };
  const rangeChars = Array.from(new Set(Array.from(list.slice(cfg.from - 1, cfg.to).join(""))));
  const chars = rangeChars.filter(c => cands(c, K).length);
  const kn = {}; rangeChars.forEach(c => cands(c, 255).forEach(k => kn[k] = (kn[k] || 0) + 1));''')
rep('''  const B1 = (BOSS1[cfg.ed + cfg.gr] || []).filter(b => inRange.has(b[1]) || "山水".includes(b[1]));
  if (B1.length) idi = B1.map(b => b[0]);''','''  const B1all = (BOSS1[cfg.ed + cfg.gr] || []).filter(b => inRange.has(b[1]) || "山水".includes(b[1])), B1 = (K & 16) ? B1all : [];
  if (B1all.length) idi = B1all.map(b => b[0]);''')
rep('''  let bag = [], ibag = [];
  return {
    size: chars.length, curated: !!cur, idioms: idi,''','''  const avail = (idi.length ? 16 : 0) | KINDS.reduce((m, k) => m | (kn[k[1]] ? k[0] : 0), 0);
  if (!(K & 16)) idi = [];
  let bag = [], ibag = [];
  return {
    size: chars.length, curated: !!cur, idioms: idi, avail, kn, kinds: K,''')
rep('''fix: fixMap[c] || [] }''','''fix: fixMap[c] || [], zy: zyMap[c] || [], poly: polyMap[c] || [] }''',2)
a=s.index('''      if (!bag.length) bag = shuffle(chars.slice());
      const c = bag.pop(), r = curMap[c], words = r ? r[1].split(" ") : two(c);'''); b=s.index('''      return { answer: c, pos, other, options: shuffle([c, ...wrong]), word, sent: useSent ? r[2] : "", def, k: "c" + c };''')
s=s[:a]+'''      if (!chars.length) return null;
      if (!bag.length) bag = shuffle(chars.slice());
      const c = bag.pop(), r = curMap[c], words = wordsOf(c), ks = cands(c, K), kind = ks[Math.floor(Math.random() * ks.length)];
      const fx = fixMap[c];
      if (kind === "fix") { const fi = Math.floor(Math.random() * fx.length), f = fx[fi]; return { k: "x" + c + fi, fix: true, answer: c, bad: f[1], sent: f[0], tip: f[3], options: shuffle([c, ...Array.from(f[2])]), word: "" }; }
      if (kind === "stroke") return { kd: "s", stroke: true, answer: c, word: words[0] || "", options: [], k: "s" + c };
      if (kind === "write") { const it = zyMap[c][Math.floor(Math.random() * zyMap[c].length)]; return { kd: "w", write: true, answer: c, word: it[0], zy: it[1], options: [], k: "w" + c }; }
      if (kind === "poly") { const pi = Math.floor(Math.random() * polyMap[c].length), it = polyMap[c][pi]; return { kd: "p", poly: true, ch: c, word: it[0], answer: it[1], options: shuffle([it[1], ...it[2]]), k: "p" + c + pi }; }
      const useSent = kind === "sent";
      let wis = words.map((w, i) => i); if (kind === "def") wis = wis.filter(i => defOf(c, words[i], i));
      const wi = useSent ? 0 : wis[Math.floor(Math.random() * wis.length)], word = (useSent ? words[0] : words[wi]) || "", pos = Array.from(word).indexOf(c), other = Array.from(word)[1 - pos];
      const make = x => word.replace(c, x), inWord = Array.from(word);
      const picked = r && (useSent ? r[5] : (r[6] || "").split(" ")[wi]);       // 有挑好的錯選項就用（一年級：避免另一個字放進去也通）
      const wrong = picked ? Array.from(picked) : shuffle(pool.filter(x => x !== c && !inWord.includes(x) && (!word || !ALLWORDS.has(make(x))))).slice(0, 3);
      const def = kind === "def" ? defOf(c, word, wi) : "";
'''+s[b:]

# ---------- 全班固定題目 ----------
rep('''[cfg.ed, cfg.gr, cfg.sem || 0, cfg.from, cfg.to].join(","));''','''[cfg.ed, cfg.gr, cfg.sem || 0, cfg.from, cfg.to].join(",") + (cfg.kinds || cfg.cnt ? "|" + (cfg.kinds || 0) + "," + (cfg.cnt || 0) : ""));''')
a=s.index('''    const want = Math.min(240, Math.max(40,'''); b=s.index('''  } finally { Math.random = R; }
  const all = N.concat(H);''')
s=s[:a]+'''    const cnt = cfg.cnt > 0 ? Math.min(200, cfg.cnt) : 0;                     // 老師自己訂的題數（0＝自動：時間越長、範圍越大，題目越多）
    const total = cnt || Math.min(240, Math.max(40, (cfg.min || 5) * 12, Math.round((src.size || 0) * .75))), wantH = cnt ? Math.round(cnt / 5) : Math.max(8, Math.round(total / 5)), seen = new Set();
    const sig = q => JSON.stringify([q.text, q.word, q.sent, q.html, q.ask, q.idiom, q.answer, q.kd, q.ch]);
    const fillN = want => { for (let t = 0; t < want * 8 + 40 && N.length < want; t++) { const q = src.next(false); if (!q || q.boss) continue; const k = sig(q); if (seen.has(k)) continue; seen.add(k); N.push(q); } };
    fillN(cnt ? cnt - wantH : total);
    for (let t = 0; t < wantH * 8 && H.length < wantH; t++) { const q = src.next(true); if (!q || !q.boss) break; const k = sig(q); if (seen.has(k)) continue; seen.add(k); H.push(q); }
    if (cnt) fillN(cnt - H.length);                                           // 魔王題不夠（或沒勾）就用一般題補滿
'''+s[b:]

# ---------- 檢討 ----------
rep('''  if (q.fix) return { q: "改錯字：" + E(q.sent)''','''  if (q.stroke) return { q: "生字筆順：照筆順寫出「" + E(q.answer) + "」" + (q.word ? "（" + E(q.word) + "）" : ""), a: E(q.answer) + "（筆順要正確）", o: [] };
  if (q.write) return { q: "看注音寫國字：" + E(q.word).replace(E(q.answer), "（" + E(q.zy) + "）"), a: E(q.answer) + "（" + E(q.word) + "）", o: [] };
  if (q.poly) return { q: "多音字：「" + E(q.word) + "」的「" + E(q.ch) + "」怎麼讀？", a: E(q.answer), o: q.options.map(E) };
  if (q.fix) return { q: "改錯字：" + E(q.sent)''')
rep('''name = c => c === "X" ? "沒找到錯字" : v.o["ABCD".indexOf(c)] || "";''','''name = c => q.stroke ? "筆順或筆畫寫錯" : q.write ? "沒有寫出來" : c === "X" ? "沒找到錯字" : v.o["ABCD".indexOf(c)] || "";''')

# ---------- 學生平板 ----------
rep('''ST.bank = classBank(ST.cfg, ST.code);
    if (!ST.bank || !ST.bank.size) throw new Error("server");''','''ST.bank = classBank(ST.cfg, ST.code);
    if (!ST.bank || !ST.bank.size) throw new Error("server");
    await loadSk(ST.cfg);''')
rep('''wrong_password: "這個分頁的登入資料失效了，請重新開班。" };''','''wrong_password: "這個分頁的登入資料失效了，請重新開班。", sk: "寫字題的筆順資料沒有下載成功，請檢查網路後再試一次。" };''')
rep('''  drawCombo();
  $("qChoices").className = "choices"; $("qAsk").className = "";''','''  drawCombo();
  $("qChoices").className = "choices"; $("qAsk").className = ""; $("qPad").hidden = true; $("padBtns").hidden = true; $("stQuiz").classList.remove("wr"); PAD.q = null;
  if (q.stroke || q.write) {
    if (!padOpen(q)) { ST.skip = (ST.skip || 0) + 1; if (ST.skip < 40) { ST.n--; return nextQ(); } }
    return;
  }
  if (q.poly) {
    $("qAsk").textContent = "「" + q.word + "」的「" + q.ch + "」要讀哪一個音？";
    $("qWord").className = "word polyq" + (q.word.length > 3 ? " w4" : q.word.length > 2 ? " w3" : ""); $("qWord").innerHTML = esc(q.word).replace(esc(q.ch), "<b>" + esc(q.ch) + "</b>");
    const box = $("qChoices"); box.innerHTML = ""; box.className = "choices zyc n" + q.options.length;
    q.options.forEach(o => { const b = document.createElement("button"); b.textContent = o; b.dataset.v = o; b.onclick = () => answer(o, b); box.appendChild(b); });
    return;
  }''')
# 答對的處理抽成一個函式，寫字題也用
a=s.index('''    ST.right++; ST.streak++; ST.best = Math.max(ST.best, ST.streak);'''); b=s.index('''  } else {
    SFX.wrong(); ST.wrong++; ST.streak = 0; drawCombo(); noteWrong(q, ch); redoPush(q); btn.classList.add("no");''')
body=s[a:b]; assert body.count('btn.classList.add("ok");')==1
body2=body.replace('btn.classList.add("ok");','if (btn) btn.classList.add("ok");')
s=s[:a]+'    rightDone(q, btn);\n'+s[b:]
rep('''function answer(ch, btn) {''','''function rightDone(q, btn) {
  const fb = $("qFb");
'''+body2+'''}
/* ===== 寫字板：一筆一筆寫，筆順和方向都要對 ===== */
const PAD = { q: null };
function padOpen(q) {
  const S = (window.SKD || {})[q.answer]; if (!S || !S.length) return false;
  const meds = S.map(x => { const o = []; for (let i = 0; i < x[1].length; i += 2) o.push([x[1][i], x[1][i + 1]]); return o; });
  Object.assign(PAD, { q, S, meds, k: 0, miss: 0, bad: 0, help: 0, badAt: 0, done: false, pts: null, L: q.stroke ? 1.05 : 1.5 });
  $("stQuiz").classList.add("wr"); $("qChoices").innerHTML = ""; $("qPad").hidden = false; $("padBtns").hidden = false; $("padGiveUp").hidden = !q.write;
  if (q.stroke) { $("qAsk").textContent = "照著筆順，在右邊的格子裡把這個字寫出來。"; $("qWord").className = "word"; $("qWord").textContent = q.answer; }
  else { $("qAsk").textContent = "看注音，在右邊的格子裡寫出國字。"; $("qWord").className = "word" + (q.word.length > 3 ? " w4" : q.word.length > 2 ? " w3" : ""); $("qWord").innerHTML = esc(q.word).replace(esc(q.answer), '<span class="zbox"><i>？</i>' + zyV(q.zy) + "</span>"); }
  $("qPad").innerHTML = '<svg viewBox="0 0 1024 1024" id="padSvg" role="img" aria-label="寫字的格子"><rect x="6" y="6" width="1012" height="1012" rx="44" class="pbg"/><path d="M512 6V1018M6 512H1018" class="pgrid"/><g id="padGhost">' + (q.stroke ? S.map(x => '<path d="' + x[0] + '"/>').join("") : "") + '</g><g id="padInk"></g><path id="padHint" d=""/><polyline id="padLine" points=""/></svg>';
  const svg = $("padSvg"), pos = e => { const r = svg.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 1024, (e.clientY - r.top) / r.height * 1024]; };
  const draw = () => $("padLine").setAttribute("points", (PAD.pts || []).map(p => p[0].toFixed(0) + "," + p[1].toFixed(0)).join(" "));
  svg.onpointerdown = e => { e.preventDefault(); if (PAD.done || ST.lock || ST.over) return; try { svg.setPointerCapture(e.pointerId); } catch (x) {} PAD.pts = [pos(e)]; draw(); };
  svg.onpointermove = e => { if (!PAD.pts) return; e.preventDefault(); const p = pos(e), l = PAD.pts[PAD.pts.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 6) { PAD.pts.push(p); draw(); } };
  svg.onpointerup = svg.onpointercancel = e => { if (!PAD.pts) return; const pts = PAD.pts; PAD.pts = null; draw(); padStroke(pts); };
  svg.oncontextmenu = e => e.preventDefault();
  padInfo(""); return true;
}
function padInfo(msg) { const p = $("padInfo"); p.className = msg ? "bad" : ""; p.textContent = msg || (PAD.done ? "" : "第 " + (PAD.k + 1) + " 筆／共 " + PAD.S.length + " 筆"); }
function padInk(k, auto) { const p = document.createElementNS("http://www.w3.org/2000/svg", "path"); p.setAttribute("d", PAD.S[k][0]); if (auto) p.setAttribute("class", "auto"); $("padInk").appendChild(p); }
function padHint() { const h = $("padHint"); h.setAttribute("d", PAD.S[PAD.k][0]); h.classList.remove("on"); void h.getBoundingClientRect(); h.classList.add("on"); }
function padNext(auto) {
  padInk(PAD.k, auto); PAD.k++; PAD.miss = 0;
  if (PAD.k >= PAD.S.length) return padEnd(false);
  padInfo("");
}
function padStroke(pts) {
  if (PAD.done || ST.lock || ST.over || !PAD.q) return;
  const res = SKM.judge(pts, PAD.meds, PAD.k, PAD.L), stroke = !!PAD.q.stroke;
  if (res === "tap") return;
  if (res === "ok") { SFX.tap(); return padNext(false); }
  PAD.miss++;
  if (res === "order" || res === "dir") { PAD.bad++; if (!PAD.badAt) PAD.badAt = PAD.k + 1; }
  padInfo(res === "order" ? "筆順不對喔！這一筆還沒輪到。" : res === "dir" ? "方向反了，換個方向寫。" : "再寫一次，照著位置慢慢寫。");
  if (stroke ? (res !== "miss" || PAD.miss >= 2) : PAD.miss >= 3) { padHint(); if (!stroke) PAD.help++; }   // 提示：把這一筆亮給他看
  if (PAD.miss >= (stroke ? 5 : 6)) { PAD.help++; PAD.auto = (PAD.auto || 0) + 1; padNext(true); }             // 一直寫不出來：幫他補上這一筆，不要卡住
}
function padEnd(gaveUp) {
  if (PAD.done) return; PAD.done = true; const q = PAD.q, stroke = !!q.stroke;
  if (gaveUp) { for (let k = PAD.k; k < PAD.S.length; k++) padInk(k, true); PAD.k = PAD.S.length; }
  padInfo(""); $("padGiveUp").hidden = true;
  const ok = !gaveUp && (stroke ? !PAD.bad && !PAD.auto : !PAD.help);
  setTimeout(() => answerW(ok, gaveUp ? "答案是「" + q.answer + "」，看清楚怎麼寫，等一下還會再考一次！" : stroke ? (PAD.bad ? "字寫出來了，可是第 " + PAD.badAt + " 筆的筆順不對，等一下再練一次！" : "有幾筆沒寫好，等一下再練一次！") : "寫出來了，可是有看提示，等一下再考一次！"), ok ? 350 : 500);
}
$("padGiveUp").onclick = () => { if (!PAD.q || PAD.done || ST.lock || ST.over) return; padEnd(true); };
function answerW(ok, why) {
  if (ST.lock || ST.over) return;
  ST.lock = true; ST.tries++; const q = ST.q;
  if (ok) return rightDone(q, null);
  SFX.wrong(); ST.wrong++; ST.streak = 0; drawCombo(); noteWrong(q, null); redoPush(q);
  const fb = $("qFb"); fb.className = "fb no"; fb.textContent = why; ST.dirty = true; setTimeout(nextQ, 3000);
}
/* 測試用：現在這一筆在螢幕上的位置 */
window.__padPts = k => { if (!PAD.q) return null; const r = $("padSvg").getBoundingClientRect(), i = k == null ? PAD.k : k; return PAD.meds[i] ? SKM.resample(PAD.meds[i], 12).map(p => [r.left + p[0] / 1024 * r.width, r.top + p[1] / 1024 * r.height]) : null; };
window.__padState = () => PAD.q ? { k: PAD.k, n: PAD.S.length, bad: PAD.bad, help: PAD.help, done: PAD.done, kind: PAD.q.stroke ? "stroke" : "write" } : null;
function answer(ch, btn) {''')
rep('''q.fix ? "應該是「" + q.answer + "」。" + (q.tip || "") : "是「''','''q.fix ? "應該是「" + q.answer + "」。" + (q.tip || "") : q.poly ? "「" + q.word + "」的「" + q.ch + "」要讀「" + q.answer + "」，記起來！" : "是「''')

# ---------- 老師設定 ----------
rep('''function readSetup() {
  const from = +$("sFrom").value, to = Math.max(from, +$("sTo").value);
  return { ed: $("sEd").value,''','''const isCh = c => c.ed !== "自訂" && c.ed !== "英語" && !/數學$/.test(c.ed);
let kindPick = null; try { const v = JSON.parse(localStorage.getItem("g101kinds")); if (Number.isInteger(v)) kindPick = v; } catch (e) {}
const readKinds = () => { let m = 0; $("sKinds").querySelectorAll("input:checked").forEach(i => m |= +i.value); return m; };
function drawKinds() {
  const c = readSetup(), box = $("sKindBox"), b = isCh(c) ? makeBank(Object.assign({}, c, { kinds: 255 })) : null;
  box.hidden = !b; if (!b) { $("sKinds").innerHTML = ""; return; }
  const want = kindPick == null ? 31 : kindPick;
  $("sKinds").innerHTML = KINDS.map(k => { const boss = k[1] === "boss", n = boss ? 0 : (b.kn[k[1]] || 0), on = boss ? !!(b.avail & 16) : n > 0;
    return '<label class="kd' + (on ? "" : " off") + '"><input type="checkbox" value="' + k[0] + '"' + (on && (want & k[0]) ? " checked" : "") + (on ? "" : " disabled") + ">" + k[2] + "<small>" + (!on ? "這個範圍沒有" : boss ? "每五題一題" : n + " 個字") + "</small></label>"; }).join("");
  $("sKinds").querySelectorAll("input").forEach(i => i.onchange = () => { let m = kindPick == null ? 31 : kindPick; $("sKinds").querySelectorAll("input:not(:disabled)").forEach(x => m = x.checked ? m | +x.value : m & ~+x.value); kindPick = m; try { localStorage.setItem("g101kinds", String(m)); } catch (e) {} setupInfo(true); });
}
function readSetup() {
  const from = +$("sFrom").value, to = Math.max(from, +$("sTo").value), cs = +$("sCnt").value, ed = $("sEd").value;
  const cnt = cs < 0 ? Math.max(5, Math.min(200, parseInt($("sCntN").value, 10) || 5)) : cs;
  return { kinds: isCh({ ed }) ? readKinds() : 0, cnt, ed,''')
rep('''function setupInfo() {
  const c = readSetup(), own = c.ed === "自訂";''','''function setupInfo(keep) {
  if (keep !== true) drawKinds();
  $("lbCntN").hidden = +$("sCnt").value >= 0;
  const c = readSetup(), own = c.ed === "自訂";''')
a=s.index('''  $("sInfo").textContent = bank ? "題庫：" + c.ed + "版 " + c.gr + " 年級上學期 第 "'''); b=s.index('''$("sCustom").oninput = setupInfo;''')
s=s[:a]+'''  if (!bank) { $("sInfo").textContent = "找不到這個版本和年級的生字資料。"; return; }
  const names = KINDS.filter(k => (bank.kinds & k[0]) && (k[1] === "boss" ? bank.idioms.length : bank.kn[k[1]])).map(k => k[2].replace(/（.*?）/g, ""));
  if (!c.kinds || !bank.size) { $("sInfo").textContent = "請至少勾選一種這個範圍有的題型（魔王題以外）。"; return; }
  let fixed = ""; if (c.cnt) { const n = classBank(c, "preview").all.length; fixed = "這一場固定出 " + n + " 題" + (n < c.cnt ? "（這個範圍和題型最多只能出 " + n + " 題）" : "") + "，全班都是同一批題目，答完一輪會再出一次，檢討比較好對。"; }
  $("sInfo").textContent = "題庫：" + c.ed + "版 " + c.gr + " 年級上學期 第 " + c.from + "～" + c.to + " 課，共 " + bank.size + " 個生字。題型：" + names.join("、") + "。" + fixed + (c.gr === 1 ? "一年級的句子和選項只用一上學過的字。" : bank.curated ? "" : "語詞是電腦從詞庫挑的，建議先按「看題庫」檢查。") + ((c.kinds & 96) ? "手寫題要用手指或觸控筆在平板上寫，筆順和方向對才算答對。" : "") + NEEDTXT;
}
'''+s[b:]
rep('''$("sCustom").oninput = setupInfo;''','''$("sCustom").oninput = () => setupInfo();''')
rep('''["sFrom", "sTo", "sMin", "sRate"].forEach(id => $(id).onchange = setupInfo);''','''["sFrom", "sTo", "sMin", "sRate", "sCnt"].forEach(id => $(id).onchange = () => setupInfo()); $("sCntN").oninput = () => setupInfo(true);''')
rep('''$("sEd").onchange = () => { $("sSem").value = "0"; fillLessons(); setupInfo(); };''','''$("sEd").onchange = () => { $("sSem").value = "0"; fillLessons(); };''')
rep('''  const bk0 = makeBank(cfg); if (!bk0) { msg.textContent = "找不到這個版本和年級的題庫。"; return; }''','''  const bk0 = makeBank(cfg); if (!bk0) { msg.textContent = "找不到這個版本和年級的題庫。"; return; }
  if (isCh(cfg) && (!cfg.kinds || !bk0.size)) { msg.textContent = "請至少勾選一種這個範圍有的題型（魔王題以外）。"; return; }''')
rep('''  { const bk0 = makeBank(cfg); if (bk0 && bk0.xm''','''  if (isCh(cfg)) { const b1 = makeBank(cfg); if (!cfg.kinds || !b1 || !b1.size) { $("sMsg").textContent = "請至少勾選一種這個範圍有的題型（魔王題以外）。"; return; } }
  { const bk0 = makeBank(cfg); if (bk0 && bk0.xm''')
# 看題庫：把注音和多音字也列出來，老師可以核對
rep('''r.fix.map(f => "<div class='fx'>改錯字：" + esc(f[0]).replace(f[1], "<s>" + f[1] + "</s>") + "</div>").join("")''','''r.fix.map(f => "<div class='fx'>改錯字：" + esc(f[0]).replace(f[1], "<s>" + f[1] + "</s>") + "</div>").join("") + (r.zy.length ? "<div class='fx'>注音：" + r.zy.map(z => esc(z[0]) + "（" + esc(z[1]) + "）").join("、") + "</div>" : "") + r.poly.map(p => "<div class='fx'>多音字：" + esc(p[0]) + "（" + esc(p[1]) + "），錯的選項 " + esc(p[2].join("、")) + "</div>").join("")''')
rep('''改錯字（劃線的是寫錯的字，取自批改作業小遊戲）。";''','''改錯字（劃線的是寫錯的字，取自批改作業小遊戲）。" + (ZY[c.ed + c.gr] ? "「注音」那一行是「看注音寫國字」會用到的讀音，「多音字」那一行是多音字的題目，請幫忙看一下有沒有和課本不一樣的地方。" : "");''')
open('site/index.html','w',encoding='utf-8').write(s)
print('ok',len(s))
