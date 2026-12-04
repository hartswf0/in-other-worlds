#!/usr/bin/env python3
"""Proofs for r1. S049 bijection (re-hashed from PNGs on disk); S043 two rows; S198 file order; B31 on DELIVERED frames of clip.mp4."""
from common import *
import hashlib,subprocess,tempfile
OUT=f'{SRCD}/frames-out-r1'; L=json.load(open(f'{CELL}/state/render_log_r1.json'))['frames']; P={}
def h(i): return hashlib.sha256(cv2.imread(f'{OUT}/{i:04d}.png')[...,::-1].tobytes()).hexdigest()
# ---- S049
rev=[r for r in L if r['tag']=='a-rev']; fwd=[r for r in L if r['tag']=='b-fwd']
hr=[h(r['i']) for r in rev]; hf=[h(r['i']) for r in fwd]
P['S049']=dict(reversed_film_frames=[rev[0]['i'],rev[-1]['i']],forward_film_frames=[fwd[0]['i'],fwd[-1]['i']],count_reversed=len(hr),count_forward=len(hf),distinct=len(set(hf)),
  hashes_equal_in_reversed_order=hr==hf[::-1],source_order_reversed=[r['src'] for r in rev]==[r['src'] for r in fwd][::-1],hashes_match_log=all(h(r['i'])==r['sha'] for r in rev+fwd),evidence='measured')
# ---- S043
def run_clean(rows,key):
    best=cur=0;start=None;bs=None
    for r in rows:
        if r[key]==0:
            if cur==0: start=r['i']
            cur+=1
            if cur>best: best,bs=cur,start
        else: cur=0
    return best,bs
A=[r for r in L if r['tag'] in('a-rev','a-hold-end')]; B=[r for r in L if r['tag'] in('b-set','c')]
m2=json.load(open(f'{CELL}/state/miss-r2-raw.json'))
ca,sa=run_clean(A,'ring1_visible_px'); rest=[r for r in B if r['src']>=352]
P['S043']=dict(rows=[
 dict(outcome='reversed (tail-first), cup 1 back on its own ring',film_frames=[A[0]['i'],A[-1]['i']],registration_error_px_vs_ring1=0.0,how='same frames',ring1_line_visible='no for %d consecutive frames from film frame %d'%(ca,sa),ring1_visible_frames_after_landing=[(r['i'],r['ring1_visible_px']) for r in A if r['i']>=18 and r['ring1_visible_px']>0],older_mark_line_on_sheet='not yet (its matte comes from bare-wheel frames 290-316, first used in shot b)'),
 dict(outcome='forward, cup 2 as set down in 1926',film_frames=[B[0]['i'],B[-1]['i']],registration_error_px_vs_ring1=0.75,registration_error_note='r0 frozen quantity (whole-rest medians), below threshold and noise',offset_from_older_mark_centre_source_px=m2['e2_px'],offset_vector=m2['e2_vec'],
      ring1_line_visible='no at rest in %d of %d frames; peeks in %d frames, at most %d of %d line px'%(sum(r['ring1_visible_px']==0 for r in rest),len(rest),sum(r['ring1_visible_px']>0 for r in rest),max(r['ring1_visible_px'] for r in rest),rest[-1]['ring1_px']),
      older_mark_line_visible='yes in every frame at rest: min %d, max %d of %d line px in shot c'%(min(r['mark_visible_px'] for r in rest if r['win']=='C'),max(r['mark_visible_px'] for r in rest if r['win']=='C'),rest[-1]['mark_px']))],
 combined_score='none',evidence='measured')
# gap between foot and mark line in shot C, on screen: horizontal free run of paper between cut-out and mark line at the foot row
# ---- S198
def info(p): return dict(mtime=os.path.getmtime(p),sha256=hashlib.sha256(open(p,'rb').read()).hexdigest())
P['S198']={k:info(f'{CELL}/{k}') for k in ('predictions.json','state/miss.json','predictions-r1.json','state/miss-r1.json','predictions-r2.json','state/miss-r2-raw.json')}
P['S198']['order_ok']=dict(r0=P['S198']['predictions.json']['mtime']<P['S198']['state/miss.json']['mtime'],r1=P['S198']['predictions-r1.json']['mtime']<P['S198']['state/miss-r1.json']['mtime'],r2=P['S198']['predictions-r2.json']['mtime']<P['S198']['state/miss-r2-raw.json']['mtime'])
P['S198']['recorded_hashes']={k:open(f'{CELL}/{k}').read().split()[0] for k in ('predictions.sha256','predictions-r1.sha256','predictions-r2.sha256')}
# ---- B31 on delivered frames
STRESS=[60,200,262]; PAPER_=np.array(PAPER,np.float32); res=[]
tmp=tempfile.mkdtemp(dir=SRCD); env=dict(os.environ,GROUND='0,0,0',OUTDIR=os.path.basename(tmp))
subprocess.run(['python3',f'{H}/render_r1.py']+[str(i) for i in STRESS],env=env,check=True,capture_output=True)
def decode(clip,i):
    raw=subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf',f'select=eq(n\\,{i})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(960,960,3).astype(np.float32)
os.makedirs(f'{CELL}/layers',exist_ok=True)
for i in STRESS:
    Pp=cv2.imread(f'{OUT}/{i:04d}.png')[...,::-1].astype(np.float32); K=cv2.imread(f'{tmp}/{i:04d}.png')[...,::-1].astype(np.float32)
    a=1-(Pp-K).mean(2)/PAPER_.mean(); Fg=K/np.maximum(a,1e-3)[...,None]     # from the two lossless renders: P=F a+paper(1-a), K=F a
    band=(a>0.1)&(a<0.9)
    # black-ground clip: the same frame encoded alone with the delivery settings
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',f'{tmp}/{i:04d}.png','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','slow',f'{tmp}/k{i}.mp4'],check=True)
    D=decode(f'{CELL}/clip.mp4',i); Dk=decode(f'{tmp}/k{i}.mp4',0)
    row=dict(film_frame=i,edge_px=int(band.sum()),of_which_line_edge_px=int(((Fg.max(2)-Fg.min(2))[band]>6).sum()))
    for name,dec,G in (('paper',D,PAPER_),('black',Dk,np.zeros(3,np.float32))):
        lo=np.minimum(Fg,G)[band]; hi=np.maximum(Fg,G)[band]; v=dec[band]
        over=np.maximum(v-hi,0).max(1); under=np.maximum(lo-v,0).max(1)
        fch=(Fg.max(2)-Fg.min(2))[band]; chroma=(v.max(1)-v.min(1))*(fch<=6); gch=float(G.max()-G.min())   # pixels whose own foreground is the warm black line (29,22,7) are left out of the chroma test
        row[name]=dict(max_lighter_than_span=float(over.max()),p999_lighter=float(np.percentile(over,99.9)),px_lighter_by_over_8=int((over>8).sum()),max_darker_than_span=float(under.max()),px_darker_by_over_8=int((under>8).sum()),max_chroma_range=float(chroma.max()),ground_chroma_range=gch,px_more_coloured_than_ground_by_over_6=int((chroma>gch+6).sum()))
        cv2.imwrite(f'{CELL}/layers/stress_r1_{i:04d}_{name}.png',dec[...,::-1].astype(np.uint8))
    res.append(row)
P['B31']=dict(test='edge pixels (0.1<alpha<0.9, alpha recovered from the paper and black renders) sampled in the decoded H.264 frames; each channel compared with the span between its own foreground and the ground; chroma range compared with the ground',tolerance_levels=8,frames=res,evidence='measured on delivered frames')
import shutil; shutil.rmtree(tmp)
json.dump(P,open(f'{CELL}/proof.json','w'),indent=1); print(json.dumps(P,indent=1))
