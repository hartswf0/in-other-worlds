#!/usr/bin/env python3
"""Cut the 1942 hammer hand frame by frame: temporal-median plate -> difference seed
(component touching the left edge) -> cv2.grabCut refine -> feathered alpha (B29, B31; no SAM installed)."""
import cv2,numpy as np,os,json
S='/home/user/in-other-worlds/film/cards/09-loop/sources/stuck'
O='/home/user/in-other-worlds/film/cards/09-loop/cells/stuck/layers/hammer'
os.makedirs(O,exist_ok=True)
A,B=258,345
fr={i:cv2.imread(f'{S}/b3/{i:04d}.png') for i in range(256,359)}
bg=np.median(np.stack([cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in fr.values()]),0).astype(np.float32)
log=[]
for i in range(A,B+1):
    im=fr[i]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    d=cv2.GaussianBlur(np.abs(g-bg),(5,5),0)
    m=(d>26).astype(np.uint8)
    m[150:,:]=0                      # the turning disc below changes by itself: not seed
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    keep=np.zeros_like(m)
    for k in range(1,n):
        if st[k,cv2.CC_STAT_LEFT]<=6 and st[k,cv2.CC_STAT_AREA]>150: keep[lab==k]=1
    if keep.sum()<200:
        log.append({'src':i,'area':0}); continue
    gc=np.full(m.shape,cv2.GC_BGD,np.uint8)
    gc[cv2.dilate(keep,np.ones((13,13),np.uint8))>0]=cv2.GC_PR_BGD
    gc[keep>0]=cv2.GC_PR_FGD
    gc[cv2.erode(keep,np.ones((5,5),np.uint8))>0]=cv2.GC_FGD
    try:
        cv2.grabCut(im,gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    a=((gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    a2=np.zeros_like(a)
    for k in range(1,n):
        if st[k,cv2.CC_STAT_AREA]>60: a2[lab==k]=1
    al=cv2.GaussianBlur(a2.astype(np.float32),(3,3),0)
    rgba=np.dstack([im,(al*255).astype(np.uint8)])
    cv2.imwrite(f'{O}/{i:04d}.png',rgba)
    ys,xs=np.nonzero(a2)
    # hammer head: right-most 14 px of the matte
    sel=xs>=xs.max()-14
    log.append({'src':i,'area':int(a2.sum()),'x1':int(xs.max()),'head_x':float(xs[sel].mean()),'head_y':float(ys[sel].mean()),'head_ymax':int(ys[sel].max())})
json.dump(log,open(f'{O}/track.json','w'),indent=0)
for l in log: print(l)
