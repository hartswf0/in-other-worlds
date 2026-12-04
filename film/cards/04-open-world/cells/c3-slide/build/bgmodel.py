"""B31/B29 helper (r1). Background model of the real room so that the room can be subtracted from the boy's matte.
Three plates, all medians over time of the source itself (FORAGED pixels, nothing invented):
  T  the moving panel in its own coordinates u = x - edge(f)  (edge from streams/push1.json)
  R  the room/wall in fixed coordinates, per pixel the median over the frames in which the panel edge is at least 8 px left of it
  L  the left wall in fixed coordinates, median over f100-146 (the boy has left it by then), used only for x<LX
match(f) = per-pixel smallest absolute difference between frame f and any plate that can apply there."""
import cv2,numpy as np,json,os
from common import *
S=json.load(open(os.path.join(CELL,'streams','push1.json'))); EDGE={f['src_frame']:f['edge_src_px'] for f in S['frames']}
LX=185; UW=118
_c={}
def gray(f):
    if f not in _c: _c[f]=cv2.GaussianBlur(cv2.imread(src(f),0).astype(np.float32),(0,0),0.6)
    return _c[f]
def build():
    fs=range(F0,F1+1); G=np.array([gray(f) for f in fs])
    xs=np.arange(320,dtype=np.float32)
    # T
    st=[]
    for f in fs:
        u=np.arange(-UW,6,dtype=np.float32); mx=np.tile((u+EDGE[f])[None],(240,1)); my=np.tile(np.arange(240,dtype=np.float32)[:,None],(1,len(u)))
        t=cv2.remap(G[f-F0],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-1); st.append(t)
    st=np.array(st); st=np.where(st<0,np.nan,st); T=np.nanmedian(st,0)
    e=np.array([EDGE[f] for f in fs])
    vis=(xs[None,:]>e[:,None]+8)                      # frames x cols
    Rm=np.where(vis[:,None,:],G,np.nan); R=np.nanmedian(Rm,0)   # nan where never revealed
    L=np.median(G[100-F0:],0)
    np.savez(os.path.join(SRC,'bg','plates.npz'),T=T,R=R,L=L)
def plates():
    if 'p' not in _c: _c['p']=np.load(os.path.join(SRC,'bg','plates.npz'))
    return _c['p']
def match(f):
    P=plates(); g=gray(f); e=EDGE[f]
    xs=np.tile(np.arange(320,dtype=np.float32)[None],(240,1)); ys=np.tile(np.arange(240,dtype=np.float32)[:,None],(1,320))
    Tf=cv2.remap(np.nan_to_num(P['T'],nan=-999).astype(np.float32),xs-e+UW,ys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-999)
    d=np.full((240,320),999,np.float32)
    ok=Tf>-1; d[ok]=np.abs(g-Tf)[ok]
    R=P['R']; ok=~np.isnan(R)&(xs>e+3); d[ok]=np.minimum(d[ok],np.abs(g-R)[ok])
    ok=xs<LX; d[ok]=np.minimum(d[ok],np.abs(g-P['L'])[ok])
    return d
if __name__=='__main__':
    build(); P=plates()
    for k in 'TRL': cv2.imwrite(os.path.join(SRC,'bg',k+'.png'),np.nan_to_num(P[k]).clip(0,255).astype(np.uint8))
    t=[]
    for f in range(46,147,7):
        d=match(f); im=cv2.imread(src(f)); v=cv2.applyColorMap(np.clip(d*6,0,255).astype(np.uint8),cv2.COLORMAP_JET)
        o=np.hstack([im,v]); cv2.putText(o,str(f),(4,16),0,0.5,(0,255,255),1); t.append(o)
    while len(t)%3: t.append(np.zeros_like(t[0]))
    cv2.imwrite(os.path.join(SRC,'bg','match.jpg'),np.vstack([np.hstack(t[k:k+3]) for k in range(0,len(t),3)]))
