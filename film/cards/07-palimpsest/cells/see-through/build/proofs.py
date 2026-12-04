"""Runs the four SCION proofs and writes state/*.json and build/proof_numbers.json."""
import json,os,sys,tempfile,shutil,hashlib,subprocess,itertools,glob,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import ops
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=os.path.join(os.path.dirname(os.path.dirname(CELL)),'sources/see-through'); W=os.path.join(S,'work')
led=json.load(open(os.path.join(CELL,'ledger.json'))); out={}
R=led['derivation'][-1]['params']; N=960
# ---------- B54: rebuild from ledger.json alone in a clean directory
T=tempfile.mkdtemp(prefix='rebuild_'); shutil.copy(os.path.join(CELL,'ledger.json'),T)
ops.run(json.load(open(os.path.join(T,'ledger.json'))),os.path.join(T,'w'))
def fh(p): return hashlib.sha256(cv2.imread(p).tobytes()).hexdigest()
eq=[fh(os.path.join(T,'w/frames/%04d.png'%f))==fh(os.path.join(W,'frames/%04d.png'%f)) for f in range(840,1080)]
D=os.path.join(T,'dec'); os.makedirs(D); subprocess.run(['ffmpeg','-v','error','-i',os.path.join(CELL,'clip.mp4'),'-vsync','0',D+'/%04d.png'],check=True)
md=[];mean=[]
for f in range(960,1080):
    a=cv2.imread(os.path.join(T,'w/frames/%04d.png'%f)).astype(int); b=cv2.imread(D+'/%04d.png'%(f-839)).astype(int); d=np.abs(a-b); md.append(int(d.max())); mean.append(float(d.mean()))
ids={x['id'] for x in led['foraged']}|{x['id'] for x in led['handmade']}|{x['id'] for x in led['derivation']}
orph=[s['id'] for s in led['derivation'] if not s['parents'] or any(p not in ids for p in s['parents'])]
# every step reaches a foraged or handmade root
par={s['id']:s['parents'] for s in led['derivation']}
def roots(i): return {i} if i not in par else set().union(*[roots(p) for p in par[i]])
layer_files=sorted(os.path.relpath(p,CELL) for p in glob.glob(os.path.join(CELL,'layers/**/*.png'),recursive=True))
lay=json.load(open(os.path.join(CELL,'layers/index.json'))) if os.path.exists(os.path.join(CELL,'layers/index.json')) else {}
out['B54']={'clean_dir':'tempfile.mkdtemp, containing only a copy of ledger.json; interpreter build/ops.py','frames_rebuilt':240,'png_frames_hash_equal':int(sum(eq)),'all_hash_equal':bool(all(eq)),
 'vs_clip_mp4_decoded_frames_960_1079':{'max_abs_diff':max(md),'mean_abs_diff':round(float(np.mean(mean)),3),'note':'H.264 crf 18 yuv420p loss'},
 'steps_without_resolvable_parents':orph,'roots_of_render':sorted(roots('d8')),'layer_files':len(layer_files),'layer_files_without_ledger_step':[f for f in layer_files if f not in lay],'evidence':'measured'}
# ---------- S184
s=json.load(open(os.path.join(W,'strata.json'))); ctx={c['id']:c for c in s['contexts']}
pool=cv2.imread(os.path.join(W,'pool_sheet.png'),0); ox,oy=R['canvas_origin']
def raster(cid,th=9):   # independent path: rasterise the stored contour on the sheet canvas with fillPoly/polylines, then warp
    m=np.zeros(pool.shape,np.uint8); pts=np.round((np.array(ctx[cid]['contour_sheet'])-[ox,oy])*16).astype(np.int32)
    cv2.polylines(m,[pts],True,255,th,cv2.LINE_AA,4); return m
res={}
for sh in R['shots']:
    if sh['kind']!='sheet': continue
    wx,wy,ws=sh['window']; sc=N/ws; A=np.float32([[sc,0,(ox-wx)*sc],[0,sc,(oy-wy)*sc]])
    pm=cv2.warpAffine(pool,A,(N,N))>127; pm_in=cv2.erode(pm.astype(np.uint8),np.ones((5,5),np.uint8))>0
    exp=np.zeros((N,N),bool); per={}
    for cid in sh['lines']:
        e=cv2.warpAffine(raster(cid),A,(N,N),flags=cv2.INTER_LINEAR)>127; per[cid]=int((e&pm).sum()); exp|=e
    last=sh['first']+sh['frames']-1
    def black(img): return (np.abs(img.astype(int)-np.array(R['black_rgb'][::-1])).sum(2)<90)
    for name,img in (('build_png',cv2.imread(os.path.join(W,'frames/%04d.png'%last))),('clip_mp4',cv2.imread(D+'/%04d.png'%(last-839)))):
        got=black(img)&pm; ex=exp&pm; res.setdefault(sh['id'],{})[name+'_IoU_in_pool']=round(float((got&ex).sum()/max(1,(got|ex).sum())),4)
    res[sh['id']]['expected_px_in_pool_by_context']=per; res[sh['id']]['frame']=last
    F=lambda f: cv2.imread(os.path.join(W,'frames/%04d.png'%f))
    if sh['id']=='cover-closed':
        fr=range(sh['first'],sh['first']+sh['frames'])
        res['closed_hold_frames_%d_%d'%(fr[0],fr[-1])]={'line_px_inside_pool_matte':max(int((black(F(f))&pm).sum()) for f in fr),'line_px_outside':int((black(F(fr[0]))&~pm).sum()),'frames':len(fr)}
    if sh['id']=='through-close':
        fr=range(sh['first'],sh['first']+sh['frames']); prog=[int((black(F(f))&pm).sum()) for f in fr]
        res['close_shot_line_px_in_pool_per_frame']=prog; res['closed_frames_before_reveal_in_close_shot']=int(sum(1 for v in prog if v==0))
        rv=prog[sh['reveal_start']:sh['reveal_start']+sh['reveal_frames']+1]
        res['reveal_monotonic_nondecreasing']=bool(all(b>=a for a,b in zip(prog,prog[1:]))); res['reveal_distinct_states']=len(set(rv))
        # along its length, not faded: every pixel in the pool is either cover or line (no intermediate interior tone)
        img=F(sh['first']+sh['reveal_start']+sh['reveal_frames']//2).astype(int); core=cv2.erode((black(img)&pm).astype(np.uint8),np.ones((3,3),np.uint8))>0
        res['mid_reveal_line_core_max_dev_from_black']=int(np.abs(img[core]-np.array(R['black_rgb'][::-1])).max()) if core.any() else None
    if sh['id']=='cover-with-ring':  # reserved absence: inside ring 1, outside pool, away from the line and the cut edge
        ring=np.zeros((N,N),np.uint8); pts=np.round((np.array(ctx['C3_ring1']['contour_sheet'])-[wx,wy])*sc).astype(np.int32); cv2.fillPoly(ring,[pts],255)
        th=int(round(R['line_sheet_px']*sc)); k=th+7; zone=(cv2.erode(ring,np.ones((k,k),np.uint8))>0)&~(cv2.dilate(pm.astype(np.uint8),np.ones((7,7),np.uint8))>0)
        for name,img in (('build_png',F(last)),('clip_mp4',cv2.imread(D+'/%04d.png'%(last-839)))):
            ok=(np.abs(img.astype(int)-np.array(R['paper_rgb'][::-1])).max(2)<=6)
            res.setdefault('crescent_inside_ring1_outside_pool',{'px':int(zone.sum()),'margin':'line half-width + 3 px; 3 px from the cover edge'})['paper_fraction_'+name]=round(float(ok[zone].mean()),4) if zone.sum() else None
a=np.array(ctx['C1_wheel_contour']['contour_sheet']); b=np.array(ctx['C3_ring1']['contour_sheet'])
res['C1_C3_nearest_approach_sheet_px']=round(float(min(np.hypot(*(a-p).T).min() for p in b)),1)
# order: asserted = observed over/after/derived; uncertain relations give no edge. cycle check + all linearisations
obs=[(r['earlier'],r['later']) for r in s['relations'] if r.get('status')=='observed' and r.get('earlier')]
nodes=[c['id'] for c in s['contexts']]
def acyclic(E):
    E=list(E); rem=set(nodes)
    while rem:
        free=[n for n in rem if not any(l==n and e in rem for e,l in E)]
        if not free: return False
        rem-=set(free)
    return True
obs=[(r['earlier'],r['later']) for r in s['relations'] if r.get('status') in ('observed','derived') and r.get('earlier')]
core=['C0_sheet','C1_wheel_contour','C2_cup1_at_rest','C3_ring1','C4_pool','C8_ring1_through_cover']
E=[(e,l) for e,l in obs if e in core and l in core]+[('C4_pool','C8_ring1_through_cover')]
lin=[' < '.join(p) for p in itertools.permutations(core) if all(p.index(e)<p.index(l) for e,l in E)]
r9=[r for r in s['relations'] if r['id']=='R9'][0]
res.update({'observed_or_derived_edges':obs,'acyclic':acyclic(obs),'compatible_linearisations_of_core_contexts':lin,'count':len(lin),
 'R9':{'status':r9['status'],'orderings_kept':['C1_wheel_contour under C3_ring1 at the crossing','C3_ring1 under C1_wheel_contour at the crossing','neither: drawn in one pass, as on the card (what the film renders)']},
 'earlier_contexts_unchanged':json.dumps(s['contexts'][:4],sort_keys=True)==json.dumps(json.load(open(led['derivation'][5]['params']['base']))['contexts'],sort_keys=True),'evidence':'measured / structurally verified'})
out['S184']=res
q=json.load(open(os.path.join(W,'query.json')))['beneath'][0]; qa=np.load(os.path.join(W,'query_C3_ring1.npy'))
dt=cv2.distanceTransform(pool,cv2.DIST_L2,5); ins=qa[:,2]>0; dd=dt[np.round(qa[ins,1]-oy).astype(int),np.round(qa[ins,0]-ox).astype(int)]
pc=np.array(np.nonzero(pool)).mean(1)[::-1]+[ox,oy]; rc=np.array(ctx['C3_ring1']['contour_sheet']).mean(0)
res['geometry']={'ring_points':q['points'],'covered_points':q['covered_points'],'covered_fraction':round(q['covered_points']/q['points'],3),'covered_runs':len(q['covered_runs']),'max_depth_of_line_inside_cover_sheet_px':round(float(dd.max()),1),'median_depth_sheet_px':round(float(np.median(dd)),1),'pool_centroid':[round(float(v),1) for v in pc],'ring_centroid':[round(float(v),1) for v in rc],'offset_sheet_px':round(float(np.hypot(*(pc-rc))),1),'offset_in_ring_half_widths':round(float(np.hypot(*(pc-rc)))/248,3)}
json.dump(out,open(os.path.join(CELL,'build/proof_numbers.json'),'w'),indent=1)
shutil.copy(os.path.join(W,'strata.json'),os.path.join(CELL,'state/strata.json')); shutil.copy(os.path.join(W,'query.json'),os.path.join(CELL,'state/query.json'))
shutil.rmtree(T); print(json.dumps(out,indent=1)[:6000])
