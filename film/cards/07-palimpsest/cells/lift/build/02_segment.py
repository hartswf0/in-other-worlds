# B29 GrabCut, frame by frame (no SAM model installed). Writes label maps: 0 bg, 1 woman(+cup in hand), 2 cup at rest
import cv2,numpy as np,json,os,sys
from common import *
OUT=os.path.join(SRC,'seg'); os.makedirs(OUT,exist_ok=True)
rest_med=np.load(os.path.join(SRC,'rest_med.npy')); bare_med=np.load(os.path.join(SRC,'bare_med.npy'))
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
# static bright background things (tray, saucers): bright in BOTH plates, left of x=80
static=((bare_med>100)&(rest_med>100)).astype(np.uint8); static[:,80:]=0; static[:90]=0
static=cv2.dilate(static,K(3))
# cup envelope from resting frames
REST0,REST1=44,244
frac=np.mean([gray(k)>150 for k in range(REST0,REST1,2)],0)
box=np.zeros((240,320),np.uint8); box[114:170,84:154]=1
env=((frac>0.12)&(box>0)).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(env); big=1+np.argmax(st[1:,4]); env=(lab==big).astype(np.uint8)
core=cv2.erode(((frac>0.9)&(box>0)).astype(np.uint8),K(1))
envd=cv2.dilate(env,K(2))
np.save(os.path.join(SRC,'cup_env.npy'),envd)
def vignette(g):
    # smooth quadratic model of the print's vignetted backdrop, fitted on sure-backdrop pixels
    yy,xx=np.mgrid[0:240,0:320].astype(np.float32)
    sel=np.zeros((240,320),bool); sel[6:34,8:312]=True; sel[6:95,8:150]=True
    sel&=(g<np.percentile(g[sel],90))
    A=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy],-1)
    c,_,_,_=np.linalg.lstsq(A[sel],g[sel].astype(np.float32),rcond=None)
    return (A@c)
def seg(k):
    g=gray(k); bgr=cv2.cvtColor(g,cv2.COLOR_GRAY2BGR)
    bgm=float(g[20:60,20:150].mean())
    resting = REST0<=k<=REST1
    cup=np.zeros_like(g)
    if resting:
        thr=bgm+55
        m=np.full(g.shape,cv2.GC_BGD,np.uint8)
        m[(envd>0)]=cv2.GC_PR_BGD
        m[(env>0)]=cv2.GC_PR_FGD
        m[(envd>0)&(g>thr)]=cv2.GC_FGD
        bm=np.zeros((1,65)); fm=np.zeros((1,65))
        x0,y0,x1,y1=70,100,170,185
        sub=bgr[y0:y1,x0:x1].copy(); ms=m[y0:y1,x0:x1].copy()
        cv2.grabCut(sub,ms,None,bm,fm,2,cv2.GC_INIT_WITH_MASK)
        c=np.zeros_like(g); c[y0:y1,x0:x1]=((ms==1)|(ms==3))
        c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(2))
        n,lab,st,_=cv2.connectedComponentsWithStats(c)
        if n>1:
            ids=np.unique(lab[(core>0)]); ids=ids[ids>0]
            cup=np.isin(lab,ids).astype(np.uint8)
    thr=bgm+48
    gi=g.astype(np.int16)
    bright=(gi>thr)
    # wheel zone: compare with the bare-wheel plate scaled to this frame's exposure
    scale=bgm/float(bare_med[20:60,20:150].mean())
    wz=np.zeros(g.shape,bool); wz[122:192,48:178]=True
    bright=np.where(wz,(gi-bare_med*scale)>22,bright).astype(np.uint8)
    bright[static>0]=0; bright[cup>0]=0
    if resting: bright[envd>0]=0
    bright[:,:5]=0; bright[:,315:]=0
    bright=cv2.morphologyEx(bright,cv2.MORPH_OPEN,K(1))
    n,lab,st,_=cv2.connectedComponentsWithStats(bright)
    keep=np.zeros_like(bright)
    for i in range(1,n):
        if st[i,4]>=60: keep[lab==i]=1
    vg=vignette(g)
    closed=cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,K(30)),(0,0),6).astype(np.int16)
    dark=(((vg-gi)>11)|((closed-gi)>10)).astype(np.uint8)
    bent = 58<=k<=246
    if bent:
        dark[:, :138]=0; dark[188:]=0; dark[130:,:158]=0   # darker table zone left of the bent head: undecidable, left out
    else:
        dark[:, :200]=0; dark[112:,:236]=0; dark[160:]=0   # upright: hair above the cheek and behind the neck only
    dark[:,315:]=0
    if bent:
        # REPAIR r1: no convex hull. The hair cannot be told from the backdrop at the right/top, so the cut there is a
        # handmade scissor line: an ellipse placed by eye on the head (inference, not a measured edge), poses 58-246.
        B=np.array([222.,134.,70.,54.]); U=np.array([252.,112.,62.,52.]); R=np.array([248.,122.,66.,54.])
        if k<=62: e=U
        elif k<80: e=U+(B-U)*(k-62)/18.
        elif k<=238: e=B
        else: e=B+(R-B)*min(1.,(k-238)/8.)
        ell=np.zeros_like(dark); cv2.ellipse(ell,(int(e[0]),int(e[1])),(int(e[2]),int(e[3])),0,0,360,1,-1)
        dark=cv2.morphologyEx(dark&ell,cv2.MORPH_CLOSE,K(6))
        n_,lab_,st_,_=cv2.connectedComponentsWithStats(dark)
        if n_>1:
            dark=(lab_==1+np.argmax(st_[1:,4])).astype(np.uint8)
            cs,_=cv2.findContours(dark,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.fillPoly(dark,[cv2.convexHull(np.vstack(cs))],1)   # hull only INSIDE the scissor ellipse
            dark=(cv2.GaussianBlur(dark*255,(0,0),3)>127).astype(np.uint8)&ell
        HEAD_ELL=ell
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,K(2))
    m=np.full(g.shape,cv2.GC_BGD,np.uint8)
    pr=cv2.dilate(keep,K(4))|cv2.dilate(dark,K(2))
    m[pr>0]=cv2.GC_PR_BGD
    m[(dark>0)]=cv2.GC_PR_FGD
    m[cv2.dilate(keep,K(1))>0]=cv2.GC_PR_FGD
    m[keep>0]=cv2.GC_FGD
    m[cv2.erode(dark,K(4))>0]=cv2.GC_FGD
    if bent: m[(HEAD_ELL==0)&(keep==0)&(cv2.dilate(keep,K(4))==0)]=cv2.GC_BGD
    m[static>0]=cv2.GC_BGD; m[cup>0]=cv2.GC_BGD; m[:,:5]=0; m[:,315:]=0
    bm=np.zeros((1,65)); fm=np.zeros((1,65))
    cv2.grabCut(bgr,m,None,bm,fm,2,cv2.GC_INIT_WITH_MASK)
    w=((m==1)|(m==3)).astype(np.uint8)
    w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,K(2))
    n,lab,st,_=cv2.connectedComponentsWithStats(w)
    out=np.zeros_like(w)
    for i in range(1,n):
        if st[i,4]>=150 and keep[lab==i].sum()>30: out[lab==i]=1
    inv=(1-out).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        x,y,ww,hh,a=st[i]
        if x>0 and y>0 and x+ww<320 and y+hh<240 and a<400: out[lab==i]=1
    L=np.zeros_like(g); L[out>0]=1; L[cup>0]=2
    return L
if __name__=='__main__':
    ks=list(range(0,330,2))
    if len(sys.argv)>1: ks=[int(a) for a in sys.argv[1:]]
    tiles=[]
    for k in ks:
        L=seg(k); cv2.imwrite(os.path.join(OUT,f'{k:04d}.png'),L)
        if len(sys.argv)>1:
            g=gray(k); v=np.full((240,320,3),PAPER[::-1],np.uint8); v[L>0]=g[L>0][:,None]; 
            v[L==2]=(v[L==2]*[0.8,0.9,1.0]).astype(np.uint8)
            tiles.append(v)
    if tiles:
        n=len(tiles); cols=5; rows=(n+cols-1)//cols
        sh=np.full((rows*240,cols*320,3),255,np.uint8)
        for i,t in enumerate(tiles): sh[(i//cols)*240:(i//cols+1)*240,(i%cols)*320:(i%cols+1)*320]=t
        cv2.imwrite(os.path.join(SRC,'seg_debug.jpg'),sh)
