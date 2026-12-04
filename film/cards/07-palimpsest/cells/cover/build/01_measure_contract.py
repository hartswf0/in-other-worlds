"""Sample + encode every pool frame; fix the stage contract BEFORE any frame is rendered; cut the beaker/hand/stream.
Writes build/polygons.json, build/contract.json (+ its sha256), layers/*.png, and tool events to build/events.jsonl."""
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))) if False else None
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
if os.path.exists(EVENTS): os.remove(EVENTS)
B=os.path.join(CELL,'build'); L=os.path.join(CELL,'layers'); os.makedirs(L,exist_ok=True)
# ---- sample + encode ----
FIRST=None; polys={}; stats={}
for k in range(0,200):
    m=pool_matte(k)
    if m.sum()==0: continue
    ys,xs=np.nonzero(m)
    if xs.min()<=7 or xs.max()>=312: break            # pool leaves the 1942 frame: no further frame is a whole pool
    if FIRST is None: FIRST=k
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)
    p=cv2.approxPolyDP(c,0.6,True)[:,0,:]
    polys[k]=p.tolist()
    stats[k]=dict(area=int(m.sum()),bbox=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],raw_pts=len(c),vertices=len(p))
    fh=sha_file(src_path(k)); mh=sha_arr(m); ph=sha(json.dumps(polys[k]).encode())
    stats[k].update(frame_sha256=fh,matte_sha256=mh,polygon_sha256=ph)
    log('sample_threshold_contour',[{'id':f'src_frame_{k:04d}','sha256':fh}],[{'id':f'matte_{k:04d}','sha256':mh}],thresh=THRESH,shadow_thresh=SHADOW_T,open_w=OPEN_W,blur='gauss5')
    log('encode_polygon',[{'id':f'matte_{k:04d}','sha256':mh}],[{'id':f'polygon_{k:04d}','sha256':ph}],approx_eps=0.6,vertices=len(p))
LAST=max(polys)
json.dump(dict(coords='source px of clip b3ef2f32 (320x240), 0-based frame index',first=FIRST,last=LAST,polygons={str(k):v for k,v in polys.items()},stats={str(k):v for k,v in stats.items()}),open(os.path.join(B,'polygons.json'),'w'))
print('pool frames',FIRST,LAST,len(polys))
# ---- stage contract (no rendering has happened yet) ----
strata=json.load(open(os.path.join(CARD,'cells','lift','state','strata.json')))
ctx={c['id']:c for c in strata['contexts']}
ring=np.array(ctx['C3_ring1']['contour_sheet'],np.float64)
rc=np.array(ctx['C2_cup1_at_rest']['foot_centre_sheet'],np.float64); halfw=ctx['C2_cup1_at_rest']['foot_half_width_sheet']
S_lift=strata['sheet']['source_to_sheet']['scale']
miss=json.load(open(os.path.join(CARD,'state','miss.json')))
mv=np.array(miss['miss_vector_source_px'])*S_lift            # sheet px, length unaltered
mlen=float(np.hypot(*mv))
card_dir=-np.array([31.,8.])/np.hypot(31,8)                   # disc relative to ring B on the card
rot=float(np.degrees(np.arctan2(card_dir[1],card_dir[0])-np.arctan2(mv[1],mv[0])))
cup2=rc+card_dir*mlen
rw=float(ring[:,0].max()-ring[:,0].min()); rh=float(ring[:,1].max()-ring[:,1].min())
x0,y0,x1,y1=stats[LAST]['bbox']; pw=x1-x0+1; ph_=y1-y0+1
s=2*halfw/pw; q=(rh/rw)/(ph_/pw)
pc=[(x0+x1)/2,(y0+y1)/2]
# impact point: where the stream lands = top of the spindle, measured on the bare disc (frame 2): darkest small blob near centre
g=cv2.GaussianBlur(gray(2),(3,3),0); roi=g[70:125,130:190]; yy,xx=np.nonzero(roi<90)
imp=[float(130+xx.mean()),float(70+yy.min())]
contract=dict(
 frozen='written by 01_measure_contract.py before 02_render.py runs; 02 refuses to run if the sha256 does not match',
 pool_source_frames=[FIRST,LAST],
 final_matte_frame=LAST, final_rule='last source frame in which the pool matte does not touch the 1942 frame border (x<=7 or x>=312)',
 scale_rule='final pool bounding-box width = 2 x cup-1 foot half-width (ring B radius) from cells/lift/state/strata.json',
 squash_rule='one affine: y scaled so the final pool bbox height/width equals ring 1 bbox height/width (shared squash)',
 centre_rule='centre of the final pool bounding box placed on the cup-2 foot centre = ring-1 centre + miss vector (state/miss.json), length unaltered, direction rotated once to the card direction',
 ring1_centre_sheet=rc.tolist(), ring1_bbox_wh=[rw,rh],
 miss_vector_sheet_measured=mv.tolist(), miss_length_sheet=mlen, rotation_deg=rot, cup2_centre_sheet=cup2.tolist(),
 final_pool_bbox_source=[x0,y0,x1,y1], pool_centre_source=pc,
 s=s, q=q, affine_source_to_sheet=[[s,0,cup2[0]-s*pc[0]],[0,s*q,cup2[1]-s*q*pc[1]]],
 impact_point_source=imp,
 cutout_rule='hand, beaker and stream are upright objects: uniform scale s, no squash, anchored so the impact point lands on the affine image of the impact point',
 stock=dict(id='loc:2002724864/ppmsca.02577',file_sha256=sha_file(STOCK),
   crop_xyxy=[986,70,1008,730],crop_what='the plain right-hand margin of the sheet, outside the watermark border; the watermarked calendar carries numerals and words and is not used (no type on screen)',
   piecing='the 22 px margin strip is laid side by side 30 times, strip i starting at scan row 70+(i*97 mod 330), 330 rows long: a 660x330 pieced sheet with a seam every 22 px',
   sheet_anchor='pieced sheet centred on the cup-2 centre, 1 scan px = 1 sheet px',ink_rgb=list(OCHRE),ink_rule='printed colour = ink x (scan luminance / mean strip luminance), gain 1, clipped'),
 line_px_sheet=9, paper=list(PAPER), black=list(BLACK))
A=np.array(contract['affine_source_to_sheet'])
# decide close-shot positions from the geometry, not by eye
fin=np.array(polys[LAST],np.float64); finS=np.c_[fin,np.ones(len(fin))]@A.T
d=np.array([cv2.pointPolygonTest(finS.astype(np.float32).reshape(-1,1,2),(float(x),float(y)),True) for x,y in ring])
contract['ring_point_deepest_under_final_pool']=dict(pt=ring[d.argmax()].tolist(),depth=float(d.max()))
contract['ring_point_farthest_outside_final_pool']=dict(pt=ring[d.argmin()].tolist(),dist=float(-d.min()))
contract['ring_points_outside_final_pool']=int((d<0).sum()); contract['ring_points_total']=len(d)
json.dump(contract,open(os.path.join(B,'contract.json'),'w'),indent=1)
h=sha_file(os.path.join(B,'contract.json')); open(os.path.join(B,'contract.sha256'),'w').write(h+'\n')
log('freeze_contract',[{'id':'strata_lift','sha256':sha_file(os.path.join(CARD,'cells','lift','state','strata.json'))},{'id':'miss_state','sha256':sha_file(os.path.join(CARD,'state','miss.json'))},{'id':f'polygon_{LAST:04d}','sha256':stats[LAST]['polygon_sha256']}],[{'id':'contract','sha256':h}])
print(json.dumps({k:contract[k] for k in ('s','q','miss_length_sheet','rotation_deg','cup2_centre_sheet','impact_point_source','ring1_bbox_wh','final_pool_bbox_source','ring_point_deepest_under_final_pool','ring_point_farthest_outside_final_pool','ring_points_outside_final_pool','ring_points_total')},indent=1))
# ---- cut-outs: hand, beaker, stream (difference from a bare-disc plate, refined by GrabCut) ----
plate=np.zeros((240,320),np.uint8)
for k in range(0,196,2): plate=np.maximum(plate,cv2.GaussianBlur(gray(k),(5,5),0))
cv2.imwrite(os.path.join(SRC,'plate_max.png'),plate)
log('bare_disc_plate',[{'id':'src_frames_0-195_step2','sha256':sha(''.join(sha_file(src_path(k)) for k in range(0,196,2)).encode())}],[{'id':'plate_max','sha256':sha_arr(plate)}],rule='per-pixel maximum of blurred frames')
iy=int(round(imp[1])); meta={}; CUT_X0=146   # beaker, stream and hand all lie right of this source column; left of it the plate differs only by a changing sheen
for k in range(0,193):
    bgr=cv2.imread(src_path(k)); g=cv2.GaussianBlur(cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY),(5,5),0)
    pm=pool_matte(k) if FIRST<=k else np.zeros((240,320),np.uint8)
    if k>LAST: pm=pool_matte(LAST)
    diff=(plate.astype(int)-g>24).astype(np.uint8)
    ptop=int(np.nonzero(pm)[0].min()) if pm.sum() else iy+6
    lim=min(ptop,iy+6)
    cand=diff.copy(); cand[lim:,:]=0; cand[:, :CUT_X0]=0; cand[:, -8:]=0
    # keep only what hangs from the top edge or lies in the stream columns
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8); keep=np.zeros_like(cand)
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a>=12 and (y<=2 or (x+w>STREAM_X[0] and x<STREAM_X[1] and h>=6)): keep[lab==i]=1
    if keep.sum()>300 and k<70:
        gc=np.full((240,320),cv2.GC_BGD,np.uint8); band=cv2.dilate(keep,np.ones((9,9),np.uint8)); gc[band>0]=cv2.GC_PR_BGD; gc[keep>0]=cv2.GC_PR_FGD
        gc[cv2.erode(keep,np.ones((5,5),np.uint8))>0]=cv2.GC_FGD; gc[lim:,:]=cv2.GC_BGD
        try:
            cv2.grabCut(bgr,gc,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK)
            keep=((gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)).astype(np.uint8)
        except cv2.error: pass
    # stream where it runs in front of the pool: a band as wide as the stream is just above the pool, down to the impact point
    if ptop<iy:
        row=keep[max(ptop-7,0)]; cx=int(round(imp[0])); runs=[]; x=STREAM_X[0]
        while x<STREAM_X[1]:
            if row[x]:
                a=x
                while x<STREAM_X[1] and row[x]: x+=1
                runs.append((a,x-1))
            else: x+=1
        if runs:
            a,b=min(runs,key=lambda r:abs((r[0]+r[1])/2-cx))
            if b-a>15: m_=(a+b)//2; a,b=m_-7,m_+8
            keep[max(ptop-6,0):,:a]=0; keep[max(ptop-6,0):,b+1:]=0
            keep[ptop:iy+9,a:b+1]=1
        else: keep[max(ptop-6,0):,:]=0
    al=cv2.GaussianBlur((keep*255).astype(np.uint8),(3,3),0)
    if al.max()==0: meta[k]=dict(empty=True); continue
    bgr=bgr*(al>0)[...,None].astype(np.uint8); rgba=np.dstack([bgr,al]); p=os.path.join(L,f'pour_{k:04d}.png'); cv2.imwrite(p,rgba)
    meta[k]=dict(px=int(keep.sum()),sha256=sha_file(p))
    log('cutout_diff_grabcut',[{'id':f'src_frame_{k:04d}','sha256':sha_file(src_path(k))},{'id':'plate_max','sha256':sha_arr(plate)}],[{'id':f'cutout_{k:04d}','sha256':meta[k]['sha256']}],diff_level=24,grabcut_iters=2 if k<70 else 0)
json.dump(meta,open(os.path.join(B,'cutouts.json'),'w'))
