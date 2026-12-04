#!/usr/bin/env python3
"""sound.py - S229 / S230. All sound is foraged; the third sound is HANDMADE from the two foraged beds.
  third(t) = [ bed_O(t)*bed_G(t) / C  +  act_M(t)*act_B(t) / C2 ] * gain(t),  gain(t) = lens area measured from the rendered frame / full lens area
C, C2 are fixed constants measured once on the crossed route (so that a muted bed gives 0, not 0/0).
Routes (same trace, same code): film (crossed) | ochre bed muted | green bed muted | picture's lens forced shut.
Writes wavs to sources/the-third-opens/stems/ (git-ignored), sound_report.json, and muxes clip.mp4."""
import numpy as np, json, os, subprocess, wave
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','the-third-opens')); ST=os.path.join(SRC,'stems'); os.makedirs(ST,exist_ok=True)
L='/home/user/hartswf0/cineosis-lab/lab/clips/'; SR=48000; FPS=24; spf=SR//FPS
CL={'bed_ochre':'51ce11f9-30c6-5cf7-8f5e-9e7acf92fd2e','bed_green':'497f7a8c-b3f6-50c3-bae0-ee81a2cf6824','hits':'3e715a85-7f0d-5329-8ec7-7779de3b270a',
    'own_man':'b51dad21-c55a-5eed-9e41-ddd50c11eba3','own_boy':'0f8a091e-f966-5adb-831a-d3ad8f0eea94'}
def load(cid):
    raw=subprocess.run(['ffmpeg','-v','error','-i',L+cid+'.mp4','-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
def rms_db(x): return float(20*np.log10(np.sqrt(np.mean(np.square(x)))+1e-12))
T=json.load(open(os.path.join(CELL,'trace.json'))); rows=T['frames']; N=len(rows); n=N*spf
OFFSET=336*spf   # cell 2 ran the same loops for 336 frames from their start: continue in phase
def bed(cid,target=-20.0):
    x=load(cid); x=x[int(0.15*SR):len(x)-int(0.15*SR)]; x=x*10**((target-rms_db(x))/20)
    return np.tile(x,int(np.ceil((n+OFFSET)/len(x)))+1)[OFFSET:OFFSET+n]
BO=bed(CL['bed_ochre']); BG=bed(CL['bed_green'])
def ramp(g,k=2):
    s=np.repeat(np.asarray(g,float),spf); k*=spf; return np.convolve(np.pad(s,(k//2,k-k//2-1),mode='edge'),np.ones(k)/k,mode='valid')[:n]
ov=[r['overlap'] for r in rows]
# plan sound rule: covered world -12 dB while the other is in front; both full in BLACK. Cell choice (declared): both -6 dB under PAPER.
gO=ramp([10**(-12/20) if o=='GREEN' else 10**(-6/20) if o=='PAPER' else 1 for o in ov])
gG=ramp([10**(-12/20) if o=='OCHRE' else 10**(-6/20) if o=='PAPER' else 1 for o in ov])
h=load(CL['hits']); env=np.sqrt(np.convolve(h**2,np.ones(480)/480,mode='same')); d=np.diff(env,prepend=0); onsets=[]
for _ in range(2):
    i=int(np.argmax(d)); onsets.append(i); d[max(0,i-SR//2):i+SR//2]=0
def hit(i,dur=0.30):
    x=h[max(0,i-240):i+int(dur*SR)].copy(); f=np.ones(len(x)); t=int(0.06*SR); f[-t:]=np.linspace(1,0,t); f[:120]=np.linspace(0,1,120); x*=f
    return x*(0.5/(np.abs(x).max()+1e-9))
HM,HB=hit(onsets[0]),hit(onsets[1])           # same two blows cell 2 uses for the man's and the boy's shoves
LEVEL={'STRAIN':0.45,'EASE_OFF':0.35,'HANDS_OFF':0.4,'FOOTFALL_YIELD':0.6,'RAP':1.0,'BUMP':1.0,'PUSH_TRIPOD_IN':0.3,'PULL_TRIPOD_BACK':0.3,'PUSH_MOWER_IN':0.3,'PULL_MOWER_BACK':0.3}
def acts(who,hh):
    a=np.zeros(n)
    for r in rows:
        for o in r['objects']:
            if o['id']==who:
                for e in o['events']:
                    if e in LEVEL: s=r['f']*spf; e2=min(n,s+len(hh)); a[s:e2]+=LEVEL[e]*hh[:e2-s]
    return a
AM=acts('M',HM); AB=acts('B',HB)
def route(name,mute_o=False,mute_g=False,gain_frames=None,C=None,C2=None):
    bo=BO*(0 if mute_o else 1); bg=BG*(0 if mute_g else 1); am=AM*(0 if mute_o else 1); ab=AB*(0 if mute_g else 1)
    g=ramp(gain_frames if gain_frames is not None else [r['third_gain'] for r in rows]); g=np.concatenate([np.zeros(spf),g[:-spf]])   # 2-frame ramp, delayed one frame so nothing sounds before the lens is measured open
    pb=bo*bg; pa=am*ab
    if C is None:
        C=np.sqrt(np.mean(pb**2))/10**(-17/20); C2=np.abs(pa).max()/0.9
    third=(pb/C+pa/C2)*g
    stems={'bed_ochre':bo*gO,'bed_green':bg*gG,'act_man':am,'act_boy':ab,'third':third}
    return stems,C,C2
def wav(path,x):
    w=wave.open(path,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
paper=np.zeros(n,bool); f0=next(r['f'] for r in rows if r['overlap']=='PAPER'); paper[f0*spf:]=True
film,C,C2=route('film')
nol=json.load(open(os.path.join(SRC,'stats_nolens.json'))); full=T['lens_area_full_px']
ctl={'ochre_muted':route('o',mute_o=True,C=C,C2=C2)[0],'green_muted':route('g',mute_g=True,C=C,C2=C2)[0],
     'lens_forced_shut':route('n',gain_frames=[s['lens_area_px']/full for s in nol],C=C,C2=C2)[0]}
mix=sum(film.values()); pk=np.abs(mix).max(); scale=0.97/pk if pk>0.97 else 1.0; mix*=scale
for k,v in film.items(): wav(os.path.join(ST,k+'.wav'),v*scale)
wav(os.path.join(ST,'mix.wav'),mix)
for k,v in ctl.items(): wav(os.path.join(ST,f'third_control_{k}.wav'),v['third'])
# ---- spectra (S230): averaged magnitude spectrum, top peaks at least 12 Hz apart, 60 Hz..6 kHz
def peaks(x,k=10,lo=60,hi=6000,sep=12):
    nf=1<<15; segs=[x[i:i+nf]*np.hanning(nf) for i in range(0,len(x)-nf,nf//2)]
    S=np.mean([np.abs(np.fft.rfft(s)) for s in segs],axis=0); fr=np.fft.rfftfreq(nf,1/SR); S[(fr<lo)|(fr>hi)]=0
    out=[]; S2=S.copy()
    while len(out)<k:
        i=int(np.argmax(S2)); 
        if S2[i]<=0: break
        out.append((round(float(fr[i]),1),round(float(20*np.log10(S[i]/S.max()+1e-12)),1))); S2[(fr>fr[i]-sep)&(fr<fr[i]+sep)]=0
    return out
pO=peaks(BO); pG=peaks(BG); x3=film['third'][paper]; p3=peaks(x3,k=24)
fO=[p[0] for p in pO]; fG=[p[0] for p in pG]; tol=3.0; new=[]
for f,db in p3:
    if min(abs(f-q) for q in fO+fG)<=6: continue
    for a in fO:
        for b in fG:
            for kind,v in (('sum',a+b),('difference',abs(a-b))):
                if abs(f-v)<=tol: new.append({'hz':f,'rel_db':db,'kind':kind,'ochre_peak_hz':a,'green_peak_hz':b,'predicted_hz':round(v,1)})
def third_db(st): return rms_db(st['third'][paper])
burst=264*spf; win=SR//2; lv=[rms_db(mix[i:i+win]) for i in range(0,n-win+1,win)]
def spec(x):
    nf=1<<15; S=np.mean([np.abs(np.fft.rfft(x[i:i+nf]*np.hanning(nf))) for i in range(0,len(x)-nf,nf//2)],axis=0); fr=np.fft.rfftfreq(nf,1/SR); S[(fr<60)|(fr>6000)]=0; return fr,S/S.max()
frq,SO=spec(BO); _,SG=spec(BG); _,S3=spec(x3)
def lvl(S,f): i=np.abs(frq-f)<=3; return round(float(20*np.log10(S[i].max()+1e-12)),1)
for c in new: c.update({'level_in_ochre_bed_rel_db':lvl(SO,c['hz']),'level_in_green_bed_rel_db':lvl(SG,c['hz']),'level_in_third_rel_db':lvl(S3,c['hz'])})
rep={'evidence':'measured','sr':SR,'dur_s':n/SR,'beds':{'ochre':CL['bed_ochre'],'green':CL['bed_green']},
     'own_tracks_tried_first':{'THE PHOTOGRAPHER b51dad21 rms_db':round(rms_db(load(CL['own_man'])),1),'Health: Your Posture 0f8a091e rms_db':round(rms_db(load(CL['own_boy'])),1),
        'decision':'not used as beds: the first is near the noise floor, the second is narration (words would caption the picture); same decision and same pair as cell 2'},
     'third_rms_db_over_PAPER_frames':{'film_crossed':round(third_db(film),1),**{k:round(third_db(v),1) for k,v in ctl.items()}},
     'third_rms_db_before_PAPER_film':round(rms_db(film['third'][~paper]),1),
     'third_burst':{'frame':264,'rms_db_frame_264':round(rms_db(film['third'][burst:burst+spf]),1),'peak_abs_264_271':round(float(np.abs(film['third'][burst:burst+8*spf]).max()),3),'rms_db_frames_256_263_before':round(rms_db(film['third'][256*spf:264*spf]),1),'rms_db_frames_216_223_man_alone':round(rms_db(film['third'][216*spf:224*spf]),1),
                    'rms_db_frames_240_247_boy_alone':round(rms_db(film['third'][240*spf:248*spf]),1),'rms_db_frames_280_311_after':round(rms_db(film['third'][280*spf:]),1),
                    'act_product_rms_db_216_223':round(rms_db((AM*AB)[216*spf:224*spf]),1),'act_product_rms_db_240_247':round(rms_db((AM*AB)[240*spf:248*spf]),1),'act_product_rms_db_264_271':round(rms_db((AM*AB)[burst:burst+8*spf]),1)},
     'normalisation_constants':{'C_bed_product':C,'C2_act_product':C2,'note':'fixed on the crossed route and reused in the controls'},
     'peaks_ochre_bed_top10_hz_db':pO,'peaks_green_bed_top10_hz_db':pG,'peaks_third_top24_hz_db':p3,'third_sum_or_difference_components_not_in_either_top10':new,
     'mix_rms_db':round(rms_db(mix),1),'min_half_second_rms_db':round(min(lv),1),'half_second_rms_db':[round(v,1) for v in lv],
     'bed_rms_db_by_state':{s:{k:round(rms_db(np.concatenate([film[k][r['f']*spf:(r['f']+1)*spf] for r in rows if r['overlap']==s])),1) for k in ('bed_ochre','bed_green')} for s in ('BLACK','GREEN','PAPER')},
     'man_action_sound_last_event_frame':max(r['f'] for r in rows[:96] for o in r['objects'] if o['id']=='M' and any(e in LEVEL for e in o['events'])),
     'act_man_rms_db_frames_66_95':round(rms_db(AM[66*spf:96*spf]),1),'gain_ramp_frames':2}
rep['film_level']={'mix_scale_factor':round(float(scale),4),'mix_scale_db':round(float(20*np.log10(scale)),2),'peak_before_scaling':round(float(pk),3),
  'third_stem_as_mixed_rms_db_over_PAPER_frames':round(rms_db(film['third'][paper]*scale),1),'third_before_scaling_rms_db':round(third_db(film),1),
  'own_tracks_whole_clip_rms_db':{'THE PHOTOGRAPHER b51dad21':round(rms_db(load(CL['own_man'])),1),'Health: Your Posture 0f8a091e':round(rms_db(load(CL['own_boy'])),1)}}
json.dump(rep,open(os.path.join(SRC,'sound_report.json'),'w'),indent=1)
print(json.dumps({k:rep[k] for k in ('third_rms_db_over_PAPER_frames','third_burst','mix_rms_db','min_half_second_rms_db')}),len(new),new[:6])
subprocess.check_call(['ffmpeg','-v','error','-y','-i',os.path.join(SRC,'picture.mp4'),'-i',os.path.join(ST,'mix.wav'),'-c:v','copy','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',os.path.join(CELL,'clip.mp4')])
