/* ===== 低年級注音 =====
   字型：ㄅ字嗨注音標楷（ButTaiwan/bpmfvs，Apache License 2.0）的子集，只在一、二年級的平板載入。
   破音字：在字後面加「異體字選擇子」挑讀音；課本的習慣「一」「不」標本調。 */
const ZYT = /*TABLE*/;
function zyIdx(s, i) {                                   // s：整句（陣列），i：第幾個字 → 第幾個讀音（0 是預設）
  const rs = ZYT.R[s[i]]; if (!rs) return 0;
  const cjk = x => x >= "\u4e00" && x <= "\u9fff"; let best = -1, n = 0;
  for (const [p, m] of rs) {
    const k = p.indexOf("*"), st = i - k; if (st < 0 || st + p.length > s.length) continue;
    let ok = true, lit = 0;
    for (let j = 0; j < p.length && ok; j++) { const pc = p[j], x = s[st + j]; if (pc === "*") ok = j === k; else if (pc === "?") ok = cjk(x); else { ok = pc === x; lit++; } }
    if (ok) { const sc = lit * 10 + p.length; if (sc > best) { best = sc; n = m; } }
  }
  return n;
}
const ZYVS = /[\u{E01E0}-\u{E01EF}]/gu;
function zyOn() {
  if (document.body.classList.contains("zy")) return; document.body.classList.add("zy");
  const SKIP = ".zyv,.noz,script,style,svg,textarea,input,#qPad", CTX = "#qWord,#qAsk,#qFb,button,p,h1,h2,h3,li,td,th,label";
  const vs = n => n ? String.fromCodePoint(0xE01E0 + n) : "";
  const q = () => (typeof ST !== "undefined" && ST.q) || null;
  const hole = el => { const Q = q(); return Q && !Q.poly && el.tagName === "I" && el.closest("#qWord") && Array.from(Q.answer || "").length === 1 ? Q.answer : null; };
  function ctxOf(node) {                                   // 這個文字節點所在的整句，和它在句子裡的位置
    const box = node.parentElement.closest(CTX) || node.parentElement; let s = [], at = 0;
    (function walk(el) { for (const ch of el.childNodes) {
      if (ch.nodeType === 3) { if (ch === node) at = s.length; s.push(...Array.from(ch.nodeValue.replace(ZYVS, ""))); }
      else if (ch.nodeType === 1) { const h = hole(ch); if (h) s.push(h); else if (!ch.matches(".zyv")) walk(ch); }
    } })(box);
    return [s, at];
  }
  function fix(node) {
    const pa = node.parentElement; if (!pa || pa.closest(SKIP)) return;
    const t = node.nodeValue; if (!/[\u4e00-\u9fff]/.test(t) || ZYVS.test(t)) { ZYVS.lastIndex = 0; return; }
    const Q = q();
    if (Q && Q.poly && pa.closest("#qAsk,#qWord") && t.includes(Q.ch)) {          // 多音字題：要考的那個字不能有注音
      const f = document.createDocumentFragment();
      t.split(Q.ch).forEach((part, k) => { if (k) { const sp = document.createElement("span"); sp.className = "noz"; sp.textContent = Q.ch; f.appendChild(sp); } if (part) f.appendChild(document.createTextNode(part)); });
      node.replaceWith(f); return;
    }
    const [s, at] = ctxOf(node), a = Array.from(t); let out = "", any = false;
    a.forEach((c, k) => {
      let n = 0;
      if (ZYT.R[c]) n = zyIdx(s, at + k);
      if (Q && a.length === 1 && c === Q.answer && pa.closest("#qChoices") && !Q.poly) {   // 答案那個選項：照它在語詞、句子裡的讀音
        const F = Array.from(Q.idiom || (Q.fix ? Q.sent.replace(Q.bad, Q.answer) : Q.sent) || Q.word || ""), i = F.indexOf(c); if (i >= 0) n = zyIdx(F, i);
      }
      if (Q && Q.poly && c === Q.ch && pa.closest("#qFb")) { const i = (ZYT.L[c] || []).indexOf(Q.answer); if (i >= 0) n = i; }
      if (n) any = true; out += c + vs(n);
    });
    if (any) node.nodeValue = out;
  }
  const all = root => { if (root.nodeType === 3) return fix(root); if (root.nodeType !== 1 || root.matches(SKIP)) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), ns = []; while (w.nextNode()) ns.push(w.currentNode); ns.forEach(fix); };
  all(document.body);
  new MutationObserver(ms => { for (const m of ms) { if (m.type === "characterData") fix(m.target); else m.addedNodes.forEach(all); } }).observe(document.body, { childList: true, subtree: true, characterData: true });
}
function zyMaybe(cfg) { if (cfg && ["南一", "康軒", "翰林"].includes(cfg.ed) && cfg.gr <= 2) zyOn(); }
