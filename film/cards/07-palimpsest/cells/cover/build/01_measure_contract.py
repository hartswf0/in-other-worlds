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
SC=(s*q*ph_+12)/(STOCK_Y[1]-STOCK_Y[0]); CROP=[STOCK_X0,STOCK_Y[0],STOCK_X0+int(np.ceil((s*pw+12)/SC)),STOCK_Y[1]]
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
 stock=dict(id='loc:2002724864/ppmsca.02577 (master tif 02577u.tif)',file_sha256=sha_file(STOCK),
   crop_xyxy=CROP,crop_what='ONE continuous cut from the plain bottom margin of the sheet (below the watermark frame, above the white backing board). No piecing, no tiling, no repeat. The watermarked calendar carries numerals and words and is not used (no type on screen)',
   piecing='none: single cut',scale_scan_to_sheet=SC,scale_rule='crop height 128 scan px is enlarged (Lanczos) to the final pool bbox height + 12 sheet px; crop width follows from the final pool bbox width + 12',
   sheet_anchor='cut centred on the cup-2 centre',ink_rgb=list(OCHRE),ink_rule='printed colour = ink x (scan luminance / mean crop luminance), gain 1, clipped'),
 line_px_sheet=9, paper=list(PAPER), black=list(BLACK))
A=np.array(contract['affine_source_to_sheet'])
# decide close-shot positions from the geometry, not by eye
fin=np.array(polys[LAST],np.float64); finS=np.c_[fin,np.ones(len(fin))]@A.T
d=np.array([cv2.pointPolygonTest(finS.astype(np.float32).reshape(-1,1,2),(float(x),float(y)),True) for x,y in ring])
contract['ring_point_deepest_under_final_pool']=dict(pt=ring[d.argmax()].tolist(),depth=float(d.max()))
contract['ring_point_farthest_outside_final_pool']=dict(pt=ring[d.argmin()].tolist(),dist=float(-d.min()))
contract['ring_points_outside_final_pool']=int((d<0).sum()); contract['ring_points_total']=len(d)
impS=A@np.array([imp[0],imp[1],1.0]); topS=float(impS[1]-s*imp[1])
pb=contract['ring_point_deepest_under_final_pool']['pt']; pc_=contract['ring_point_farthest_outside_final_pool']['pt']
WB=float(max(400,abs(impS[0]-pb[0])+110)); WC=float(max(400,abs(impS[0]-pc_[0])+110))
contract['shot_windows']=dict(rule='every window has its top edge on the top edge of the 1942 frame as placed on the sheet (the cut-outs end there). A, A2: medium, 640 wide, centred in x on ring 1. B: its near edge 40 sheet px beyond the ring point deepest under the final pool, wide enough to hold the stream. C: the same from the ring point farthest outside the final pool. D: 540 wide, centred in x on ring 1 (whole ring, final state).',
  A=[float(rc[0]-320),topS,640.],B=[float(pb[0]-40) if pb[0]<impS[0] else float(pb[0]+40-WB),topS,WB],C=[float(pc_[0]+40-WC) if pc_[0]>impS[0] else float(pc_[0]-40),topS,WC],D=[float(rc[0]-270),topS,540.])
json.dump(contract,open(os.path.join(B,'contract.json'),'w'),indent=1)
h=sha_file(os.path.join(B,'contract.json')); open(os.path.join(B,'contract.sha256'),'w').write(h+'\n')
log('freeze_contract',[{'id':'strata_lift','sha256':sha_file(os.path.join(CARD,'cells','lift','state','strata.json'))},{'id':'miss_state(state/miss.json, cell put-back measurement)','sha256':sha_file(os.path.join(CARD,'state','miss.json'))},{'id':f'polygon_{LAST:04d}','sha256':stats[LAST]['polygon_sha256']}],[{'id':'contract','sha256':h}])
print(json.dumps({k:contract[k] for k in ('s','q','miss_length_sheet','rotation_deg','cup2_centre_sheet','impact_point_source','ring1_bbox_wh','final_pool_bbox_source','ring_point_deepest_under_final_pool','ring_point_farthest_outside_final_pool','ring_points_outside_final_pool','ring_points_total')},indent=1))
# ---- cut-outs: hand, beaker, stream (difference from a bare-disc plate, refined by GrabCut) ----
plate=np.zeros((240,320),np.uint8)
for k in range(0,196,2): plate=np.maximum(plate,cv2.GaussianBlur(gray(k),(5,5),0))
cv2.imwrite(os.path.join(SRC,'plate_max.png'),plate)
log('bare_disc_plate',[{'id':'src_frames_0-195_step2','sha256':sha(''.join(sha_file(src_path(k)) for k in range(0,196,2)).encode())}],[{'id':'plate_max','sha256':sha_arr(plate)}],rule='per-pixel maximum of blurred frames')
iy=int(round(imp[1])); meta={}; CUT_X0=146   # beaker, stream and hand all lie right of this source column; left of it the plate differs only by a changing sheen
END_REF=245; ref_end=cv2.GaussianBlur(gray(END_REF),(5,5),0)      # the full pool with nothing over it: reference for the withdrawal frames
CUT_LAST=232
def stream_run(row):
    cx=int(round(imp[0])); runs=[]; x=STREAM_X[0]
    while x<STREAM_X[1]:
        if row[x]:
            a=x
            while x<STREAM_X[1] and row[x]: x+=1
            runs.append((a,x-1))
        else: x+=1
    return min(runs,key=lambda r:abs((r[0]+r[1])/2-cx)) if runs else None
for k in range(0,CUT_LAST+1):
    bgr=cv2.imread(src_path(k)); raw=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY); g=cv2.GaussianBlur(raw,(5,5),0)
    if k<=LAST:
        pm=pool_matte(k) if FIRST<=k else np.zeros((240,320),np.uint8)
        diff=(plate.astype(int)-g>24).astype(np.uint8)
        ptop=int(np.nonzero(pm)[0].min()) if pm.sum() else iy+6
        lim=min(ptop,iy+6)
        cand=diff.copy(); cand[pm>0]=0; cand[iy+10:,:]=0; cand[:, :CUT_X0-26]=0; cand[:lim, :CUT_X0]=0; cand[:, -8:]=0
        run=stream_run(cand[max(lim-10,0)])
        if run: cand[max(lim-6,0):,:max(run[0]-3,0)]=0; cand[max(lim-6,0):,run[1]+4:]=0      # below the pool top only the stream's own columns: closes the gap between the stream foot and the matte
        else: cand[max(lim-6,0):,:]=0
        n,lab,st,_=cv2.connectedComponentsWithStats(cand,8); keep=np.zeros_like(cand)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if a>=12 and (y<=2 or (x+w>STREAM_X[0] and x<STREAM_X[1] and h>=6)): keep[lab==i]=1
        if keep.sum()>300 and k<70:
            gc=np.full((240,320),cv2.GC_BGD,np.uint8); band=cv2.dilate(keep,np.ones((9,9),np.uint8)); gc[band>0]=cv2.GC_PR_BGD; gc[keep>0]=cv2.GC_PR_FGD
            gc[cv2.erode(keep,np.ones((5,5),np.uint8))>0]=cv2.GC_FGD; gc[iy+10:,:]=cv2.GC_BGD; gc[(pm>0)]=cv2.GC_BGD
            try:
                cv2.grabCut(bgr,gc,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK)
                keep=((gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)).astype(np.uint8)
            except cv2.error: pass
        # the stream where it runs in front of the pool: its own lit pixels (brighter than the lacquer behind it), not a band
        if ptop<iy and run:
            a,b=run; a-=2; b+=2
            hl=np.zeros_like(keep); hl[ptop-1:iy+2,a:b+1]=(raw[ptop-1:iy+2,a:b+1]>HL).astype(np.uint8)   # down to the top of the centre pin, where the stream lands
            hl=cv2.morphologyEx(hl,cv2.MORPH_CLOSE,np.ones((5,2),np.uint8))
            keep[ptop-1:iy+9,:]=0; keep|=hl
        method='plate difference 24'+(' + grabCut x2' if k<70 else '')+'; stream over pool = source pixels brighter than %d'%HL
    else:
        d=(np.abs(g.astype(int)-ref_end.astype(int))>18).astype(np.uint8); d[:, :6]=0; d[:, -6:]=0
        n,lab,st,_=cv2.connectedComponentsWithStats(d,8); keep=np.zeros_like(d)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if a>=10 and y<=2: keep[lab==i]=1                         # what hangs from the top edge: beaker, fingers, the thinning stream
        keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))   # drops the thin arc where the pool edge itself has moved since the reference frame
        n,lab,st,_=cv2.connectedComponentsWithStats(keep,8); keep=np.zeros_like(d)
        for i in range(1,n):
            if st[i][1]<=2 and st[i][4]>=40: keep[lab==i]=1
        thin=(np.abs(raw.astype(int)-gray(END_REF).astype(int))>22).astype(np.uint8); thin[iy+6:,:]=0; thin[:, :STREAM_X[0]]=0; thin[:, STREAM_X[1]:]=0
        n,lab,st,_=cv2.connectedComponentsWithStats(thin,8)
        for i in range(1,n):
            x,y,w,h,a=st[i]
            if h>=8 and w<=10: keep[lab==i]=1                           # the thread of lacquer
        keep=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
        method='difference 18 from the bare full pool (source frame %d), components hanging from the top edge + thread'%END_REF
    al=(keep*255).astype(np.uint8)
    if al.max()==0: meta[k]=dict(empty=True); continue
    bgr=bgr*(al>0)[...,None].astype(np.uint8); rgba=np.dstack([bgr,al]); p=os.path.join(L,f'pour_{k:04d}.png'); cv2.imwrite(p,rgba)
    meta[k]=dict(px=int(keep.sum()),sha256=sha_file(p))
    used=[{'id':f'src_frame_{k:04d}','sha256':sha_file(src_path(k))}]+([{'id':'plate_max','sha256':sha_arr(plate)}] if k<=LAST else [{'id':f'src_frame_{END_REF:04d}','sha256':sha_file(src_path(END_REF))}])
    log('cutout',used,[{'id':f'cutout_{k:04d}','sha256':meta[k]['sha256']}],method=method)
json.dump(meta,open(os.path.join(B,'cutouts.json'),'w'))
