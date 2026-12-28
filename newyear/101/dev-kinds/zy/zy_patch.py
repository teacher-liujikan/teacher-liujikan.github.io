import json,sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
js=open('zy.js',encoding='utf-8').read().replace('/*TABLE*/',open('table.json',encoding='utf-8').read())
rep('function makeBank(cfg) {', js+'function makeBank(cfg) {')
rep('ST.bank = classBank(ST.cfg, ST.code);','ST.bank = classBank(ST.cfg, ST.code); zyMaybe(ST.cfg);')
rep('</style>',open('zy.css',encoding='utf-8').read()+'</style>')
rep('筆順資料來源：教育部常用國字標準字體筆順學習網。','筆順資料來源：教育部常用國字標準字體筆順學習網。注音字型：ㄅ字嗨注音標楷（ButTaiwan/bpmfvs，Apache 2.0）。')
open(dst,'w',encoding='utf-8').write(s); print('zy ok',len(s))
