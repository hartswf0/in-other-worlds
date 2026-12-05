#!/usr/bin/env python3
"""sound.py (cell held-ring): 16 s mono 48 kHz. FORAGED: three short stretches of clip sound not used by cell four-sheets
(listed in SEGS; none 1 s or longer is used twice here). HANDMADE: the band as a string. Each stretch of band between two
neighbouring grips sounds a pitch inversely proportional to its current length (the straight distance between the two
hands that bound it, read from package/band.npz each frame); a stretch exists only while both its ends are gripped, so
when the child lets go two pitches are replaced by one lower one. Strikes (decaying partials + a short noise burst made
in numpy) fall where the log says a grip changes. Nothing here was listened to: levels are measured, not heard."""
import numpy as np, json, os, wave, sys
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'..','..'))
SR=48000; NF=384; N=SR*NF//24
B=np.load(f'{CELL}/package/band.npz'); sc=json.load(open(f'{CELL}/package/scene.json')); node=sc['node_of']
SEGS=[dict(world='haul',wav='held-ring/haul.wav',src_start=6.00,src_end=7.20,out_t=6.0,gain=0.8),      # the climber's own clip sound, under the heave
      dict(world='mark',wav='four-sheets/mark.wav',src_start=2.00,src_end=2.90,out_t=2.6,gain=0.35),  # marker on the board, while it lays the line
      dict(world='halt',wav='four-sheets/halt.wav',src_start=2.20,src_end=3.10,out_t=11.3,gain=0.6)]  # street sound of the policeman's clip, when the ring is sprung
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768; assert w.getframerate()==SR; return a
out=np.zeros(N)
for s in SEGS:
    a=rd(f"{CARD}/sources/{s['wav']}")[int(s['src_start']*SR):int(s['src_end']*SR)].copy()
    k=int(0.01*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k); i=int(s['out_t']*SR); out[i:i+len(a)]+=a*s['gain']
# ---- the band as a string
order=['MARK','PRESS','HALT','HAUL']                       # going round the ring by node index
grip=B['grip']; ops=['HAUL','MARK','PRESS','HALT']; x=B['x']; joined=B['joined']
C=110.0*np.linalg.norm(x[383][node['HAUL']]-x[383][0])       # the longest stretch (W1-W2), at rest, sounds 110 Hz
voices={}                                                  # (a,b) -> per-frame freq (0 = silent)
for f in range(NF):
    held=[o for o in order if grip[f][ops.index(o)]]
    pairs=[(held[i],held[i+1]) for i in range(len(held)-1)]
    if joined[f] and len(held)>1: pairs.append((held[-1],held[0]))
    for a,b in pairs:
        pa=x[f][node[a]]; pb=x[f][node[b]]; d=float(np.linalg.norm(pa-pb)); voices.setdefault((a,b),np.zeros(NF))[f]=C/max(d,1.0)
t=np.arange(N)/SR; fi=np.arange(N)*24/SR
events=[]; log=[]
for (a,b),fr in voices.items():
    on=fr>0; f_s=np.interp(fi,np.arange(NF),np.where(on,fr,np.nan)); amp=np.interp(fi,np.arange(NF),on.astype(float))
    # hold frequency across gaps for interpolation
    idx=np.where(on)[0]; f_s=np.interp(fi,idx,fr[idx]); 
    amp=np.convolve(amp,np.ones(960)/960,'same')
    ph=2*np.pi*np.cumsum(f_s)/SR
    starts=[f for f in range(NF) if on[f] and (f==0 or not on[f-1])]
    env=np.full(N,0.35)
    for st in starts:
        i=st*SR//24; env[i:]+=1.0*np.exp(-(t[i:]-t[i])/0.9); events.append(st)
    v=(np.sin(ph)+0.4*np.sin(2*ph)+0.2*np.sin(3*ph))*amp*env*0.07
    out+=v; log.append(dict(stretch=f'{a}-{b}',frames_sounding=int(on.sum()),hz_min=round(float(fr[on].min()),1),hz_max=round(float(fr[on].max()),1),struck_at=starts))
rng=np.random.default_rng(10)
REL=int(np.argmax(~grip[:,2])); REG=int(REL+np.argmax(grip[REL:,2]))
for fr_,g in ((30,0.10),(112,0.10),(REL,0.30),(REG,0.14)):   # take, join, the palm comes off (snap), the palm returns: noise bursts
    i=fr_*SR//24; n=int(0.12*SR); out[i:i+n]+=rng.standard_normal(n)*np.exp(-np.arange(n)/(0.018*SR))*g
strain=np.interp(fi,np.arange(NF),np.minimum(B['shape'],0.3))              # the heave: a low rub whose level follows how far out of round the ring is
out+=0.5*strain*np.sin(2*np.pi*55*t)*(0.6+0.4*np.sin(2*np.pi*7*t))
out/=max(1.0,np.abs(out).max()/0.89)
w=wave.open(f'{CARD}/sources/held-ring/sound.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
win=SR//2; rms=[float(np.sqrt((out[i:i+win]**2).mean())) for i in range(0,N-win+1,win//2)]
db=[round(20*np.log10(max(r,1e-9)),1) for r in rms]
json.dump(dict(release_frame=REL,regrip_frame=REG,foraged=SEGS,voices=log,min_dbfs_half_second=min(db),peak=round(float(np.abs(out).max()),3)),open(f'{HERE}/soundlog.json','w'),indent=1)
print('min dBFS over 0.5 s windows',min(db)); [print(l) for l in log]
