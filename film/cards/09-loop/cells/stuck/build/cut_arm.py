#!/usr/bin/env python3
"""Cut the 1938 pickup arm from each of the 40 loop frames: polygon seed -> cv2.grabCut -> feathered alpha."""
import cv2,numpy as np,os
S='/home/user/in-other-worlds/film/cards/09-loop/sources/stuck/arm'
O='/home/user/in-other-worlds/film/cards/09-loop/cells/stuck/layers/arm'
os.makedirs(O,exist_ok=True)
poly=np.array([(129,81),(236,57),(239,73),(143,94),(131,93)],np.int32)
for i in range(1,41):
    im=cv2.imread(f'{S}/{i:04d}.png')
    seed=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(seed,[poly],1)
    gc=np.full(seed.shape,cv2.GC_BGD,np.uint8)
    gc[cv2.dilate(seed,np.ones((7,7),np.uint8))>0]=cv2.GC_PR_BGD
    gc[seed>0]=cv2.GC_PR_FGD
    gc[cv2.erode(seed,np.ones((7,7),np.uint8))>0]=cv2.GC_FGD
    cv2.grabCut(im,gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    a=((gc==1)|(gc==3)).astype(np.float32)
    a=cv2.GaussianBlur(a,(3,3),0)
    cv2.imwrite(f'{O}/{i:04d}.png',np.dstack([im,(a*255).astype(np.uint8)])[50:100,122:240])
print('arm ok; tip at crop (11,40)')
