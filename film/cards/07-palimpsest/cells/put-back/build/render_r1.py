#!/usr/bin/env python3
"""Repair render r1. Same sheet, same mattes, same ring 1 and wheel contour as render.py (their geometry code is executed unchanged).
New: (1) close main framing; (2) the pale mark that earlier cups left on the wheel head (in the 1926 print) is cut out with its own greys while
the wheel is bare, and its measured contour stays on the sheet as a black line; (3) no staged miss."""
import hashlib,sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'render.py')).read().split('# ---------- shots ----------')[0]
os.environ['RING']='min'; exec(src)          # ring_poly, wheel_poly, chaikin, rgba, geometry.json (unchanged)
OUT=f'{SRCD}/'+os.environ.get('OUTDIR','frames-out-r1'); os.makedirs(OUT,exist_ok=True)
GROUND=tuple(int(v) for v in os.environ.get('GROUND','249,241,230').split(','))
# ---------- ring 0: contour of the pale-mark matte (build/measure_r2.py) ----------
mk=np.load(f'{SRCD}/mark_matte.npy').astype(np.uint8)
cs,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
mark_poly=chaikin(cv2.approxPolyDP(c,0.8,True).reshape(-1,2).astype(np.float32)+0.5,3)
bare=np.load(f'{SRCD}/bare.npy')
ma=cv2.GaussianBlur(mk.astype(np.float32),(0,0),0.6)
# inside ring 1 the photographic patch is punched out at screen resolution (paper stays inside ring 1): see frame()
g=json.load(open(f'{CELL}/state/geometry.json')); g['mark_polygon_source_px']=mark_poly.round(2).tolist(); g['mark_method']='contour of the pale-mark matte: bare-wheel median (frames 290-316) above the midpoint between the mark 95th percentile and the wheel median, largest component; corner cutting only, no ellipse fitted'
json.dump(g,open(f'{CELL}/state/geometry.json','w'))
mx,my=113.05,159.38
WINS={'W':(40.,62.,135.),'M':(mx-32.,112.,64.),'C':(mx-22.5,131.,45.)}
LW={'W':(4,9,5),'M':(6,9,7),'C':(9,12,10)}      # ring 1, wheel, mark
def line_mask(poly,win,lw,inner):
    x0,y0,w=win; s=960/w; SS=2
    p=((poly-[x0,y0])*s*SS).astype(np.int32); m=np.zeros((960*SS,960*SS),np.uint8)
    if inner:
        cv2.fillPoly(m,[p],255); e=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*lw*SS+1,2*lw*SS+1))); m=m-e
    else: cv2.polylines(m,[p],True,255,lw*SS,cv2.LINE_AA)
    return cv2.resize(m,(960,960),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def up(a,Fg,win):
    x0,y0,w=win; s=960/w
    M=np.float32([[s,0,-x0*s+(s-1)/2],[0,s,-y0*s+(s-1)/2]])
    au=cv2.warpAffine(a,M,(960,960),flags=cv2.INTER_CUBIC); Fu=cv2.warpAffine(Fg,M,(960,960),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    au=cv2.GaussianBlur(au,(0,0),s*0.35); ah=np.clip((au-0.5)*(s/1.6)+0.5,0,1)
    return ah,np.clip(Fu,0,255)
def clean(f,a,Fg):
    """B31 repair: (1) the tray seam: columns left of x=62 above the wheel are keyed by a hard plate, so an arm crossing it tears; there the
    alpha is taken from brightness alone when a solid arm is present on both sides. (2) holes and specks: 3x3 median on F, closing on alpha,
    components not attached to the largest solid body dropped."""
    a=a.copy(); Fg=cv2.medianBlur(Fg.astype(np.float32),3)
    if 340<=f<=350:      # arm and cup crossing the bright mark: enclosed dropouts under 60 px are filled (stated in ledger)
        solid=(a>0.5).astype(np.uint8); ff=solid.copy(); cv2.floodFill(ff,None,(0,0),2); holes=(ff==0).astype(np.uint8)
        n,lab,st,_=cv2.connectedComponentsWithStats(holes)
        for k in range(1,n):
            if st[k,4]<60: a[lab==k]=1.0
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    core=(a>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(core,connectivity=8)
    if n>1:
        big=st[1:,4].max(); keep=np.zeros(n,bool)
        for k in range(1,n): keep[k]=st[k,4]>=max(150,0.08*big)
        a=a*cv2.dilate(keep[lab].astype(np.uint8),np.ones((5,5),np.uint8))
    return a,Fg
_c={}
def cut(f,w):
    if (f,w) not in _c:
        if len(_c)>6: _c.clear()
        a,Fg=rgba(f); a,Fg=clean(f,a,Fg); _c[(f,w)]=up(a,Fg,WINS[w])
    return _c[(f,w)]
_lm={}
def frame(f,w,ring1,mark_line,mark_photo):
    win=WINS[w]
    if w not in _lm:
        l1,lw_,l0=LW[w]; x0_,y0_,ww_=win; hole=np.zeros((960,960),np.uint8); cv2.fillPoly(hole,[((ring_poly-[x0_,y0_])*960/ww_).astype(np.int32)],1); pp=up(ma,bare.astype(np.float32),win); pp=(pp[0]*(1-hole),pp[1]); _lm[w]=(line_mask(wheel_poly,win,lw_,False),line_mask(ring_poly,win,l1,True),line_mask(mark_poly,win,l0,False),pp)
    wl,rl,ml,(pa,pF)=_lm[w]
    img=np.empty((960,960,3),np.float32); img[:]=GROUND
    if mark_photo: img=pF[...,None]*pa[...,None]+img*(1-pa[...,None])
    L=wl
    if ring1: L=np.maximum(L,rl)
    if mark_line: L=np.maximum(L,ml)
    img=img*(1-L[...,None])+np.array(BLACK,np.float32)*L[...,None]
    al=None
    if f is not None:
        a,Fg=cut(f,w); al=a; a=a[...,None]; img=Fg[...,None]*a+img*(1-a)
    cov=np.zeros((960,960),np.float32) if al is None else al
    vis=(int(((rl>0.5)&(cov<0.5)).sum()) if ring1 else 0, int((rl>0.5).sum()), int(((ml>0.5)&(cov<0.5)).sum()) if mark_line else 0, int((ml>0.5).sum()))
    return np.clip(img+0.5,0,255).astype(np.uint8),vis
LIFT=list(range(190,260,2))
seq=[]   # (src frame, window, ring1, mark line, mark photo, tag)
seq+=[(None,'M',1,0,0,'a-hold')]*12
for f in LIFT[::-1]: seq+=[(f,'M',1,0,0,'a-rev')]*2
seq+=[(LIFT[0],'M',1,0,0,'a-hold-end')]*2
for f in LIFT: seq+=[(f,'M',1,0,0,'b-fwd')]*2
seq+=[(LIFT[-1],'M',1,0,0,'b-hold')]*4
for f in range(288,300,2): seq+=[(f,'W',1,1,1,'b-reach')]*2      # clip frames 300-318 are cut: the matte tears where the arm crosses the tray seam
seq+=[(None,'M',1,1,1,'b-mark')]*12                                 # the bare wheel's own mark, nobody in frame (bare-wheel median of 290-316)
for f in range(320,360,2): seq+=[(f,'M',1,1,1,'b-set')]*2
for f in range(360,450,2): seq+=[(f,'C',1,1,0,'c')]*2
assert len(seq)==312,len(seq)
only=[int(x) for x in sys.argv[1:]]
log=[]; last=None
for i,(f,w,r1,mlne,mph,tag) in enumerate(seq):
    if only and i not in only: continue
    key=(f,w,r1,mlne,mph)
    if key!=last: im,vis=frame(f,w,r1,mlne,mph); last=key
    cv2.imwrite(f'{OUT}/{i:04d}.png',im[...,::-1])
    log.append(dict(i=i,src=f,win=w,tag=tag,ring1=r1,mark_line=mlne,mark_photo=mph,ring1_visible_px=vis[0],ring1_px=vis[1],mark_visible_px=vis[2],mark_px=vis[3],sha=hashlib.sha256(im.tobytes()).hexdigest()))
if not only and GROUND==(249,241,230):
    for w in WINS:
        if w in _lm: np.save(f'{SRCD}/r1_ring1mask_{w}.npy',_lm[w][1]); np.save(f'{SRCD}/r1_markmask_{w}.npy',_lm[w][2])
    json.dump({'windows':WINS,'line_widths_ring1_wheel_mark':LW,'frames':log},open(f'{CELL}/state/render_log_r1.json','w'))
print('rendered',len(log))
