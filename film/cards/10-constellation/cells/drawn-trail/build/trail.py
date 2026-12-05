"""S118 Associative Trail Engine + S095 Crossing Story Score, run on this cell's corpus.
Writes trail.json: items (stable ids, source locations), edges item->item (with frame and angle spans), revisions (try 1, try 2),
the shown trail (acw) and the kept branch (cw), each with its stroke-geometry hash. `python3 trail.py --replay` rebuilds the stroke
geometry of every frame from trail.json alone (parameters + direction) and compares hashes and edges."""
import json, os, sys, hashlib, numpy as np, cv2
import stage
from stage import *
PJ=json.load(open(os.path.join(CELL,'layers','pieces','pieces.json'))); PBY={p['world']:p for p in PJ}
def sha(path): return hashlib.sha256(open(path,'rb').read()).hexdigest()[:16]
def items():
    it=[dict(id='W2',kind='token',token='marker ink (the stroke itself)',source=dict(clip='6022db06-27a3-55ab-a513-03d450c8e5d7',film='Surviving Forced Landings (2008)',span_s=[2377.41,2379.28],note='hand source frames 6..62'),ring_angle=170.0)]
    for w in ('W3','W4','W1'):
        p=PBY[w]; it.append(dict(id=w,kind='token',token=p['name'],source=dict(clip=p['clip'],time_s=p['source_time_s'],rect_x0y0x1y1=list(p['rect']),frame=p['frame']),
                                 ring_angle=WORLDS[w],artifact_sha=sha(os.path.join(CELL,'layers','pieces',p['name']+'.png'))))
    return it
def build(direction,nf):
    st,info=run(direction,NF=nf); edges=[]; prev='W2'; f_prev=0; th_prev=0.0
    for w,t in info['reach']:
        fs=[s['f'] for s in st if s['pieces'][w]['state']=='placed']
        if fs: edges.append(dict(frm=prev,to=w,arc_deg=round(t-th_prev,3),frames=[f_prev,fs[0]],carried_from_frame=[s['f'] for s in st if s['pieces'][w]['state']=='carried'][0],
                                 placed_while='stretched' if st[fs[0]]['mode']=='strain' else 'drawing',status='made')); prev=w; f_prev=fs[0]; th_prev=t
    rest_end=phi_of(BAND_DEG,direction)%360
    edges.append(dict(frm=prev,to='W2',arc_deg=round(360-th_prev,3),status='unresolved',drawn_deg=round(BAND_DEG-th_prev,3),missing_deg=round(360-BAND_DEG,3)))
    revs=[dict(rev=i+1,slip_frame=f,max_travel_deg=round(st[f]['th_tip'],3),stops_at_ring_angle=round(phi_of(st[f]['th_tip'],direction)%360,3)) for i,f in enumerate(info['slips'])]
    last=st[-1]; c=np.array([CX,CY])
    out=dict(direction=direction,frames=nf,sequence=['W2']+info['order'],edges=edges,revisions=revs,
             outcome=dict(band_rest_end_ring_angle=round(rest_end,3),last_world_band_reaches_at_rest=[w for w,t in info['reach'] if t<=BAND_DEG][-1],worlds_band_does_not_reach_at_rest=[w for w,t in info['reach'] if t>BAND_DEG],gap_deg_at_rest=round(360-BAND_DEG,3),free_tail_hangs_from=[w for w,t in info['reach'] if t==info['anchor']][0],free_tail_deg=round(BAND_DEG-info['anchor'],3),
                          last_token_placed_while=edges[-2]['placed_while'],end_world_last_frame=[round(float(v),3) for v in last['end']],end_radial_dev_last_frame=round(float(np.linalg.norm(last['end']-c)-R),3)),
             geom_hash=geom_hash(st,direction))
    return st,out
PARAMS=dict(VMAX=VMAX,CX=CX,CY=CY,R=R,START=START,WORLDS=WORLDS,BAND_DEG=BAND_DEG,DRAW_END=DRAW_END,LEAD=LEAD,PULL_RATE=PULL_RATE,SLIP_STRAIN=SLIP_STRAIN,RET_AFTER=RET_AFTER,RET_LEN=RET_LEN,LIFT_LEN=LIFT_LEN,S_H=S_H,PHI0=PHI0,G=list(G),KB=KB,KS=KS,DAMP=DAMP)
TP=os.path.join(CELL,'trail.json')
if '--replay' in sys.argv:
    T=json.load(open(TP)); ok=True
    for k,v in T['params'].items():
        setattr(stage,k,np.array(v) if k=='G' else v)
    for name in ('shown','branch'):
        t=T[name]; st,out=build(t['direction'],t['frames'])
        same=out['geom_hash']==t['geom_hash'] and out['edges']==t['edges'] and out['revisions']==t['revisions']; ok&=same
        print(name,t['direction'],'replayed hash',out['geom_hash'][:16],'logged',t['geom_hash'][:16],'EQUAL' if same else 'DIFFERENT')
    fl=json.load(open(os.path.join(CELL,'framelog.json'))); st,_=build('acw',288)
    d=max(float(np.abs(np.array(a['end_world'])-s['end']).max()) for a,s in zip(fl['frames'],st)); print('max |replayed end - rendered framelog end| (card px):',round(d,4),'| framelog hash equal:',fl['geom_hash']==T['shown']['geom_hash'])
    sys.exit(0 if ok and d<1e-3 else 1)
st_a,a=build('acw',288); st_c,c=build('cw',340)
json.dump(dict(scion='S118/S095',revision=2,params=PARAMS,items=items(),shown=a,branch=c,
   note='Edges are associative connections made by the stroke, not factual claims about the source films. The cw branch is stored and replayable; it is not in clip.mp4. Nothing here is claimed about Bush or Calvino.'),open(TP,'w'),indent=1)
# one still of the kept branch, wide, last frame
import render
img=render.render_frame(st_c[-1],'cw',np.array([[render.SW,0,0],[0,render.SW,0.]])); cv2.imwrite(os.path.join(CELL,'branch_cw_last.png'),img)
for t in (a,c): print(t['direction'],t['sequence'],t['revisions'],t['outcome'])
