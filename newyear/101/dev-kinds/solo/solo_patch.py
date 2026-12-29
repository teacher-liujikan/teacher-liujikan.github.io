import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep('(G.demo || G.noteOK)','(!G.solo && (G.demo || G.noteOK))',3)
rep('setTimeout(() => lampOpen(nextQ)','setTimeout(() => G.solo ? nextQ() : lampOpen(nextQ)')
rep('function recal() {','function recal() {\n  if (G.solo) return;')
rep('G.target = targetFor(seats.length);','G.target = G.solo ? G.soloN : targetFor(seats.length);')
rep('capE = () => staged() && G.gate < 3 ?','capE = () => staged() && G.gate < 3 && !G.solo ?')
rep('$("qFb").className = "fb"; $("qFb").innerHTML = q.boss ?','$("qFb").className = "fb"; $("qFb").innerHTML = G.solo ? "大家一起想一想，再請老師點答案。" : q.boss ?')
rep('async function push() {','async function push() {\n  if (G.solo) return;')
rep('"充電 ＋" + gain + " " + IC.bolt + "";','(G.solo ? "101 又更亮了！" : "充電 ＋" + gain + " " + IC.bolt + "");')
rep('<span class="pill" id="qWho"></span>','<span class="pill" id="qWho"></span><span class="pill" id="soloN"></span>')
a='        <button id="bBank">看題庫</button>'
i=s.index(a); j=s.index('</div>',i)+6
s=s[:j]+'''
      <div class="solobox"><b>班上沒有平板？</b>電視出題，全班一起答，老師幫忙點答案。
        答對 <select id="sSoloN"><option>10</option><option>15</option><option selected>20</option><option>30</option><option>40</option></select> 題點亮 101、放煙火；
        <select id="sSoloG"><option value="1">全班一起答</option><option value="2">分 2 組輪流</option><option value="3">分 3 組輪流</option><option value="4">分 4 組輪流</option><option value="5">分 5 組輪流</option><option value="6">分 6 組輪流</option></select>
        <button id="bSolo">不用平板，直接開始</button></div>'''+s[j:]
rep('</style>',open('solo.css',encoding='utf-8').read()+'</style>')
k=s.rindex('</script>'); s=s[:k]+open('solo.js',encoding='utf-8').read()+s[k:]
open(dst,'w',encoding='utf-8').write(s); print('solo ok',len(s))
