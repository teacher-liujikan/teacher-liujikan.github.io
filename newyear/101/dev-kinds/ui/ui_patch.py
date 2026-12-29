import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
s=s.replace('</style>',open('ui.css',encoding='utf-8').read()+'</style>',1)
k=s.rindex('</script>'); s=s[:k]+open('ui.js',encoding='utf-8').read()+s[k:]
open(dst,'w',encoding='utf-8').write(s); print('ui ok',len(s))
