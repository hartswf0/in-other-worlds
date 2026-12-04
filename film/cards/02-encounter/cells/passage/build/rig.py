#!/usr/bin/env python3
"""rig.py - cell 4 (passage): stage geometry and the cut-paper rig.
The man / boy / mower / camera-and-tripod pieces are the ones cell 2 (who-is-in-front/layers, grabCut frame mattes)
and cell 3 (the-third-opens/layers, hinged pieces) cut; they are READ from those folders, not copied.
Placement functions are copied from cells/the-third-opens/build/scene.py (so the first frame here equals its last)
and extended: the mower and the kit can leave their owner's hands (own transform), which cell 3 never needed.
Segmentation everywhere is cv2.grabCut / thresholds / hand polygons; no SAM model is installed."""
import cv2, numpy as np, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'..','..'))
SRC=os.path.join(CARD,'sources','passage'); os.makedirs(SRC,exist_ok=True)
C2=os.path.join(CARD,'cells','who-is-in-front','layers'); C3=os.path.join(CARD,'cells','the-third-opens','layers'); LAY=os.path.join(CELL,'layers')
W=960
COL={'paper':(251,243,234),'ochre':(196,146,51),'green':(30,75,64),'ink':(20,20,18)}
OC=(352.9,410.3,214.1); GC=(601.3,406.3,214.9)
ix=json.load(open(os.path.join(C2,'index.json'))); pj=json.load(open(os.path.join(C3,'pieces.json')))
PIV={'cam':(40,62),'kit':(124,226),'mhead':(56,86),'mbody':(48,246),'marm':(46,78)}; CAM_SET=(14,30); ARM_AT=(40,86)
_mc={}
def matte(name,i):
    if (name,i) not in _mc:
        r=ix[name][i]; p=cv2.imread(os.path.join(C2,r['file']),cv2.IMREAD_UNCHANGED); _mc[(name,i)]=(r,p[:,:,0].copy(),p[:,:,3].copy())
    return _mc[(name,i)]
_pc={}
def piece(n,d=C3):
    if n not in _pc:
        p=cv2.imread(os.path.join(d,n+'.png'),cv2.IMREAD_UNCHANGED); _pc[n]=(p[:,:,0].copy(),p[:,:,3].copy())
    return _pc[n]
def disc_alpha(c):
    S=4; m=np.zeros((W*S,W*S),np.uint8); cv2.circle(m,(int(round((c[0]+0.5)*S)),int(round((c[1]+0.5)*S))),int(round(c[2]*S)),255,-1)
    return cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
yy,xx=np.mgrid[0:W,0:W]
dO=np.sqrt((xx-OC[0])**2+(yy-OC[1])**2); dG=np.sqrt((xx-GC[0])**2+(yy-GC[1])**2)
hO=dO<=OC[2]; hG=dG<=GC[2]
LENS=hO&hG; LENS_D=cv2.dilate(LENS.astype(np.uint8),np.ones((3,3),np.uint8))>0
aO=disc_alpha(OC); aG=disc_alpha(GC); OWN_O=(aO>=0.999)&(~LENS); OWN_G=(aG>=0.999)&(~LENS)   # cut exactly at the arc (cell 3 cut 1 px outside it; the lens pixels themselves are untouched either way)
DISCS_D=cv2.dilate(((aO>0)|(aG>0)).astype(np.uint8),np.ones((5,5),np.uint8))>0     # type may not touch this
LENS_IN=cv2.erode(LENS.astype(np.uint8),np.ones((5,5),np.uint8))>0                  # "all pixels inside" test, 2 px margin
def T(dx,dy): return np.array([[1,0,dx],[0,1,dy],[0,0,1.]])
def R(p,deg):
    t=np.deg2rad(deg); c,s=np.cos(t),np.sin(t); return np.array([[c,-s,p[0]-c*p[0]+s*p[1]],[s,c,p[1]-s*p[0]-c*p[1]],[0,0,1.]])
def S(s): return np.array([[s,0,0],[0,s,0],[0,0,1.]])
def place(g,a,M):
    M=np.float32(M[:2]); return (cv2.warpAffine(g,M,(W,W),flags=cv2.INTER_LANCZOS4,borderValue=0),
                                 cv2.warpAffine(a,M,(W,W),flags=cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255.)
MS=1.55; BS=1.5
def man_base(i):
    r=ix['man'][i]; tx=389.4+38-MS*(236-r['x0']); ty=OC[1]+168-MS*(291-r['y0'])
    return np.array([[MS,0,round(tx)],[0,MS,round(ty)],[0,0,1.]])
def boy_base(i,dx):
    r=ix['boy'][i]; left=592+dx; top=GC[1]+186-BS*r['h']
    return np.array([[-BS,0,round(left)+BS*r['w']],[0,BS,round(top)],[0,0,1.]])
def hinge(al):
    ys,xs=np.where(al[:al.shape[0]*2//3]>100); hx=xs.min(); hy=ys[xs<=hx+3].mean(); return hx,hy
def mower_M(i,dx,rot):
    r=ix['boy'][i]; rm,gm0,am0=matte('mower',i); hx0,hy0=hinge(am0)
    rm2,gm,am=matte('mower',4); hx,hy=hinge(am)
    Tm=T(rm['x0']-r['x0']+hx0-hx,rm['y0']-r['y0']+hy0-hy)
    return gm,am,boy_base(i,dx)@Tm@R((hx,hy),rot)
def stage_centre(a,M):
    ys,xs=np.where(a>127); c=M@np.array([xs.mean(),ys.mean(),1.]); return c[0],c[1]
def kit_M(P):
    """camera-and-tripod: standing (cell 3 placement) then carried: lifted, turned about its stage centre, moved"""
    B0=man_base(0); Mk=T(P['kit_dx'],P.get('kit_dy',0))@B0@R(PIV['kit'],P['kit_rot'])
    if P.get('kit_turn',0):
        g,a=piece('kit'); cx,cy=stage_centre(a,Mk); Mk=R((cx,cy-40),P['kit_turn'])@Mk
    return Mk
def sprites(P):
    """list of (name, world, grey, alpha) before holdout. Entities that are gone (rewritten) are simply not in P['present']."""
    out=[]; pres=P['present']
    B0=man_base(0); Mb=T(P['m_dx'],P['m_dy'])@B0@R(PIV['mbody'],P['m_rot'])
    if 'kit' in pres:
        Mk=kit_M(P)
        g,a=piece('kit'); out.append(('kit','O',)+place(g,a,Mk))
        g,a=piece('cam'); out.append(('cam','O',)+place(g,a,Mk@T(*CAM_SET)))
    g,a=piece('mbody'); out.append(('mbody','O',)+place(g,a,Mb))
    g,a=piece('marm'); out.append(('marm','O',)+place(g,a,Mb@T(ARM_AT[0]-PIV['marm'][0],ARM_AT[1]-PIV['marm'][1])@R(PIV['marm'],P['arm'])))
    g,a=piece('mhead'); out.append(('mhead','O',)+place(g,a,Mb@R(PIV['mhead'],P['mhead'])))
    i=P['b_pose']
    if 'mower' in pres:
        gm,am,Mm=mower_M(i,P['b_dx'],P['mow_rot'])
        if P.get('mow_free'):                      # released / carried: own stage transform, frozen from the hand pose
            gm,am,Mm=mower_M(P['mow_free']['pose'],P['mow_free']['b_dx'],P['mow_rot'])
        cx,cy=stage_centre(am,Mm); Mm=T(P.get('mow_dx',0),P.get('mow_dy',0))@R((cx,cy),P.get('mow_turn',0))@Mm
        out.append(('mower','G',)+place(gm,am,Mm))
    Mbb=boy_base(i,P['b_dx'])
    g,a=piece(f'bbody_{i:02d}'); out.append(('bbody','G',)+place(g,a,Mbb))
    g,a=piece(f'bhead_{i:02d}'); out.append(('bhead','G',)+place(g,a,Mbb@R(pj[f'bhead_{i:02d}']['pivot_crop_px'],P['bhead'])))
    return out
