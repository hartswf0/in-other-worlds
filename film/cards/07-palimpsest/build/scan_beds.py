"""Scan every cache clip with sound for a speech-free stretch long enough to serve as one room bed.
Voicing test as in cells/press (normalised autocorrelation peak at 80-300 Hz in 40 ms windows). numpy only; nobody listened."""
import json, os, subprocess, sys, numpy as np
KIT='/home/user/bolas/tools/allways-forage'; SR=16000
idx=json.load(open(os.path.join(KIT,'index.json')))
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
def voiced(x,thr=.4,floor=-55,N=640,hop=160):
    out=[];en=[]
    for i in range(0,len(x)-N,hop):
        f=x[i:i+N]*np.hanning(N); e=20*np.log10(np.sqrt((f**2).mean())+1e-9); S=np.abs(np.fft.rfft(f,2048))**2; ac=np.fft.irfft(S)[:260]; ac/=ac[0]+1e-12
        out.append(bool(ac[SR//300:SR//80].max()>thr and e>floor)); en.append(e)
    return np.array(out),np.array(en)
res=[]
for e in idx:
    m=e.get('media',{}); p=m.get('clip') if isinstance(m,dict) else None
    if not p or not os.path.exists(p): continue
    x=load(p)
    if len(x)<SR*8: continue
    v,en=voiced(x)
    if len(v)==0: continue
    res.append(dict(id=e['id'],title=e.get('title'),year=e.get('year'),page=e.get('page'),desc=(e.get('description') or e.get('caption') or '')[:160],dur=round(len(x)/SR,1),voiced=round(float(v.mean()),3),rms=round(float(np.median(en)),1),p10=round(float(np.percentile(en,10)),1),p90=round(float(np.percentile(en,90)),1),audio_kind=e.get('audio')))
res.sort(key=lambda r:r['voiced'])
json.dump(res,open(sys.argv[1],'w'),indent=1)
for r in res[:40]: print(r['id'][:8],r['dur'],r['voiced'],r['rms'],r['p10'],r['p90'],r['audio_kind'],r['title'],'|',r['desc'][:90])
