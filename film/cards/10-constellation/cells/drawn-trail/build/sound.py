"""Sound for cell drawn-trail, driven by framelog.json (the recorded trail), 12 s mono 48 kHz.
FORAGED: the marker clip's own track once through (4.4 s, never repeated); under 1 s of the 1947 and 1951 clips' tracks as their piece is taken up
(the 1938 amateur clip is silent: measured -57 dBFS throughout, so the door edge has no clip sound).
HANDMADE (numpy): marker rub (noise scaled by tip speed), one plucked string per arc completed (f = 44880 / arc degrees),
the open tail as a string under tension (pitch follows logged strain), slip snap, sagging pitch, low room tone."""
import numpy as np, json, wave, os
from stage import *
SR=48000; N=SR*12; rng=np.random.default_rng(10)
SRCD=os.path.join(CELL,'..','..','sources','drawn-trail')
log=json.load(open(os.path.join(CELL,'framelog.json'))); F=log['frames']
def rd(n):
    w=wave.open(os.path.join(SRCD,n+'.wav')); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0
def put(dst,x,t,g=1.0):
    i=int(t*SR); x=x[:max(0,N-i)]; dst[i:i+len(x)]+=g*x
def fade(x,n=480):
    x=x.copy(); n=min(n,len(x)//2); r=np.linspace(0,1,n); x[:n]*=r; x[-n:]*=r[::-1]; return x
def pluck(f,dur=2.6,decay=0.9965):
    n=int(SR*dur); p=int(round(SR/f)); buf=rng.uniform(-1,1,p); out=np.empty(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=decay*0.5*(buf[i%p]+buf[(i+1)%p])
    return out
def lp(x,a):
    y=np.empty_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
out=np.zeros(N); used=[]
# foraged
mk=rd('6022db06')[:int(3.25*SR)]; put(out,fade(mk),0.0,0.5); used.append(dict(clip='6022db06',src=[0.0,round(len(mk)/SR,2)],at=0.0,gain=0.5))
ARC={'W3':51.0,'W4':99.0,'W1':89.0}; CLIPSND={'W4':('814e3e9c',0.3),'W1':('a1ae303e',2.0)}
placed={}
for i,fr in enumerate(F):
    for w,sx in fr['pieces'].items():
        if sx=='carried' and (w,'c') not in placed:
            placed[(w,'c')]=i
            if w in CLIPSND:
                n,t0=CLIPSND[w]; x=rd(n)[int(t0*SR):int((t0+0.9)*SR)]; put(out,fade(x,2400),i/24,0.45); used.append(dict(clip=n,src=[t0,t0+0.9],at=round(i/24,3),gain=0.45))
        if sx=='placed' and (w,'p') not in placed:
            placed[(w,'p')]=i; f=44880.0/ARC[w]; put(out,fade(pluck(f)),i/24,0.22); used.append(dict(handmade='pluck',world=w,hz=round(f,1),at=round(i/24,3)))
# handmade marker rub from tip speed while drawing
th=np.array([fr['th_tip'] for fr in F]); sp=np.abs(np.gradient(th)); draw=np.array([fr['mode']=='draw' for fr in F])
env=np.interp(np.arange(N)/SR*24,np.arange(len(F)),np.where(draw,sp/sp.max(),0))
noise=rng.normal(0,1,N); rub=noise-lp(noise,0.25); out+=0.035*env*lp(rub,0.5)
# tail as a string: pitch from logged strain while held; snap at slip; sagging pitch afterwards
strain=np.array([max(0,fr['strain']) for fr in F]); held=np.array([fr['mode'] in('strain','lift') for fr in F])
st_s=np.interp(np.arange(N)/SR*24,np.arange(len(F)),strain); held_s=np.interp(np.arange(N)/SR*24,np.arange(len(F)),held.astype(float))
f0=44880.0/121.0
freq=f0*np.sqrt(1+14*st_s); ph=2*np.pi*np.cumsum(freq)/SR
tone=(np.sin(ph)+0.4*np.sin(2*ph)+0.2*np.sin(3*ph))*held_s*np.clip(st_s/0.1,0,1)*0.10
out+=tone; used.append(dict(handmade='tail string',hz_rest=round(f0,1),rule='f = f0*sqrt(1+14*strain), strain from framelog'))
for sf in log['info']['slips']:
    t=sf/24; n=int(0.05*SR); snap=rng.normal(0,1,n)*np.exp(-np.arange(n)/(0.008*SR)); put(out,snap,t,0.5)
    n=int(1.6*SR); tt=np.arange(n)/SR
    end=np.array([F[min(len(F)-1,sf+k)]['end_world'][1] for k in range(40)]); sag=np.interp(tt*24,np.arange(40),end-end[0])
    fr_=f0*0.8/(1+0.012*np.clip(sag,0,None)); p=2*np.pi*np.cumsum(fr_)/SR
    put(out,(np.sin(p)+0.3*np.sin(2*p))*np.exp(-tt/0.5),t,0.12); used.append(dict(handmade='slip snap + sagging pitch',at=round(t,3)))
room=lp(rng.normal(0,1,N),0.02); out+=0.012*room/np.abs(room).std()
out=np.tanh(out*1.1)/1.1; out*=10**(-2.0/20)/np.abs(out).max()   # r1: peak normalised to -2 dBFS before encoding
out[:240]*=np.linspace(0,1,240); out[-240:]*=np.linspace(1,0,240)
w=wave.open(os.path.join(SRCD,'sound.wav'),'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
n=SR//4; lv=[round(float(20*np.log10(np.sqrt((out[i:i+n]**2).mean())+1e-9)),1) for i in range(0,N,n)]
json.dump(dict(peak_dbfs=round(float(20*np.log10(np.abs(out).max())),2),events=used,level_dbfs_per_quarter_second=lv,min_dbfs=min(lv)),open(os.path.join(CELL,'soundlog.json'),'w'),indent=1)
print('levels',lv)
