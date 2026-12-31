/* ===== 彩蛋：自己畫的煙火 =====
   老師開班時勾選才有。101 全亮之後、倒數之前，平板出現一塊夜空讓孩子用 20 秒畫煙火；
   電視先把全班的作品排出來給老師看（可以點掉不想放的），老師按下去才一起放。
   作品跟答題紀錄一起加密送出（第二段，最多 186 個位元組，所以只留簡單的線條），後台不用改。 */
const EGG_COL = ["#FFE14A", "#FF6B9D", "#7CF5E6", "#B79CFF", "#FFFFFF", "#FF9D3C"];
const eggOn = cfg => !!(cfg && (cfg.snd == null ? 0 : cfg.snd) & 16);
/* 筆畫 → 位元組：第一格是顏色，後面每兩格一個點（0～250），255,255 表示提筆 */
function eggEncode(strokes, col) {
  strokes = strokes.filter(s => s.length > 1); if (!strokes.length) return null;
  const len = s => s.reduce((n, p, i) => i ? n + Math.hypot(p[0] - s[i - 1][0], p[1] - s[i - 1][1]) : 0, 0);
  const total = strokes.reduce((n, s) => n + len(s), 0) || 1, room = 91 - strokes.length;      // 一共放得下 92 組數字
  const out = [col & 7];
  strokes.forEach((s, si) => {
    const n = Math.max(2, Math.round(room * len(s) / total)), L = len(s) || 1; let acc = 0, k = 1, last = s[0]; const pts = [s[0]];
    for (let i = 1; i < n; i++) { const want = L * i / (n - 1); while (k < s.length && acc + Math.hypot(s[k][0] - last[0], s[k][1] - last[1]) < want) { acc += Math.hypot(s[k][0] - last[0], s[k][1] - last[1]); last = s[k]; k++; }
      if (k >= s.length) { pts.push(s[s.length - 1]); break; } const d = Math.hypot(s[k][0] - last[0], s[k][1] - last[1]) || 1, f = (want - acc) / d; const p = [last[0] + (s[k][0] - last[0]) * f, last[1] + (s[k][1] - last[1]) * f]; acc = want; last = p; pts.push(p); }
    if (si) out.push(255, 255);
    pts.forEach(p => out.push(Math.max(0, Math.min(250, Math.round(p[0]))), Math.max(0, Math.min(250, Math.round(p[1])))));
  });
  return new Uint8Array(out.slice(0, 186));
}
function eggDecode(a) {
  if (!a || a.length < 5) return null; const strokes = [[]];
  for (let i = 1; i + 1 < a.length; i += 2) { if (a[i] === 255 && a[i + 1] === 255) strokes.push([]); else if (a[i] <= 250 && a[i + 1] <= 250) strokes[strokes.length - 1].push([a[i], a[i + 1]]); }
  const s = strokes.filter(x => x.length > 1); return s.length ? { col: EGG_COL[a[0] % EGG_COL.length], strokes: s } : null;
}
function eggPaint(cv, d, lw) {                                               // 把一張作品畫在小畫布上
  const c = cv.getContext("2d"), k = cv.width / 250; c.clearRect(0, 0, cv.width, cv.height); c.lineCap = c.lineJoin = "round"; c.strokeStyle = d.col; c.lineWidth = lw || cv.width / 40; c.shadowColor = d.col; c.shadowBlur = cv.width / 22;
  d.strokes.forEach(s => { c.beginPath(); s.forEach((p, i) => i ? c.lineTo(p[0] * k, p[1] * k) : c.moveTo(p[0] * k, p[1] * k)); c.stroke(); });
}
/* ---------- 平板：畫煙火 ---------- */
const EGG = { strokes: [], col: 0, cur: null, t: 0 };
async function eggPack(buf) { if (!ST.draw) return buf; const b = new Uint8Array(await crypto.subtle.encrypt(RSA, ST.pub, ST.draw)), a = new Uint8Array(buf), o = new Uint8Array(a.length + b.length); o.set(a); o.set(b, a.length); return o.buffer; }
function drawNote(note) {
  const p = String(note || "").split("|"); if (p[0] !== "D") return false;
  if (ST.eggId !== p[1] && !ST.fin) { ST.eggId = p[1]; eggOpen(+p[2] || 20); }
  return true;
}
function eggOpen(sec) {
  $("pad").hidden = true; $("lamp").hidden = true; ST.lock = true; sendUnits(); ST.dirty = true;
  const box = $("egg"), cv = $("eggCv"), c = cv.getContext("2d"); box.hidden = false; box.classList.remove("done"); EGG.strokes = []; EGG.cur = null;
  const size = () => { const r = cv.getBoundingClientRect(); cv.width = cv.height = Math.round(r.width * (window.devicePixelRatio || 1)); redraw(); };
  const redraw = () => { const d = { col: EGG_COL[EGG.col], strokes: EGG.strokes.concat(EGG.cur ? [EGG.cur] : []).filter(s => s.length > 1) }; c.clearRect(0, 0, cv.width, cv.height); if (d.strokes.length) eggPaint(cv, d, cv.width / 34); };
  const at = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 250, (e.clientY - r.top) / r.height * 250]; };
  cv.onpointerdown = e => { if (box.classList.contains("done")) return; e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (x) {} EGG.cur = [at(e)]; };
  cv.onpointermove = e => { if (!EGG.cur) return; const p = at(e), l = EGG.cur[EGG.cur.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 2) { EGG.cur.push(p); redraw(); } };
  cv.onpointerup = cv.onpointercancel = () => { if (EGG.cur && EGG.cur.length > 1 && EGG.strokes.length < 12) EGG.strokes.push(EGG.cur); EGG.cur = null; redraw(); };
  $("eggCols").innerHTML = ""; EGG_COL.forEach((col, i) => { const b = document.createElement("button"); b.style.background = col; b.setAttribute("aria-pressed", i === EGG.col); b.setAttribute("aria-label", "顏色 " + (i + 1)); b.onclick = () => { EGG.col = i; [...$("eggCols").children].forEach((x, j) => x.setAttribute("aria-pressed", j === i)); redraw(); }; $("eggCols").appendChild(b); });
  $("eggClear").onclick = () => { EGG.strokes = []; EGG.cur = null; redraw(); };
  const done = () => { clearInterval(EGG.t); if (box.classList.contains("done")) return; if (EGG.cur && EGG.cur.length > 1) EGG.strokes.push(EGG.cur); EGG.cur = null; box.classList.add("done");
    ST.draw = eggEncode(EGG.strokes, EGG.col); ST.dirty = true; setTimeout(push, 50); $("eggMsg").textContent = ST.draw ? "畫好了！抬頭看電視，等老師放煙火。" : "時間到！抬頭看電視，一起看煙火。"; };
  $("eggDone").onclick = done; window.__eggDone = done; window.__eggSet = (s, col) => { EGG.strokes = s; EGG.col = col || 0; redraw(); };
  let left = sec; $("eggT").textContent = left; $("eggMsg").textContent = "用手指畫出你的煙火，老師會放到 101 的天空！";
  clearInterval(EGG.t); EGG.t = setInterval(() => { left--; $("eggT").textContent = Math.max(0, left); if (left <= 5 && left > 0) SFX.tick(); if (left <= 0) done(); }, 1000);
  setTimeout(size, 30); window.addEventListener("resize", size);
}
/* ---------- 電視：收作品 → 老師先看 → 一起放 ---------- */
function eggHead(seat, bytes) { G.eggRaw = G.eggRaw || {}; if (bytes.length > 256) { G.eggRaw[seat] = bytes.slice(256, 512); return bytes.slice(0, 256); } return bytes; }
function eggFake(seat) {                                                     // 示範模式：假裝小朋友畫了這些
  const t = seat % 5, s = [], P = (r, a, cx, cy) => [(cx || 125) + r * Math.cos(a), (cy || 125) + r * Math.sin(a)];
  if (t === 0) { const a = []; for (let i = 0; i <= 10; i++) a.push(P(i % 2 ? 42 : 105, -Math.PI / 2 + i * Math.PI / 5)); s.push(a); }
  else if (t === 1) { const a = []; for (let i = 0; i <= 40; i++) { const u = i / 40 * 2 * Math.PI; a.push([125 + 6.2 * 16 * Math.pow(Math.sin(u), 3), 118 - 6.2 * (13 * Math.cos(u) - 5 * Math.cos(2 * u) - 2 * Math.cos(3 * u) - Math.cos(4 * u))]); } s.push(a); }
  else if (t === 2) { const a = []; for (let i = 0; i <= 44; i++) a.push(P(8 + i * 2.3, i * .42)); s.push(a); }
  else if (t === 3) { for (let i = 0; i < 8; i++) s.push([P(30, i * Math.PI / 4), P(108, i * Math.PI / 4)]); }
  else { const a = []; for (let i = 0; i <= 24; i++) a.push(P(100, i * Math.PI / 12)); s.push(a); s.push([P(8, 0, 90, 100), P(8, 3, 90, 100)]); s.push([P(8, 0, 160, 100), P(8, 3, 160, 100)]); const m = []; for (let i = 0; i <= 8; i++) m.push(P(55, Math.PI * (.15 + .7 * i / 8))); s.push(m); }
  return eggDecode(eggEncode(s, seat % EGG_COL.length));
}
async function eggCollect() {
  const out = [];
  for (const seat of joined()) {
    let d = null;
    if (G.demo) { if (seat % 7 !== 3) d = eggFake(seat); }
    else if (G.eggRaw && G.eggRaw[seat]) { try { d = eggDecode(new Uint8Array(await crypto.subtle.decrypt(RSA, G.privKey, G.eggRaw[seat]))); } catch (e) {} }
    if (d) out.push({ seat, d, on: true });
  }
  return out;
}
function eggStage(next) {
  if (!eggOn(G.cfg) || !(G.demo || G.noteOK) || G.eggDone) return next();
  if (G.solo) { G.eggDone = true; return eggSolo(next); }
  G.eggDone = true; G.eggRaw = {}; G.eggShow = [];
  const box = $("eggTv"), sec = window.__eggSec || 20; box.hidden = false; box.className = "sheet eggTv wait"; $("eggTvList").innerHTML = "";
  /* 網路慢的時候，別的廣播可能晚到、把「開始畫」蓋掉，所以畫的這段時間每兩秒重送一次，並且告訴平板還剩幾秒 */
  const eid = Date.now() % 1000000, sendD = n => { if (!G.demo && n > 5) setNote("D|" + eid + "|" + n).catch(() => {}); };
  G.eggLive = true; sendD(sec);
  if (G.T) G.T.announce("101 全亮了！放煙火之前，請大家用 <b>" + sec + " 秒</b>，畫出<b>自己的煙火</b>！", 5.5);
  $("eggTvH").textContent = "小朋友正在畫自己的煙火"; let left = sec; $("eggTvT").textContent = left;
  const iv = setInterval(async () => {
    left--; $("eggTvT").textContent = Math.max(0, left); if (left % 2 === 0) sendD(left);
    if (left === 0) $("eggTvH").textContent = "時間到！作品飛過來了……";
    if (left > -5) { if (left <= 0 && !G.demo) fetchStats().catch(() => {}); return; }                 // 多等幾秒，把最後送出的作品收齊
    clearInterval(iv); G.eggLive = false;
    if (!G.demo) { try { await fetchStats(); } catch (e) {} }
    const list = await eggCollect(); if (!list.length) { box.hidden = true; return next(); }
    box.className = "sheet eggTv pick"; $("eggTvH").textContent = "畫了 " + list.length + " 個，老師先看。點一下＝不放";
    const count = () => { const n = list.filter(x => x.on).length; $("eggGo").textContent = n ? "放這 " + n + " 個煙火！" : "都不放，直接倒數"; };
    list.forEach(it => { const b = document.createElement("button"); b.className = "eggCard"; b.innerHTML = "<canvas width='220' height='220'></canvas><span>" + it.seat + " 號</span>"; eggPaint(b.firstChild, it.d);
      b.onclick = () => { it.on = !it.on; b.classList.toggle("off", !it.on); count(); }; $("eggTvList").appendChild(b); });
    count();
    $("eggGo").onclick = () => { G.eggShow = list.filter(x => x.on); box.hidden = true; next(); };
    $("eggSkip").onclick = () => { G.eggShow = []; box.hidden = true; next(); };
  }, 1000);
}
/* 放煙火時：每一張作品先一道光衝上天，再炸開變成孩子畫的樣子 */
function eggFire() {
  const list = (G.eggShow || []).slice(); if (!list.length) return;
  let cv = $("eggFx"); if (!cv) { cv = document.createElement("canvas"); cv.id = "eggFx"; document.body.appendChild(cv); }
  const fit = () => { cv.width = innerWidth; cv.height = innerHeight; }; fit(); window.addEventListener("resize", fit);
  const c = cv.getContext("2d"), t0 = performance.now(), GAP = 1.15, LIFE = 4.2, rnd1 = n => { const x = Math.sin(n * 91.7) * 43758.5; return x - Math.floor(x); };
  const shots = []; for (let r = 0; r < 2; r++) list.forEach((it, i) => shots.push({ it, at: 1.2 + (r * list.length + i) * GAP, x: .1 + .8 * rnd1(i * 3 + r * 17 + 1), y: .14 + .3 * rnd1(i * 7 + r * 5 + 2), sz: .2 + .09 * rnd1(i + r * 9 + 3) }));
  const end = shots[shots.length - 1].at + LIFE;
  (function frame() {
    const t = (performance.now() - t0) / 1000; c.clearRect(0, 0, cv.width, cv.height); c.globalCompositeOperation = "lighter"; c.lineCap = c.lineJoin = "round";
    for (const s of shots) {
      const a = t - s.at; if (a < 0 || a > LIFE) continue;
      const W = cv.width, H = cv.height, cx = s.x * W, cy = s.y * H, R = s.sz * H, col = s.it.d.col;
      if (a < .55) { const u = a / .55, y = H - (H - cy) * (1 - Math.pow(1 - u, 2)); c.strokeStyle = col; c.globalAlpha = .9; c.lineWidth = 4; c.beginPath(); c.moveTo(cx, y + 46); c.lineTo(cx, y); c.stroke(); continue; }
      const b = a - .55, grow = 1 - Math.pow(1 - Math.min(1, b / .45), 3), fade = b > 2.4 ? Math.max(0, 1 - (b - 2.4) / 1.25) : 1, drop = b > 2.4 ? Math.pow(b - 2.4, 2) * H * .03 : 0;
      c.globalAlpha = fade; c.strokeStyle = col; c.shadowColor = col; c.shadowBlur = 18; c.lineWidth = Math.max(3, R / 34) * (1 + .25 * Math.sin(b * 14));
      s.it.d.strokes.forEach(st => { c.beginPath(); st.forEach((p, i) => { const x = cx + (p[0] - 125) / 125 * R * grow, y = cy + (p[1] - 125) / 125 * R * grow + drop; i ? c.lineTo(x, y) : c.moveTo(x, y); }); c.stroke(); });
      c.shadowBlur = 0; c.fillStyle = "#fff";
      s.it.d.strokes.forEach((st, si) => st.forEach((p, i) => { if ((i + si) % 2) return; const tw = .5 + .5 * Math.sin(b * 9 + i * 1.7 + si), x = cx + (p[0] - 125) / 125 * R * grow * (1 + .04 * tw), y = cy + (p[1] - 125) / 125 * R * grow + drop + (b > 1.2 ? (b - 1.2) * 6 * rnd1(i + si * 13) : 0); c.globalAlpha = fade * tw; c.beginPath(); c.arc(x, y, 2.6, 0, 7); c.fill(); }));
      if (b < 2.6) { c.globalAlpha = Math.min(1, b * 3) * fade; c.shadowBlur = 0; c.fillStyle = "#fff"; c.font = "900 " + Math.round(H * .03) + "px 'Noto Sans TC',sans-serif"; c.textAlign = "center"; c.fillText(s.it.label || s.it.seat + " 號", cx, cy + R + H * .04); }
    }
    c.globalAlpha = 1; c.globalCompositeOperation = "source-over";
    if (t < end && G.phase === "finale") requestAnimationFrame(frame); else c.clearRect(0, 0, cv.width, cv.height);
  })();
}

/* 沒有平板的玩法：請同學輪流上台，在電視（觸控大屏或滑鼠）上畫；老師在旁邊看著，所以不用再另外檢查 */
function eggSolo(next) {
  const box = $("egg"), cv = $("eggCv"), c = cv.getContext("2d"), list = []; let strokes = [], cur = null, col = 0;
  box.hidden = false; box.classList.remove("done"); box.classList.add("solo");
  if (G.T) G.T.announce("101 全亮了！放煙火之前，請同學<b>上台畫自己的煙火</b>！", 5.5);
  const size = () => { const r = cv.getBoundingClientRect(); cv.width = cv.height = Math.round(r.width * (window.devicePixelRatio || 1)); redraw(); };
  const redraw = () => { const d = { col: EGG_COL[col], strokes: strokes.concat(cur ? [cur] : []).filter(s => s.length > 1) }; c.clearRect(0, 0, cv.width, cv.height); if (d.strokes.length) eggPaint(cv, d, cv.width / 34); };
  const at = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 250, (e.clientY - r.top) / r.height * 250]; };
  const info = () => { $("eggT").textContent = list.length; $("eggMsg").innerHTML = "已經畫了 " + list.length + " 個煙火。<br>畫好按「畫好了，換下一位」；最多 12 個。"; $("eggAll").textContent = list.length ? "放這 " + list.length + " 個煙火！" : "不畫了，直接倒數"; };
  cv.onpointerdown = e => { e.preventDefault(); try { cv.setPointerCapture(e.pointerId); } catch (x) {} cur = [at(e)]; };
  cv.onpointermove = e => { if (!cur) return; const p = at(e), l = cur[cur.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 2) { cur.push(p); redraw(); } };
  cv.onpointerup = cv.onpointercancel = () => { if (cur && cur.length > 1 && strokes.length < 12) strokes.push(cur); cur = null; redraw(); };
  $("eggCols").innerHTML = ""; EGG_COL.forEach((cl, i) => { const b = document.createElement("button"); b.style.background = cl; b.setAttribute("aria-pressed", i === col); b.setAttribute("aria-label", "顏色 " + (i + 1)); b.onclick = () => { col = i; [...$("eggCols").children].forEach((x, k) => x.setAttribute("aria-pressed", k === i)); redraw(); }; $("eggCols").appendChild(b); });
  $("eggClear").onclick = () => { strokes = []; cur = null; redraw(); };
  $("eggDone").textContent = "畫好了，換下一位";
  $("eggDone").onclick = () => { const d = eggDecode(eggEncode(strokes, col)); if (d && list.length < 12) { list.push({ seat: list.length + 1, label: "第 " + (list.length + 1) + " 個", d, on: true }); SFX.right(); } strokes = []; cur = null; redraw(); info(); };
  $("eggAll").onclick = () => { const d = eggDecode(eggEncode(strokes, col)); if (d && list.length < 12) list.push({ seat: list.length + 1, label: "第 " + (list.length + 1) + " 個", d, on: true }); G.eggShow = list; box.hidden = true; box.classList.remove("solo"); next(); };
  window.__eggSoloSet = s => { strokes = s; redraw(); };
  info(); setTimeout(size, 30); window.addEventListener("resize", size);
}
