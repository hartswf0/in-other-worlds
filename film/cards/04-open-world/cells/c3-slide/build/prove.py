"""Run every proof of cell c3-slide and write records/proofs.json. Re-renders the variants it needs (no tracking is run here)."""
import cv2,numpy as np,json,os,subprocess,sys,hashlib,glob,shutil
from common import *
import palace, openwork, wall as W
R=os.path.join(CELL,'records'); os.makedirs(R,exist_ok=True)
def render(*a): subprocess.check_call([sys.executable,os.path.join(HERE,'render.py')]+list(a))
S=json.load(open(os.path.join(CELL,'streams','push1.json')))
# variants: A/B silent wide runs (measured, authored ease) and a 20-frame trim made by editing the stream only
render('--edl','wide','--silent','--name','wide_measured','--out',os.path.join(R,'silent_measured.mp4'))
render('--edl','wide','--silent','--name','wide_ease','--mode','ease','--out',os.path.join(R,'silent_ease_control.mp4'))
T=dict(S); T['id']='push1_trim20'; T['frames']=[f for f in S['frames'] if not (106<=f['src_frame']<=125)]; T['edit']='frames 106-125 deleted by hand-editing the stream'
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
        op=np.zeros((960,960),bool); op[:872,int(np.ceil(fr['J']))+2:max(int(e)-2,0)]=True; op&=~cv2.dilate(a.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)
        nonpaper=float((np.abs(im[op]-PAPER).sum(1)>40).mean()) if op.sum() else 0.0
        out.append({'src_frame':fr['src_frame'],'travel':fr['travel_src_px'],'width_px':width,'hand_to_edge_px':d_edge,'hand_on_panel':on_panel,'hand_in_front_frac':front,'opening_nonpaper_frac':nonpaper,'config':fr['config']})
    return out
M=measure('wide_measured'); C=measure('wide_ease')
json.dump({'measured':M,'ease_control':C},open(os.path.join(R,'per_frame.json'),'w'))
K=3.4
slide=[m for m in M if 56<=m['src_frame']<=112]; grip=[m for m in M if m['src_frame']>=88]
de=[m['hand_to_edge_px'] for m in slide if m['hand_to_edge_px'] is not None]
P['B11_hand_edge']={'evidence':'measured','rule':'trailing edge of the paper panel within 6 screen px of the hand matte',
  'slide_frames_56_112':{'n':len(slide),'within_6px':int(sum(1 for d in de if d<=6)),'max_px':max(de),'frames_over_6px':[m['src_frame'] for m in slide if (m['hand_to_edge_px'] or 0)>6]},
  'grip_frames_88_125':{'n':len(grip),'within_6px':int(sum(1 for m in grip if m['hand_to_edge_px'] is not None and m['hand_to_edge_px']<=6)),'max_px':max(m['hand_to_edge_px'] for m in grip if m['hand_to_edge_px'] is not None)},
  'hand_touching_panel_all_slide_frames':bool(all(m['hand_on_panel'] for m in slide)),
  'control_ease_grip_frames':{'max_px':max(c['hand_to_edge_px'] for c in C if c['src_frame']>=88 and c['hand_to_edge_px'] is not None),'frames_over_6px':int(sum(1 for c in C if 56<=c['src_frame']<=112 and (c['hand_to_edge_px'] or 0)>6))}}
fr=[m['hand_in_front_frac'] for m in M if m['hand_in_front_frac'] is not None]
P['B11_identity']={'evidence':'measured','hands_over_panel_frames':len(fr),'min_fraction_of_hand_pixels_not_green':min(fr),
  'note':'hand matte is composited last on every frame; where it overlaps the panel span the pixel is his, not green'}
a=frames('wide_measured'); b=frames('wide_trim20')
same=all(hashlib.sha1(open(x,'rb').read()).hexdigest()==hashlib.sha1(open(y,'rb').read()).hexdigest() for x,y in zip(a,b))
P['B11_trim']={'evidence':'structurally verified','frames_before':len(a),'frames_after':len(b),'removed':len(a)-len(b),'kept_frames_identical':bool(same),'tracking_rerun':False,'how':'streams/push1_trim20.json = push1.json minus 20 frame records; render.py reads only the stream'}
P['B11_matte_audit']={'evidence':'perceptually judged','result':'FAIL in part','note':'outside the boy matte every pixel comes from the hand-made layers (structural). Inside the traced line some room survives: slivers of wall beside the trunk and between the legs on several frames, a patch of floor at the shoes in frames 52-70. Not zero.'}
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
P['S203']={'evidence':'structurally verified','frames_checked':len(cfgs),'configs_seen':sorted(set(cfgs)),'all_permitted':bool(set(cfgs)<=palace.PERMITTED),
  'forbidden_tests':tests,'enumerated':len(en),'permitted':int(sum(e['permitted'] for e in en)),'permitted_names':sorted({e['name'] for e in en if e['permitted']}),
  'max_travel_fraction_in_film':max(f['travel_src_px'] for f in run('film'))/S['track_stop_travel_src_px']}
json.dump({'modules':palace.MODULES,'connections':palace.CONNECTIONS,'constraints':palace.CONSTRAINTS,'request':{'knock':True,'vote_passed':True,'source':'handed over from cells c1 and c2'},'configurations':en},open(os.path.join(R,'palace.json'),'w'),indent=0)
# S099
tm=np.array([m['travel'] for m in M]); wm=np.array([m['width_px'] for m in M],float); wc=np.array([c['width_px'] for c in C],float)
r=float(np.corrcoef(tm,wm)[0,1]); k=float((tm*wm).sum()/(tm*tm).sum())
P['S099']={'evidence':'measured','opening_width_vs_travel':{'pearson_r':r,'fitted_constant_px_per_src_px':k,'K_authored':K,'max_abs_residual_px':float(np.abs(wm-k*tm).max())},
  'control_vs_measured':{'rms_width_difference_px':float(np.sqrt(((wm-wc)**2).mean())),'max_width_difference_px':float(np.abs(wm-wc).max()),'frame_of_max':int(M[int(np.argmax(np.abs(wm-wc)))]['src_frame']),
     'control_has_rebound':bool((np.diff(wc)<-1).any()),'measured_has_rebound':bool((np.diff(wm)<-1).any())},
  'opening_nonpaper_frac_max':max(m['opening_nonpaper_frac'] for m in M),'final_opening_width_px':float(wm[-1]),'final_opening_fraction_of_frame_width':float(wm[-1]/960),
  'model_invention':openwork.MODEL_INVENTION,'blind_pair':'records/silent_A.mp4 and records/silent_B.mp4; key in records/ab_key.json (for the separate critic; not judged by the maker)'}
json.dump({'invariants':openwork.INVARIANTS,'open_parameters':openwork.OPEN_PARAMETERS,'participant':openwork.PARTICIPANT,'model_invention':openwork.MODEL_INVENTION,
  'realizations':[{'id':'R-film','file':'clip.mp4','travel':'participant'},{'id':'R-measured-wide','file':'records/silent_measured.mp4','travel':'participant'},{'id':'R-ease-control','file':'records/silent_ease_control.mp4','travel':'authored smoothstep f56-f112 (control, not in the film)'},{'id':'R-trim20','file':'records/trim20.mp4','travel':'participant, 20 frames cut'}],
  'critical_judgment':'pending: a fresh critic compares silent_A and silent_B'},open(os.path.join(R,'openwork.json'),'w'),indent=1)
shutil.copy(os.path.join(R,'silent_ease_control.mp4'),os.path.join(R,'silent_A.mp4')); shutil.copy(os.path.join(R,'silent_measured.mp4'),os.path.join(R,'silent_B.mp4'))
json.dump({'A':'authored ease curve (control)','B':'measured travel of the real wall (the film)'},open(os.path.join(R,'ab_key.json'),'w'))
os.remove(os.path.join(R,'silent_ease_control.mp4')); os.remove(os.path.join(R,'silent_measured.mp4'))
json.dump(P,open(os.path.join(R,'proofs.json'),'w'),indent=1); print(json.dumps(P,indent=1))
