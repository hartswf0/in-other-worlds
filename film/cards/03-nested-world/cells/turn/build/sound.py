"""Sound for cell turn. FORAGED: the clip's own optical track, never retimed. HANDMADE: rolling rattle and notch ticks synthesized from the event log.
- 0..2.5 s: clip audio 0..2.5 s under the full-frame shot (sync).
- paper, cranking: the audio of exactly the source frames the hand shows (loop frames 7..43 = 0.2336..1.4348 s), cut at the loop points, 4 ms fades.
  hard pass: the picture's crank runs 2.5x; the track is NOT sped up: two copies of the same loop are laid half a loop apart (crank density x2).
- stopped: the clip's later sound (3.30..4.90 s, the case shot) low, as room tone; never digital silence.
- rattle: band-limited noise, level proportional to roll speed; a tick each time a ground notch (120 px) passes the contact point; a soft scrape proportional
  to the inner disc's speed relative to its host (the swing)."""
import numpy as np, json, os, wave, math
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); SRC=os.path.join(CELL,'..','..','sources','turn')
SR=48000
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a
clip=rd(f'{SRC}/crank.wav'); tr=json.load(open(f'{CELL}/world/run_hard.trace.json')); log=tr['ticks']; N=len(log)-1
total=int((60+N)/24*SR); out=np.zeros(total,np.float32)
def put(sig,at,gain=1.0):
    at=int(at); n=min(len(sig),total-at)
    if n>0: out[at:at+n]+=sig[:n]*gain
def fade(s,ms=4):
    k=int(SR*ms/1000); s=s.copy(); r=np.linspace(0,1,k); s[:k]*=r; s[-k:]*=r[::-1]; return s
put(fade(clip[:int(2.5*SR)]),0)      # sync sound of the source shot, untouched
loop=fade(clip[int(7/29.97*SR):int(31/29.97*SR)])     # 0.234..1.034 s: the stretch with no pitched voiced bursts (see world/voicing.json)
t0=clip[int(3.38*SR):int(3.78*SR)]; tone=fade(np.concatenate([t0,t0[::-1],t0,t0[::-1]]),30)   # unvoiced room noise, forward/backward so the 0.4 s piece does not tick
P0=int(2.5*SR); tick=lambda t:P0+int(t/24*SR)
# crank spans from the event log
spans=[]; on=None
for r in log[1:]:
    if r['rate']>0 and on is None: on=[r['tick']-1,r['rate']]
    if on is not None: on[1]=max(on[1],r['rate'])
    if r['rate']==0 and on is not None: spans.append((on[0],r['tick']-1,on[1])); on=None
for a,b,rate in spans:
    seg=np.zeros(int((b-a)/24*SR),np.float32); offs=[0] if rate<1.5 else [0,len(loop)//4]
    for o in offs:
        pos=-o if o else 0
        while pos<len(seg):
            s=loop[max(0,-pos):]; p=max(0,pos); n=min(len(s),len(seg)-p); seg[p:p+n]+=s[:n]*(0.8 if len(offs)>1 else 1.0); pos+=len(loop) if len(offs)==1 else len(loop)//2
    put(fade(seg),tick(a))
# room tone bed everywhere on paper, lower while cranking
pos=P0
while pos<total: put(tone,pos,0.22); pos+=len(tone)-int(0.03*SR)
# handmade rattle
rng=np.random.default_rng(3); n=total-P0; noise=rng.standard_normal(n).astype(np.float32)
def band(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x)).astype(np.float32)
tt=np.arange(n)/SR*24
bx=np.array([r['black'][0] for r in log]); v=np.abs(np.gradient(bx))*24
rel=np.array([math.hypot(r['ochre'][0]-r['hollow'][0],r['ochre'][1]-r['hollow'][1]) for r in log])
ang=np.unwrap([math.atan2(r['ochre'][0]-r['hollow'][0],r['ochre'][1]-r['hollow'][1]) for r in log]); sw=np.abs(np.gradient(ang))*24
env_v=np.interp(tt,np.arange(len(v)),v)/820; env_s=np.interp(tt,np.arange(len(sw)),sw)/12
rattle=band(noise,140,900)*env_v*0.10+band(noise,900,3200)*np.clip(env_s,0,1.5)*0.035
ticks=np.zeros(n,np.float32); xs=np.interp(tt,np.arange(len(bx)),bx)
sc=json.load(open(f'{CELL}/scene.json'))['prims']['/World/Ground/Scraps']['polys']; sx=np.sort([np.mean([v[0] for v in p]) for p in sc])
k=np.searchsorted(sx,xs); idx=np.nonzero(np.diff(k)>0)[0]      # a tick each time the contact point passes a ground scrap
burst=band(rng.standard_normal(int(0.03*SR)).astype(np.float32),600,4000)*np.exp(-np.arange(int(0.03*SR))/SR/0.006)
for i in idx:
    m=min(len(burst),n-i); ticks[i:i+m]+=burst[:m]*0.25
out[P0:]+=rattle+ticks
pk=np.abs(out).max(); out=out/pk*0.8
w=wave.open(f'{SRC}/turn_mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()
# measured: no digital silence (rms per 100 ms window)
win=int(0.1*SR); rms=[float(np.sqrt(np.mean(out[i:i+win]**2))) for i in range(0,total-win,win)]
json.dump(dict(duration_s=total/SR,crank_spans_ticks=spans,scrap_ticks=len(idx),min_window_rms_db=round(20*math.log10(min(rms)+1e-9),1),max_window_rms_db=round(20*math.log10(max(rms)),1),peak=float(np.abs(out).max())),open(f'{CELL}/world/sound_report.json','w'),indent=1)
print(open(f'{CELL}/world/sound_report.json').read())
