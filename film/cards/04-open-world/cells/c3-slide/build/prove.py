"""Run every proof of cell c3-slide and write records/proofs.json. Re-renders the variants it needs (no tracking is run here)."""
import cv2,numpy as np,json,os,subprocess,sys,hashlib,glob,shutil
from common import *
import palace, openwork, wall as W
R=os.path.join(CELL,'records'); os.makedirs(R,exist_ok=True)
def render(*a): subprocess.check_call([sys.executable,os.path.join(HERE,'render.py')]+list(a))
S=json.load(open(os.path.join(CELL,'streams','push1.json')))
# variants: A/B silent wide runs (measured, authored ease) and a 20-frame trim made by editing the stream only
render()
render('--edl','wide','--silent','--name','wide_measured','--out',os.path.join(R,'silent_measured.mp4'))
render('--edl','wide','--silent','--name','wide_ease','--mode','ease','--out',os.path.join(R,'silent_ease_control.mp4'))
T=dict(S); T['id']='push1_trim20'; T['frames']=[f for f in S['frames'] if not (100<=f['src_frame']<=119)]; T['edit']='frames 100-119 deleted by hand-editing the stream'
tp=os.path.join(CELL,'streams','push1_trim20.json'); json.dump(T,open(tp,'w'))
render('--edl','wide','--silent','--name','wide_trim20','--stream',tp,'--out',os.path.join(R,'trim20.mp4'))
P={}
def frames(name): return sorted(glob.glob(os.path.join(SRC,'frames-'+name,'*.png')))
def run(name): return json.load(open(os.path.join(R,'run_%s.json'%name)))['frames']
GREEN=np.array(W.GREEN,np.float32); PAPER=np.array(W.PAPER,np.float32)
def measure(name):
    out=[]
    for fr,png in zip(run(name),frames(name)):
        im=cv2.imread(png)[...,::-1].astype(np.float32); z=np.load(png.replace('.png','.npz')); ah=z['ah']>127; a=z['a']>127
        row=im[100:140]; paper=(np.abs(row-PAPER).sum(2)<40).mean(0)>0.5; width=int(paper[:800].sum())
        e=fr['edge_x']; xs=np.where(ah.any(0))[0]
        if len(xs):
            d_edge=0.0 if xs.min()<=e<=xs.max() else float(min(abs(xs.min()-e),abs(xs.max()-e)))
            on_panel=bool(xs.max()>=e and xs.min()<=e+fr['PW'])
            hp=ah&(np.arange(960)[None,:]>=e)&(np.arange(960)[None,:]<=e+fr['PW'])
            front=float((np.abs(im[hp]-GREEN).sum(1)>60).mean()) if hp.sum() else None
        else: d_edge=None; on_panel=None; front=None
        # opening region above and beside him: any non-paper pixel that is not the boy?
        op=np.zeros((960,960),bool); op[:960,max(int(np.ceil(fr['J']))+2,0):max(int(e)-2,0)]=True; op&=~cv2.dilate(a.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)
        nonpaper=float((np.abs(im[op]-PAPER).sum(1)>40).mean()) if op.sum() else 0.0
        out.append({'src_frame':fr['src_frame'],'travel':fr['travel_src_px'],'width_px':width,'hand_to_edge_px':d_edge,'hand_on_panel':on_panel,'hand_in_front_frac':front,'opening_nonpaper_frac':nonpaper,'config':fr['config']})
    return out
M=measure('wide_measured'); C=measure('wide_ease')
json.dump({'measured':M,'ease_control':C},open(os.path.join(R,'per_frame.json'),'w'))
K=json.load(open(os.path.join(R,'run_wide_measured.json')))['K']
GRIP0=98      # from f98 he has the trailing edge in his hand (before that his palm is flat on the panel's face, 10-40 source px from the edge)
allf=[m for m in M]; grip=[m for m in M if m['src_frame']>=GRIP0]
def stat(L):
    d=[(m['src_frame'],m['hand_to_edge_px']) for m in L]
    return {'n':len(L),'no_hand_matte':[f for f,v in d if v is None],'within_6px':int(sum(1 for f,v in d if v is not None and v<=6)),
            'max_px':max([v for f,v in d if v is not None] or [None]),'frames_over_6px':[f for f,v in d if v is not None and v>6]}
P['B11_hand_edge']={'evidence':'measured','rule':'trailing edge of the paper panel within 6 screen px of the hand+forearm matte (0 = the edge lies inside the matte span)',
  'RESTATED':'the bar as written (every frame of the slide) cannot hold: until f97 his palm is on the face of the panel, not at its edge. Restated on the grip frames f%d-134 and reported for all frames as well.'%GRIP0,
  'grip_frames':stat(grip),'all_wide_frames_84_134':stat(allf),
  'control_ease_grip_frames':stat([c for c in C if c['src_frame']>=GRIP0])}
tv=np.array([f['travel_src_px'] for f in S['frames']]); back=[(int(S['frames'][i+1]['src_frame']),round(float(tv[i]-tv[i+1]),2)) for i in range(len(tv)-1) if tv[i]-tv[i+1]>2 and S['frames'][i+1]['src_frame']<139]
P['B11_monotonic']={'evidence':'measured','rule':'no backward step over 2 source px before the stop (f139)','violations':back,'pass':not back,
  'largest_backward_step_before_stop_px':float(max(0,(tv[:-1]-tv[1:])[:139].max())),'interpolated_frames':S.get('interpolated_frames'),'A_rescaled_frames':[S['A_rescaled_frames'][0],S['A_rescaled_frames'][-1]] if S.get('A_rescaled_frames') else None}
fr=[m['hand_in_front_frac'] for m in M if m['hand_in_front_frac'] is not None]
P['B11_identity']={'evidence':'measured','hands_over_panel_frames':len(fr),'min_fraction_of_hand_pixels_not_green':min(fr),
  'note':'hand matte is composited last on every frame; where it overlaps the panel span the pixel is his, not green'}
a=frames('wide_measured'); b=frames('wide_trim20')
ra={f['src_frame']:p for f,p in zip(run('wide_measured'),a)}; rb={f['src_frame']:p for f,p in zip(run('wide_trim20'),b)}
same=all(hashlib.sha1(open(ra[k],'rb').read()).hexdigest()==hashlib.sha1(open(rb[k],'rb').read()).hexdigest() for k in rb)
P['B11_trim']={'evidence':'structurally verified','frames_before':len(a),'frames_after':len(b),'removed':len(a)-len(b),'kept_frames_identical':bool(same),'tracking_rerun':False,'how':'streams/push1_trim20.json = push1.json minus 20 frame records; render.py reads only the stream'}
def audit():
    """room left inside the matte, as a number: share of matte pixels that look like flat mid-grey wall (texture energy < 3, grey 95-235).
    Skin on a forearm can also be flat, so the floor of this number is not zero; r0's first-pass mattes are measured the same way."""
    import matte2
    out={'r0_first_pass':[], 'r1':[]}
    for f in range(70,135):
        g,b,tx=matte2.feat(f); flat=(tx<3.0)&(b>95)&(b<235)&(np.abs(g-b)<6)
        for k,p in (('r0_first_pass','m%04d.png'),('r1','n%04d.png')):
            m=cv2.imread(os.path.join(SRC,'matte',p%f),0)>0; out[k].append(float((m&flat).sum()/max(m.sum(),1)))
    return {k:{'mean':float(np.mean(v)),'max':float(np.max(v)),'frame_of_max':int(70+int(np.argmax(v)))} for k,v in out.items()}
P['B11_matte_audit']={'evidence':'measured (number) + perceptually judged (frames)','flat_wall_like_share_of_matte_f70_134':audit(),
  'outside_matte':'every pixel outside the boy matte comes from the hand-made layers (structural: the source frame is only read through the matte)',
  'repaired_frames':json.load(open(os.path.join(SRC,'matte','repaired.json'))),
  'judged_from_frames':'see proof.md'}
P['B11_tracking_check']=S['check']
# S203
cfgs=[f['config'] for n in ('film','wide_measured','wide_ease','wide_trim20') for f in run(n)]
tests={}
s=palace.State()
try: palace.slide(s,'panel_R',0.2); tests['slide_before_cut_free']='ALLOWED (model is wrong)'
except palace.Forbidden as e: tests['slide_before_cut_free']='rejected: '+str(e)
try: palace.cut_free(s,'panel_R'); tests['cut_without_knock_and_vote']='ALLOWED (model is wrong)'
except palace.Forbidden as e: tests['cut_without_knock_and_vote']='rejected: '+str(e)
s.request=palace.Request(True,True); palace.cut_free(s,'panel_R')
for name,args in {'past_stop':('panel_R',1.2,0.0),'off_track':('panel_R',0.5,4.0)}.items():
    try: palace.slide(s,*args); tests[name]='ALLOWED (model is wrong)'
    except palace.Forbidden as e: tests[name]='rejected: '+str(e)
s.cut_free['panel_L']=True
try: palace.slide(s,'panel_L',0.5); tests['left_before_right']='ALLOWED (model is wrong)'
except palace.Forbidden as e: tests['left_before_right']='rejected: '+str(e)
en=palace.enumerate_configurations()
no=subprocess.run([sys.executable,'-c',"import sys,os;sys.path.insert(0,%r);import palace;s=palace.State();s.request=palace.Request(knock=True,vote_passed=False)\ntry:\n palace.cut_free(s,'panel_R');print('ALLOWED')\nexcept palace.Forbidden as e:print('rejected: '+str(e))"%HERE],capture_output=True,text=True).stdout.strip()
tests['knock_without_vote']=no
P['S203']={'request_read_from':json.load(open(os.path.join(R,'run_film.json')))['request'],'evidence':'structurally verified','frames_checked':len(cfgs),'configs_seen':sorted(set(cfgs)),'all_permitted':bool(set(cfgs)<=palace.PERMITTED),
  'forbidden_tests':tests,'enumerated':len(en),'permitted':int(sum(e['permitted'] for e in en)),'permitted_names':sorted({e['name'] for e in en if e['permitted']}),
  'max_travel_fraction_in_film':max(f['travel_src_px'] for f in run('film'))/S['track_stop_travel_src_px']}
json.dump({'modules':palace.MODULES,'connections':palace.CONNECTIONS,'constraints':palace.CONSTRAINTS,'request':json.load(open(os.path.join(R,'run_film.json')))['request'],'configurations':en},open(os.path.join(R,'palace.json'),'w'),indent=0)
# S099
tm=np.array([m['travel'] for m in M]); wm=np.array([m['width_px'] for m in M],float); wc=np.array([c['width_px'] for c in C],float)
r=float(np.corrcoef(tm,wm)[0,1]); k=float((tm*wm).sum()/(tm*tm).sum())
P['S099']={'evidence':'measured','opening_width_vs_travel':{'pearson_r':r,'fitted_constant_px_per_src_px':k,'K_authored':K,'max_abs_residual_px':float(np.abs(wm-k*tm).max())},
  'control_vs_measured':{'rms_width_difference_px':float(np.sqrt(((wm-wc)**2).mean())),'max_width_difference_px':float(np.abs(wm-wc).max()),'frame_of_max':int(M[int(np.argmax(np.abs(wm-wc)))]['src_frame']),
     'control_has_rebound':bool((np.diff(wc)<-1).any()),'measured_has_rebound':bool((np.diff(wm)<-1).any())},
  'opening_nonpaper_frac_max':max(m['opening_nonpaper_frac'] for m in M),'final_opening_width_px':float(wm[-1]),'final_opening_fraction_of_frame_width':float(wm[-1]/960),
  'model_invention':openwork.model_invention(S,[f['src_frame'] for f in run('film')]),'blind_pair':'records/silent_A.mp4 and records/silent_B.mp4; which is which was drawn with os.urandom, the key is NOT in the cell folder (sources/c3-slide/sealed/ab_key.json, git-ignored); records/ab_seal.json holds its sha256'}
json.dump({'invariants':openwork.INVARIANTS,'open_parameters':openwork.OPEN_PARAMETERS,'participant':openwork.PARTICIPANT,'model_invention':openwork.model_invention(S,[f['src_frame'] for f in run('film')]),
  'realizations':[{'id':'R-film','file':'clip.mp4','travel':'participant'},{'id':'R-measured-wide','file':'records/silent_measured.mp4','travel':'participant'},{'id':'R-ease-control','file':'records/silent_ease_control.mp4','travel':'authored smoothstep from first motion to f134 (control, not in the film)'},{'id':'R-trim20','file':'records/trim20.mp4','travel':'participant, 20 frames cut'}],
  'critical_judgment':'pending: a fresh critic compares silent_A and silent_B'},open(os.path.join(R,'openwork.json'),'w'),indent=1)
flip=os.urandom(1)[0]&1
pair=('silent_ease_control.mp4','silent_measured.mp4') if flip else ('silent_measured.mp4','silent_ease_control.mp4')
shutil.copy(os.path.join(R,pair[0]),os.path.join(R,'silent_A.mp4')); shutil.copy(os.path.join(R,pair[1]),os.path.join(R,'silent_B.mp4'))
SEAL=os.path.join(SRC,'sealed'); os.makedirs(SEAL,exist_ok=True)
key=json.dumps({'A':pair[0],'B':pair[1],'salt':os.urandom(8).hex()}); open(os.path.join(SEAL,'ab_key.json'),'w').write(key)
json.dump({'sha256_of_key':hashlib.sha256(key.encode()).hexdigest(),'key_location':'sources/c3-slide/sealed/ab_key.json (git-ignored; open only after judging)','question':'In which of silent_A / silent_B does the boy push the green piece, and in which does it move by itself?'},open(os.path.join(R,'ab_seal.json'),'w'),indent=1)
if os.path.exists(os.path.join(R,'ab_key.json')): os.remove(os.path.join(R,'ab_key.json'))
# sound: nobody here can listen. What can be measured: does the sync track get louder when the panel moves faster?
import wave
boy_a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',BOY,'-f','f32le','-ac','1','-ar','48000','-'],stdout=subprocess.PIPE,check=True).stdout,np.float32)
env=np.array([np.sqrt((boy_a[int(f/29.97*48000):int((f+1)/29.97*48000)]**2).mean()) for f in range(40,147)])
spd=np.abs(np.diff(np.array([f['travel_src_px'] for f in S['frames']])[39:147]))
P['sound']={'evidence':'measured (levels only); content UNKNOWN: not listened to by anyone in this cell',
  'sync_rms_vs_panel_speed_pearson_r_f40_146':float(np.corrcoef(env,spd)[0,1]),'sync_rms_rest_f40_55':float(env[:16].mean()),'sync_rms_slide_f56_139':float(env[16:100].mean()),
  'film':json.load(open(os.path.join(R,'audio_film.json')))}
os.remove(os.path.join(R,'silent_ease_control.mp4')); os.remove(os.path.join(R,'silent_measured.mp4'))
json.dump(P,open(os.path.join(R,'proofs.json'),'w'),indent=1); print(json.dumps(P,indent=1))
