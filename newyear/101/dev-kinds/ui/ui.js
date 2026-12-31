/* ===== 開始前的設定畫面：分成四段，一段只做一件事 ===== */
(function () {
  const card = $("setup").querySelector(".card"), old = card.querySelector(".grid"), rowb = card.querySelector(".rowb");
  const lab = id => $(id).closest("label");
  const sec = (n, title, sub) => { const d = document.createElement("section"); d.className = "sec"; d.innerHTML = "<h3><i>" + n + "</i>" + title + (sub ? "<small>" + sub + "</small>" : "") + "</h3>"; return d; };
  const grid = ids => { const d = document.createElement("div"); d.className = "grid"; ids.forEach(id => d.appendChild(lab(id))); return d; };
  const s1 = sec(1, "出什麼題", "選版本和範圍"), s2 = sec(2, "怎麼玩", "玩法、時間、難度"), s3 = sec(3, "班級和聲音"), s4 = sec(4, "開始", "選一種");
  s1.appendChild(grid(["sEd", "sGr", "sFrom", "sTo", "sSem"])); s1.appendChild($("sKindBox")); s1.appendChild($("sCustomBox")); s1.appendChild(grid(["sCnt", "sCntN"])); s1.appendChild($("sInfo"));
  s2.appendChild(grid(["sMode", "sMin", "sRate"])); s2.appendChild(card.querySelector(".eggopt"));
  s3.appendChild(grid(["sSize", "sSnd", "sVoice"]));
  const a = document.createElement("div"); a.className = "startcard"; a.innerHTML = "<b class='t'>班上有平板</b><p>學生掃 QR code 進來，每個人用自己的平板答題。</p>"; a.appendChild($("bOpen"));
  const solo = card.querySelector(".solobox"), b = document.createElement("div"); b.className = "startcard";
  b.innerHTML = "<b class='t'>班上沒有平板</b><p>電視出題，全班一起答，老師幫忙點答案。不用連線。</p><div class='solorow'><span>答對</span></div>";
  const row = b.querySelector(".solorow"); row.appendChild($("sSoloN")); row.insertAdjacentHTML("beforeend", "<span>題就點亮 101</span>"); row.appendChild($("sSoloG")); const bs = $("bSolo"); bs.classList.add("main"); b.appendChild(bs);
  const cards = document.createElement("div"); cards.className = "startcards"; cards.appendChild(a); cards.appendChild(b); s4.appendChild(cards);
  const more = document.createElement("div"); more.className = "morebtns"; [...rowb.children].forEach(x => more.appendChild(x)); s4.appendChild(more); s4.appendChild(card.querySelector("#sMsg"));
  card.insertBefore(s1, old); card.insertBefore(s2, old); card.insertBefore(s3, old); card.insertBefore(s4, old);
  /* 跨年當天後台塞車的臨時提醒；之後不需要就把這一行拿掉 */
  s1.insertAdjacentHTML("beforebegin", "<div class='busynote'><b>現在使用的班級很多，平板連線可能不穩。</b>建議改用下面的「不用平板，直接在電視玩」，一樣能全班答題、點亮 101、放煙火，而且不會卡。</div>");
  old.remove(); rowb.remove(); solo.remove();
  card.querySelector(".eggopt span").innerHTML = "<b>彩蛋：自己畫的煙火</b><small>101 全亮後，小朋友用 20 秒畫煙火；老師先看過，按了才放。</small>";
})();
