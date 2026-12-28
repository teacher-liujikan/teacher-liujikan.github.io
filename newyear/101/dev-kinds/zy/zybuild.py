# 低年級注音：用「ㄅ字嗨注音標楷」(ButTaiwan/bpmfvs, Apache-2.0) 的子集，破音字用異體字選擇子挑讀音
import re,json,collections,sys,os
B='/home/claude/bpmf/bpmfvs/'
Z={}
for ln in open(B+'phonetic/phonic_table_Z.txt',encoding='utf-8'):
    t=ln.rstrip('\n').split('\t')
    if len(t)>=4 and not ln.startswith('#'): Z[t[0]]=t[3:]
PAT=collections.defaultdict(list)
NODB=set('一不著都得子地')                       # 這幾個字不用資料庫的規則（課本一、不標本調；其他自己訂）
for ln in open(B+'ime/poyin_db.txt',encoding='utf-8'):
    m=re.match(r'\[(.)[\]}] ?(\S+)\t(.*)',ln.rstrip('\n'))
    if not m: continue
    c,r,ps=m.groups()
    if c in NODB or c not in Z or r not in Z[c]: continue
    for p in ps.split('/'):
        if p and '*' in p and p!='*' and p.count('*')==1: PAT[c].append((p,Z[c].index(r)))
def my(c,rd,pats):
    for p in pats.split(): PAT[c].append((p,Z[c].index(rd)))
my('長','ㄓㄤˇ','*大 *高 *出 *得 *在 生* 成* *滿'); my('個','˙ㄍㄜ','一* 兩* 這* 那* 幾* 哪* 每* 三* 四* 五* 六* 七* 八* 九* 十*')
my('子','˙ㄗ','?*'); my('子','ㄗˇ','王* 種* 親* 男* 女* 分* 原* 電* 君* 公* 孔* 孟* 才* 妻* 母* 父* 學* 棋* 粒* 瓜* 松* 魚* 的* 了* 和* 是* 有* 在* 把* 個* 小* 大* 好* *女 *孫 *彈 *時 主*')
my('得','˙ㄉㄜ','?* 捨不*'); my('得','ㄉㄜˊ','*到 *分 *獎 *意 獲* 取* 心* 贏* 不*不')
my('著','ㄓㄠˊ','睡* 找* 猜*'); my('著','ㄓㄠ','*急'); my('都','ㄉㄨ','首* *市')
my('西','˙ㄒㄧ','東*'); my('巴','˙ㄅㄚ','尾* 嘴* 下*'); my('相','ㄒㄧㄤ','*反 *同 *撞 互* *信 *見 *遇 *處 *似 *差')
my('呀','˙ㄧㄚ','?*'); my('地','˙ㄉㄜ','慢慢* 快快* 輕輕* 靜靜* 高興* 開心* 快樂* 認真* 用力* 小心* 不停* 漸漸* 偷偷* 悄悄* 大聲* 小聲*')
my('哇','ㄨㄚ','*哇 哇*')
CJK=lambda ch:'\u4e00'<=ch<='\u9fff'
def idx(s,i):
    c=s[i]; best=None
    for p,n in PAT.get(c,()):
        k=p.index('*'); st=i-k
        if st<0 or st+len(p)>len(s): continue
        ok=True; lit=0
        for j,pc in enumerate(p):
            x=s[st+j]
            if pc=='*': ok=ok and j==k
            elif pc=='?': ok=ok and CJK(x)
            else: ok=ok and pc==x; lit+=1
            if not ok: break
        if ok:
            sc=lit*10+len(p)
            if not best or sc>best[0]: best=(sc,n,p)
    return (best[1],best[2]) if best else (0,None)
if __name__=='__main__':
    h=open('../kinds/site/index.html',encoding='utf-8').read()
    for name in ['const CUR_X = ','const DEFS = ','const IDIOMS = ','const FIX = ','const CUR = ']:
        i=h.find(name); j=h.find('\n',i); h=h[:i]+h[j:]
    chars=sorted(set(c for c in h if CJK(c)))
    runs=sorted(set(re.findall(r'[\u4e00-\u9fff]+',h)))
    used=collections.defaultdict(set); dec={}
    for r in runs:
        for i,c in enumerate(r):
            if c in PAT:
                # 記下所有對得上的規則（不只贏的），執行時才會選到一樣的
                for p,n in PAT[c]:
                    k=p.index('*'); st=i-k
                    if st<0 or st+len(p)>len(r): continue
                    if all((pc=='*' and j==k) or (pc=='?' and CJK(r[st+j])) or pc==r[st+j] for j,pc in enumerate(p)): used[c].add((p,n))
    table={c:sorted(v) for c,v in used.items() if any(n for p,n in v)}
    poly=json.load(open('../kinds/poly.json',encoding='utf-8')); zl={}
    for bk in poly.values():
        for c in bk: zl[c]=Z.get(c,[])
    json.dump({'runs':runs,'dec':[[idx(r,i)[0] if r[i] in table else 0 for i in range(len(r))] for r in runs]},open('corpus.json','w',encoding='utf-8'),ensure_ascii=False)
    open('table.json','w',encoding='utf-8').write(json.dumps({'R':table,'L':zl},ensure_ascii=False,separators=(',',':')))
    open('chars.txt','w',encoding='utf-8').write(''.join(chars))
    print('chars',len(chars),'rule chars',len(table),'rules',sum(len(v) for v in table.values()),'table bytes',os.path.getsize('table.json'))
    if '--font' in sys.argv:
        from fontTools.ttLib import TTFont
        from fontTools import subset
        f=TTFont(B+'fonts/BpmfZihiKaiStd-Regular.ttf'); opt=subset.Options(); opt.flavor='woff2'; opt.layout_features=[]; opt.notdef_outline=True
        sub=subset.Subsetter(opt); sub.populate(unicodes=[ord(c) for c in chars]+list(range(0xE01E0,0xE01E8))); sub.subset(f); f.flavor='woff2'; f.save('../zy.woff2'); print('zy.woff2',os.path.getsize('../zy.woff2')//1024,'KB')
    # 給人看的：這幾個字在題庫裡怎麼讀
    if '--show' in sys.argv:
        g=collections.defaultdict(set)
        for r in runs:
            for i,c in enumerate(r):
                if c in sys.argv[-1]: g[(c,Z[c][idx(r,i)[0]])].add(r[max(0,i-2):i+3])
        for k,v in sorted(g.items()): print(k[0],k[1],len(v),' '.join(sorted(v)[:40]))
