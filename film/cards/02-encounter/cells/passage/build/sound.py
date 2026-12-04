#!/usr/bin/env python3
"""sound.py - cell 4. Beds FORAGED (same pair as cells 2 and 3), both full (overlap is PAPER throughout).
third(t) = bed_O(t)*bed_G(t)/C * gain(t): HANDMADE from the two foraged beds; gain = lens area (constant, 1.0 here) x
(0.45 + 1.0*swell), swell = 1 during the two 18-frame unseen intervals (ramps of 4 frames): the third swells when it holds something.
Action sounds: FORAGED hits (Men, Steel and Earthquakes 3e715a85 transients) on release, set-down, landings and type landings;
HANDMADE filtered-noise bursts for wing down-strokes and cloth (no foraged wing or cloth recording was found in the time; declared).
Writes wavs to sources/passage/stems (git-ignored), sound_report.json, muxes clip.mp4 and scene.mp4."""
import numpy as np, json, os, subprocess, wave, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','passage')); ST=os.path.join(SRC,'stems'); os.makedirs(ST,exist_ok=True)
L='/home/user/hartswf0/cineosis-lab/lab/clips/'; SR=48000; FPS=24; spf=SR//FPS
CL={'bed_ochre':'51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e','bed_green':'497f7a8c-b3f6-50c3-bae0-ee81a2cf6824','hits':'3e715a85-7f0d-5329-8ec7-7779de3b270a'}
def load(cid):
    raw=subprocess.run(['ffmpeg','-v','error','-i',L+cid+'.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
def rms_db(x): return float(20*np.log10(np.sqrt(np.mean(np.square(x)))+1e-12))
T=json.load(open(os.path.join(CELL,'trace.json'))); rows=T['frames']; EV=T['events']; N=len(rows); n=N*spf
def bed(cid,target=-20.0,t0=27.0):          # loop phase counted from film 0:11 (start of cell 2), so the loop runs on through the cuts
    x=load(cid); x=x[int(0.15*SR):len(x)-int(0.15*SR)]; x=x*10**((target-rms_db(x))/20)
    off=int(t0*SR)%len(x); reps=int(np.ceil((n+off)/len(x)))+1; return np.tile(x,reps)[off:off+n]
bo=bed(CL['bed_ochre']); bg=bed(CL['bed_green'])
def ramp(g,k=4):
    s=np.repeat(np.asarray(g,float),spf); kk=k*spf; return np.convolve(np.pad(s,(kk//2,kk-kk//2-1),mode='edge'),np.ones(kk)/kk,mode='valid')[:n]
gain=ramp([r['third_gain']*(0.45+1.0*r['third_swell']) for r in rows])
C=np.sqrt(np.mean((bo*bg)**2))/10**(-20/20)
def third(mo=False,mg=False): return (bo*(0 if mo else 1))*(bg*(0 if mg else 1))/C*gain
h=load(CL['hits']); env=np.sqrt(np.convolve(h**2,np.ones(480)/480,mode='same')); d=np.diff(env,prepend=0); onsets=[]; dd=d.copy()
for _ in range(3):
    i=int(np.argmax(dd)); onsets.append(i); dd[max(0,i-SR//2):i+SR//2]=0
def hit(i,dur=0.30,lp=None,amp=0.5):
    x=h[max(0,i-240):i+int(dur*SR)].copy(); f=np.ones(len(x)); t=int(0.06*SR); f[-t:]=np.linspace(1,0,t); f[:120]=np.linspace(0,1,120); x*=f
    if lp: x=np.convolve(x,np.ones(lp)/lp,mode='same')
    return x*(amp/(np.abs(x).max()+1e-9))
rng=np.random.default_rng(2)
def burst(dur,lo,hi,amp):                  # HANDMADE: band-limited noise with a fast attack and a slow fall
    m=int(dur*SR); x=rng.standard_normal(m); X=np.fft.rfft(x); fq=np.fft.rfftfreq(m,1/SR); X[(fq<lo)|(fq>hi)]=0; x=np.fft.irfft(X,m)
    e=np.minimum(np.linspace(0,1,m)*12,1)*np.linspace(1,0,m)**2; x*=e; return x*(amp/(np.abs(x).max()+1e-9))
act=np.zeros(n); hand=np.zeros(n)
def put(buf,f,x):
    s=f*spf; e=min(n,s+len(x)); buf[s:e]+=x[:e-s]
put(act,EV['mower_release'],hit(onsets[0])); put(act,EV['kit_release'],hit(onsets[1])); put(act,200,hit(onsets[2],amp=0.35))
for f in (EV['crane_lands'],156,290,EV['sheet_caught']): put(act,f,hit(onsets[2],dur=0.15,amp=0.3))
for f in (EV['wordmark_lands'],EV['sentence_lands']): put(act,f,hit(onsets[0],dur=0.35,lp=40,amp=0.6))
for f in EV['wing_downstrokes']: put(hand,f,burst(0.11,250,2600,0.22))
for f in range(EV['sheet_exit'],EV['sheet_caught'],6): put(hand,f,burst(0.24,150,1400,0.16))
for f in range(EV['sheet_caught']+9,N-6,18): put(hand,f,burst(0.30,150,1000,0.07))
stems={'bed_ochre':bo,'bed_green':bg,'third':third(),'act_foraged':act,'act_handmade':hand}
mix=sum(stems.values()); pk=np.abs(mix).max(); sc=0.97/pk if pk>0.97 else 1.0; mix*=sc
def wav(path,x):
    w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
for k,v in stems.items(): wav(os.path.join(ST,k+'.wav'),v*sc)
wav(os.path.join(ST,'mix.wav'),mix)
win=SR//2; lv=[rms_db(mix[i:i+win]) for i in range(0,n-win+1,win)]
iv=np.zeros(n,bool)
for a in (EV['mower_inside'],EV['kit_inside']): iv[a*spf:(a+18)*spf]=True
t3=stems['third']
rep={'evidence':'measured','sr':SR,'dur_s':n/SR,'mix_rms_db':rms_db(mix),'min_half_second_rms_db':min(lv),'half_second_rms_db':[round(v,1) for v in lv],'mix_scale':sc,
     'third_rms_db':{'whole_scene':round(rms_db(t3),1),'inside_the_two_intervals':round(rms_db(t3[iv]),1),'outside_intervals':round(rms_db(t3[~iv]),1)},
     'third_control_rms_db':{'ochre_bed_muted':round(rms_db(third(mo=True)),1),'green_bed_muted':round(rms_db(third(mg=True)),1)},
     'hit_onsets_s_in_source':[o/SR for o in onsets],'handmade':'wing and cloth bursts are synthesized band-limited noise (numpy), not foraged',
     'longest_gain_ramp_frames':4}
json.dump(rep,open(os.path.join(SRC,'sound_report.json'),'w'),indent=1); print(json.dumps({k:rep[k] for k in ('mix_rms_db','min_half_second_rms_db','third_rms_db','third_control_rms_db')}))
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(SRC,'picture.mp4'),'-i',os.path.join(ST,'mix.wav'),'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',os.path.join(CELL,'clip.mp4')])
