import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
js=open('hv.js',encoding='utf-8').read()
rep('const SFX = (() => {', js+'\nconst SFX = (() => {')
rep('<option value="4">電腦唸字幕</option>','<option value="32">小羊主持人說話（台灣口音，新）</option><option value="4">電腦唸字幕</option>')
rep('if (vm != null) vmode = vm;','if (vm != null) { vmode = vm; if (vmode === 32) HostVoice.load(); }')
rep('      if (vmode !== 4) {\n        if (!ctx()) return;','      if (vmode === 32 && ctx() && HostVoice.ready && HostVoice.play(ac, fx, plain, d => { clearTimeout(duckT); duckT = setTimeout(back, d * 1000 + 250); })) { if (music) { music.gain.setTargetAtTime(.2, ac.currentTime, .08); clearTimeout(duckT); duckT = setTimeout(back, 9000); } return; }\n      if (vmode !== 4) {\n        if (!ctx()) return;')
rep('hush() { ','hush() { HostVoice.stop(ac); ')
rep('注音字型：ㄅ字嗨注音標楷','主持人語音：Built with Furedo-TTS（Furedo Community License 1.0）。注音字型：ㄅ字嗨注音標楷')
open(dst,'w',encoding='utf-8').write(s); print('hv ok',len(s))
