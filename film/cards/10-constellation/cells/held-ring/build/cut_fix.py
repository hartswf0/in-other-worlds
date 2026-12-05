#!/usr/bin/env python3
"""cut_fix.py (repair r1): tighten the child mattes. The r0 cut kept slabs of the door panel to the right of the child (a
straight scissor edge). Right of the matte's median column (the raised hand is always on the left) every horizontal run of
matte narrower than 17 px is removed, then the largest component is kept. Idempotent; rewrites layers/child/*.png alpha."""
import cv2, numpy as np, glob, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); tot=0
for p in sorted(glob.glob(f'{CELL}/layers/child/*.png')):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=(im[...,3]>127).astype(np.uint8); xs=np.nonzero(a)[1]; mid=int(np.median(xs))
    o=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((1,17),np.uint8)); b=a.copy(); b[:,mid:]=o[:,mid:]
    n,lab,st,_=cv2.connectedComponentsWithStats(b)
    if n>1: b=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
    tot+=int(a.sum()-b.sum()); im[...,3]=b*255; cv2.imwrite(p,im)
print('matte pixels removed',tot)
