#!/usr/bin/env python3
"""Renders the put-back scene: 312 frames, 960x960. One paper sheet; cut-outs premultiplied over it; lines hard black.
Writes frames to sources/put-back/frames-out, state/miss.json inputs (ring geometry), and proof data."""
from common import *
import hashlib,sys
OUT=f'{SRCD}/frames-out'; os.makedirs(OUT,exist_ok=True)
def rgba(f):
    z=np.load(f'{SRCD}/rgba/{f:04d}.npz'); return z['a'],z['F']
# ---------- ring 1: measured from the cup-1 foot matte at its last resting frames (226..236) ----------
MODE=os.environ.get('RING','min'); A=(np.min if MODE=='min' else np.median)(np.stack([rgba(f)[0] for f in range(190,238,2)]),0)   # where the foot stood in EVERY resting frame of the strip
cup=(A>0.5).astype(np.uint8); cup[:, :70]=0; cup[:,150:]=0; cup[:110]=0
n,lab,st,_=cv2.connectedComponentsWithStats(cup); k=1+np.argmax(st[1:,4]); cup=(lab==k)
ys=np.where(cup.any(1))[0]; yb=ys.max()
wid=np.array([cup[y].sum() for y in range(yb-12,yb+1)])       # widths of the lowest 13 rows
# the foot: the lowest rows; its widest row is the foot rim
yr=yb-12+int(np.argmax(wid[-5:])+len(wid)-5); cols=np.where(cup[yr])[0]; xl,xr=cols.min(),cols.max()
front=[(x,float(np.where(cup[:,x])[0].max())+0.5) for x in range(xl,xr+1)]   # measured: lower boundary of the foot matte
cx=(xl+xr)/2+0.5; cy=yr+0.5
back=[(2*cx-x,2*cy-y) for x,y in front]                         # inferred: point reflection of the measured front arc (hidden by the foot in the source)
ring_poly=np.array([(x+0.5,y) for x,y in front]+[(x+0.5,y) for x,y in back][::1],np.float32)
def chaikin(p,n=3):
    for _ in range(n):
        q=np.roll(p,-1,0); p=np.stack([0.75*p+0.25*q,0.25*p+0.75*q],1).reshape(-1,2)
    return p.astype(np.float32)
ring_poly=chaikin(cv2.convexHull(ring_poly).reshape(-1,2))     # corner-cutting only; no ellipse is fitted
# ---------- wheel contour (ring A): contour of the wheel-head matte in the bare-wheel plate ----------
bare=np.load(f'{SRCD}/bare.npy'); g=cv2.GaussianBlur(bare,(0,0),2.0)
wm=(g>74).astype(np.uint8); wm[:128]=0; wm[:, :30]=0; wm[:,170:]=0; wm[196:]=0
wm=cv2.morphologyEx(wm,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
cs,_=cv2.findContours(wm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
wheel_poly=chaikin(cv2.approxPolyDP(cv2.convexHull(c),1.0,True).reshape(-1,2).astype(np.float32)+0.5)
geom={'ring1_polygon_source_px':ring_poly.round(2).tolist(),'ring1_centre':[cx,cy],'ring1_width_px':float(xr-xl+1),
      'ring1_front_arc':'measured (lower boundary of the cup-1 foot matte, per-pixel minimum alpha over resting frames 190-236, at 0.5)','ring1_back_arc':'inferred (point reflection of the front arc; hidden by the foot in the source)',
      'wheel_polygon_source_px':wheel_poly.round(1).tolist(),'wheel_method':'threshold 74 on the blurred bare-wheel median (frames 290-310), opened, convex hull of largest contour; low contrast, +-3 px'}
json.dump(geom,open(f'{CELL}/state/geometry.json','w'))
# ---------- shots ----------
WIN_AB=(40.,62.,135.); WIN_C=(cx-25.,cy-27.,50.)
def line_mask(poly,win,lw,inner):
    x0,y0,w=win; s=960/w; SS=2
    p=((poly-[x0,y0])*s*SS).astype(np.int32)
    m=np.zeros((960*SS,960*SS),np.uint8)
    if inner:
        cv2.fillPoly(m,[p],255); e=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*lw*SS+1,2*lw*SS+1))); m=m-e
    else: cv2.polylines(m,[p],True,255,lw*SS,cv2.LINE_AA)
    return cv2.resize(m,(960,960),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def cutout(f,win):
    a,Fg=rgba(f); x0,y0,w=win; s=960/w
    M=np.float32([[s,0,-x0*s+ (s-1)/2],[0,s,-y0*s+(s-1)/2]])
    au=cv2.warpAffine(a,M,(960,960),flags=cv2.INTER_CUBIC); Fu=cv2.warpAffine(Fg,M,(960,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    au=cv2.GaussianBlur(au,(0,0),s*0.35)
    ah=np.clip((au-0.5)*(s/1.6)+0.5,0,1)        # cut edge: the matte's 0.5 contour, 1-2 screen px of antialias, no soft fringe
    return ah,np.clip(Fu,0,255)
_lm={}
def frame(f,win,ring,lwr,lww):
    key=(win,lwr,lww)
    if key not in _lm: _lm[key]=(line_mask(wheel_poly,win,lww,False),line_mask(ring_poly,win,lwr,True))
    wl,rl=_lm[key]
    img=np.empty((960,960,3),np.float32); img[:]=PAPER
    L=wl if not ring else np.maximum(wl,rl)
    img=img*(1-L[...,None])+np.array(BLACK,np.float32)*L[...,None]
    if f is not None:
        a,Fg=cutout(f,win); a=a[...,None]
        img=Fg[...,None]*a+img*(1-a)             # premultiplied over: colour is F*a, sheet is weighted (1-a)
    return np.clip(img+0.5,0,255).astype(np.uint8)
LIFT=list(range(190,260,2))                       # the strip: 35 frames; cup at rest, she straightens, lifts it away
seq=[]                                            # (source frame or None, window, ring on sheet, tag)
seq+= [(None,'AB',True,'a-hold')]*12
for f in LIFT[::-1]: seq+=[(f,'AB',True,'a-rev')]*2
seq+= [(LIFT[0],'AB',True,'a-hold-end')]*2
for f in LIFT: seq+=[(f,'AB',True,'b-fwd')]*2
seq+= [(LIFT[-1],'AB',True,'b-hold')]*4
for f in range(288,320,2): seq+=[(f,'AB',True,'b-reach')]*2
for f in range(320,354,2): seq+=[(f,'AB',True,'b-set')]*2
seq+= [(352,'AB',True,'b-hold2')]*4
for f in range(346,430,2): seq+=[(f,'C',True,'c')]*2
assert len(seq)==312,len(seq)
cache={}; log=[]
for i,(f,w,ring,tag) in enumerate(seq):
    key=(f,w,ring)
    if key not in cache:
        cache={key:frame(f,WIN_AB if w=='AB' else WIN_C,ring,5 if w=='AB' else 10,9 if w=='AB' else 14)} if len(cache)>3 else {**cache,key:frame(f,WIN_AB if w=='AB' else WIN_C,ring,5 if w=='AB' else 10,9 if w=='AB' else 14)}
    im=cache[key]
    cv2.imwrite(f'{OUT}/{i:04d}.png',im[...,::-1])
    log.append(dict(i=i,src=f,win=w,tag=tag,sha=hashlib.sha256(im.tobytes()).hexdigest()))
np.save(f'{SRCD}/ringmask_AB.npy',_lm[(WIN_AB,5,9)][1]); np.save(f'{SRCD}/ringmask_C.npy',_lm[(WIN_C,10,14)][1])
json.dump({'windows':{'AB':WIN_AB,'C':WIN_C},'frames':log},open(f'{CELL}/state/render_log.json','w'))
print('rendered',len(seq),'ring w',xr-xl+1,'centre',cx,cy,'ring poly h',ring_poly[:,1].max()-ring_poly[:,1].min(),'wheel bbox',wheel_poly.min(0),wheel_poly.max(0))
