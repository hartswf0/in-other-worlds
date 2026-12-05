"""Render cell drawn-trail: 288 frames, 960x960. Two cameras on one recorded trail:
r1: paper upright and still in every shot; the hand travels. close 3x, medium 2x, wide = the card framing."""
import cv2, numpy as np, json, os, sys, math
from stage import *
SRCD=os.path.join(CELL,'..','..','sources','drawn-trail'); FR=os.path.join(SRCD,'frames-out'); os.makedirs(FR,exist_ok=True)
SW=960/361.0; LINE_W=2.0
# r1: the paper stays still in every shot and the hand travels over it; three shot scales, each camera fixed for the length of its shot.
ZOOMS={'wide':1.0,'medium':2.0,'medium2':2.6,'close':3.0}
CUTS=[(0,'close'),(38,'medium'),(66,'close'),(100,'medium'),(132,'close'),(188,'medium2'),(221,'close'),(252,'wide')]
track=json.load(open(os.path.join(CELL,'layers','hand','track.json')))
TIP={int(k):np.array(v['tip']) for k,v in track['frames'].items()}
HAND={p:cv2.imread(os.path.join(CELL,'layers','hand',f'h_{p:04d}.png'),cv2.IMREAD_UNCHANGED) for p in TIP}
PM={m['name']:m for m in json.load(open(os.path.join(CELL,'layers','pieces','pieces.json')))}
PIMG={}
for n,m in PM.items():
    im=cv2.imread(os.path.join(CELL,'layers','pieces',n+'.png'),cv2.IMREAD_UNCHANGED)
    PIMG[n]=im
def shot(f):
    k=[c for c in CUTS if c[0]<=f][-1]; return k[1]
def shot_span(f):
    i=[j for j,c in enumerate(CUTS) if c[0]<=f][-1]; return CUTS[i][0],(CUTS[i+1][0] if i+1<len(CUTS) else NF)
_CAM={}
def cam_for(f,st):
    """fixed camera of the shot containing frame f: centred on the bounding box of the gripping tip over the shot, pushed a little outward toward the arm"""
    a,b=shot_span(f); view=shot(f)
    if a in _CAM: return _CAM[a]
    k=SW*ZOOMS[view]
    if view=='wide': M=np.array([[SW,0,0],[0,SW,0.]])
    else:
        P=np.array([s['P'] for s in st[a:b] if s['gripping']] or [s['P'] for s in st[a:b]]); c=(P.min(0)+P.max(0))/2
        ctr=np.array([CX,CY]); out=c-ctr; out/=np.linalg.norm(out)+1e-9
        if view=='close': c=c+out*10.0
        elif view=='medium2': c=c+out*4.0
        else: c=ctr+out*38.0
        M=np.array([[k,0,480-k*c[0]],[0,k,480-k*c[1]]])
    _CAM[a]=M; return M
def compose(Ma,Mb):
    a=np.vstack([Ma,[0,0,1]]); b=np.vstack([Mb,[0,0,1]]); return (a@b)[:2]
def over(canvas,img,M,interp=cv2.INTER_LINEAR):
    w=cv2.warpAffine(img,M,(960,960),flags=interp,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    a=w[...,3:4].astype(np.float32)/255.; canvas[:]=canvas*(1-a)+w[...,:3].astype(np.float32)*a; return w[...,3]
def resample(pts,h=0.5):
    """the stroke centre line at even spacing h (card px), so the ribbon's normals are well defined across the arc/tail joint"""
    seg=np.linalg.norm(np.diff(pts,axis=0),axis=1); keep=np.concatenate([[True],seg>1e-9]); pts=pts[keep]
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]); u=np.append(np.arange(0,L[-1],h),L[-1])
    return np.stack([np.interp(u,L,pts[:,0]),np.interp(u,L,pts[:,1])],1)
def ribbon(pts,M,w=LINE_W):
    """flat-ended band of constant width w (world units) along pts -> screen polygon"""
    d=np.gradient(pts,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-12; n=np.stack([-d[:,1],d[:,0]],1)
    poly=np.vstack([pts+n*w/2,(pts-n*w/2)[::-1]]); return poly@M[:,:2].T+M[:,2]
SS=4
def draw_ink(canvas,pts,M,clips=()):
    """Exact-coverage ink: the ribbon polygon is filled at 4x without edge fattening and area-averaged down.
    clips: (point, direction) in world units; ink within 8 card px of the point and beyond it along the direction is not drawn (never ahead of the tip)"""
    if len(pts)<2: return
    poly=ribbon(resample(pts),M)
    q=np.round(np.clip(poly,-3000,4000)*SS*16).astype(np.int32)
    mb=np.zeros((960*SS,960*SS),np.uint8); cv2.fillPoly(mb,[q],255,lineType=cv2.LINE_8,shift=4)
    m=cv2.resize(mb,(960,960),interpolation=cv2.INTER_AREA)
    k=np.linalg.norm(M[:,0])
    for P,d in clips:
        Ps=M[:,:2]@P+M[:,2]; ds=M[:,:2]@d; ds/=np.linalg.norm(ds); r=int(8*k)+2
        x0,y0=max(0,int(Ps[0])-r),max(0,int(Ps[1])-r); x1,y1=min(960,int(Ps[0])+r),min(960,int(Ps[1])+r)
        if x1<=x0 or y1<=y0: continue
        Y,X=np.mgrid[y0:y1,x0:x1]; ah=(X-Ps[0])*ds[0]+(Y-Ps[1])*ds[1]
        sub=m[y0:y1,x0:x1]; sub[(ah>-0.5)&(np.hypot(X-Ps[0],Y-Ps[1])<8*k)]=0
    a=(m.astype(np.float32)/255.)[...,None]; canvas[:]=canvas*(1-a)+np.array(INK[::-1],np.float32)*a
def ink_clips(s,direction,pts):
    if not s['gripping'] or len(pts)<2: return []
    e=pts[-1]-pts[-2]; e=e/(np.linalg.norm(e)+1e-12); c=[(s['P'],e)]            # along the band's own end
    if s['mode'] in('draw','strain'):
        a=np.radians(phi_of(s['th_tip'],direction)); c.append((s['P'],sgn(direction)*np.array([-np.sin(a),-np.cos(a)])))   # along the ring, direction of travel
    return c
def hand_M(s):
    """hand source px -> world"""
    Rr=Rm(s['beta']); M=np.zeros((2,3)); M[:,:2]=S_H*Rr; M[:,2]=s['P']-S_H*Rr@TIP[s['pose']]; return M
def piece_M(name,pc,w,direction):
    m=PM[name]; W,H=m['size']; sc=m['world_len']/W; c,ang=piece_pose(pc,w,direction); Rr=Rm(ang)
    M=np.zeros((2,3)); M[:,:2]=sc*Rr; M[:,2]=c-sc*Rr@np.array([W/2,H/2]); return M
def render_frame(s,direction,M,layers=False):
    big=np.linalg.norm(M[:,0])>SW*1.5
    canvas=np.empty((960,960,3),np.float32); canvas[:]=PAPER[::-1]
    pts=stroke_points(s,direction); inkc=canvas.copy(); draw_ink(inkc,pts,M,ink_clips(s,direction,pts)); canvas[:]=inkc
    for w,pc in s['pieces'].items():
        Mp=compose(M,piece_M(PIECE_OF[w],pc,w,direction)); im=PIMG[PIECE_OF[w]]; k=np.linalg.norm(Mp[:,0])
        if k<0.75:                                       # reduce with area averaging first (no aliasing), then place
            im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); Mp=Mp.copy(); Mp[:,:2]/=k
        over(canvas,im,Mp,cv2.INTER_CUBIC)
    ha=None
    if s['pose'] in HAND:
        ha=over(canvas,HAND[s['pose']],compose(M,hand_M(s)),cv2.INTER_CUBIC)
    out=np.clip(canvas,0,255).astype(np.uint8)
    if layers: return out,np.clip(inkc,0,255).astype(np.uint8),ha
    return out
if __name__=='__main__':
    direction='acw'; st,info=run(direction); log=[]
    for s in st:
        f=s['f']; view=shot(f); M=cam_for(f,st)
        img=render_frame(s,direction,M)
        cv2.imwrite(os.path.join(FR,f'f_{f:04d}.png'),img)
        tip_s=M[:,:2]@s['P']+M[:,2]; end_s=M[:,:2]@s['end']+M[:,2]
        log.append(dict(f=f,view=view,mode=s['mode'],ev=s['ev'],th_tip=round(s['th_tip'],4),pose=s['pose'],gripping=s['gripping'],strain=round(s['strain'],5),
                        tip_world=[round(float(v),3) for v in s['P']],end_world=[round(float(v),3) for v in s['end']],
                        tip_screen=[round(float(v),2) for v in tip_s],end_screen=[round(float(v),2) for v in end_s],cam=[round(float(v),3) for v in M.ravel()],
                        pieces={w:p['state'] for w,p in s['pieces'].items()}))
    json.dump(dict(info={k:(v if k!='reach' else [[a,b] for a,b in v]) for k,v in info.items()},cuts=CUTS,geom_hash=geom_hash(st,direction),frames=log),open(os.path.join(CELL,'framelog.json'),'w'))
    print('rendered',len(st),info)
