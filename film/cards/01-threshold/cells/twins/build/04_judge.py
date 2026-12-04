#!/usr/bin/env python3
"""Blind judge (S054). Input: image file paths ONLY. It never opens trace.json, the twin record or any file name
that carries the hidden value. It knows the public stage contract (disc geometry, ring radius and height) and nothing else.
For each frame it answers ring_in_front = true | false | "cannot tell".
Usage: python3 04_judge.py frame.png [frame.png ...]  -> JSON on stdout"""
import sys, json, cv2, numpy as np
DISC=(407.6,404.1,228.9); R=216.7; CY=397.1
def judge(path):
    g=cv2.cvtColor(cv2.imread(path),cv2.COLOR_BGR2GRAY).astype(np.float32); H,W=g.shape
    th=np.radians(np.arange(0,360,0.5)); best=(-1,None)
    for cx in np.arange(560,960.5,0.5):                       # where is the outlined circle? fit its line outside the disc
        x=cx+R*np.cos(th); y=CY+R*np.sin(th)
        ok=(x>=0)&(x<W-1)&(y>=0)&(y<H-1)&(np.hypot(x-DISC[0],y-DISC[1])>DISC[2]+4)
        if ok.sum()<150: continue
        s=(g[y[ok].round().astype(int),x[ok].round().astype(int)]<110).mean()
        if s>best[0]: best=(float(s),float(cx))
    cx=best[1]; d=float(np.hypot(cx-DISC[0],CY-DISC[1]))
    out={'frame':path.split('/')[-1],'ring_cx_estimate':cx,'ring_fit':round(best[0],3),'centre_distance':round(d,1)}
    yy,xx=np.mgrid[0:H,0:W]
    ov=(np.hypot(xx-DISC[0],yy-DISC[1])<DISC[2]-5)&(np.hypot(xx-cx,yy-CY)<R-7)
    out['overlap_px']=int(ov.sum())
    if d>=DISC[2]+R-1 or ov.sum()<200:
        out['answer']='cannot tell'; out['why']='the two shapes do not overlap: no pixel carries their order'
    else:
        m=float(g[ov].mean()); out['overlap_mean_luminance']=round(m,1)
        out['answer']=bool(m>128); out['why']='overlap is paper: the outlined circle is in front' if m>128 else 'overlap is black: the disc is in front'
    return out
if __name__=='__main__': print(json.dumps([judge(p) for p in sys.argv[1:]],indent=1))
