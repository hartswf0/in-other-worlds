#!/usr/bin/env python3
"""shots.py - the editor's camera (repair r1). The cells stage everything on one 960 stage at card scale. A close shot is
NOT a blow-up of rendered frames: every cut-out is warped again from its source matte with the camera matrix composed onto
the cell's own placement matrix, the two discs are redrawn at camera scale, and the hold-out against O∩G is recomputed in
camera space. The lens therefore stays one flat value in close shots too, and the check (no figure pixel in the lens) is
made again per frame. HANDMADE (code); the pictures warped are the cells' FORAGED cut-outs."""
import cv2, numpy as np
W=960
class Rec:
    """wraps a cell module's place(g,a,M): keeps (source grey, source alpha, 3x3 matrix) for every layer it returns"""
    def __init__(s,mod): s.orig=mod.place; s.map={}; mod.place=s
    def __call__(s,g,a,M):
        M3=np.vstack([np.asarray(M,np.float64).reshape(-1,3)[:2],[0,0,1.]]); r=s.orig(g,a,M); s.map[id(r[0])]=(g,a,M3,r[0]); return r
    def src(s,g): return s.map[id(g)][:3]
    def clear(s): s.map={}
_da={}
def disc_alpha(cx,cy,r):
    k=(round(cx,2),round(cy,2),round(r,2))
    if k not in _da:
        if len(_da)>40: _da.clear()
        S=4; m=np.zeros((W*S,W*S),np.uint8); cv2.circle(m,(int(round((cx+0.5)*S)),int(round((cy+0.5)*S))),int(round(r*S)),255,-1)
        yy,xx=np.mgrid[0:W,0:W]; _da[k]=(cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype(np.float32)/255.,((xx-cx)**2+(yy-cy)**2)<=r*r)
    return _da[k]
def camM(cam):
    s,x0,y0=cam; return np.array([[s,0,-s*x0],[0,s,-s*y0],[0,0,1.]])
def geom(oc,gc,cam):
    """discs (cx,cy,r) on stage -> camera space alpha, hard masks, lens, dilated lens"""
    s,x0,y0=cam
    aO,hO=disc_alpha((oc[0]-x0)*s,(oc[1]-y0)*s,oc[2]*s); aG,hG=disc_alpha((gc[0]-x0)*s,(gc[1]-y0)*s,gc[2]*s)
    lens=hO&hG; lens_d=cv2.dilate(lens.astype(np.uint8),np.ones((3,3),np.uint8))>0
    return aO,aG,lens,lens_d
def shot(sprs,oc,gc,fill,cam,COL,type_alpha=None,groups=None):
    """sprs: [(name, world 'O'|'G', src grey, src alpha, M3 stage placement)] in draw order. Returns frame, stats."""
    C=camM(cam); aO,aG,lens,lens_d=geom(oc,gc,cam)
    P=np.array(COL['paper'],np.float32); O=np.array(COL['ochre'],np.float32); G=np.array(COL['green'],np.float32); F=np.array(fill,np.float32)
    aO3=aO[...,None]; aG3=aG[...,None]
    img=P*(1-aO3)*(1-aG3)+O*aO3*(1-aG3)+G*aG3*(1-aO3)+F*aO3*aG3
    ownO=(aO>=0.999)&~lens_d; ownG=(aG>=0.999)&~lens_d; st={'fig_px_in_lens':0,'h':{}}; vis={}
    for n,w,g,a,M in sprs:
        Mc=np.float32((C@M)[:2])
        gg=cv2.warpAffine(g,Mc,(W,W),flags=cv2.INTER_LANCZOS4,borderValue=0); aa=cv2.warpAffine(a,Mc,(W,W),flags=cv2.INTER_LINEAR,borderValue=0).astype(np.float32)/255.
        aa=aa*(ownO if w=='O' else ownG); img=img*(1-aa[...,None])+gg.astype(np.float32)[...,None]*aa[...,None]
        st['fig_px_in_lens']+=int((aa>0)[lens].sum()); vis[n]=aa>0.5
    for grp,ns in (groups or {}).items():
        m=np.zeros((W,W),bool)
        for n in ns:
            if n in vis: m|=vis[n]
        ys=np.where(m.any(axis=1))[0]; st['h'][grp]=int(ys.max()-ys.min()+1) if len(ys) else 0
    if type_alpha is not None and type_alpha.any():
        L=cv2.warpAffine(type_alpha,np.float32(C[:2]),(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
        L[cv2.dilate(((aO>0)|(aG>0)).astype(np.uint8),np.ones((5,5),np.uint8))>0]=0
        img=img*(1-L[...,None])+np.array(COL['ink'],np.float32)*L[...,None]; st['type_px_in_lens_or_disc']=0
    return np.clip(img+0.5,0,255).astype(np.uint8),st
