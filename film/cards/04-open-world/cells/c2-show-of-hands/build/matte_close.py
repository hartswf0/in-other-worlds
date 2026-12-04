"""Close shot (src f423-486): lit faces and raised arms.
Plan asked for GrabCut. Tried first (seeded GrabCut, 3 iterations per frame): unstable, it ate the mid-grey suits
(test sheet sources/c2-show-of-hands/close_test_grabcut.jpg). Method used instead, written down in amendments.md:
 1. standing crowd P0 at f424 (arms still down): a scissor line traced by hand along the head tops (the backdrop is the
    same grey as the faces, so luminance cannot find it); everything below the line is crowd (dense to the frame bottom);
 2. backdrop plate B = median of f423-428 outside P0;
 3. per frame: P0 OR |frame - B| > 16 (arms and hats entering the backdrop area), cleaned, kept if attached to the crowd;
 4. cv2.grabCut refines ONLY a 9 px band along the contour (inside sure fg, outside sure bg).
No SAM model installed."""
import cv2, numpy as np
SRC='/home/user/in-other-worlds/film/cards/04-open-world/sources/c2-show-of-hands/raw/f%04d.png'
CLOSE=(423,486)
# hand-traced head line on f424, in 1.5x pixel coordinates of the top 260 rows
TRACE=[(0,150),(20,140),(30,100),(55,65),(100,55),(140,62),(165,95),(190,150),(205,175),(215,150),(240,132),(275,130),(285,125),(310,118),(340,125),(355,160),(375,155),(410,160),(420,130),(450,120),(480,130),(495,150),(500,120),(525,103),(560,108),(585,135),(610,150),(615,125),(640,110),(670,112),(695,140),(710,135),(735,138),(750,150),(770,135),(800,128),(830,135),(850,160),(870,125),(890,115),(920,120),(935,140),(960,140)]
_s={}
def _setup():
    if _s: return
    fr=[cv2.imread(SRC%i) for i in range(423,429)]
    med=np.median(np.stack(fr),0).astype(np.uint8)
    H,W=med.shape[:2]
    P0=np.zeros((H,W),np.uint8)
    pts=[(x/1.5,y/1.5) for x,y in TRACE]
    cv2.fillPoly(P0,[np.array([(0,H)]+pts+[(W,H)],np.int32)],1)
    _s['P0']=P0; _s['B']=cv2.GaussianBlur(cv2.cvtColor(med,cv2.COLOR_BGR2GRAY),(5,5),0).astype(np.float32)
def matte(i,refine=True):
    _setup(); P0=_s['P0']; B=_s['B']
    im=cv2.imread(SRC%i); g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(5,5),0).astype(np.float32)
    H,W=g.shape
    d=((np.abs(g-B)>16)&(P0==0)).astype(np.uint8)
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    u=cv2.morphologyEx((P0|d),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab=cv2.connectedComponents(u,connectivity=8)
    m=np.isin(lab,np.unique(lab[H-1][u[H-1]>0])).astype(np.uint8)&u
    if refine:
        k=np.ones((13,13),np.uint8)
        inner=cv2.erode(m,k); outer=cv2.dilate(m,np.ones((7,7),np.uint8))
        mask=np.full((H,W),cv2.GC_BGD,np.uint8); mask[outer>0]=cv2.GC_PR_BGD; mask[m>0]=cv2.GC_PR_FGD; mask[inner>0]=cv2.GC_FGD
        try:
            cv2.grabCut(im,mask,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK)
            m2=((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD)).astype(np.uint8)
            if m2.sum()>0.6*m.sum(): m=m2
        except cv2.error: pass
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return im,m
