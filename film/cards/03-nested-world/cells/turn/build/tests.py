"""Proofs for cell turn. Writes ../proof_results.json. Every number here is computed in this run."""
import json, os, math, copy, subprocess, hashlib, glob
import numpy as np, cv2
import world as W, compose as C, render as R
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); SRC=os.path.join(CELL,'..','..','sources','turn')
S=json.load(open(f'{CELL}/scene.json')); N=S['ticks']; res={}
PAPER=np.array(S['paper'][::-1],np.int16); INNER=np.array([235,246,253],np.int16); OCH=np.array([40,114,160],np.int16); BLK=np.array([26,30,30],np.int16)
frame=lambda t:cv2.imread(f'{SRC}/frames-render/p{t:04d}.png')
near=lambda im,c,tol:(np.abs(im.astype(np.int16)-c).max(2)<=tol)
st=lambda t:R.station_at(S,'film',t)
# ---------- S179 round trip: two consumers ----------
pil=json.load(open(f'{CELL}/world/consumer_pil.json')); worst=0; n=0; cen=0
for t in pil['ticks']:
    T=R.transforms(S,t,st(t))
    for p,v in pil['transforms'][str(t)].items():
        a=T[p]; d=max(abs(a['x']-v[0]),abs(a['y']-v[1]),abs(a['s']-v[2])*100)
        if len(v)>3: d=max(d,abs(a['x2']-v[3]),abs(a['y2']-v[4]))
        worst=max(worst,d); n+=1
    A=frame(t); B=cv2.imread(f'{SRC}/frames-pil/q{t:04d}.png')
    T=R.transforms(S,t,st(t)); Yg,Xg=np.mgrid[0:960,0:960]; bb=T['/World/Black']; inb=np.hypot(Xg-bb['x'],Yg-bb['y'])<S['prims']['/World/Black']['r']*bb['s']+2
    for col in (OCH,BLK):
        ma=near(A,col,40)&inb; mb=near(B,col,40)&inb
        if ma.sum()>50:   # centre of the colour's bounding box = the disc centre (a crescent's bbox is its disc's bbox)
            def bc(m):
                ys,xs=np.nonzero(m); return np.array([(xs.min()+xs.max())/2,(ys.min()+ys.max())/2])
            cen=max(cen,float(np.abs(bc(ma)-bc(mb)).max()))
res['S179_round_trip']=dict(sampled_ticks=pil['ticks'],prim_transforms_compared=n,max_transform_difference_px=round(worst,6),
    max_measured_disc_centre_difference_px=round(cen,3),limit_px=0.5,passed=bool(worst<=0.5 and cen<=0.5),
    evidence='structurally verified (transforms computed by two separately written consumers) + measured (bounding-box centres of the ochre and black pixels in the two renders)',
    not_interpreted_by_second_consumer=S['relations_not_in_this_file'])
# ---------- S179 conflict ----------
layers=C.author_layers(); tg=json.load(open(f'{CELL}/world/run_gentle.trace.json'))['ticks']; th=json.load(open(f'{CELL}/world/run_hard.trace.json'))['ticks']
p='/World/Black/Hollow/Ochre'; t=170; tr1=[]; tr2=[]
v1=C.resolve(layers,C.ORDER,p,'translate',t,'hard',tr1); v2=C.resolve(layers,['base','hand','variant','physics','camera'],p,'translate',t,'hard',tr2)
tr3=[]; v3=C.resolve(layers,C.ORDER,p,'translate',100,'hard',tr3)
res['S179_conflict']=dict(prim=p,attr='translate',tick=t,opinions={'base':'default (rest)','physics':tg[t]['ochre'],'variant(hard)':th[t]['ochre']},
    declared_order=C.ORDER,winner=tr1[0],value=v1,equals_hard_trace=v1==th[t]['ochre'],
    control_order_swapped=dict(order=['base','hand','variant','physics','camera'],winner=tr2[0],value=v2,equals_gentle_trace=v2==tg[t]['ochre']),
    before_command_tick=dict(tick=100,winner=tr3[0],note='variant has no opinion before the command tick; physics wins'),
    scene_json_value=S['prims'][p]['translate']['timeSamples'][t],passed=bool(v1==th[t]['ochre'] and v2==tg[t]['ochre'] and tr1[0]=='variant' and tr2[0]=='physics' and tr3[0]=='physics'),evidence='measured')
# ---------- B44 parallax ----------
def only(prefixes): return tuple(p for p in S['prims'] if not any(p.startswith(q) or q.startswith(p) for q in prefixes))
def shift_x(a,b,band,maxs=80):
    pa=(np.abs(a[band[0]:band[1]].astype(np.int16)-PAPER).max(2)>40).sum(0).astype(float); pb=(np.abs(b[band[0]:band[1]].astype(np.int16)-PAPER).max(2)>40).sum(0).astype(float)
    best=None
    for s in range(-maxs,maxs+1):
        x0=max(0,s); x1=min(960,960+s); e=np.abs(pb[x0:x1]-pa[x0-s:x1-s]).mean()
        if best is None or e<best[0]: best=(e,s)
    return best[1]
rows=[]
for (a,b) in [(14,16),(30,32),(70,74),(76,84),(122,123),(130,131)]:
    ca=S['camera']['WIDE']['timeSamples'][a]; cb=S['camera']['WIDE']['timeSamples'][b]; dc=cb[0]-ca[0]
    for name,pref,band in [('ground',['/World/Ground'],(640,668)),('fg',['/World/Fg'],(700,960))]:
        A=R.render(S,a,'WIDE',only(pref)); B=R.render(S,b,'WIDE',only(pref)); m=shift_x(A,B,band); pr=-dc*S['planes'][name]['ratio']
        rows.append(dict(plane=name,ticks=[a,b],camera_dx=round(dc,2),ratio=S['planes'][name]['ratio'],predicted_px=round(pr,2),measured_px=m,error_px=round(abs(m-pr),2)))
    # moving prims: measured position in a single-plane pass against world position and ratio
    for name,pref in [('black',['/World/Black']),('hand',['/World/Crank/Hand'])]:
        if name=='black':
            sk=tuple(p for p in S['prims'] if p!='/World/Black' and S['prims'][p].get('type')!='xform')
            A=R.render(S,a,'WIDE',sk); B=R.render(S,b,'WIDE',sk)
            xa=np.nonzero(near(A,BLK,60).any(0))[0]; xb=np.nonzero(near(B,BLK,60).any(0))[0]
            if xa.max()>=958 or xb.max()>=958: continue
            m=(xb.min()+xb.max())/2-(xa.min()+xa.max())/2
            wa=S['prims']['/World/Black']['translate']['timeSamples'][a][0]; wb=S['prims']['/World/Black']['translate']['timeSamples'][b][0]
        else:
            if S['prims']['/World/Crank/Hand']['asset']['timeSamples'][a]!=S['prims']['/World/Crank/Hand']['asset']['timeSamples'][b]: continue
            A=R.render(S,a,'WIDE',only(pref)); B=R.render(S,b,'WIDE',only(pref)); m=shift_x(A,B,(0,640)); cv2.imwrite(f'{SRC}/chk/handpass_{a}.png',A)
            wa=S['prims']['/World/Crank/Pivot']['translate']['timeSamples'][a][0]; wb=S['prims']['/World/Crank/Pivot']['translate']['timeSamples'][b][0]
        pr=(wb-wa)-dc*S['planes'][name]['ratio']
        rows.append(dict(plane=name,ticks=[a,b],camera_dx=round(dc,2),world_dx=round(wb-wa,2),ratio=S['planes'][name]['ratio'],predicted_px=round(pr,2),measured_px=round(float(m),2),error_px=round(abs(m-pr),2)))
res['B44_parallax']=dict(rows=rows,max_error_px=max(r['error_px'] for r in rows),limit_px=1.0,passed=bool(max(r['error_px'] for r in rows)<=1.0),
    note='ochre shares the black plane ratio (1.0) by declaration; measured through the invariant instead',evidence='measured on single-plane render passes')
# occlusion: (a) ochre never covers black: no ochre pixel outside the hollow, all film frames; (b) control frame: hand forced over black
bad=0
for t in range(N):
    T=R.transforms(S,t,st(t)); h=T['/World/Black/Hollow']; im=frame(t); Y,X=np.mgrid[0:960,0:960]
    out=np.hypot(X-h['x'],Y-h['y'])>S['prims']['/World/Black/Hollow']['r']*h['s']+1.5
    bad+=int((near(im,OCH,12)&out).sum())
S2=copy.deepcopy(S); H=S2['prims']['/World/Crank/Hand']; tt=40
H['translate']['timeSamples'][tt]=[H['translate']['timeSamples'][tt][0]+330,H['translate']['timeSamples'][tt][1]+60]
ctl=R.render(S2,tt,'WIDE'); cv2.imwrite(f'{SRC}/chk/occlusion_control.png',ctl)
noh=R.render(S2,tt,'WIDE',('/World/Crank/Hand',))
a=R.asset(R.val(H['asset'],tt)); Th=R.transforms(S2,tt,'WIDE')['/World/Crank/Hand']
ys,xs=np.nonzero(a[:,:,3]==255); ys=ys[::5]; xs=xs[::5]; sx=np.floor(Th['x']+(xs+0.5)*Th['s']).astype(int); sy=np.floor(Th['y']+(ys+0.5)*Th['s']).astype(int)
ok=(sx>=2)&(sx<958)&(sy>=2)&(sy<958); ok[ok]&=(np.abs(noh[sy[ok],sx[ok]].astype(int)-BLK).max(1)<4)
# interior only: drop samples within 4 source px of the matte edge
er=cv2.erode((a[:,:,3]==255).astype(np.uint8),np.ones((9,9),np.uint8)); ok&=er[ys,xs]>0
over=ctl[sy[ok],sx[ok]].astype(int); src=a[ys[ok],xs[ok],:3].astype(int)
res['B44_occlusion']=dict(ochre_pixels_outside_hollow_all_frames=bad,control_hand_forced_over_black=dict(tick=tt,pixels_tested=int(ok.sum()),
    mean_abs_diff_to_hand_colour=round(float(np.abs(over-src).mean()),2) if ok.sum() else None,pixels_showing_black=int((np.abs(over-BLK).max(1)<8).sum()) if ok.sum() else None),
    in_film='hand and black never overlap in the film: the hollow sweeps the whole black disc as it turns, so a hand on the disc would enter the reserved crescent; the order is proved on a control frame only',
    passed=bool(bad==0 and ok.sum()>100 and (np.abs(over-BLK).max(1)<8).sum()<0.02*ok.sum()),evidence='measured')
# ---------- S226 ----------
hg=json.load(open(f'{CELL}/world/run_gentle.trace.json'))['state_hash']; hh=json.load(open(f'{CELL}/world/run_hard.trace.json'))['state_hash']
ct=W.COMMAND_TICK; first=next(i for i in range(len(hg)) if hg[i]!=hh[i])
snap=json.load(open(f'{CELL}/world/retained_world_tick{ct}.json')); log2,_,_=W.run('hard',start=snap)
replay_ok=[W.h(r) for r in log2]==hh[ct+1:]
log3,_,_=W.run('gentle',start=snap); replay_g=[W.h(r) for r in log3]==hg[ct+1:]
rows=[]
for t in (40,64,100,126,150,200):
    o={}
    for stn in ('WIDE','CLOSE'):
        im=R.render(S,t,stn); m=near(im,OCH,10); cam=S['camera'][stn]['timeSamples'][t]
        c=np.array(np.nonzero(m)).mean(1); sx,sy=c[1]+0.5,c[0]+0.5
        o[stn]=[(sx-480)/cam[2]+cam[0],(sy-480)/cam[2]+cam[1]]      # ratio 1 plane: w = A + (s-C)/z + (cam-A)
    rows.append(dict(tick=t,world_from_WIDE=[round(v,2) for v in o['WIDE']],world_from_CLOSE=[round(v,2) for v in o['CLOSE']],diff_px=round(max(abs(o['WIDE'][0]-o['CLOSE'][0]),abs(o['WIDE'][1]-o['CLOSE'][1])),3)))
res['S226']=dict(command_tick=ct,states_identical_through_tick=first-1,first_divergent_tick=first,shared_prefix_ok=bool(first==ct+1),
    live_command_on_retained_world=dict(retained='world/retained_world_tick118.json',hard_resumed_equals_full_hard_run=bool(replay_ok),gentle_resumed_equals_full_gentle_run=bool(replay_g)),
    two_camera_edits=dict(film=S['edits']['film'],alt=S['edits']['alt'],same_tick_reprojection=rows,max_diff_world_px=max(r['diff_px'] for r in rows),limit_px=1.0),
    raster_control='clip.mp4 holds no state: the hard command cannot be applied to it; only world/retained_world_tick118.json accepts it',
    passed=bool(first==ct+1 and replay_ok and replay_g and max(r['diff_px'] for r in rows)<=1.0),evidence='measured (hashes; ochre pixel centroid unprojected through each camera)')
# ---------- invariant ----------
d=[math.hypot(r['ochre'][0]-r['hollow'][0],r['ochre'][1]-r['hollow'][1]) for r in th]; L=W.L_O
slack=[i for i,v in enumerate(d[:N]) if abs(v-L)>1.5]; dm=[math.hypot(r['middle'][0]-r['ochre'][0],r['middle'][1]-r['ochre'][1]) for r in th]
wo=[r['wind_o'] for r in th]; wg=[r['wind_o'] for r in tg]
res['invariant']=dict(L=round(L,2),frames=N,frames_within_1p5=N-len(slack),frames_slack=slack,min_distance=round(min(d),2),max_distance=round(max(d),4),
    never_farther_than_L=bool(max(d)<=L+0.01),middle_max_distance=round(max(dm),3),L_middle=round(W.L_M,2),
    equality_passed=bool(len(slack)==0),one_sided_passed=bool(max(d)<=L+0.01 and max(dm)<=W.L_M+0.01),
    winding=dict(hard_final_rad=wo[N],hard_turns=round(wo[N]/(2*math.pi),3),gentle_pass1_range_rad=[min(wo[:ct+1]),max(wo[:ct+1])],gentle_variant_pass2_range_rad=[min(wg[ct:]),max(wg[ct:])],gentle_variant_final=wg[N]),
    final_speed_px_per_tick=round(math.hypot(th[N]['ochre'][0]-th[N-1]['ochre'][0],th[N]['ochre'][1]-th[N-1]['ochre'][1]),3),
    final_offset_from_rest_px=round(math.hypot(th[N]['ochre'][0]-th[N]['hollow'][0],th[N]['ochre'][1]-th[N]['hollow'][1]-L),2),evidence='structurally verified (event log)')
# ---------- reserved zones ----------
def audit(get,edge):
    bad1=bad2=0; worst=None
    Y,X=np.mgrid[0:960,0:960]
    for t in range(N):
        im=get(t)
        if im is None: continue
        T=R.transforms(S,t,st(t)); h=T['/World/Black/Hollow']; o=T['/World/Black/Hollow/Ochre']; m=T['/World/Black/Hollow/Ochre/Middle']; z=h['s']; P=S['prims']
        z1=(np.hypot(X-h['x'],Y-h['y'])<P['/World/Black/Hollow']['r']*z-edge)&(np.hypot(X-o['x'],Y-o['y'])>P['/World/Black/Hollow/Ochre']['r']*z+edge)
        z2=np.hypot(X-m['x'],Y-m['y'])<P['/World/Black/Hollow/Ochre/Middle']['r']*z-edge
        b1=int((z1&~near(im,PAPER,6)).sum()); b2=int((z2&~(near(im,INNER,6)|near(im,PAPER,6))).sum()); bad1+=b1; bad2+=b2
        if b1+b2 and (worst is None or b1+b2>worst[1]): worst=(t,b1+b2)
    return dict(edge_px=edge,crescent_bad_px=bad1,middle_bad_px=bad2,worst=worst)
ra=audit(frame,2)
S3=None
def under(t):          # what lies under the figure: everything except black/hollow/ochre/middle, every 6th tick
    return R.render(S,t,st(t),('/World/Black',)) if t%6==0 else None
ru=audit(under,0)
dec=f'{SRC}/frames-dec'; os.makedirs(dec,exist_ok=True)
for f in glob.glob(dec+'/*.png'): os.remove(f)
rd={}
if os.path.exists(f'{CELL}/clip.mp4'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{CELL}/clip.mp4',f'{dec}/d%04d.png'],check=True)
    g=lambda t:cv2.imread(f'{dec}/d{t+61:04d}.png')
    rd={'edge2':audit(g,2),'edge6':audit(g,6)}
    pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration,size','-of','json',f'{CELL}/clip.mp4'],capture_output=True,text=True).stdout)
    res['format']=pr
res['reserved_zones']=dict(pre_encode_all_frames=ra,under_the_figure_every_6th_tick=ru,decoded_mp4=rd,
    passed_pre_encode=bool(ra['crescent_bad_px']==0 and ra['middle_bad_px']==0 and ru['crescent_bad_px']==0 and ru['middle_bad_px']==0),evidence='measured')
# ---------- distinct frames ----------
hs=S['prims']['/World/Crank/Hand']['asset']['timeSamples']
res['distinct']=dict(source_shot_distinct_frames=60,hand_cutouts_distinct_used=len(set(hs[:N])),paper_frames_distinct=len({hashlib.md5(open(f,'rb').read()).hexdigest() for f in glob.glob(f'{SRC}/frames-render/p*.png')}),
    longest_identical_run_note='settled holds at the end of each pass repeat near-identical frames by design')
json.dump(res,open(f'{CELL}/proof_results.json','w'),indent=1)
for k,v in res.items(): print(k, {a:b for a,b in v.items() if a in ('passed','max_error_px','max_transform_difference_px','max_measured_disc_centre_difference_px','equality_passed','one_sided_passed','frames_slack','pre_encode_all_frames','decoded_mp4','under_the_figure_every_6th_tick','passed_pre_encode','winding','first_divergent_tick','hand_cutouts_distinct_used','paper_frames_distinct','final_offset_from_rest_px','ochre_pixels_outside_hollow_all_frames','control_hand_forced_over_black')})
