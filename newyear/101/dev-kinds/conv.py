import json,math,os,shutil
books=json.load(open('books.json'))
def conv(ch):
    d=json.load(open('sk/%x.json'%ord(ch))); out=[]
    q=lambda v:int(round(v/2))
    for s in d:
        p=[]
        for o in s['outline']:
            t=o['type']
            if t in 'ML': p.append('%s%d %d'%(t,q(o['x']),q(o['y'])))
            elif t=='Q': p.append('Q%d %d %d %d'%(q(o['begin']['x']),q(o['begin']['y']),q(o['end']['x']),q(o['end']['y'])))
            elif t=='C': p.append('C%d %d %d %d %d %d'%(q(o['begin']['x']),q(o['begin']['y']),q(o['mid']['x']),q(o['mid']['y']),q(o['end']['x']),q(o['end']['y'])))
        tr=[[q(a['x']),q(a['y'])] for a in s['track']]
        path=''.join(p)+'Z'
        # 原始資料裡少數筆畫重複出現兩次（年、製、慰、薄）：同一筆只留第一次
        if any(o[0]==path or (math.dist(o[2][0],tr[0])<13 and math.dist(o[2][-1],tr[-1])<13) for o in out): continue
        raw=tr
        if len(tr)>=3:                      # 起筆的小頓筆：第一段很短就拿掉第二個點
            L=sum(math.dist(tr[i],tr[i+1]) for i in range(len(tr)-1)); f=math.dist(tr[0],tr[1])
            if f<0.13*L and f<95: tr=[tr[0]]+tr[2:]
        out.append([path,[v for pt in tr for v in pt],raw])
    return [[a,b] for a,b,_ in out]
ID={'南一':'n','康軒':'k','翰林':'h'}
dst='/home/claude/w101/out/sk'; shutil.rmtree(dst,ignore_errors=True); os.makedirs(dst)
tot=0;mx=0;n=0;allc={}
for b,ls in books.items():
    for i,s in enumerate(ls):
        data={c:conv(c) for c in dict.fromkeys(s)}; allc.update(data)
        js='/* 筆順資料來源：教育部「常用國字標準字體筆順學習網」（經 g0v zh-stroke-data 專案轉檔） */\nObject.assign(window.SKD=window.SKD||{},%s);\n'%json.dumps(data,ensure_ascii=False,separators=(',',':'))
        fn='%s/%s%s-%02d.js'%(dst,ID[b[:2]],b[2:],i+1); open(fn,'w',encoding='utf-8').write(js); sz=len(js.encode()); tot+=sz; mx=max(mx,sz); n+=1
json.dump(allc,open('skall.json','w'),ensure_ascii=False)
print(n,'files',tot//1024,'KB total, biggest',mx//1024,'KB;', {c:len(allc[c]) for c in '年製慰薄小'})
