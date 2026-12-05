#!/usr/bin/env python3
"""contact sheet of the clip: every 8th frame, numbered; and three full-rate strips (heave, release, return) for silent reading"""
import cv2, numpy as np, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); D=os.path.join(CELL,'..','..','sources','held-ring','frames-out')
def sheet(frs,name,sz,cols,label=True):
    t=[]
    for f in frs:
        im=cv2.resize(cv2.imread(f'{D}/{f:04d}.png'),(sz,sz),interpolation=cv2.INTER_AREA)
        if label: cv2.putText(im,str(f),(5,16),0,0.45,(0,0,200),1)
        t.append(im)
    while len(t)%cols: t.append(np.full_like(t[0],255))
    cv2.imwrite(name,np.vstack([np.hstack(t[k:k+cols]) for k in range(0,len(t),cols)]),[cv2.IMWRITE_JPEG_QUALITY,82])
sheet(range(0,384,8),f'{CELL}/sheet.jpg',200,8)
sheet(range(236,300,2),os.path.join(D,'..','strip_release.jpg'),240,8,False)       # no numbers: for the silent, textless reading
sheet(range(318,382,2),os.path.join(D,'..','strip_return.jpg'),240,8,False)
