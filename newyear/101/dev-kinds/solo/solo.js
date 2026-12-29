/* ===== 沒有平板的玩法：電視（或觸控大屏）出題，全班一起答、或分組輪流答，老師幫忙點答案。
   做法：把學生的答題畫面直接疊在電視的 101 上面，答對一題算一格能量；答對指定的題數就點亮 101、放煙火。不用連線、不用開班。 ===== */
$("bSolo").onclick = async () => {
  SFX.setup(+$("sSnd").value & 1, +$("sSnd").value & 2, +$("sVoice").value); SFX.unlock();
  const cfg = readSetup(); cfg.min = 600; cfg.mode = 0;
  if (cfg.ed === "自訂" && CUSTOM.length < 5) { $("sMsg").textContent = "自己出題至少要 5 題。"; return; }
  { const bk0 = makeBank(cfg); if (bk0 && bk0.xm && !bk0.en && !bk0.enough) { $("sMsg").textContent = "這個範圍的題目不到 5 題，請多選幾個單元。"; return; } }
  const ng = +$("sSoloG").value, N = +$("sSoloN").value;
  Object.assign(G, { demo: true, solo: true, soloN: N, cfg, size: ng, code: "單機", seed: "solo" + Date.now(), dbank: null, bots: [], noteOK: false, phase: "lobby", stats: {}, base: {}, energy: 0, miles: new Set() });
  for (let s = 1; s <= ng; s++) G.stats[s] = { right: 0, tries: 0, ms: 0, wrong: 0, look: { h: (s - 1) % 3, g: s % 2, c: (s - 1) % 6 }, bonus: 0, best: 0, boss: 0, lucky: 0, nian: 0, wk: [], sent: 0 };
  $("setup").hidden = true; SFX.level(0); SFX.startMusic(); $("bSound").hidden = false; drawSound(); setSubject(cfg);
  clearInterval(G.poll); G.poll = setInterval(tick, 2000);
  window.__luck = 0;
  Object.assign(ST, { cfg, code: "", seat: 1, right: 0, tries: 0, ms: 0, wrong: 0, bonus: 0, streak: 0, best: 0, boss: 0, lucky: 0, redo: [], n: 0, over: false, playing: true, wk: [], sent: 0, dirty: false, lock: false, bank: classBank(cfg, G.seed) });
  try { await loadSk(cfg); } catch (e) {}
  document.body.classList.add("solo"); $("stu").classList.add("peek"); zyMaybe(cfg);
  await $("bStart").onclick();
  if (G.T) G.T.announce(ng > 1 ? "分成 <b>" + ng + " 組</b>輪流答題，全班答對 <b>" + N + " 題</b>，就能點亮 101、放煙火！" : "全班一起答題，答對 <b>" + N + " 題</b>，就能點亮 101、放煙火！", 5);
  if (G.T && !G.T.__solo) { const an = G.T.announce; G.T.announce = (h, s) => an.call(G.T, String(h).replace(/(\d+) 號/g, G.size > 1 ? "第 $1 組" : "全班"), s); G.T.__solo = true; }   // 主持人說的「幾號」改成「第幾組」
  soloBegin();
};
function soloBegin() {
  const S = G.S = { right: ST.right, tries: ST.tries, turn: 1, done: false, peek: false, justRight: false };
  const who = () => { $("qWho").innerHTML = G.size > 1 ? "輪到 <b>第 " + S.turn + " 組</b>" : "全班一起答"; $("soloN").innerHTML = "答對 <b>" + Math.min(G.soloN, ST.right) + "</b>／" + G.soloN + " 題"; };
  const real = nextQ;
  nextQ = function () {
    if (G.phase !== "play") return;
    const ok = S.justRight; S.justRight = false;
    const go = () => { S.peek = false; if (G.phase !== "play") return; S.turn = S.turn % G.size + 1; ST.seat = S.turn; who(); real(); };
    if (ok) { S.peek = true; setTimeout(go, 2300); } else go();                // 答對了：先把題目收起來兩秒，讓全班看 101 亮起來
  };
  who(); stShow("stQuiz"); real();
  clearInterval(G.soloT); G.soloT = setInterval(() => {
    const st = G.stats[S.turn];
    if (st && ST.tries > S.tries) { st.tries += ST.tries - S.tries; S.tries = ST.tries; G.stats[1].wk = (ST.wk || []).slice(); }
    if (st && ST.right > S.right) { const d = ST.right - S.right; S.right = ST.right; st.right += d; st.sent += d; S.justRight = true; who(); tick(); }
    if (G.phase === "play" && G.gate < 2 && floors() >= GATES[G.gate] && floors() < 101) {          // 亮到 34、67 樓：無人機排數字慶祝一下（不用過關任務）
      const n = ++G.gate; SFX.evWin(false); SFX.cheer(); droneShow(GATES[n - 1]);
      if (G.T) { G.T.cheer(); G.T.announce("<b>" + GATES[n - 1] + " 樓亮起來了！</b>無人機飛上天了！下一站：<b>" + GATES[n] + " 樓</b>，繼續答題！", 4.6); }
    }
    if (G.phase === "play" && !S.done && G.energy >= G.target) { S.done = true; G.gate = 3; setTimeout(() => finish(true), 2600); }
    $("stu").classList.toggle("peek", S.peek || S.done || G.phase !== "play" || !!document.querySelector(".drones") || !$("story").hidden);
  }, 200);
}
