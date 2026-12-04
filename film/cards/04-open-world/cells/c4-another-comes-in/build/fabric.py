"""fabric.py -- the slot, its import rule (S141), the recast compositor (B16), all driven by the registry (S140).
Everything a recast needs is read from registry/components.json; nothing is read from the matte work folder."""
import os,json,hashlib,cv2,numpy as np
from common import *
import wall as W, wallplate as P
T=P.T; SLOT=P.SLOT
PAPER=W.paper(); WALL=P.build(); GREEN=WALL[...,3]>0.5
PLATE=W.over(PAPER,WALL)                       # the fixed plate, nobody in it
ALLOWED=('public domain','cc0','cc by','cc by-sa','rights as listed by movingimagearchive.com')
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def load(c,i):
    d=c['dependencies']['frames'][i]
    img=cv2.imread(os.path.join(CARD,d['frame'])); m=cv2.imread(os.path.join(CARD,d['matte']),0)
    return img,m
def fill(m):
    b=(m>127).astype(np.uint8); inv=1-b; n,lab,st,_=cv2.connectedComponentsWithStats(inv,4); h,w=b.shape
    for j in range(1,n):
        x,y,ww,hh,a=st[j]
        if x>0 and y>0 and x+ww<w and y+hh<h: b[lab==j]=1
    return b*255
_pan={}
def pan(c):
    """cumulative horizontal shift of the BACKGROUND in the source (camera pan), by LK on points outside the matte"""
    if c['id'] in _pan: return _pan[c['id']]
    sh=[0.0]; prev=None
    for i in range(len(c['dependencies']['frames'])):
        img,m=load(c,i); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
        bgm=cv2.erode(255-cv2.dilate(m,np.ones((41,41),np.uint8)),np.ones((9,9),np.uint8))
        if prev is not None:
            p=cv2.goodFeaturesToTrack(prev[0],200,0.01,7,mask=prev[1])
            dx=0.0
            if p is not None:
                q,stt,_=cv2.calcOpticalFlowPyrLK(prev[0],g,p,None,winSize=(21,21),maxLevel=2)
                ok=stt.ravel()==1
                if ok.sum()>=6: dx=float(np.median((q-p)[ok,0,0]))
            sh.append(sh[-1]+dx)
        prev=(g,bgm)
    s=np.array(sh); s=np.convolve(np.pad(s,2,mode='edge'),np.ones(5)/5,'valid')
    _pan[c['id']]=s; return s
def placement(c,i):
    p=c['place']; s=p['s']
    if p.get('anchor')=='jamb':
        _,m0=load(c,0); xs=np.where((m0>127).any(0))[0]; ox0=p['jamb_x']-s*xs.min()
        return s,ox0-s*(pan(c)[i]-pan(c)[0]),p['oy']
    return s,p['ox'],p['oy']
def visitor(c,i):
    """the cut-out on the 960 frame: RGB (uint8, ungraded) and alpha (float)"""
    img,m=load(c,i); m=fill(m); s,ox,oy=placement(c,i)
    M=np.array([[s,0,ox],[0,s,oy]],np.float32)
    rgb=cv2.warpAffine(img,M,(960,960),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.warpAffine(m,M,(960,960),flags=cv2.INTER_LINEAR).astype(np.float32)/255.
    a=np.clip((cv2.GaussianBlur(a,(0,0),1.0)-0.3)/0.45,0,1)
    return rgb[...,::-1],a
def measure(c):
    """per frame: overlap of the cut-out with the green wall, lowest matte row, bbox"""
    rows=[]
    for i in range(len(c['dependencies']['frames'])):
        _,a=visitor(c,i); b=a>0.5; n=int(b.sum())
        if n==0: rows.append(dict(i=i,n=0,over=1.0,low=-1,x0=0,x1=0,rect=0)); continue
        ys,xs=np.where(b); bb=(xs.max()-xs.min()+1)*(ys.max()-ys.min()+1)
        rows.append(dict(i=i,n=n,over=float((b&GREEN).sum())/n,low=int(ys.max()),x0=int(xs.min()),x1=int(xs.max()),rect=n/float(bb)))
    return rows
TOL=0.005
def contact(rows):
    """contact = the last frame of the opening run in which the visitor is still wholly inside the opening.
    Up to and including it the visitor is composited BEHIND the wall; from the next frame, in front."""
    c=-1
    for r in rows:
        if r['over']<=TOL: c=r['i']
        else: break
    return c
def import_rule(c,check_files=True):
    """S141. Returns (ok, reasons, facts). A component enters the slot only if all hold."""
    why=[]; facts={}
    lic=(c.get('license') or '').lower()
    if not lic or not any(k in lic for k in ALLOWED): why.append('R1 licence: none declared, or not one of the allowed licences')
    if not c.get('author') or not c.get('page'): why.append('R1 attribution: author or source page missing')
    if check_files:
        bad=[d['frame'] for d in c['dependencies']['frames'] if not (os.path.exists(os.path.join(CARD,d['frame'])) and os.path.exists(os.path.join(CARD,d['matte'])) and sha(os.path.join(CARD,d['frame']))==d['frame_sha'] and sha(os.path.join(CARD,d['matte']))==d['matte_sha'])]
        facts['dependencies_checked']=len(c['dependencies']['frames']); facts['dependencies_bad']=len(bad)
        if bad: why.append('R2 dependencies: %d listed files missing or changed'%len(bad))
    if len(c['dependencies']['frames'])<24: why.append('R3 length: fewer than 24 distinct frames')
    rows=measure(c); k=contact(rows); facts['contact_index']=k
    rect=float(np.median([r['rect'] for r in rows])); facts['matte_fill_of_bbox_median']=round(rect,3)
    if rect>0.93: why.append('R4 matte: the component is a rectangle (matte fills %.0f%% of its bounding box): an unmatted plate, not a cut-out'%(100*rect))
    if k<0: why.append('R5 fits the opening: on its first frame %.1f%% of the component already lies over the wall (tolerance %.1f%%)'%(100*rows[0]['over'],100*TOL))
    else:
        r=rows[k]; facts.update(contact_src_frame=c['dependencies']['frames'][k]['src_frame'],width_at_contact=r['x1']-r['x0']+1,lowest_row_at_contact=r['low'],over_wall_at_contact=r['over'])
        if r['x1']-r['x0']+1>SLOT[1]-SLOT[0]: why.append('R5 fits the opening: %d px wide at contact, the opening is %d'%(r['x1']-r['x0']+1,SLOT[1]-SLOT[0]))
        if abs(r['low']-T)>6: why.append('R6 threshold: lowest row at contact is y=%d, %d px from the threshold line y=%d (limit 6)'%(r['low'],abs(r['low']-T),T))
    return (not why),why,facts
def frame(c,i,k):
    """one recast frame. i<=k: visitor under the wall; i>k: over. Returns frame, visitor alpha, order"""
    rgb,a=visitor(c,i); A=a[...,None]
    if i<=k:
        f=(PAPER.astype(np.float32)*(1-A)+rgb.astype(np.float32)*A); f=W.over(np.clip(f+0.5,0,255).astype(np.uint8),WALL); order='behind'
    else:
        f=np.clip(PLATE.astype(np.float32)*(1-A)+rgb.astype(np.float32)*A+0.5,0,255).astype(np.uint8); order='front'
    f[a==0]=PLATE[a==0]
    return f,a,order
