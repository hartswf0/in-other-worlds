"""Proof tests for cell turn (r1). Writes ../proof_results.json. Everything named 'decoded' is measured on frames decoded from ../clip.mp4."""
import json, os, math, subprocess, hashlib, copy, sys
import numpy as np, cv2
import world as W, compose as C, render as R
CELL=C.CELL; SRC=os.path.join(CELL,'..','..','sources','turn'); DEC=f'{SRC}/frames-dec'; N=W.N_TICKS; OFF=60
scene=json.load(open(f'{CELL}/scene.json')); res={}
PAPER=np.array(scene['paper'][::-1],int); OCH=np.array([40,114,160],int); BLK=np.array([26,30,30],int)
subprocess.run(f'rm -rf {DEC}; mkdir -p {DEC}; ffmpeg -v error -y -i {CELL}/clip.mp4 {DEC}/d%04d.png',shell=True,check=True)
def dec(t): return cv2.imread(f'{DEC}/d{OFF+t+1:04d}.png')
def kasa(P):
    A=np.c_[2*P[:,0],2*P[:,1],np.ones(len(P))]; c=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0]; return c[0],c[1],math.sqrt(c[2]+c[0]**2+c[1]**2)
def measure(im,z=1.0):
    """ochre and hollow circles from pixels alone (radii are free; z only sets a loose search window).
    ochre = least-squares circle through the hull of the ochre pixels; hollow = robust least-squares circle through the inner edge of the black."""
    i=im.astype(int); och=(np.abs(i-OCH).sum(2)<60).astype(np.uint8); blk=(np.abs(i-BLK).sum(2)<90).astype(np.uint8)
    och=cv2.morphologyEx(och,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(och)
    if n<2: return None
    och=(lab==1+int(np.argmax(st[1:,4]))).astype(np.uint8)
    c=max(cv2.findContours(och,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len); hull=cv2.convexHull(c)[:,0,:].astype(float); ox,oy,orad=kasa(hull)
    # rays from the ochre centre (always inside the hollow): the first crossing into black along each ray is a point of the hollow's edge
    lum=i.sum(2)/3.0; bk=np.clip((PAPER.mean()-lum)/(PAPER.mean()-BLK.mean()),0,1).astype(np.float32); bk[och>0]=0; bk[np.abs(i-OCH).sum(2)<140]=0
    NA=720; cap=int((189.6+54.4+8)*z); pol=cv2.warpPolar(bk,(cap,NA),(ox,oy),cap,cv2.WARP_POLAR_LINEAR|cv2.INTER_LINEAR); pts=[]
    for k in range(NA):
        row=pol[k]; j=np.nonzero(row>=0.5)[0]
        if len(j)==0 or j[0]==0: continue
        j=j[0]; rr=j-1+(0.5-row[j-1])/max(1e-6,row[j]-row[j-1]); th=2*math.pi*k/NA; pts.append((ox+rr*math.cos(th),oy+rr*math.sin(th)))
    P=np.array(pts); P=P[(P[:,0]>2)&(P[:,0]<957)&(P[:,1]>2)&(P[:,1]<957)]; hx,hy,hr=kasa(P)
    for thr in (6,3,1.5,1.0,1.0):
        Q=P[np.abs(np.hypot(P[:,0]-hx,P[:,1]-hy)-hr)<thr*z]
        if len(Q)<60: break
        hx,hy,hr=kasa(Q)
    v=(OCH-PAPER).astype(float); k=((i-PAPER)*v).sum(2)/(v*v).sum(); resid=np.abs(i-PAPER-k[:,:,None]*v).max(2)
    return (ox,oy,orad),(hx,hy,hr),((k>0.03)&(resid<14+16*np.clip(k,0,1))),None        # ochre and its own antialiased edge: pixels on the paper-ochre mixing line
# 1. invariant on every decoded frame + reserved audit on the delivered encoding
L=W.L_O; rows=[]; worst=0; aud=[]; EDGE=3; TOL=24
for t in range(N):
    st=R.station_at(scene,'film',t); z=scene['camera'][st]['timeSamples'][t][2]; im=dec(t); (ox,oy,orad),(hx,hy,hr),och,hol=measure(im,z)
    d=math.hypot(ox-hx,oy-hy)/z; rows.append(d-L)
    k=np.ones((2*EDGE+1,2*EDGE+1),np.uint8); Y,X=np.mgrid[:960,:960]
    zone=(np.hypot(X-hx,Y-hy)<hr-EDGE-1)&(cv2.dilate(och.astype(np.uint8),k)==0)
    dev=np.abs(im.astype(int)-PAPER).max(2)[zone]; aud.append((t,int(dev.max()),int((dev>TOL).sum()),int(zone.sum())))
tl=[r['ticks'] for r in (json.load(open(f'{CELL}/world/run_{v}.trace.json')) for v in ('gentle','hard'))]
logdev={v:max(abs(math.hypot(r['ochre'][0]-r['hollow'][0],r['ochre'][1]-r['hollow'][1])-L) for r in tl[i]) for i,v in enumerate(('gentle','hard'))}
res['invariant']=dict(L=round(L,2),limit=1.5,decoded_frames=N,decoded_max_abs_dev=round(float(np.abs(rows).max()),2),decoded_worst_tick=int(np.abs(rows).argmax()),
    decoded_mean_abs_dev=round(float(np.abs(rows).mean()),2),log_max_abs_dev=logdev,
    middle_log_max_slack_hard=round(max(W.L_M-math.hypot(r['ochre'][0]-r['middle'][0],r['ochre'][1]-r['middle'][1]) for r in tl[1]),1),passed=bool(np.abs(rows).max()<=1.5 and max(logdev.values())<=1.5))
w=max(aud,key=lambda a:a[1])
res['reserved_decoded']=dict(edge_px=EDGE,level_tol=TOL,frames=N,worst_tick=w[0],worst_level_dev=w[1],frames_with_pixels_over_tol=sum(1 for a in aud if a[2]>0),min_zone_px=min(a[3] for a in aud),passed=all(a[2]==0 for a in aud))
# reserved audit on the renders at 1 px edge; and the hand/sleeve never inside the disc
mind=1e9; rr=[]
for t in range(0,N):
    st=R.station_at(scene,'film',t); cam=scene['camera'][st]['timeSamples'][t]; z=cam[2]; im=cv2.imread(f'{SRC}/frames-render/p{t:04d}.png')
    (ox,oy,orad),(hx,hy,hr),och,hol=measure(im,z); Y,X=np.mgrid[:960,:960]
    zone=(np.hypot(X-hx,Y-hy)<hr-2.5)&(cv2.dilate(och.astype(np.uint8),np.ones((3,3),np.uint8))==0); rr.append(int(np.abs(im.astype(int)-PAPER).max(2)[zone].max()))
    if t%6==0:
        h=R.render(scene,t,st,only=['hand']); m=np.abs(h.astype(int)-PAPER).max(2)>12
        if m.any():
            bx,by=R.project(scene,'black',R.val(scene['prims']['/World/Black']['translate'],t),cam); ys,xs=np.nonzero(m); mind=min(mind,float(np.hypot(xs-bx,ys-by).min()/z))
res['reserved_render']=dict(edge_px=1,max_level_dev=max(rr),passed=max(rr)<=6,render_limit_note='limit 6 levels: the innermost paper (253,246,235) differs from paper (251,243,234) by 3',hand_min_distance_from_black_centre_px=round(mind,1),black_radius=W.RB,hand_outside_disc=bool(mind>W.RB))
# 2. S179 round trip
pil=json.load(open(f'{CELL}/world/consumer_pil.json')); md=0; cnt=0
for t in pil['ticks']:
    T=R.transforms(scene,t,R.station_at(scene,'film',t))
    for p,rec in pil['transforms'][str(t)].items():
        a=T[p]; v=[a['x'],a['y'],a['s']]+([a['rot']] if 'rot' in a else [])+([a['x2'],a['y2']] if 'x2' in a else [])+([a['phase']] if 'phase' in a else [])
        md=max(md,max(abs(x-y) for x,y in zip(v,rec))); cnt+=1
ras=[]; cen=[]
for t in pil['ticks']:
    a=cv2.imread(f'{SRC}/frames-render/p{t:04d}.png'); b=cv2.imread(f'{SRC}/frames-pil/q{t:04d}.png'); zz=scene['camera'][R.station_at(scene,'film',t)]['timeSamples'][t][2]; ma,mb=measure(a,zz),measure(b,zz)
    for i in (0,1): ras.append(math.hypot(ma[i][0]-mb[i][0],ma[i][1]-mb[i][1]))
    gy=int(R.transforms(scene,t,R.station_at(scene,'film',t))['/World/Ground']['y'])-6; a=a[:gy]; b=b[:gy]     # above the ground line: the reels are excluded
    ga=(np.abs(a.astype(int)-BLK).sum(2)<40); gb=(np.abs(b.astype(int)-BLK).sum(2)<40)
    if ga.sum()>500: cen.append(math.hypot(*(np.argwhere(ga).mean(0)-np.argwhere(gb).mean(0))))
    ha=(np.abs(a.astype(int)-PAPER).max(2)>12)&(np.abs(a.astype(int)-BLK).sum(2)>150)&(np.abs(a.astype(int)-OCH).sum(2)>=170); hb=(np.abs(b.astype(int)-PAPER).max(2)>12)&(np.abs(b.astype(int)-BLK).sum(2)>150)&(np.abs(b.astype(int)-OCH).sum(2)>=170)
    ha=cv2.erode(ha.astype(np.uint8),np.ones((5,5),np.uint8))>0; hb=cv2.erode(hb.astype(np.uint8),np.ones((5,5),np.uint8))>0
    if ha.sum()>2000: cen.append(math.hypot(*(np.argwhere(ha).mean(0)-np.argwhere(hb).mean(0))))
sc2,layers=C.compose('hard'); tk=140; tr=[]; v1=C.resolve(layers,C.ORDER,'/World/Black/Hollow/Ochre','translate',tk,'hard',tr)
o2=['base','hand','variant','physics','camera']; tr2=[]; v2=C.resolve(layers,o2,'/World/Black/Hollow/Ochre','translate',tk,'hard',tr2)
tr3=[]; v3=C.resolve(layers,C.ORDER,'/World/Black/Hollow/Ochre','translate',100,'hard',tr3)
res['S179']=dict(transform_values_compared=cnt,ticks=pil['ticks'],max_transform_diff_px=round(md,4),transform_limit=0.5,
    raster_centre_diffs_n=len(ras),raster_max_diff_px=round(max(ras),3),centroid_max_diff_px=round(max(cen),2),centroid_median_diff_px=round(float(np.median(cen)),2),raster_what='ochre circle centre, hollow circle centre, centroid of black pixels above the ground line (disc, chain, pulley, bar), centroid of grey pixels above it (fist and sleeve, WIDE only): cv2 render vs PIL render',
    conflict=dict(prim='/World/Black/Hollow/Ochre.translate',tick=tk,declared_order=C.ORDER,winner=tr[0],value=v1,swapped_order=o2,swapped_winner=tr2[0],swapped_value=v2,differs=v1!=v2,
        tick_100_winner=tr3[0],note='at tick 100 the variant layer holds no sample (it speaks only after the command tick), so physics wins under either order'),
    passed=bool(md<=0.5 and max(ras)<=0.5 and v1!=v2))
# 3. B44 parallax: same tick, camera slid 50 px; each plane rendered alone; shift measured by column-profile correlation
t=40; cam=list(scene['camera']['WIDE']['timeSamples'][t]); dc=50.0; cam2=[cam[0]+dc,cam[1],cam[2]]; par={}
for pl in scene['planes']:
    a=R.render(scene,t,'WIDE',only=[pl],cam=cam); b=R.render(scene,t,'WIDE',only=[pl],cam=cam2)
    if pl=='ground': a=a[650:];b=b[650:]
    pa=(255-cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)).astype(float).sum(0); pb=(255-cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)).astype(float).sum(0)
    best=min(range(20,120),key=lambda s:np.abs(pa[s:]-pb[:len(pb)-s]).mean()); cand=np.arange(best-1,best+2)
    e=[np.abs(pa[s:]-pb[:len(pb)-s]).mean() for s in cand]; sub=best+0.5*(e[0]-e[2])/(e[0]-2*e[1]+e[2]) if (e[0]-2*e[1]+e[2])>0 else best
    exp=dc/scene['planes'][pl]['depth']; par[pl]=dict(depth=scene['planes'][pl]['depth'],ratio=scene['planes'][pl]['ratio'],expected_px=round(exp,2),measured_px=round(float(sub),2),err=round(abs(sub-exp),2))
occ=[]; 
for t in range(0,W.COMMAND_TICK+32,2):
    if R.station_at(scene,'film',t)!='WIDE': continue
    h=np.abs(R.render(scene,t,'WIDE',only=['hand']).astype(int)-PAPER).max(2)>40; b=np.abs(R.render(scene,t,'WIDE',only=['black']).astype(int)-BLK).sum(2)<40
    ov=h&b
    if ov.sum()>0:
        f=cv2.imread(f'{SRC}/frames-render/p{t:04d}.png'); occ.append((t,int(ov.sum()),int((np.abs(f.astype(int)-BLK).sum(2)<40)[ov].sum())))
oo=0
for t in range(0,N,6):
    f=cv2.imread(f'{SRC}/frames-render/p{t:04d}.png'); st=R.station_at(scene,'film',t); T=R.transforms(scene,t,st); o=T['/World/Black/Hollow/Ochre']
    Y,X=np.mgrid[:960,:960]; m=T['/World/Black/Hollow/Ochre/Middle']; ring=(np.hypot(X-o['x'],Y-o['y'])<135.2*o['s']-2)&(np.hypot(X-m['x'],Y-m['y'])>95.5*m['s']+2)
    oo+=int((np.abs(f.astype(int)-OCH).sum(2)>=60)[ring].sum())
res['B44']=dict(camera_slide_px=dc,tick=t,parallax=par,parallax_passed=all(p['err']<=1.0 for p in par.values()),
    hand_over_black=dict(what='the fist and cuff pass in front of the black pulley, crank bar and chain (black plane) on every crank turn; they never overlap the black disc itself, because the hollow rotates through that sector',
        wide_ticks_with_overlap=len(occ),ticks_checked=(W.COMMAND_TICK+32)//2,max_overlap_px=max(o[1] for o in occ),overlap_px_showing_black_in_film=sum(o[2] for o in occ),total_overlap_px=sum(o[1] for o in occ)),
    ochre_over_black_plane=dict(what='inside the ochre ring no non-ochre pixel on sampled ticks (ochre is drawn over the black plane, whose hollow is paper)',non_ochre_px=oo),
    no_fog_no_blur='depth is carried by size-independent parallax and occlusion only; planes are flat and sharp, because the card has no shadow, haze or blur',
    passed=bool(all(p['err']<=1.0 for p in par.values()) and len(occ)>10 and oo==0))
# 4. S226
S=f'{SRC}/frames-alt'; os.makedirs(S,exist_ok=True); rp=[]
for t in range(0,N,12):
    cv2.imwrite(f'{S}/p{t:04d}.png',R.render(scene,t,R.station_at(scene,'alt',t)))
    w=[]
    for im,ed in ((cv2.imread(f'{SRC}/frames-render/p{t:04d}.png'),'film'),(cv2.imread(f'{S}/p{t:04d}.png'),'alt')):
        st=R.station_at(scene,ed,t); cam=scene['camera'][st]['timeSamples'][t]; m=measure(im,cam[2]); A=scene['camera_reference']
        w.append([(m[i][j]-480)/cam[2]+A[j]+(cam[j]-A[j]) for i in (0,1) for j in (0,1)])
    truth=R.val(scene['prims']['/World/Black/Hollow/Ochre']['translate'],t)+R.val(scene['prims']['/World/Black/Hollow']['translate'],t)
    rp.append((t,max(abs(a-b) for a,b in zip(w[0],w[1])),max(abs(a-b) for a,b in zip(w[0],truth))))
tg,th=[json.load(open(f'{CELL}/world/run_{v}.trace.json')) for v in ('gentle','hard')]; ct=W.COMMAND_TICK
same=sum(1 for a,b in zip(tg['state_hash'][:ct+1],th['state_hash'][:ct+1]) if a==b); first=next(i for i,(a,b) in enumerate(zip(tg['state_hash'],th['state_hash'])) if a!=b)
snap=json.load(open(f'{CELL}/world/retained_world_tick{ct}.json')); rep={}
for v in ('gentle','hard'):
    log,_,_=W.run(v,start=copy.deepcopy(snap)); ref=(tg if v=='gentle' else th)['state_hash'][ct+1:]; rep[v]=all(W.h(r)==x for r,x in zip(log,ref)) and len(log)==len(ref)
res['S226']=dict(reprojection_ticks=[r[0] for r in rp],max_wide_vs_close_world_diff_px=round(max(r[1] for r in rp),2),max_vs_log_world_diff_px=round(max(r[2] for r in rp),2),
    shared_state_hashes_up_to_command_tick=f'{same}/{ct+1}',first_differing_tick=first,replay_from_retained_world_matches=rep,
    wind_gentle_after=[round(min(r['wind_o'] for r in tg['ticks'][ct:]),2),round(max(r['wind_o'] for r in tg['ticks'][ct:]),2)],
    wind_hard_after=[round(min(r['wind_o'] for r in th['ticks'][ct:]),2),round(max(r['wind_o'] for r in th['ticks'][ct:]),2)],hard_end_wind=th['ticks'][-1]['wind_o'],
    hard_end_theta_over_2pi=round(th['ticks'][-1]['theta']/(2*math.pi),4),
    passed=bool(max(r[1] for r in rp)<=1.0 and same==ct+1 and first==ct+1 and all(rep.values())))
# 5. format, hand frames, sound
pr=json.loads(subprocess.run(f'ffprobe -v error -show_streams -show_format -of json {CELL}/clip.mp4',shell=True,capture_output=True,text=True).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; a=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
src=R.val(scene['prims']['/World/Crank/Fist']['asset'],0); poses=sorted({x for x in scene['prims']['/World/Crank/Fist']['asset']['timeSamples']})
res['format']=dict(video=v['codec_name'],pix_fmt=v['pix_fmt'],size=[v['width'],v['height']],fps=v['r_frame_rate'],frames=int(v['nb_frames']),audio=a['codec_name'],duration=float(pr['format']['duration']),bytes=int(pr['format']['size']),
    distinct_source_frames_in_opening_shot=60,distinct_fist_cutouts_used=len(poses),law_identical_to_put=open(f'{CELL}/build/law.py','rb').read()==open(f'{CELL}/../put/build/law.py','rb').read())
json.dump(res,open(f'{CELL}/proof_results.json','w'),indent=1)
for k,v in res.items(): print(k, v.get('passed',''), json.dumps(v)[:600])
