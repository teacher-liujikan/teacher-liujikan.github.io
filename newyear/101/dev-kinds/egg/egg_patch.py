import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep('snd: +$("sSnd").value | +$("sVoice").value,','snd: +$("sSnd").value | +$("sVoice").value | ($("sEgg").checked ? 16 : 0),')
rep('      <p class="note" id="sInfo"></p>','      <label class="eggopt"><input type="checkbox" id="sEgg"><span>彩蛋：101 全亮後，讓小朋友用 20 秒在平板上<b>畫自己的煙火</b>。電視會先把作品排出來給老師看，老師按了才放。</span></label>\n      <p class="note" id="sInfo"></p>')
rep('data: b64(await crypto.subtle.encrypt(RSA, ST.pub, plain))','data: b64(await eggPack(await crypto.subtle.encrypt(RSA, ST.pub, plain)))')
rep('await crypto.subtle.decrypt(RSA, G.privKey, unb64(data))','await crypto.subtle.decrypt(RSA, G.privKey, eggHead(seat, unb64(data)))')
rep('ST.fin = true; $("pad").hidden = true;','ST.fin = true; $("egg").hidden = true; $("pad").hidden = true;')
rep('  if (finNote(note)) return;','  if (finNote(note)) return;\n  if (drawNote(note)) return;')
a='  /* 結束的儀式：時間到 → 年獸逃走'
i=s.index(a); j=s.index('\nfunction showResults() {',i)
body=s[i:j].rstrip(); assert body.endswith('}')
body=body[:-1].rstrip()
s=s[:i]+'  G.eggDone = false; const ceremony = () => {\n'+body+'\n  };\n  eggStage(ceremony);\n}'+s[j:]
rep("  const go = () => {\n    $(\"crowd\").innerHTML = joined().map(s => avatar(s, G.stats[s].look, true)).join(\"\"); $(\"crowd\").className = \"crowd show\";\n    setTimeout(() => { $(\"dock\").innerHTML = \"\"; const b = document.createElement(\"button\"); b.className = \"main\"; b.textContent = \"看結算\"; b.onclick = showResults; $(\"dock\").appendChild(b); }, 9000);","  const go = () => {\n    eggFire();\n    $(\"crowd\").innerHTML = joined().map(s => avatar(s, G.stats[s].look, true)).join(\"\"); $(\"crowd\").className = \"crowd show\";\n    setTimeout(() => { $(\"dock\").innerHTML = \"\"; const b = document.createElement(\"button\"); b.className = \"main\"; b.textContent = \"看結算\"; b.onclick = showResults; $(\"dock\").appendChild(b); }, 9000);")
html='''<div id="egg" hidden><canvas id="eggCv"></canvas><div class="side"><h2>畫你的煙火！</h2><div id="eggT">20</div><p id="eggMsg"></p><div id="eggCols"></div><div class="btns"><button id="eggClear">清掉重畫</button><button class="main" id="eggDone">畫好了</button><button class="main" id="eggAll">放煙火！</button></div></div></div>
<div class="sheet eggTv" id="eggTv" hidden style="z-index:55"><div class="card"><h2 id="eggTvH"></h2><div id="eggTvT"></div><div id="eggTvList"></div><div class="eggBtns"><button class="main" id="eggGo"></button><button id="eggSkip">都不放</button></div><p class="note" style="margin-top:8px">點一下作品可以選「不放」。</p></div></div>
'''
k=s.rindex('<script>'); s=s[:k]+html+s[k:]
rep('</style>',open('egg.css',encoding='utf-8').read()+'</style>')
k=s.rindex('</script>'); s=s[:k]+open('egg.js',encoding='utf-8').read()+s[k:]
rep('const setNote = note => G.demo ? Promise.resolve() : teacher("note", { note });','''/* 廣播排隊一個一個送，順序才不會亂；畫煙火的時候只放行「開始畫」和「結束」 */
let noteQ = Promise.resolve();
const setNote = note => {
  if (G.demo) return Promise.resolve();
  if (G.eggLive && !/^[DF]\\|/.test(note)) return Promise.resolve();
  const p = noteQ.then(() => teacher("note", { note }));
  noteQ = Promise.race([p.catch(() => {}), new Promise(r => setTimeout(r, 5000))]);
  return p;
};''')
open(dst,'w',encoding='utf-8').write(s); print('egg ok',len(s))
