#!/usr/bin/env python3
"""Runs every proof of cell TWINS and writes proof.json, twin_pair.json, judge_output.json, failure-gallery/, sheet.jpg."""
import json, os, subprocess, hashlib, shutil, wave, cv2, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
FR=os.path.join(CELL,'..','..','sources','twins','frames-render'); F=lambda g:os.path.join(FR,'f%04d.png'%g)
tr=json.load(open(os.path.join(CELL,'trace.json'))); fr=tr['frames']; S=tr['sections']
A=[f for f in fr if f['section']=='A']; B=[f for f in fr if f['section']=='B']; P=[f for f in fr if f['section']=='prelude']
R={}; ev=lambda label,**k:dict(evidence=label,**k)
# ---------- S054
a0,b0=cv2.imread(F(A[0]['g'])),cv2.imread(F(B[0]['g'])); p_last=cv2.imread(F(P[-1]['g']))
d=int(np.abs(a0.astype(int)-b0.astype(int)).max())
R['S054_first_frames_identical']=ev('measured',max_abs_difference=d,also_vs_snapshot_frame=int(np.abs(a0.astype(int)-p_last.astype(int)).max()),sha_equal=A[0]['sha256']==B[0]['sha256'],passed=d==0)
act=lambda X:[(f['op'],f['boy_src'],f['contact'],f['ring_cx']) for f in X]
R['S054_action_lists_identical']=ev('structurally verified',n_frames=len(A),passed=act(A)==act(B))
J=os.path.join(CELL,'judge-in'); os.makedirs(J,exist_ok=True)
key={}
for lab,g in (('A_first',A[0]['g']),('A_last',A[-1]['g']),('B_first',B[0]['g']),('B_last',B[-1]['g'])):
    name=hashlib.sha256(('blind'+lab).encode()).hexdigest()[:10]+'.png'; shutil.copy(F(g),os.path.join(J,name)); key[name]=lab   # opaque names
names=sorted(key)                                                                                                         # order unrelated to labels
out=json.loads(subprocess.check_output(['python3','-I',os.path.join(HERE,'04_judge.py')]+[os.path.join(J,n) for n in names]))
truth={'A_first':'cannot tell','A_last':False,'B_first':'cannot tell','B_last':True}
rows=[{**o,'label_revealed_after_judging':key[o['frame']],'expected':truth[key[o['frame']]],'correct':o['answer']==truth[key[o['frame']]]} for o in out]
# sweep: at which frame of each run can the judge first tell? (each frame judged alone)
sweep={}
for lab,X in (('A',A),('B',B)):
    ans=json.loads(subprocess.check_output(['python3','-I',os.path.join(HERE,'04_judge.py')]+[F(f['g']) for f in X[::3]]))
    first=next((X[::3][i]['n'] for i,o in enumerate(ans) if o['answer']!='cannot tell'),None)
    wrong=[X[::3][i]['n'] for i,o in enumerate(ans) if o['answer']!='cannot tell' and o['answer']!=(lab=='B')]
    sweep[lab]={'frames_judged':len(ans),'first_frame_judge_can_tell':first,'first_overlap_frame_in_trace':tr['first_overlap_frame'][lab],'wrong_answers_at':wrong}
json.dump({'judge':'build/04_judge.py','input':'image paths only, opaque file names','rows':rows,'sweep_every_3rd_frame':sweep},open(os.path.join(CELL,'judge_output.json'),'w'),indent=1)
R['S054_blind_judge']=ev('measured',rows=[{k:r[k] for k in ('label_revealed_after_judging','answer','expected','correct')} for r in rows],sweep=sweep,
   passed=all(r['correct'] for r in rows) and not sweep['A']['wrong_answers_at'] and not sweep['B']['wrong_answers_at'])
D=tr['geometry']['disc']; yy,xx=np.mgrid[0:960,0:960]
lens=(np.hypot(xx-D[0],yy-D[1])<D[2]-4)&(np.hypot(xx-tr['geometry']['registered'],yy-tr['geometry']['ring_cy'])<tr['geometry']['ring_r']-6)
lum=lambda g:float(cv2.cvtColor(cv2.imread(F(g)),cv2.COLOR_BGR2GRAY)[lens].mean())
la,lb=lum(A[-1]['g']),lum(B[-1]['g'])
lens_in=(np.hypot(xx-D[0],yy-D[1])<D[2]-6)&(np.hypot(xx-tr['geometry']['registered'],yy-tr['geometry']['ring_cy'])<tr['geometry']['ring_r']-6)
lensB=cv2.imread(F(B[-1]['g']))[lens_in]   # 6 px inside both edges: clear of the two lines' antialiasing
held=[len(np.unique(cv2.imread(F(f['g']))[(np.hypot(xx-D[0],yy-D[1])<D[2]-6)&(np.hypot(xx-f['ring_cx'],yy-tr['geometry']['ring_cy'])<tr['geometry']['ring_r']-6)].reshape(-1,3),axis=0)) for f in B if f['lens_area']>3000]
R['S054_lens_luminance']=ev('measured',end_A=round(la,2),end_B=round(lb,2),lens_px=int(lens.sum()),end_B_lens_interior_pixel_min=int(lensB.min()),lens_interior_distinct_colours_max_over_all_B_frames=int(max(held)),B_frames_checked=len(held),end_B_lens_interior_distinct_colours=int(len(np.unique(lensB.reshape(-1,3),axis=0))),passed=la<45 and lb>230)
json.dump({'pair_id':'card01-twins-001','shared_first_frame':{'file':'layers/shared_first_frame.png','sha256_of_rgb':A[0]['sha256']},
  'hidden_value':{'name':'ring_in_front','A':False,'B':True},'action':[{'n':f['n'],'op':f['op'],'boy_src':f['boy_src'],'contact':f['contact'],'ring_cx':f['ring_cx']} for f in A],
  'rule':'unilateral contact: the ring moves only when the boy\'s leading hand presses the inside of its rim; it stops at registration',
  'expected_ending':{'A':'rim under the disc, overlap black, boy a photograph inside the disc with arms down','B':'lens of bare paper, disc\'s lost edge kept as a line, nothing shown in the lens'},
  'judge_response':rows},open(os.path.join(CELL,'twin_pair.json'),'w'),indent=1)
shutil.copy(F(A[0]['g']),os.path.join(CELL,'layers','shared_first_frame.png'))
# ---------- B45
import importlib.util
spec=importlib.util.spec_from_file_location('r',os.path.join(HERE,'03_render.py')); r=importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
bad=[]; G=os.path.join(CELL,'failure-gallery'); os.makedirs(G,exist_ok=True)
for f in fr:
    val=f['section']=='B'; nodes=[n for n in r.LAYERS if not (n=='lost_edge' and not val)]
    edges=[e for e in r.dag(val) if e[0] in nodes and e[1] in nodes]; order=r.topo(edges,nodes)          # raises on a cycle
    if f['order']!=order or any(order.index(a)>order.index(b) for a,b in edges): bad.append((f['g'],'order'))
st=lambda f:(f['ring_cx'],f['boy_src'],tuple(f['contact']))
for p,f in zip(fr,fr[1:]):
    if p['section']==f['section'] and st(p)==st(f) and p['sha256']!=f['sha256']: bad.append((f['g'],'pixels changed without a state change'))
    if f['section']=='B' and p['section']=='B' and f['lens_area']<p['lens_area']-1e-6: bad.append((f['g'],'lens shrank'))
    if f['section']!='B' and f['lens_area']!=0: bad.append((f['g'],'holdout outside run B'))
    # crossing: the boy's shown area may only change on a figure/ring tick
    if p['section']==f['section'] and st(p)==st(f) and (p['boy_photo_px'],p['boy_contour_px'])!=(f['boy_photo_px'],f['boy_contour_px']): bad.append((f['g'],'boy coverage pop'))
# A and B must differ only inside the overlap region (the declared holdout and what it holds out)
maxout=0
for a,b in zip(A,B):
    if a['n']%4: continue
    ia,ib=cv2.imread(F(a['g'])).astype(int),cv2.imread(F(b['g'])).astype(int)
    ov=(np.hypot(xx-D[0],yy-D[1])<D[2]+1)&(np.hypot(xx-a['ring_cx'],yy-tr['geometry']['ring_cy'])<tr['geometry']['ring_r']+3)
    m=int(np.abs(ia-ib).max(2)[~ov].max()); maxout=max(maxout,m)
    if m>0: bad.append((b['g'],'A/B differ outside the overlap by %d'%m))
for g,why in bad[:12]: shutil.copy(F(g),os.path.join(G,'g%04d_%s.png'%(g,why.split()[0])))
open(os.path.join(G,'README.txt'),'w').write('Failure-frame gallery for B45 assertions.\n'+('EMPTY: no frame failed.\n' if not bad else '\n'.join('%d %s'%b for b in bad)+'\n'))
R['B45_occlusion']=ev('structurally verified',frames_checked=len(fr),dag_edges={'ring_in_front=false':r.dag(False),'ring_in_front=true':r.dag(True)},
   order_false=A[0]['order'],order_true=B[0]['order'],cycle='none (Kahn sort completes for both switch values)',alpha='asserted finite and in [0,1] for every layer of every composited frame in 03_render.py',
   max_A_B_difference_outside_overlap=maxout,failures=bad,passed=not bad)
# ---------- B114
def disc_fit(g):
    im=cv2.cvtColor(cv2.imread(F(g)),cv2.COLOR_BGR2GRAY).astype(np.float32); pts=[]
    for th in np.radians(np.arange(185,266,1.0)):             # upper-left arc: never covered by ring, boy or man
        rr=np.arange(200,260,0.25); x=D[0]+rr*np.cos(th); y=D[1]+rr*np.sin(th)
        v=cv2.remap(im,x.astype(np.float32)[None],y.astype(np.float32)[None],cv2.INTER_LINEAR)[0]; i=int(np.argmax(v>139.5))
        t=(139.5-v[i-1])/(v[i]-v[i-1]); rad=rr[i-1]+t*0.25; pts.append((D[0]+rad*np.cos(th),D[1]+rad*np.sin(th)))
    pts=np.array(pts); Am=np.c_[2*pts,np.ones(len(pts))]; sol=np.linalg.lstsq(Am,(pts**2).sum(1),rcond=None)[0]
    return sol[0],sol[1],float(np.sqrt(sol[2]+sol[0]**2+sol[1]**2))
fits=np.array([disc_fit(f['g']) for f in fr]); dev=np.abs(fits-fits[0]).max(0)
R['B114_disc_zero_transform']=ev('measured',fit_frame0=[round(float(v),3) for v in fits[0]],max_deviation_over_336_frames_px=[float(v) for v in dev],
   declared=[D[0],D[1],D[2]],disc_layer_hashes=len({f['disc_layer_sha'] for f in fr}),passed=bool(dev.max()==0))
viol=[]; steps=[]
for X in (A,B):
    for p,f in zip(X,X[1:]):
        if f['ring_cx']!=p['ring_cx']:
            steps.append((f['n'],round(f['ring_cx']-p['ring_cx'],2),f['op'].split('(')[0]))
            if (f['n']-15)%3 or f['op'].split('(')[0] not in ('SLIDE','SNAP') or f['ring_cx']>p['ring_cx']: viol.append(f['g'])
if any(f['ring_cx']!=tr['geometry']['apart'] for f in P): viol.append('prelude')
half=steps[:len(steps)//2]
R['B114_ring_steps']=ev('structurally verified',steps_per_run=len(half),steps=half,min_frames_between_steps=int(min(b[0]-a[0] for a,b in zip(half,half[1:]))),
   tick='every 3rd frame = 8 poses/s; no interpolated in-betweens exist in the renderer',final_ring_cx=A[-1]['ring_cx'],violations=viol,passed=not viol and A[-1]['ring_cx']==tr['geometry']['registered'])
body=tr['body_length_px']; worst=0
for f in fr:    # independent estimate of the support point on the placed matte (bottom 10 rows), against the declared contact
    m=cv2.resize(cv2.imread(os.path.join(CELL,'layers','boy','m%04d.png'%f['boy_src']),0),None,fx=r.BOY_SCALE,fy=r.BOY_SCALE,interpolation=cv2.INTER_AREA)>127
    ys,xs=np.nonzero(m); bot=ys.max(); sx=np.nonzero(m[bot-9:bot+1])[1].mean()
    e=np.hypot(f['boy_xy'][0]+sx-f['contact'][0],f['boy_xy'][1]+bot-f['contact'][1])/body; worst=max(worst,float(e))
R['B114_planted_support']=ev('measured',where='on the placed matte layer, not on the composite (inside the lens the boy is not drawn)',max_error_body_lengths=round(worst,4),limit=0.04,body_length_px=body,
   note='near-tautological: placement pins the support point; the test only bounds estimator and rounding error',passed=worst<0.04)
R['B114_perceptual']=ev('perceptually judged (from frames, by the maker, not independent)',note='see proof.md')
# ---------- S091
R['S091_consistency_probe']=ev('structurally verified',**json.load(open(os.path.join(CELL,'fork.json')))['consistency_probe'])
R['S091_consistency_probe']['passed']=R['S091_consistency_probe'].pop('pass')
# ---------- sound and file
w=wave.open(os.path.join(HERE,'sound.wav')); pcm=np.frombuffer(w.readframes(w.getnframes()),np.int16); s=tr['silence']
dec=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',os.path.join(CELL,'clip.mp4'),'-f','s16le','-ac','1','-ar','48000','-']),np.int16).astype(float)
rms=lambda x:float(np.sqrt((x.astype(float)**2).mean()))
R['sound_silence_12_frames']=ev('measured',pcm_max_abs_in_window=int(np.abs(pcm[s['sample_from']:s['sample_to']]).max()),pcm_rms_half_second_before=round(rms(pcm[s['sample_from']-24000:s['sample_from']]),1),
   encoded_rms_in_window_inner_8_frames=round(rms(dec[s['sample_from']+4000:s['sample_to']-4000]),2),encoded_rms_half_second_before=round(rms(dec[s['sample_from']-24000:s['sample_from']]),1),
   window_frames=[s['g_from'],s['g_to']],passed=int(np.abs(pcm[s['sample_from']:s['sample_to']]).max())==0)
kinds={}
for e in tr['sound_events']: kinds.setdefault(e['section'],{}).setdefault(e['kind']+('' if e.get('audible',True) else '(silent)'),0); kinds[e['section']][e['kind']+('' if e.get('audible',True) else '(silent)')]+=1
R['sound_events']=ev('structurally verified',counts=kinds)
pr=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate:format=duration,size','-of','json',os.path.join(CELL,'clip.mp4')]))
R['file']=ev('measured',**pr)
cap=cv2.VideoCapture(os.path.join(CELL,'clip.mp4')); enc={}
for g in (A[0]['g'],B[0]['g']):
    cap.set(cv2.CAP_PROP_POS_FRAMES,g); enc[g]=cap.read()[1].astype(int)
R['encoded_first_frames']=ev('measured',max_abs_difference_after_h264=int(np.abs(enc[A[0]['g']]-enc[B[0]['g']]).max()),mean_abs_difference=round(float(np.abs(enc[A[0]['g']]-enc[B[0]['g']]).mean()),4),
   note='the identity claim is made before encoding; this is what survives H.264')
R['mattes']=ev('measured',distinct_boy_mattes_on_screen=len({f['boy_src'] for f in fr}),boy_mattes_cut=len(r.CUTS),method='cv2.grabCut per frame, hand-set seed guide; no SAM model installed')
json.dump(R,open(os.path.join(CELL,'proof.json'),'w'),indent=1,default=str)
for k,v in R.items(): print(k,'->',v.get('passed','-'),{kk:vv for kk,vv in v.items() if kk in('max_abs_difference','end_A','end_B','max_error_body_lengths','max_deviation_over_336_frames_px','steps_per_run','pcm_max_abs_in_window','encoded_rms_in_window_inner_8_frames','encoded_rms_half_second_before','max_abs_difference_after_h264','distinct_boy_mattes_on_screen','failures','sweep','counts','max_A_B_difference_outside_overlap')})
# ---------- contact sheet
gs=[int(round(i*(len(fr)-1)/23)) for i in range(24)]
t=[cv2.resize(cv2.imread(F(g)),(320,320),interpolation=cv2.INTER_AREA) for g in gs]
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack(t[i:i+6]) for i in range(0,24,6)]),[cv2.IMWRITE_JPEG_QUALITY,88])
