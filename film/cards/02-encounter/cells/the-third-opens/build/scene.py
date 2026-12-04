#!/usr/bin/env python3
"""scene.py - cell 3, the-third-opens (film 0:25-0:38, 312 frames at 24 fps).
B1 Gilliam cut-out rig: hinged paper pieces with pivots, stepped poses (12/s), held impact frames.
  python3 build/scene.py cut      -> cuts the pieces (layers/*.png + layers/pieces.json)
  python3 build/scene.py trace    -> writes trace.json (acts, poses, overlap state per frame)
  python3 build/scene.py render   -> sources/the-third-opens/picture.mp4, stats.json (adds measured lens area to trace.json)
  python3 build/scene.py render --control-nolens -> picture with the overlap never opened (S229 control), stats_nolens.json
  python3 build/scene.py test 0,60,96 -> sources/the-third-opens/test.jpg
Source mattes (frame-by-frame grabCut cuts of the two inhabitants) are read from ../who-is-in-front/layers
(cell 2 made them; they are not copied here). Pieces cut here: man body / head / arm, camera-and-tripod kit,
boy body / head.  Segmentation is cv2.grabCut (cell 2) plus hand-placed polygon cuts (here); no SAM model is installed."""
import cv2, numpy as np, json, os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','the-third-opens')); os.makedirs(SRC,exist_ok=True)
C2=os.path.abspath(os.path.join(CELL,'..','who-is-in-front','layers')); LAY=os.path.join(CELL,'layers')
W=960; N=312
COL={'paper':(251,243,234),'ochre':(196,146,51),'green':(30,75,64),'black':(32,29,23)}
FILL={'OCHRE':COL['ochre'],'GREEN':COL['green'],'BLACK':COL['black'],'PAPER':COL['paper']}
OC=(352.9,410.3,214.1); GC=(601.3,406.3,214.9)
ix=json.load(open(os.path.join(C2,'index.json')))
def matte(name,i):
    r=ix[name][i]; p=cv2.imread(os.path.join(C2,r['file']),cv2.IMREAD_UNCHANGED); return r,p[:,:,0].copy(),p[:,:,3].copy()
# ---------------------------------------------------------------- piece cuts (crop coordinates of the named matte)
PIECES={
 # man, upright frame m050 of THE PHOTOGRAPHER (matte index 0)
 'cam':   {'matte':('man',0),'polys':[[(0,0),(64,0),(66,34),(88,28),(90,40),(66,50),(52,64),(40,60),(28,62),(10,46),(0,30)]],'pivot':(40,62),'set_down_offset':(14,30)},  # camera and cloth
 'kit':   {'matte':('man',0),'polys':[[(60,88),(78,88),(139,222),(139,240),(116,230),(84,168),(70,130),(60,112)]],             # two front legs (one connected piece)
           'pivot':(68,96)},                                                                                                    # tripod head: the legs swing about it
 'backleg':{'matte':('man',0),'polys':[[(46,136),(60,136),(66,184),(52,186)]],'pivot':(52,140),'discard':True},                # third leg, seen between his legs: cut away and not used (r0 left it floating)
 'mhead': {'matte':('man',0),'polys':[[(46,56),(60,50),(76,52),(78,70),(72,86),(52,88),(44,76)]],'pivot':(56,86)},
 'mbody': {'matte':('man',0),'minus':['cam','kit','mhead','backleg'],'pivot':(48,246)},
 # arm: forearm and sleeve from the bent frame m073 (matte index 23)
 'marm':  {'matte':('man',23),'polys':[[(38,70),(58,68),(74,100),(86,128),(76,138),(60,120),(42,100)]],'pivot':(46,78),'attach_on_mbody':(50,98)},
}
BOY_HEAD_ROWS=52   # head = pixels above this crop row (neck), boy mattes 13..16
def poly_mask(shape,polys):
    m=np.zeros(shape,np.uint8)
    for p in polys: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    return m
def cut():
    os.makedirs(LAY,exist_ok=True); rec={}
    masks={}
    for n,d in PIECES.items():
        r,g,a=matte(*d['matte'])
        if 'polys' in d: masks[n]=poly_mask(a.shape,d['polys'])
    for n,d in PIECES.items():
        r,g,a=matte(*d['matte'])
        if 'minus' in d:
            m=np.full(a.shape,255,np.uint8)
            for o in d['minus']: m[masks[o]>0]=0
        else: m=masks[n]
        al=np.minimum(a,m)
        if d.get('discard'): continue
        nc,lab,stt,_=cv2.connectedComponentsWithStats((al>127).astype(np.uint8),connectivity=8)   # keep one connected piece: no loose scraps
        if nc>2:
            keep=1+int(np.argmax(stt[1:,cv2.CC_STAT_AREA])); al=np.where(lab==keep,al,0).astype(np.uint8)
        ncomp=cv2.connectedComponents((al>127).astype(np.uint8),connectivity=8)[0]-1
        cv2.imwrite(os.path.join(LAY,n+'.png'),np.dstack([g,g,g,al]))
        rec[n]={'file':n+'.png','source_matte':r['file'],'src_frame':r['src_frame'],'crop_origin_in_640x480':[r['x0'],r['y0']],
                'polygons_crop_px':d.get('polys'),'minus':d.get('minus'),'pivot_crop_px':d['pivot'],'area_px':int((al>127).sum()),'connected_components':int(ncomp),
                'attach_on_mbody':d.get('attach_on_mbody')}
    for i in range(13,17):   # only the four boy mattes the timeline uses (b067-b070)
        r,g,a=matte('boy',i); h=a.copy(); h[BOY_HEAD_ROWS:]=0; b=a.copy(); b[:BOY_HEAD_ROWS-8]=0   # body keeps 8 rows of neck under the head so the hinge never opens a slit
        cv2.imwrite(os.path.join(LAY,f'bhead_{i:02d}.png'),np.dstack([g,g,g,h])); cv2.imwrite(os.path.join(LAY,f'bbody_{i:02d}.png'),np.dstack([g,g,g,b]))
        ys,xs=np.where(a[BOY_HEAD_ROWS-3:BOY_HEAD_ROWS+3]>127); px=int(xs.mean()) if len(xs) else r['w']//2
        rec[f'bhead_{i:02d}']={'file':f'bhead_{i:02d}.png','source_matte':r['file'],'src_frame':r['src_frame'],'crop_origin_in_640x480':[r['x0'],r['y0']],
                               'cut':f'rows above crop y={BOY_HEAD_ROWS}','pivot_crop_px':[px,BOY_HEAD_ROWS],'area_px':int((h>127).sum())}
        rec[f'bbody_{i:02d}']={'file':f'bbody_{i:02d}.png','source_matte':r['file'],'src_frame':r['src_frame'],'crop_origin_in_640x480':[r['x0'],r['y0']],
                               'cut':f'rows from crop y={BOY_HEAD_ROWS-8} down','pivot_crop_px':[px,BOY_HEAD_ROWS],'area_px':int((b>127).sum())}
    json.dump(rec,open(os.path.join(LAY,'pieces.json'),'w'),indent=1); print('cut',len(rec),'pieces')
# ---------------------------------------------------------------- timeline: acts -> stepped parameters
def step(keys,f):
    v=None
    for k in sorted(keys):
        if k<=f: v=keys[k]
    return v
K={  # every key is a pose change on the 2-frame grid (12 poses/s); values hold until the next key. r1 timeline.
 'm_pose': {**{2*i:23-i for i in range(24)}},
 'm_rig':  {0:0,48:1},                 # 1 = hinged pieces. At 48 the pieces sit exactly where the last matte was (same pixels): the switch is not an event
 'cam_off':{0:0,50:0.5,52:1.0},        # the camera is lowered onto the tripod head in two poses; it lands (blow) on 52
 'kit_front':{0:0,108:1,140:0,208:1},  # 1 while he holds the tripod in front of his body
 'm_follow': {0:0},
 'arm_front':{0:0,144:1,188:0},      # the arm is in front of the torso while he uses it
 'm_dx': {0:0,54:-8,56:-20,58:-32,60:-40, 108:-26,110:-12, 118:-4, 134:-12, 144:8,146:20,148:32,150:42, 166:30,168:20,170:10, 184:0,186:-10, 208:-36, 210:-36,212:-38,214:-40, 216:-18, 222:-44, 226:-36, 254:-36,256:-38,258:-40, 264:-18, 270:-44, 274:-36},
 'm_dy':   {0:0,54:-7,56:-9,58:-5,60:0},
 'm_rot': {0:0,54:-4,56:-7,60:-2,64:0, 112:2,116:4,118:8, 134:3,138:0, 144:3,148:6,150:10, 166:6,170:0, 172:-2, 184:0, 210:-2,212:-4,214:-5, 216:12, 222:-5, 226:0, 254:-2,256:-4,258:-5, 264:12, 270:-5, 274:0},
 'arm': {0:40, 144:6,146:-22,148:-48,150:-58, 166:-58,168:-62,170:-70,172:-77, 184:-40,186:0,188:40},
 'mhead':  {0:0,60:-8,72:0, 118:8,134:4,140:0, 150:4,166:0,172:10, 184:0, 190:-10,204:0, 214:-8,216:10,222:-16,226:0, 240:-10,250:0, 258:-8,264:10,270:-16,274:0,276:-12,278:-24},
 'kit_dx': {0:0, 118:18, 134:0,136:-12,138:-36, 208:'T-14', 210:'T-22',212:'T-32',214:'T-40', 216:'T+0', 222:'T-30', 226:'T-14', 254:'T-22',256:'T-32',258:'T-40', 264:'T+0', 270:'T-30', 274:'T-14'},
 'kit_dy': {0:0, 208:-10, 210:-16,212:-22,214:-28, 216:-10, 222:-16, 226:-10, 254:-16,256:-22,258:-28, 264:-10, 270:-16, 274:-10},
 'kit_rot':{0:0, 112:-22,114:-44,116:-64, 134:-44,136:-22,138:0, 208:-2, 210:3,212:8,214:14, 216:-8, 222:4, 226:-2, 254:3,256:8,258:14, 264:-8, 270:4, 274:-2},
 # boy: strains to 71, looks 72-83, pulls back 84-96 footfall 96
 'b_pose': {0:16,84:15,88:14,92:13,96:13, 184:14,186:15,188:16, 204:15,206:14,208:13, 234:14,236:13,238:13, 240:15, 246:14, 250:13, 254:14,256:13, 264:15, 270:14, 274:13},
 'b_dx': {0:0,84:10,88:22,92:36,96:'R+0', 184:'I+60',186:'I+36',188:'I+14',190:'I+0', 204:'I+30',206:'I+70',208:'R+0', 234:'R+8',236:'R+16',238:'R+24', 240:'T+0', 246:'R+20', 250:'R+0', 254:'R+8',256:'R+16',258:'R+24', 264:'T+0', 270:'R+20', 274:'R+0'},
 'bhead':  {0:0,72:5,76:10,80:14, 108:8, 118:14,134:8, 150:16,166:8, 184:0,190:-6,204:4,208:8, 216:16,226:8, 238:12,240:-10,246:20,250:8, 258:12,264:-10,270:20,274:8,276:16,278:26},
 'mow_rot':{0:42},
}
EASE_M=[12,24,36]; STRAIN_B=[6,18,30,42,54,66]   # the man eases off in three audible stages while he straightens; the boy's strain pulses (3 px toward the lens) while he still pushes
ACTS={ # frame -> [(who, act)]
 0:[('M','STRAIGHTEN')],52:[('M','HANDS_OFF')],54:[('M','STEP_BACK')],60:[('M','FOOTFALL_YIELD')],
 72:[('B','LOOK'),('B','STOP_PUSH')],84:[('B','PULL_BACK')],96:[('B','FOOTFALL_YIELD')],
 108:[('M','GRIP_KIT')],112:[('M','PUSH_TRIPOD_IN')],134:[('M','PULL_TRIPOD_BACK')],144:[('M','REACH_ARM_IN')],166:[('M','PULL_ARM_BACK')],172:[('M','LOOK_AT_HAND')],
 184:[('B','PUSH_MOWER_IN')],204:[('B','PULL_MOWER_BACK')],208:[('M','GRIP_KIT')],
 210:[('M','WIND_UP')],216:[('M','RAP')],222:[('M','RECOIL')],234:[('B','WIND_UP')],240:[('B','BUMP')],246:[('B','RECOIL')],
 254:[('M','WIND_UP'),('B','WIND_UP')],264:[('M','RAP'),('B','BUMP')],270:[('M','RECOIL'),('B','RECOIL')],276:[('M','TURN_HEAD_TO_PAPER'),('B','TURN_HEAD_TO_PAPER')]}
for f in EASE_M: ACTS.setdefault(f,[]).append(('M','EASE_OFF'))
for f in STRAIN_B: ACTS.setdefault(f,[]).append(('B','STRAIN'))
def overlap_at(f): return 'BLACK' if f<60 else ('GREEN' if f<96 else 'PAPER')
# ---------------------------------------------------------------- geometry and drawing
_dc={}
def disc_alpha(c):
    if c not in _dc:
        S=4; m=np.zeros((W*S,W*S),np.uint8); cv2.circle(m,(int(round((c[0]+0.5)*S)),int(round((c[1]+0.5)*S))),int(round(c[2]*S)),255,-1)
        _dc[c]=cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
    return _dc[c]
yy,xx=np.mgrid[0:W,0:W]
hO=((xx-OC[0])**2+(yy-OC[1])**2)<=OC[2]**2; hG=((xx-GC[0])**2+(yy-GC[1])**2)<=GC[2]**2
LENS=hO&hG; CROSS=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)); LENS_D=cv2.dilate(LENS.astype(np.uint8),CROSS)>0   # holdout = lens plus its 4-neighbours (keeps the antialiased arc clean)
aO=disc_alpha(OC); aG=disc_alpha(GC); OWN_O=(aO>=0.999)&(~LENS_D); OWN_G=(aG>=0.999)&(~LENS_D)
def A(M): return np.vstack([np.asarray(M,np.float64).reshape(2,3),[0,0,1]])
def T(dx,dy): return np.array([[1,0,dx],[0,1,dy],[0,0,1.]])
def R(p,deg):
    t=np.deg2rad(deg); c,s=np.cos(t),np.sin(t); return np.array([[c,-s,p[0]-c*p[0]+s*p[1]],[s,c,p[1]-s*p[0]-c*p[1]],[0,0,1.]])
def place(g,a,M):
    M=np.float32(M[:2]); return (cv2.warpAffine(g,M,(W,W),flags=cv2.INTER_LANCZOS4,borderValue=0),
                                 cv2.warpAffine(a,M,(W,W),flags=cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255.)
_pc={}
def piece(n):
    if n not in _pc:
        p=cv2.imread(os.path.join(LAY,n+'.png'),cv2.IMREAD_UNCHANGED); _pc[n]=(p[:,:,0].copy(),p[:,:,3].copy())
    return _pc[n]
MS=1.55; BS=1.5; RIG_SCALE=1.0   # r1: no scale change at the switch to hinged pieces
def SC(p,k): return np.array([[k,0,p[0]*(1-k)],[0,k,p[1]*(1-k)],[0,0,1.]])
def man_base(i):      # cell 2's placement at its last frame (fig_front_x 389.4, pen 38): crop -> stage
    r=ix['man'][i]; tx=389.4+38-MS*(236-r['x0']); ty=OC[1]+168-MS*(291-r['y0'])
    return np.array([[MS,0,round(tx)],[0,MS,round(ty)],[0,0,1.]])
def boy_base(i,dx):   # mirrored; bbox left edge at 592+dx, feet on the feet line
    r=ix['boy'][i]; left=592+dx; top=GC[1]+186-BS*r['h']
    return np.array([[-BS,0,round(left)+BS*r['w']],[0,BS,round(top)],[0,0,1.]])
def hinge(al):
    ys,xs=np.where(al[:al.shape[0]*2//3]>100); hx=xs.min(); hy=ys[xs<=hx+3].mean(); return hx,hy
def mower_M(i,dx,rot):
    r=ix['boy'][i]; rm,gm0,am0=matte('mower',i); hx0,hy0=hinge(am0)
    k2=4; rm2,gm,am=matte('mower',k2); hx,hy=hinge(am)   # one sunlit mower matte (b058), hinged at his hands in every pose
    Tm=T(rm['x0']-r['x0']+hx0-hx,rm['y0']-r['y0']+hy0-hy)
    return gm,am,boy_base(i,dx)@Tm@R((hx,hy),rot)
def sprites(P):
    """returns list of (name, world, grey, alpha) before holdout"""
    out=[]
    if P['m_rig']==0:
        r,g,a=matte('man',P['m_pose']); M=T(P['m_off'],0)@man_base(P['m_pose']); out.append(('man','O',)+place(g,a,M))
    else:
        B0=man_base(0); bp=PIECES['mbody']['pivot']
        Mb=T(P['m_dx'],P['m_dy'])@B0@R(bp,P['m_rot'])@SC(bp,RIG_SCALE)
        Mk=T(P['kit_dx'],P['kit_dy'])@B0@R(PIECES['kit']['pivot'],P['kit_rot']); so=PIECES['cam']['set_down_offset']; c=P['cam_off']
        g,a=piece('kit'); kit=[('kit','O',)+place(g,a,Mk)]
        g,a=piece('cam'); kit.append(('cam','O',)+place(g,a,Mk@T(so[0]*c,so[1]*c)))
        d=PIECES['marm']; at=d['attach_on_mbody']; pv=d['pivot']
        g,a=piece('marm'); arm=[('marm','O',)+place(g,a,Mb@T(at[0]-pv[0],at[1]-pv[1])@R(pv,P['arm']))]   # the arm hangs behind the torso until it is used
        g,a=piece('mbody'); body=[('mbody','O',)+place(g,a,Mb)]
        g,a=piece('mhead'); head=[('mhead','O',)+place(g,a,Mb@R(PIECES['mhead']['pivot'],P['mhead']))]
        ab=(body+arm) if P['arm_front'] else (arm+body)
        out+= (ab+kit+head) if P['kit_front'] else (kit+ab+head)
    i=P['b_pose']; pj=json.load(open(os.path.join(LAY,'pieces.json'))) if 'pj' not in _pc else _pc['pj']; _pc['pj']=pj
    gm,am,Mm=mower_M(i,P['b_dx']+P['b_off'],P['mow_rot']); out.append(('mower','G',)+place(gm,am,Mm))
    Mb=boy_base(i,P['b_dx']+P['b_off'])
    g,a=piece(f'bbody_{i:02d}'); out.append(('bbody','G',)+place(g,a,Mb))
    g,a=piece(f'bhead_{i:02d}'); out.append(('bhead','G',)+place(g,a,Mb@R(pj[f'bhead_{i:02d}']['pivot_crop_px'],P['bhead'])))
    return out
def held(P,names,own):
    h=v=0
    for n,w,g,a in sprites(P):
        if n in names: m=(a>0.5)&own; h+=int((m&LENS_D).sum()); v+=int(m.sum())
    return h,v
def base_P(f):
    P={k:step(v,f) for k,v in K.items()}; P['m_off']=P['b_off']=0
    for k in ('kit_dx','b_dx','m_dx'):
        if isinstance(P[k],str): P[k]=0
    return P
def params(f,res):
    P={k:step(v,f) for k,v in K.items()}
    P['m_off']=0; P['b_off']=-3 if any(0<=f-s<6 for s in STRAIN_B) else 0
    for k in ('kit_dx','b_dx'):
        v=P[k]
        if isinstance(v,str): P[k]=res[k][{'T':'TOUCH','R':'REST','I':'IN'}[v[0]]]+int(v[1:])
    if P['m_follow']: P['m_dx']=P['m_dx']+P['kit_dx']
    return P
def resolve():
    """contact positions found from the cut-outs themselves (the arc is where the object first meets the lens)"""
    P=base_P(264); P['kit_front']=1; kt=None
    for d in range(-160,120):                                   # tripod, in its striking pose: last shift before its feet meet the lens
        P['kit_dx']=d
        if held(P,('kit','cam'),aO>=0.999)[0]>0: break
        kt=d
    bts={}
    for i in (13,14,15,16):
        P=base_P(264); P['b_pose']=i; last=None
        for d in range(200,-200,-1):
            P['b_dx']=d
            if held(P,('mower',),aG>=0.999)[0]>0: break
            last=d
        bts[i]=last
    rest=max(bts.values())+14
    P=base_P(190); P['b_pose']=16; bin_=bts[16]; share=0                  # how far the mower goes in: until well over half of it is across, the boy himself never
    for d in range(bts[16],bts[16]-160,-2):
        P['b_dx']=d
        if held(P,('bbody','bhead'),aG>=0.999)[0]>0: break
        h,v=held(P,('mower',),aG>=0.999); bin_=d; share=h/max(v,1)
        if share>=0.62: break
    return {'kit_dx':{'TOUCH':kt},'b_dx':{'TOUCH':bts[15],'REST':rest,'IN':bin_,'mower_share_across_at_IN':round(share,3),'touch_by_pose':bts}}
def make_trace():
    res=resolve(); rows=[]; prev=None
    for f in range(N):
        P=params(f,res); ov=overlap_at(f); ev={'M':[],'B':[]}
        for who,act in ACTS.get(f,[]): ev[who].append(act)
        rows.append({'f':f,'film_t':round(25+f/24,4),'overlap':ov,'overlap_changed':prev is not None and ov!=prev,
                     'discs':{'ochre':OC,'green':GC},
                     'objects':[{'id':'M','events':ev['M'],'push':f<60,**{k:P[k] for k in ('m_pose','m_rig','m_dx','m_dy','m_rot','arm','mhead','kit_dx','kit_dy','kit_rot','kit_front','arm_front','m_follow','cam_off','m_off')}},
                                {'id':'B','events':ev['B'],'push':f<72,**{k:P[k] for k in ('b_pose','b_dx','bhead','mow_rot','b_off')}}]})
        prev=ov
    json.dump({'fps':24,'cell':'the-third-opens','film_frames':[600,911],'contact_positions':res,
               'note':'overlap state changes only on FOOTFALL_YIELD acts; lens_area_px and third_gain are added by render (measured from the rendered frame).','frames':rows},
              open(os.path.join(CELL,'trace.json'),'w'))
    print('trace',N,res)
def row_params(row):
    P={}; [P.update({k:v for k,v in o.items() if k not in('id','events','push')}) for o in row['objects']]; return P
def measure_lens(img):
    """lens area measured from the rendered picture: paper-coloured pixels that are enclosed (not connected to the frame border)"""
    d=np.abs(img.astype(np.int16)-np.array(COL['paper'],np.int16)).max(axis=2)<=6
    d=cv2.erode(d.astype(np.uint8),np.ones((3,3),np.uint8))
    n,lab=cv2.connectedComponents(d,connectivity=4)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))
    cnt=np.bincount(lab.ravel(),minlength=n); return int(sum(cnt[i] for i in range(1,n) if i not in border))
P3=lambda c: np.array(c,np.float32)
def compose(row,force_fill=None,holdout=True):
    P=row_params(row); fill=P3(FILL[force_fill or row['overlap']])
    aO3=aO[...,None]; aG3=aG[...,None]
    img=P3(COL['paper'])*(1-aO3)*(1-aG3)+P3(COL['ochre'])*aO3*(1-aG3)+P3(COL['green'])*aG3*(1-aO3)+fill*aO3*aG3
    st={'f':row['f'],'fig_px_in_lens':0,'held_out_px':{},'h':{},'lum':{},'visible_px':{}}
    vis={}
    for n,w,g,a in sprites(P):
        own=OWN_O if w=='O' else OWN_G; disc=(aO>=0.999) if w=='O' else (aG>=0.999)
        pre=a>0.5; st['held_out_px'][n]=int((pre&disc&LENS_D).sum())
        if holdout: a=a*own
        else: a=a*disc
        img=img*(1-a[...,None])+g.astype(np.float32)[...,None]*a[...,None]
        st['fig_px_in_lens']+=int((a>0)[LENS].sum()); vis[n]=a>0.5
        st['visible_px'][n]=int(vis[n].sum()); st['lum'][n]=float((g*a).sum()/max(a.sum(),1))
    for grp,ns in (('man',('man','mbody','mhead','marm')),('boy',('bbody','bhead'))):
        m=np.zeros((W,W),bool)
        for n in ns:
            if n in vis: m|=vis[n]
        ys=np.where(m.any(axis=1))[0]; st['h'][grp]=int(ys.max()-ys.min()+1) if len(ys) else 0
    out=np.clip(img+0.5,0,255).astype(np.uint8)
    st['lens_area_px']=measure_lens(out)
    return out,st,vis
def enc(path):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-r','24',path],stdin=subprocess.PIPE)
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='cut': cut()
    elif cmd=='trace': make_trace()
    elif cmd=='test':
        tr=json.load(open(os.path.join(CELL,'trace.json')))['frames']; fs=[int(x) for x in sys.argv[2].split(',')]
        tiles=[cv2.resize(compose(tr[f])[0],(480,480),interpolation=cv2.INTER_AREA) for f in fs]
        for t,f in zip(tiles,fs): cv2.putText(t,str(f),(6,20),0,0.6,(255,0,0),2)
        rws=[np.hstack(tiles[i:i+4]+[np.full((480,480,3),255,np.uint8)]*(4-len(tiles[i:i+4]))) for i in range(0,len(tiles),4)]
        cv2.imwrite(os.path.join(SRC,sys.argv[3] if len(sys.argv)>3 else 'test.jpg'),cv2.cvtColor(np.vstack(rws),cv2.COLOR_RGB2BGR))
    elif cmd=='render':
        ctl='--control-nolens' in sys.argv
        T_=json.load(open(os.path.join(CELL,'trace.json'))); rows=T_['frames']
        p=enc(os.path.join(SRC,'picture_nolens.mp4' if ctl else 'picture.mp4')); stats=[]
        fd=os.path.join(SRC,'frames-pre'); os.makedirs(fd,exist_ok=True)
        full=max(1,measure_lens(compose(rows[100])[0]))
        for row in rows:
            img,st,vis=compose(row,force_fill=('GREEN' if (ctl and row['overlap']=='PAPER') else None)); stats.append(st); p.stdin.write(img.tobytes())
            if not ctl:
                row['lens_area_px']=st['lens_area_px']; row['third_gain']=round(st['lens_area_px']/full,5)
                cv2.imwrite(os.path.join(fd,f"f{row['f']:03d}.png"),cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
        p.stdin.close(); p.wait()
        json.dump(stats,open(os.path.join(SRC,'stats_nolens.json' if ctl else 'stats.json'),'w'))
        if not ctl: T_['lens_area_full_px']=full; json.dump(T_,open(os.path.join(CELL,'trace.json'),'w'))
        print('rendered',len(stats),'control' if ctl else '','lens full',full)
