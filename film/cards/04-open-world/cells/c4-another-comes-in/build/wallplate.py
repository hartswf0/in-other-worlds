"""wallplate.py -- the ONE fixed plate of cell 4: the inside camera, close on the open slot.
Built from the card's shared wall (build/wall.py, copied here unedited as wall.py). HANDMADE in code.
Inside camera = mirror of the outside camera. Slot = PANEL mirrored = inside wall x 79..359.
Camera: K=1.6 screen px per wall px; slot on screen x 64..512; threshold line (foot of the wall) y=955."""
import numpy as np,cv2
import wall as W
K=1.6; SLOT=(64,512); T=955
_X0=79-SLOT[0]/K; _Y0=880-T/K
def build():
    L=W.mirror(W.wall_rgba(K)).copy()                       # 1536 px, K px per wall px, inside view
    n=L.shape[0]; xs=(np.arange(n,dtype=np.float32)+0.5)/K   # wall x of each column
    hole=np.clip(np.minimum(xs-79,359-xs)*K+0.5,0,1)[None,:]*np.ones((n,1),np.float32)
    a=L[...,3]*(1-hole)                                      # green alpha with the slot cut out
    green=(W.mirror(W.wall_rgba(K))[...,3]>0.5)&(hole<0.5)
    # contact shadow of the cut jambs on the paper beyond (same recipe as wall.py: 3 px, down-right)
    solid=(L[...,3]>0.5).astype(np.float32)*(1-hole)
    sh=cv2.GaussianBlur(np.roll(np.roll(solid,3,0),3,1),(0,0),2.6)*0.22*hole
    out=np.zeros_like(L); out[...,:3]=L[...,:3]; out[...,3]=a
    ink=np.array(W.INK,np.float32)/255.
    al=a+sh*(1-a); out[...,:3]=(L[...,:3]*a[...,None]+ink*(sh*(1-a))[...,None])/np.maximum(al,1e-6)[...,None]; out[...,3]=al
    x0=int(round(_X0*K)); y0=int(round(_Y0*K))
    return out[y0:y0+960,x0:x0+960].copy()
def slot_matte():
    """uint8 960x960: 255 where the opening is (bare paper beyond + the paper floor under the wall), 0 where wall is"""
    w=build(); return ((w[...,3]<0.02)).astype(np.uint8)*255
def wall_mask():
    w=build(); return (w[...,3]>0.02)
