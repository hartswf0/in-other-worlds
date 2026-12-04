"""Proofs (numbers only; proof.md words them) and ledger.json. Reads the event log written by the other scripts; adds nothing to it."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
B=os.path.join(CELL,'build'); L=os.path.join(CELL,'layers'); FR=os.path.join(SRC,'frames-cover')
C=json.load(open(os.path.join(B,'contract.json'))); P=json.load(open(os.path.join(B,'polygons.json'))); TL=json.load(open(os.path.join(B,'timeline.json'))); RL=json.load(open(os.path.join(B,'render_log.json')))
A=np.array(C['affine_source_to_sheet']); LAST=C['final_matte_frame']
strata=json.load(open(os.path.join(CARD,'cells','lift','state','strata.json'))); ctx={c['id']:c for c in strata['contexts']}
ring=np.array(ctx['C3_ring1']['contour_sheet'])
out={}
# ---------- structural: last frame of the cell and the whole ring at sheet scale ----------
def masks(win,N=960):
    x0,y0,w=win; z=N/w
    S=lambda p:np.round(((np.asarray(p,np.float64)-[x0,y0])*z)*16).astype(np.int32)
    inside=np.zeros((N,N),np.uint8); cv2.fillPoly(inside,[S(ring)],255,shift=4)
    line=np.zeros((N,N),np.uint8); cv2.polylines(line,[S(ring)],True,255,int(round(C['line_px_sheet']*z))+4,cv2.LINE_8,shift=4)   # line + 2 px guard
    fin=np.array(P['polygons'][str(LAST)],np.float64); ps=np.c_[fin,np.ones(len(fin))]@A.T
    pool=np.zeros((N,N),np.uint8); cv2.fillPoly(pool,[S(ps)],255,shift=4)
    return inside>0,line>0,pool>0
def check(img,win):
    inside,line,pool=masks(win); im=cv2.cvtColor(img,cv2.COLOR_BGR2RGB).astype(int)
    paper=(np.abs(im-np.array(PAPER)).max(2)<=6); dark=(np.abs(im-np.array(BLACK)).max(2)<=40)
    cres=inside&~line&~cv2.dilate(pool.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)     # inside ring 1, off the line, outside the pool
    poolcore=cv2.erode(pool.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
    return dict(crescent_px=int(cres.sum()),crescent_paper_fraction=float(paper[cres].mean()) if cres.sum() else None,
                line_px_under_pool_visible=int((dark&poolcore).sum()),pool_px=int(poolcore.sum()),
                line_px_expected_under_pool=int((line&poolcore).sum()),visible_line_px_outside_pool=int((dark&~pool).sum()))
last=cv2.imread(os.path.join(FR,'0263.png')); out['last_frame_839']=check(last,TL[263]['win'])
out['shot_B_last_frame_715']=check(cv2.imread(os.path.join(FR,'0139.png')),TL[139]['win'])
out['first_frame_final_state_773']=check(cv2.imread(os.path.join(FR,'0197.png')),TL[197]['win'])
fin=np.array(P['polygons'][str(LAST)],np.float64); ps=(np.c_[fin,np.ones(len(fin))]@A.T).astype(np.float32).reshape(-1,1,2)
d=np.array([cv2.pointPolygonTest(ps,(float(x),float(y)),True) for x,y in ring])
seg=np.hypot(*np.diff(np.vstack([ring,ring[:1]]),axis=0).T); cov=d>0
out['ring_centreline']=dict(length_sheet_px=float(seg.sum()),covered_fraction=float(seg[cov].sum()/seg.sum()),max_reach_past_line=float(d.max()),max_shortfall=float(-d.min()))
# every frame: paper inside ring 1 where neither pool nor cut-out nor line is (B3)
worst=1.0
for t,r in zip(TL,RL):
    if t['f']%4 and t['f']!=263: continue
    img=cv2.imread(os.path.join(FR,f"{t['f']:04d}.png")); inside,line,_=masks(t['win'])
    im=cv2.cvtColor(img,cv2.COLOR_BGR2RGB).astype(int)
    nonpaper=(np.abs(im-np.array(PAPER)).max(2)>6)
    ochre_or_grey=nonpaper&~line
    # pixels that are neither paper nor line must be pool (ochre family) or cut-out (grey): classify by chroma
    chroma=im.max(2)-im.min(2); grey=ochre_or_grey&(chroma<22); och=ochre_or_grey&(chroma>=22)
    free=inside&~line&~cv2.dilate((grey|och).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
    if free.sum(): worst=min(worst,float((~nonpaper)[free].mean()))
out['paper_fraction_in_free_ring_interior_min_over_sampled_frames']=worst
# colours on screen
im=cv2.cvtColor(last,cv2.COLOR_BGR2RGB).reshape(-1,3).astype(int); ch=im.max(1)-im.min(1)
out['last_frame_pool_mean_rgb']=[float(v) for v in im[(ch>60)].mean(0)]
# ---------- S021: one printed frame traced end to end ----------
f=172; t=TL[f]; k=RL[f]['pool_src']; st=P['stats'][str(k)]
out['S021_trace']=dict(printed_frame=576+f,source_frame_index=k,source_frame_sha256=st['frame_sha256'],threshold=dict(level=THRESH,shadow_level=SHADOW_T,blur='gaussian 5x5',stream_sever_open_w=OPEN_W),
    matte_sha256=st['matte_sha256'],matte_area_px=st['area'],contour_points=st['raw_pts'],polygon_vertices=st['vertices'],polygon_sha256=st['polygon_sha256'],
    transform=dict(affine_source_to_sheet=C['affine_source_to_sheet'],window_sheet=t['win'],contract_sha256=open(os.path.join(B,'contract.sha256')).read().strip()),
    stock=dict(id=C['stock']['id'],file_sha256=C['stock']['file_sha256'],crop_xyxy=C['stock']['crop_xyxy'],ink_rgb=C['stock']['ink_rgb']),output_frame_sha256=RL[f]['sha256'],output_matches_file=sha_file(os.path.join(FR,f'{f:04d}.png'))==RL[f]['sha256'])
base=pool_matte(k); comp=[]
for th in (THRESH-12,THRESH-6,THRESH,THRESH+6,THRESH+12):
    m=pool_matte(k,th); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
    for eps in (0.3,0.6,1.2):
        p=cv2.approxPolyDP(c,eps,True); pm=np.zeros_like(m); cv2.fillPoly(pm,[p],1)
        comp.append(dict(threshold=th,eps=eps,area=int(m.sum()),iou_vs_baseline=float((m&base).sum()/(m|base).sum()),vertices=len(p),polygon_area_error_px=int(abs(int(pm.sum())-int(m.sum()))),
                         edge_shift_sheet_px=float(np.sqrt(m.sum()/np.pi)-np.sqrt(base.sum()/np.pi))*C['s']))
out['S021_variation_computation']=comp
# printing variation: same polygon, different stock piecing / ink -> edge identical, only interior values move
stock=cv2.imread(STOCK); x0,y0,x1,y1=C['stock']['crop_xyxy']; SCs=C['stock']['scale_scan_to_sheet']
def cutstock(dx,ink):
    crop=stock[y0:y1,x0+dx:x1+dx]; big=cv2.resize(crop,(int(round(crop.shape[1]*SCs)),int(round(crop.shape[0]*SCs))),interpolation=cv2.INTER_LANCZOS4); lum=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32)
    return np.clip((lum/lum.mean())[...,None]*np.array(ink[::-1],np.float32),0,255).astype(np.uint8)
b_=cutstock(0,OCHRE); hh,ww=b_.shape[:2]
poly=np.array(P['polygons'][str(k)],np.float64); psk=np.c_[poly,np.ones(len(poly))]@A.T; org=np.array(C['cup2_centre_sheet'])-[ww/2,hh/2]
mk=np.zeros((hh,ww),np.uint8); cv2.fillPoly(mk,[np.round((psk-org)*16).astype(np.int32)],255,shift=4)
def pr(dx,ink):
    o=np.full((hh,ww,3),PAPER[::-1],np.uint8); tx=cutstock(dx,ink); o[mk>0]=tx[mk>0]; return o
b0=pr(0,OCHRE); prn=[]
for name,dx,ink in (('baseline',0,OCHRE),('another cut of the same margin, 700 scan px to the right',700,OCHRE),('other ink (188,150,80)',0,(188,150,80))):
    o=pr(dx,ink); dd=np.abs(o.astype(int)-b0.astype(int)).max(2)
    prn.append(dict(variant=name,print_sha256=sha_arr(o),polygon_sha256=st['polygon_sha256'],px_changed_inside_cut=int((dd>0)[mk>0].sum()),px_changed_outside_cut=int((dd>0)[mk==0].sum()),mean_abs_diff_inside=float(dd[mk>0].mean()),mottle_std_levels=float(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY)[mk>0].std())))
# does any texture recur inside the cut? autocorrelation of the inked cut at lags >= 16 px (a tile would give a peak near 1)
gl=cv2.cvtColor(b_,cv2.COLOR_BGR2GRAY).astype(np.float32); gl-=cv2.GaussianBlur(gl,(0,0),12); F=np.fft.rfft2(gl); ac=np.fft.irfft2(F*np.conj(F),gl.shape); ac/=ac[0,0]; ac[:16,:16]=0; ac[-16:,:16]=0; ac=ac[:, :ww//2]
out['stock_repeat_test']=dict(max_normalised_autocorrelation_at_lag_ge_16px=float(ac.max()),r0_tile_would_give='about 1.0 at a 22 px lag',fit=json.load(open(os.path.join(B,'stock_fit.json'))))
out['S021_variation_printing']=prn
# ---------- S183: graph from the event log ----------
ev=[json.loads(l) for l in open(EVENTS)]
nodes={}; edges=[]; missing=[]; collisions=[]
for i,e in enumerate(ev):
    act=f"act{i:04d}:{e['activity']}"
    for role,lst in (('used',e['used']),('generated',e['generated'])):
        for n in lst:
            if not n.get('sha256'): missing.append((act,n['id'])); continue
            if n['id'] in nodes and nodes[n['id']]!=n['sha256']: collisions.append(n['id'])
            nodes[n['id']]=n['sha256']
            edges.append((n['id'],act) if role=='used' else (act,n['id']))
adj={}; indeg={}
for a,b in edges: adj.setdefault(a,[]).append(b); indeg[b]=indeg.get(b,0)+1; indeg.setdefault(a,0)
q=[n for n,dg in indeg.items() if dg==0]; seen=0
while q:
    n=q.pop(); seen+=1
    for m in adj.get(n,[]):
        indeg[m]-=1
        if indeg[m]==0: q.append(m)
gen={b for a,b in edges if a.startswith('act')}; roots=sorted(n for n in nodes if n not in gen)
pf=[r for r in RL]; chain_ok=0
gen_by={b:a for a,b in edges if a.startswith('act')}; used_by={}
for a,b in edges:
    if b.startswith('act'): used_by.setdefault(b,[]).append(a)
for r in RL:
    if r['pool_src'] is None: continue
    a=gen_by.get(f"printed_frame_{r['film_frame']:04d}"); pid=f"polygon_{r['pool_src']:04d}"
    if a and pid in used_by[a]:
        a2=gen_by[pid]; mid=used_by[a2][0]; a3=gen_by[mid]
        if f"src_frame_{r['pool_src']:04d}" in used_by[a3]: chain_ok+=1
# recorded vs truthful: recompute hashes of what is on disk now and compare with the log
recheck=dict(checked=0,mismatch=0)
for r in RL:
    recheck['checked']+=1; recheck['mismatch']+= sha_file(os.path.join(FR,f"{r['f']:04d}.png"))!=r['sha256']
for kk,stt in P['stats'].items():
    recheck['checked']+=1; recheck['mismatch']+= sha_file(src_path(int(kk)))!=stt['frame_sha256']
out['S183_graph']=dict(events=len(ev),entity_nodes=len(nodes),activity_nodes=len(ev),edges=len(edges),acyclic=bool(seen==len(indeg)),entities_without_hash=missing,identity_collisions=collisions,
    root_entities=roots[:8]+(['... %d source frames'%sum(r.startswith('src_frame_') for r in roots)]),pool_frames_printed=sum(r['pool_src'] is not None for r in RL),
    pool_frames_with_full_chain_source_to_print=chain_ok,distinct_pool_source_frames_on_screen=len({r['pool_src'] for r in RL if r['pool_src'] is not None}),pool_source_frames_sampled=len(P['polygons']),hash_recheck=recheck)
json.dump(out,open(os.path.join(B,'proof_numbers.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in out.items() if k not in('S021_variation_computation',)},indent=1)[:6000])
# ---------- ledger ----------
item=json.load(open(os.path.join(SRC,'loc','item_2002724864.json')))['item']
BEDX=[x for x in json.load(open('/home/user/bolas/tools/allways-forage/index.json')) if x['id'].startswith('acefc60e')][0]
ledger=dict(schema='cell-ledger/1',cell='cover',film_frames=[576,839],
 note='"claims" are assertions made by the maker and are not tool output. "logged" entries are summaries of build/events.jsonl, which the build scripts wrote as they ran; proof_numbers.json S183_graph validates that log.',
 foraged=[
  dict(kind='claim',id='b3ef2f32-ea89-5744-8940-c804848c95e0',title='Command Performance (1942)',year=1942,author='via movingimagearchive.com',license='Rights as listed by movingimagearchive.com (largely public domain); not independently verified',
       source_url='https://www.movingimagearchive.com/sources/command-performance-66691535?clip=b3ef2f32-ea89-5744-8940-c804848c95e0',start=103.003,end=120.954,local_path=CLIP,sha256=sha_file(CLIP),
       what_it_shows='a hand tips a metal beaker over a bright disc with a centre pin; dark lacquer falls in a stream and spreads into a round pool (clip frames 0-232 used (pour 0-166, thinning thread and the return and withdrawal of the beaker 181-232; frame 245 as the bare-pool reference); the pool is whole in frame for frames 15-166)',
       used_as='(1) photographic cut-outs of beaker, fingers and falling stream, source frames 0-166 and 181-232; (2) the MOTION and OUTLINE of the ochre cover: 152 pool mattes, source frames 15-166, every one used, none interpolated; (3) NOT sound: its track is narration and is not used in this revision'),
  dict(kind='claim',id='loc:2002724864',title=item['title'],year='1883',author='Canson & Montgolfier (papermaker)',license='No known restrictions on publication.',rights_advisory_field=item.get('rights_advisory'),
       rights_text_verbatim=item['rights_information'],source_url='https://www.loc.gov/pictures/item/2002724864/',handle='https://hdl.loc.gov/loc.pnp/ppmsca.02577',file_url='https://tile.loc.gov/storage-services/master/pnp/ppmsca/02500/02577u.tif (the larger resource named in the record, 4230x3348)',
       call_number=item.get('call_number'),reproduction_number=item.get('reproduction_number'),collection='Tissandier Collection',title_note='Title devised by Library staff.',retrieved='2026-12-04, User-Agent film-research/1.0',
       local_path=STOCK,sha256=sha_file(STOCK),start=None,end=None,crop_xyxy=C['stock']['crop_xyxy'],
       what_it_shows='a blank sheet of 1883 stationery, photographed by the Library; one continuous cut of its plain bottom margin is used (crop_xyxy in master-scan px), enlarged %.3fx'%C['stock']['scale_scan_to_sheet']+'',
       used_as='MATERIAL of the ochre cover: the surface texture of the paper. Sourced object. It has no motion of its own in the film and nothing is claimed about what was ever written or poured on it.'),
  dict(kind='claim',id='cells/lift/state/strata.json',title='ring 1 and wheel contours (cell lift, from POTTERY ca. 1926 clip 163bcd54)',author='cell lift',license='as that cell\'s ledger',source_url='see cells/lift/ledger.json',start=None,end=None,local_path='cells/lift/state/strata.json',sha256=sha_file(os.path.join(CARD,'cells','lift','state','strata.json')),what_it_shows='contexts C1 wheel contour and C3 ring 1 in sheet px (ring 1 is now a fitted ellipse: lower arc measured, upper arc inferred, per that cell)',used_as='the lines already on the sheet; not altered, not moved'),
  dict(kind='claim',id='state/miss.json',title='measured miss between cup 1 and cup 2 (cell put-back, r0 measurement on POTTERY ca. 1926 clip 163bcd54)',author='cell put-back',producing_cell='put-back',license="as that cell's ledger",source_url='see cells/put-back/ledger.json',start=None,end=None,
       local_path='state/miss.json',sha256=sha_file(os.path.join(CARD,'state','miss.json')),
       what_it_shows='it holds cell put-back\'s measurement, not this cell\'s: median resting foot centres of cup 1 and cup 2, miss_vector_source_px (-0.73, 0.17), miss 0.75 source px, outcome H-hit, with that cell\'s caveat that the miss is below the foot-centre scatter',
       used_as='SETS THE PLACEMENT OF THE COVER. contract.json centre_rule: cover centre = ring-1 centre + this vector scaled by the lift similarity (length kept, 21.87 sheet px), direction rotated once to the card direction. Hashed as an input of the freeze_contract event in build/events.jsonl. A claim taken on trust from another cell; this cell did not re-measure it.'),
  dict(kind='claim',id=BEDX['id'],title='%s (%s)'%(BEDX['title'],BEDX.get('year')),year=BEDX.get('year'),author='via movingimagearchive.com',license='Rights as listed by movingimagearchive.com (largely public domain); not independently verified',
       source_url=BEDX['page'],start=BEDX['start'],end=BEDX['end'],local_path=BED_CLIP,sha256=sha_file(BED_CLIP),what_it_shows='picture not used. Its optical sound track over the first 11 s: steady hiss with a low hum, no voiced frames by the scan in build/sound.json',
       used_as='sound bed for the whole cell, clip seconds 0-11, gain only. Not synchronous sound; not the sound of the pour.'),
 ],
 handmade=[
  dict(what='paper sheet',how='flat (249,241,230) fill in code'),
  dict(what='black lines',how='cv2.polylines of the strata contours, 9 sheet px, (29,22,7)'),
  dict(what='ochre ink',how='plate ochre (188,136,46) multiplied by the scan margin\'s luminance relative to its mean; gain 1. The colour is NOT the 1883 paper\'s (which is grey-buff, mean about (155,171,179) BGR); the colour is invented, the mottle is sourced'),
  dict(what='enlargement of the cut',how='the single margin cut is enlarged %.3fx with Lanczos so that one cut spans the whole cover; no piecing, no seam, no repeat (stock_repeat_test in proof_numbers.json)'%C['stock']['scale_scan_to_sheet']),
  dict(what='staging',how='placement, scale and squash of the cover and all five shot windows by build/contract.json (frozen before rendering); 6-frame slide-in of the beaker at the start (not in the footage); source time runs forward only: A 0-59, C 60-99, B 100-133, A2 134-166 (ones then twos), D cut-outs 181-232 with the cover held at contract frame 166, then an 18-frame hold; cut-out frames 167-180 are skipped across the cut; all per frame in build/timeline.json'),
  dict(what='held cover under the returning beaker',how='in the footage the lacquer keeps spreading past the 1942 frame edge after frame 166; here the cover stops at 166 (contract final_rule). That stop is the contract\'s, not the footage\'s.'),
 ],
 sourced_vs_invented=dict(sourced_object=['1883 sheet margin (texture, one cut)','1959 optical-track noise (sound bed)','1942 beaker, fingers, stream (pixels)'],sourced_motion=['outline of the pool in each of 152 frames, 1942'],invented=['that this lacquer was poured on this sheet over this ring: a staged fiction','ochre colour','enlargement of the cut','slide-in','the cover stopping at source frame 166','the pairing of a 1959 track hiss with a 1942 picture','squash to the bench view'],
       historical_caption='none written; the Library\'s devised title is quoted only here, never on screen'),
 derivation_steps=[
  dict(step=1,name='source frame',tool='ffmpeg -vsync 0 (run in shell before the logger existed: claim; the frame files it produced are hashed in every later logged event)'),
  dict(step=2,name='sample',tool='common.pool_matte: gaussian 5x5, grey < %d (< %d inside the beaker\'s pre-pour shadow), hole fill, horizontal opening %d px to sever the stream, geodesic regrowth'%(THRESH,SHADOW_T,OPEN_W),logged='sample_threshold_contour x152'),
  dict(step=3,name='encoding',tool='cv2.findContours + approxPolyDP eps 0.6 -> polygon in source px',logged='encode_polygon x152'),
  dict(step=4,name='transform',tool='one affine from contract.json (s=%.4f, squash q=%.4f) to sheet px; then the shot window'%(C['s'],C['q']),logged='freeze_contract x1'),
  dict(step=5,name='print',tool='fillPoly mask at 2x, the single inked cut copied through the mask, opaque; lines first, cover over them, cut-outs last; area downsample to 960',logged='print_frame x264'),
  dict(step='5b',name='photographic cut-outs',tool='plate difference + cv2.grabCut (frames under 70); stream over the cover = source pixels brighter than grey %d; frames 181-232 by difference from the bare full pool (frame 245), opened 9x9, top-edge components only. No SAM model is installed; none used.'%HL,logged='cutout x(see by_activity)'),
  dict(step=6,name='encode',tool='ffmpeg libx264 crf 17 + aac 128k',logged='encode x1')],
 logged=dict(event_log='build/events.jsonl',events=len(ev),by_activity={a:sum(e['activity']==a for e in ev) for a in sorted({e['activity'] for e in ev})}),
 not_logged_by_tools=['the curl downloads from loc.gov (only the resulting file hash is recorded)','ffmpeg frame extraction and its decoder version','what libx264 does to the printed frames (the mp4 is hashed, its decoded frames are not compared)','the choice of clip, of stock and of every threshold: human/maker decisions, recorded as claims'],
 output=dict(clip='clip.mp4',sha256=sha_file(os.path.join(CELL,'clip.mp4'))))
json.dump(ledger,open(os.path.join(CELL,'ledger.json'),'w'),indent=1)
