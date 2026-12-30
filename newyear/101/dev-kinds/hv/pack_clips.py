import json,subprocess,os,struct,re,wave
from concurrent.futures import ThreadPoolExecutor
idx=json.load(open('idx.json'))
def enc(i):
    subprocess.run(['ffmpeg','-v','error','-y','-i','wav/%04d.wav'%i,'-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse','-ar','24000','-ac','1','trim/%04d.wav'%i],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i','trim/%04d.wav'%i,'-c:a','libmp3lame','-b:a','40k','-ar','24000','-ac','1','-write_xing','0','-id3v2_version','0','mp3/%04d.mp3'%i],check=True)
os.makedirs('trim',exist_ok=True)
with ThreadPoolExecutor(8) as ex: list(ex.map(enc,idx.values()))
blob=b'';table={}
for k,i in idx.items():
    d=open('mp3/%04d.mp3'%i,'rb').read(); table[k]=[len(blob),len(d)]; blob+=d
j=json.dumps(table,ensure_ascii=False,separators=(',',':')).encode()
open('host.pack','wb').write(struct.pack('<I',len(j))+j+blob)
tot=0
for i in idx.values():
    w=wave.open('trim/%04d.wav'%i); tot+=w.getnframes()/24000
print('pack',os.path.getsize('host.pack'),'audio sec',round(tot))
