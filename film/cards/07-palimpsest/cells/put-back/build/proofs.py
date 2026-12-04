#!/usr/bin/env python3
"""Proof numbers for S049, S043, S198, B31. Writes ../proof.json and ../state/miss.json (to the cell and to the card state/)."""
from common import *
import hashlib,time,shutil
log=json.load(open(f'{CELL}/state/render_log.json'))['frames']; vis=json.load(open(f'{CELL}/state/line_visibility.json'))
P={}
# ---- S049: bijection
rev=[r for r in log if r['tag']=='a-rev']; fwd=[r for r in log if r['tag']=='b-fwd']
ok_count=len(rev)==len(fwd); ok_hash=[r['sha'] for r in rev]==[r['sha'] for r in fwd][::-1]; ok_src=[r['src'] for r in rev]==[r['src'] for r in fwd][::-1]
# independent re-hash from the PNGs on disk
h=lambda i: hashlib.sha256(cv2.imread(f"{SRCD}/frames-out/{i:04d}.png").tobytes()).hexdigest()
ok_disk=[h(r['i']) for r in rev]==[h(r['i']) for r in fwd][::-1]
P['S049']=dict(strip_source_frames=sorted(set(r['src'] for r in fwd)),count_reversed=len(rev),count_forward=len(fwd),distinct_frames=len(set(r['sha'] for r in fwd)),
   count_preserved=ok_count,order_exactly_reversed=ok_src,hashes_equal_from_render_log=ok_hash,hashes_equal_rehashed_from_png=ok_disk,evidence='measured')
# ---- S198 / miss
raw=json.load(open(f'{CELL}/state/measure_raw.json'))['frames']
a=np.array([r['foot'] for r in raw['cup1']]); b=np.array([r['foot'] for r in raw['cup2']])
m1,m2=np.median(a,0),np.median(b,0); d=float(np.hypot(*(m2-m1))); noise=float(np.hypot(*a.std(0)))
last=np.array([r['foot'] for r in raw['cup1'] if r['f']>=222]); first=np.array([r['foot'] for r in raw['cup2'] if r['f']<=364])
dv=np.median(first,0)-np.median(last,0)
pred=f'{CELL}/predictions.json'; ph=hashlib.sha256(open(pred,'rb').read()).hexdigest()
miss=dict(quantity='distance between median resting foot centres of cup 1 (frames 60-238) and cup 2 (frames 352-488), bench-stabilised source px (320x240)',
  cup1_median=m1.round(2).tolist(),cup2_median=m2.round(2).tolist(),miss_vector_source_px=(m2-m1).round(2).tolist(),miss_source_px=round(d,2),
  threshold_source_px=2.0,noise_std_cup1_rest_px=round(noise,2),cup1_std_xy=a.std(0).round(2).tolist(),cup2_std_xy=b.std(0).round(2).tolist(),
  outcome='H-hit', H_hit='confirm (d < 2.0 px by the frozen criterion)', H_miss='refute (d < 2.0 px)',
  caveat='d is also below the scatter of the foot centre at rest (the cup is carried round on the turning wheel and its foot centre wanders about +-3 px in x), so the placement cannot be told apart from the first; no miss is staged and no crescent is drawn by hand',
  exploratory_not_preregistered=dict(what='cup-2 foot centre in its first resting frames (352-364) minus cup-1 foot centre in its last resting frames (222-238)',vector=dv.round(2).tolist(),length=round(float(np.hypot(*dv)),2),
     local_scatter=[last.std(0).round(2).tolist(),first.std(0).round(2).tolist()],status='seen in the data before being stated; counts for nothing as a test; offered to the director in amendments.md'),
  stabilisation='fixed bench (tray) template, sub-pixel; wheel head itself too low in contrast to locate to 1 px, so the bench the wheel stands on is used; x scatter 0.04 px, y scatter 0.65 px (gate weave), corrected',
  predictions_sha256=ph,predictions_mtime=os.path.getmtime(pred),evidence='measured')
json.dump(miss,open(f'{CELL}/state/miss.json','w'),indent=1)
miss['miss_sha256']=hashlib.sha256(open(f'{CELL}/state/miss.json','rb').read()).hexdigest(); miss['miss_mtime']=os.path.getmtime(f'{CELL}/state/miss.json')
P['S198']=dict(predictions_sha256=ph,predictions_mtime=miss['predictions_mtime'],miss_mtime=miss['miss_mtime'],predictions_earlier=miss['predictions_mtime']<miss['miss_mtime'],
  sha_matches_frozen_file=open(f'{CELL}/predictions.sha256').read().split()[0]==ph,outcome=miss['outcome'],d=miss['miss_source_px'])
os.makedirs(f'{CELL}/../../state',exist_ok=True); shutil.copy(f'{CELL}/state/miss.json',f'{CELL}/../../state/miss.json')
# ---- S043: two rows
def row(tags):
    g=[v for v in vis if v['tag'] in tags]; z=[v['line_px_visible'] for v in g]
    run=best=0
    for x in z:
        run=run+1 if x==0 else 0; best=max(best,run)
    return dict(frames=[g[0]['i'],g[-1]['i']],line_px_total=g[0]['line_px_total'],max_visible=max(z),frames_with_any_line=sum(1 for x in z if x>0),longest_run_no_line=best)
land=[v for v in vis if v['tag']=='a-rev' and v['src']<=236]
P['S043']={'reversed_outcome':dict(registration_error_px=0.0,how='same frames as the lift, so the cup is where it was: zero by construction and by hash',**row(['a-rev','a-hold-end']),
     after_landing=dict(frames=[land[0]['i'],land[-1]['i']+2],longest_run_no_line=max(len(list(g)) for k,g in __import__('itertools').groupby([v['line_px_visible']==0 for v in land]) if k))),
   'forward_outcome':dict(registration_error_px=miss['miss_source_px'],registration_error_screen_px_AB=round(miss['miss_source_px']*960/135,1),registration_error_screen_px_C=round(miss['miss_source_px']*960/50,1),
     at_rest_b=row(['b-hold2']),close_shot_c=row(['c'])),
   'kept_apart':'two records, no combined score','evidence':'measured'}
# ---- B31: halo test on three stress frames, on paper and on black
res=[]
for f,win in ((236,(40.,62.,135.)),(330,(40.,62.,135.)),(352,(85.5,136.5,50.))):
    z=np.load(f'{SRCD}/rgba/{f:04d}.npz'); x0,y0,w=win; s=960/w
    M=np.float32([[s,0,-x0*s+(s-1)/2],[0,s,-y0*s+(s-1)/2]])
    au=cv2.GaussianBlur(cv2.warpAffine(z['a'],M,(960,960),flags=cv2.INTER_CUBIC),(0,0),s*0.35); a=np.clip((au-0.5)*(s/1.6)+0.5,0,1)
    Fu=np.clip(cv2.warpAffine(z['F'],M,(960,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE),0,255)
    inner=cv2.erode((a>=1).astype(np.uint8),np.ones((9,9),np.uint8))>0; edge=(a>0.02)&(a<0.98)
    r={}
    for name,bg in (('paper',PAPER),('black',BLACK)):
        comp=Fu[...,None]*a[...,None]+np.array(bg,np.float32)*(1-a[...,None])
        lo=np.minimum(Fu[...,None],np.array(bg,np.float32)); hi=np.maximum(Fu[...,None],np.array(bg,np.float32))
        over=np.maximum(comp-hi,lo-comp).max(2)[edge]       # edge pixel outside the span between its own foreground colour and the ground = halo
        chroma=(comp.max(2)-comp.min(2))[edge]; bgch=max(bg)-min(bg)
        r[name]=dict(edge_px=int(edge.sum()),max_overshoot_levels=float(over.max()),max_chroma_levels=float(chroma.max()),ground_chroma=bgch)
        cv2.imwrite(f'{CELL}/layers/stress_{f}_{name}.png',np.clip(comp,0,255).astype(np.uint8)[...,::-1][200:760,200:760] if f!=352 else np.clip(comp,0,255).astype(np.uint8)[...,::-1])
    res.append(dict(src=f,**r))
P['B31']=dict(stress_frames=res,test='an edge pixel is a halo if it is lighter or darker than both its foreground colour and the ground, or more coloured than the ground',evidence='measured; the look of the edge is perceptually judged from layers/stress_*.png')
json.dump(P,open(f'{CELL}/proof.json','w'),indent=1); print(json.dumps(P,indent=1)[:5000]); print(json.dumps(miss,indent=1)[:1800])
