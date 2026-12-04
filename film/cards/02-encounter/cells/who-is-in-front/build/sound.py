#!/usr/bin/env python3
"""sound.py - foraged sound only, gains driven by trace.json. Writes stems (wav, git-ignored) to
sources/who-is-in-front/stems/ and muxes clip.mp4. Sound rule (plan.json): covered world ducked 12 dB
while the other is in front; both full in BLACK and before the discs overlap. No third sound here (no PAPER state in this cell)."""
import numpy as np, json, os, subprocess, wave
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','who-is-in-front')); ST=os.path.join(SRC,'stems'); os.makedirs(ST,exist_ok=True)
L='/home/user/hartswf0/cineosis-lab/lab/clips/'; SR=48000; FPS=24
CL={'bed_ochre':'51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e','bed_green':'497f7a8c-b3f6-50c3-bae0-ee81a2cf6824','hits':'3e715a85-7f0d-5329-8ec7-7779de3b270a'}
def load(cid):
    raw=subprocess.run(['ffmpeg','-v','error','-i',L+cid+'.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
def rms_db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-12)
rows=json.load(open(os.path.join(CELL,'trace.json')))['frames']; N=len(rows); n=N*SR//FPS; spf=SR//FPS
def bed(cid,target=-20.0):
    x=load(cid); x=x[int(0.15*SR):len(x)-int(0.15*SR)]; x=x*10**((target-rms_db(x))/20)
    reps=int(np.ceil(n/len(x)))+1; return np.tile(x,reps)[:n], len(x)/SR
bo,lo=bed(CL['bed_ochre']); bg,lg=bed(CL['bed_green'])
def gain_curve(duck_state):
    g=np.ones(N)
    for r in rows:
        if r['overlap']==duck_state: g[r['f']]=10**(-12/20)
    s=np.repeat(g,spf); k=2*spf; ker=np.ones(k)/k        # 2-frame ramp, under the 6-frame limit
    return np.convolve(np.pad(s,(k//2,k-k//2-1),mode='edge'),ker,mode='valid')[:n]
go=gain_curve('GREEN'); gg=gain_curve('OCHRE')
h=load(CL['hits']); env=np.sqrt(np.convolve(h**2,np.ones(480)/480,mode='same')); d=np.diff(env,prepend=0)
onsets=[]; dd=d.copy()
for _ in range(2):
    i=int(np.argmax(dd)); onsets.append(i); dd[max(0,i-SR//2):i+SR//2]=0
def hit(i,dur=0.30):
    x=h[max(0,i-240):i+int(dur*SR)].copy(); f=np.ones(len(x)); t=int(0.06*SR); f[-t:]=np.linspace(1,0,t); f[:120]=np.linspace(0,1,120); x*=f
    return x*(0.5/ (np.abs(x).max()+1e-9))
hm,hb=hit(onsets[0]),hit(onsets[1])
am=np.zeros(n); ab=np.zeros(n)
for r in rows:
    for o in r['objects']:
        if 'SHOVE' in o['events']:
            tgt,hh=(am,hm) if o['id']=='M' else (ab,hb); s=r['f']*spf; e=min(n,s+len(hh)); tgt[s:e]+=hh[:e-s]
stems={'bed_ochre':bo*go,'bed_green':bg*gg,'act_man':am,'act_boy':ab}
mix=sum(stems.values()); pk=np.abs(mix).max(); 
if pk>0.97: mix*=0.97/pk
def wav(path,x):
    w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
for k,v in stems.items(): wav(os.path.join(ST,k+'.wav'),v)
wav(os.path.join(ST,'mix.wav'),mix)
win=SR//2; lv=[rms_db(mix[i:i+win]) for i in range(0,n-win+1,win)]
rep={'evidence':'measured','sr':SR,'dur_s':n/SR,'bed_loop_s':{'ochre':lo,'green':lg},'hit_onsets_s_in_source':[o/SR for o in onsets],
     'mix_rms_db':rms_db(mix),'min_half_second_rms_db':min(lv),'half_second_rms_db':[round(v,1) for v in lv],
     'ducking_db':{'ochre_bed_when_GREEN':-12,'green_bed_when_OCHRE':-12},
     'stem_rms_db_by_state':{s:{k:round(rms_db(np.concatenate([v[r['f']*spf:(r['f']+1)*spf] for r in rows if r['overlap']==s])),1) for k,v in stems.items() if k.startswith('bed')} for s in ('NONE','OCHRE','GREEN','BLACK')}}
json.dump(rep,open(os.path.join(SRC,'sound_report.json'),'w'),indent=1); print(json.dumps(rep)[:900])
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(SRC,'picture.mp4'),'-i',os.path.join(ST,'mix.wav'),'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',os.path.join(CELL,'clip.mp4')])
