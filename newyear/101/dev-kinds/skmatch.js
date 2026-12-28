/* ===== 寫字板的筆畫判定（座標是 1024 × 1024，y 往下）===== */
const SKM = (() => {
  const d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  const plen = p => { let s = 0; for (let i = 1; i < p.length; i++) s += d(p[i - 1], p[i]); return s; };
  function resample(p, n) {
    const L = plen(p), out = [p[0].slice()]; if (L < 1e-6) { while (out.length < n) out.push(p[0].slice()); return out; }
    const step = L / (n - 1); let acc = 0, i = 1, prev = p[0];
    while (out.length < n - 1 && i < p.length) {
      const seg = d(prev, p[i]);
      if (acc + seg >= step && seg > 0) { const t = (step - acc) / seg, q = [prev[0] + (p[i][0] - prev[0]) * t, prev[1] + (p[i][1] - prev[1]) * t]; out.push(q); prev = q; acc = 0; }
      else { acc += seg; prev = p[i]; i++; }
    }
    while (out.length < n) out.push(p[p.length - 1].slice());
    return out;
  }
  function segDist(p, a, b) { const vx = b[0] - a[0], vy = b[1] - a[1], l2 = vx * vx + vy * vy; let t = l2 ? ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / l2 : 0; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - vx * t, p[1] - a[1] - vy * t); }
  const toLine = (p, m) => { let b = 1e9; for (let i = 1; i < m.length; i++) b = Math.min(b, segDist(p, m[i - 1], m[i])); return m.length < 2 ? d(p, m[0]) : b; };
  const N = 16;
  function measure(pts, med) {
    const U = resample(pts, N), M = resample(med, N), lu = plen(pts), lm = plen(med); let avg = 0, pw = 0, pr = 0;
    for (let i = 0; i < N; i++) { avg += toLine(U[i], med); pw += d(U[i], M[i]); pr += d(U[i], M[N - 1 - i]); }
    return { avg: avg / N, pw: pw / N, pr: pr / N, dS: d(U[0], M[0]), dE: d(U[N - 1], M[N - 1]), rS: d(U[0], M[N - 1]), rE: d(U[N - 1], M[0]), lu, lm, tiny: lm < 110 };
  }
  /* L：寬鬆程度（有描紅 1，沒有描紅 1.5） */
  function fits(m, L, anyDir) {
    const pw = anyDir || m.tiny ? Math.min(m.pw, m.pr) : m.pw, r = (m.lu + 40) / (m.lm + 40);
    if (m.avg > 95 * L || pw > 130 * L || r < .38 || r > 2.7) return false;
    if (anyDir || m.tiny) return Math.min(m.dS, m.dE) <= 200 * L;
    return m.dS <= 170 * L && m.dE <= 210 * L && m.pw <= m.pr * 1.02;
  }
  const score = m => (m.tiny ? Math.min(m.pw, m.pr) : m.pw) + m.avg;
  /* 回傳：ok（寫對這一筆）／order（寫到後面的筆畫）／dir（方向反了）／miss */
  function judge(pts, meds, k, L) {
    if (pts.length < 2 || plen(pts) < 12) return "tap";
    const m = measure(pts, meds[k]), okK = fits(m, L, false); let better = -1, bs = 1e9;
    for (let j = k + 1; j < meds.length; j++) { const mj = measure(pts, meds[j]); if (fits(mj, L, false)) { const s = score(mj); if (s < bs) { bs = s; better = j; } } }
    if (okK && (better < 0 || score(m) <= bs * 1.25)) return "ok";
    if (!okK && !m.tiny && m.avg <= 95 * L && m.pr <= 130 * L && m.rS <= 170 * L && m.rE <= 210 * L && m.pr < m.pw * .7 && (better < 0 || m.pr + m.avg <= bs)) return "dir";
    if (better >= 0) return "order";
    return "miss";
  }
  return { judge, measure, fits, resample, plen };
})();
if (typeof module !== "undefined") module.exports = SKM;
