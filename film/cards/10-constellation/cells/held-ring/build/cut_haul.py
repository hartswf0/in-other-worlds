#!/usr/bin/env python3
"""cut_haul.py (cell held-ring, repair r1): the hauler. cv2 matte (threshold + GrabCut refine; no SAM model installed) of the
climber in clip 34d15d69 ('ANTARTICA, 1939 - 1941'): a man hauling himself up a rock slope by one outstretched gloved hand.
The sunlit rock is bright (V about 170); the man is dark (V about 100). Cast shadows are dark too but bluer (Lab b about 131
against 136 for the jacket) and are taken out by colour before the component is chosen. Holes inside the figure are filled.
The fist point = centroid of the leftmost 14 matte columns (the glove).
Writes layers/haul/NNNN.png (RGBA, cropped) and merges 'haul' into layers/cutouts.json."""
import cv2, numpy as np, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'..','..'))
SRC=os.path.join(CARD,'sources','held-ring','fr_ant'); LAY=os.path.join(CELL,'layers'); os.makedirs(f'{LAY}/haul',exist_ok=True)
F0,F1=140,236
KEEP=set(range(176,191))|{191,192,193,194,205,206,207,211,212,213,214,215,217,218,219,220,221}   # the drawings the exposure sheet uses; the rest are cut for tracking and not written (size)
out=[]; prev=None
def fill(a):
    ff=a.copy(); h,w=a.shape; pad=np.zeros((h+2,w+2),np.uint8); big=np.zeros((h+2,w+2),np.uint8); big[1:-1,1:-1]=a
    m2=np.zeros((h+4,w+4),np.uint8); cv2.floodFill(big,m2,(0,0),2); return ((big!=2)[1:-1,1:-1]).astype(np.uint8)
for f in range(F0,F1+1):
    im=cv2.imread(f'{SRC}/{f:04d}.png'); H,W=im.shape[:2]; sm=cv2.GaussianBlur(im,(0,0),2.0)
    V=cv2.cvtColor(sm,cv2.COLOR_BGR2HSV)[...,2].astype(np.int32); Lb=cv2.cvtColor(sm,cv2.COLOR_BGR2LAB)[...,2].astype(np.int32)
    dark=(V<138); shadow=(Lb<134)&(V>106)
    a=(dark&~shadow).astype(np.uint8); a[:,:2]=0
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    n,lab,st,cen=cv2.connectedComponentsWithStats(a)
    if n<2: continue
    if prev is None: k=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))
    else: ov=[int((prev[lab==i]).sum()) for i in range(1,n)]; k=1+int(np.argmax(ov))
    a=(lab==k).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); a=fill(a)
    # GrabCut refine in a narrow band round the threshold matte
    m=np.where(a>0,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype(np.uint8)
    m[cv2.erode(a,np.ones((9,9),np.uint8))>0]=cv2.GC_FGD; m[cv2.dilate(a,np.ones((9,9),np.uint8))==0]=cv2.GC_BGD
    try: cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    if n>1: a=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
    a=fill(a); prev=a.copy()
    # scissor rule for the cast shadow that hangs under the outstretched arm: in the left 34% of the figure (source frames 140..200) keep, per column, only the first run of matte from the top, at most 62 px deep
    ys,xs=np.nonzero(a); bx0,bx1=xs.min(),xs.max()+1
    for xcol in (range(bx0,bx0+int(0.34*(bx1-bx0))) if f<=200 else []):       # only while he is bent over with the arm out; upright (201..236) the rule would cut his body
        col=a[:,xcol]; yy=np.nonzero(col)[0]
        if len(yy)==0: continue
        top=yy[0]; gap=np.nonzero(col[top:]==0)[0]; end=top+(gap[0] if len(gap) else len(col)-top); end=min(end,top+62); a[end:,xcol]=0
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    if n>1: a=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
    ys,xs=np.nonzero(a); bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    sel=a[:,bx0:bx0+14]; yy,xx=np.nonzero(sel); fist=(float(xx.mean()+bx0),float(yy.mean()))
    k=int(np.argmin((xx+bx0-fist[0])**2+(yy-fist[1])**2)); fist=(float(xx[k]+bx0),float(yy[k]))      # snapped to the nearest matte pixel, so the grip point is on the glove
    if f not in KEEP: continue
    cv2.imwrite(f'{LAY}/haul/{f:04d}.png',np.dstack([im[by0:by1,bx0:bx1],a[by0:by1,bx0:bx1]*255]))
    out.append(dict(frame=f,bbox=[int(bx0),int(by0),int(bx1),int(by1)],hand=[round(fist[0]-bx0,2),round(fist[1]-by0,2)],hand_src=[round(fist[0],2),round(fist[1],2)],area=int(a.sum())))
p=f'{LAY}/cutouts.json'; C=json.load(open(p)); C['haul']=out; json.dump(C,open(p,'w'))
print(len(out),'haul cut-outs')
