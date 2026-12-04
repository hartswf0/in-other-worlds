"""wall.py -- the one green wall of card 04, for every cell (written by cell c1-knock; import a copy, do not edit).

Coordinates: WALL SPACE = the 960x960 frame of the wide OUTSIDE camera (behind the man who knocks).
The wide INSIDE camera is the mirror image: x_inside = 959 - x_outside (use mirror()).
  WALL  = (40, 50, 920, 880)   x0,y0,x1,y1 of the green flat; paper shows round it and below it (the floor is bare paper)
  PANEL = (600, 50, 880, 880)  the door-wide panel (280 px) that is cut free and slid; outside coords.
                               Seen from inside it is x 79..359. The man's blows land at about (745, 372).
Colours are sampled from the plate (ref/geometry.json): PAPER (251,243,234), GREEN (26,66,56).
Everything here is HANDMADE in code: fibre is seeded noise (seed 4), no photograph.

API
  paper(h=960,w=960)                        -> uint8 RGB paper ground with fibre
  wall_rgba(scale=1.0)                      -> float32 RGBA (0..1) of the whole wall-space frame at `scale` px per wall px:
                                               the green flat with fibre, cut edge, and a 3 px contact shadow on the paper
  view(layer, cam, out=960)                 -> crop/resample a wall-space layer for camera cam=(x0,y0,s): screen = (wall-(x0,y0))*s
  flex(layer, d, contact, scale=1.0)        -> the layer bowed by a blow: top edge at the contact column moves down d px
                                               (wall px), with a dent shading round the contact point; d=0 returns the layer
  over(bg_rgb_uint8, layer_rgba_float)      -> composite
  Spring(...)                               -> the damped spring every cell must use for the wall's deflection
  mirror(img)                               -> inside-camera view of an outside-camera image (and back)
"""
import numpy as np, cv2
PAPER=(251,243,234); GREEN=(26,66,56); INK=(23,21,15)
WALL=(40,50,920,880); PANEL=(600,50,880,880); CONTACT=(745,372); SEED=4
FLEX_GAIN=1.8      # px of top-edge deflection per px/frame of measured hand speed
def _noise(h,w,seed,sig):
    r=np.random.RandomState(seed); n=r.rand(h,w).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),sig); n=(n-n.mean())/(n.std()+1e-6); return n
def _fibre(h,w,seed):
    """paper fibre: fine grain + long soft horizontal/diagonal fibres + broad mottling"""
    g=_noise(h,w,seed,0.7)*0.5
    r=np.random.RandomState(seed+1); f=r.rand(h,w).astype(np.float32)
    f=cv2.GaussianBlur(f,(0,0),sigmaX=9,sigmaY=0.8); f=(f-f.mean())/(f.std()+1e-6)
    m=_noise(h//8+1,w//8+1,seed+2,3); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC)
    return g+0.6*f+0.7*m
_cache={}
def paper(h=960,w=960,seed=SEED+10):
    k=('p',h,w,seed)
    if k not in _cache:
        t=_fibre(h,w,seed); _cache[k]=np.clip(np.array(PAPER,np.float32)[None,None]+t[...,None]*1.6,0,255).astype(np.uint8)
    return _cache[k].copy()
def wall_rgba(scale=1.0):
    k=('w',scale)
    if k in _cache: return _cache[k]
    n=int(round(960*scale)); t=_fibre(n,n,SEED)
    # fibre is laid at the finest scale asked for, so wide and close views show the same sheet
    rgb=np.clip(np.array(GREEN,np.float32)[None,None]+t[...,None]*np.array([3.2,4.6,4.0],np.float32),0,255)/255.
    a=np.zeros((n,n),np.float32); x0,y0,x1,y1=[int(round(v*scale)) for v in WALL]; a[y0:y1,x0:x1]=1
    a=cv2.GaussianBlur(a,(0,0),0.5*max(scale,1))
    # contact shadow of the sheet lying on the paper: 3 px, offset down-right, on the paper only
    sh=cv2.GaussianBlur(np.roll(np.roll(a,int(round(2*scale)),0),int(round(1.5*scale)),1),(0,0),1.6*scale)*0.22
    sa=np.clip(sh*(1-a),0,1)
    out=np.zeros((n,n,4),np.float32)
    al=a+sa*(1-a)
    out[...,:3]=(rgb*a[...,None]+np.array(INK,np.float32)/255.*(sa*(1-a))[...,None])/np.maximum(al,1e-6)[...,None]
    out[...,3]=al; _cache[k]=out; return out
def view(layer,cam,out=960,layer_scale=1.0):
    """cam=(x0,y0,s) in wall px: screen=(wall-(x0,y0))*s. layer is at layer_scale px per wall px."""
    x0,y0,s=cam; k=s/layer_scale
    M=np.array([[k,0,-x0*s],[0,k,-y0*s]],np.float32)
    return cv2.warpAffine(layer,M,(out,out),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def flex(layer,d,contact=CONTACT,scale=1.0):
    """Bow the sheet. d = deflection in wall px (signed: + is pushed away from the outside camera).
    Geometry: the flat rocks about its foot and bows across its width, so its top edge at the contact column
    moves down by exactly d (this is the measurable quantity); the texture pinches toward the contact point;
    the dent is shaded as if lit from upper left. d=0 is the identity."""
    if abs(d)<1e-4: return layer
    h,w=layer.shape[:2]; ys,xs=np.mgrid[0:h,0:w].astype(np.float32)
    X=xs/scale; Y=ys/scale; cx,cy=contact; x0,y0,x1,y1=WALL
    gx=0.35+0.65*np.exp(-((X-cx)**2)/(2*300.0**2)); gx/= (0.35+0.65)   # 1 at the contact column
    wy=np.clip((y1-Y)/(y1-y0),0,1.15)
    r2=(X-cx)**2+(Y-cy)**2; bump=np.exp(-r2/(2*170.0**2))
    sy=Y-d*gx*wy - 0.035*d*bump*(Y-cy)/17.0
    sx=X - 0.035*d*bump*(X-cx)/17.0 + 0.25*d*np.exp(-((Y-cy)**2)/(2*260.0**2))*np.clip((X-(x1-200))/200,0,1)
    out=cv2.remap(layer,(sx*scale).astype(np.float32),(sy*scale).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    # dent shading: slope of the bump against a light from upper left; ring of light and dark round the contact
    slope=(-(X-cx)*0.7-(Y-cy)*0.7)/170.0*bump
    shade=1.0+0.42*d*slope/6.0 - 0.035*abs(d)*bump/6.0
    out[...,:3]=np.clip(out[...,:3]*shade[...,None],0,1)
    return out
def over(bg,layer):
    a=layer[...,3:4]; return np.clip(bg.astype(np.float32)*(1-a)+layer[...,:3]*255.*a,0,255).astype(np.uint8)
def mirror(img): return img[:,::-1].copy()
class Spring:
    """Damped spring for the wall's deflection, stepped once per film frame (24 fps), 8 substeps.
    kick(speed) adds an impulse so that an isolated blow peaks at FLEX_GAIN*speed px. Period 6 frames, zeta 0.5:
    an isolated 19 px blow is under 1 px within 7 frames."""
    W=2*np.pi/6.0; Z=0.5; SUB=8
    def __init__(self): self.x=0.0; self.v=0.0; self._unit=None
    def _peak_unit(self):
        if Spring._cal is None:
            s=Spring.__new__(Spring); s.x=0.0; s.v=1.0; p=0.0
            for _ in range(24):
                s.step(); p=max(p,abs(s.x))
            Spring._cal=p
        return Spring._cal
    _cal=None
    def kick(self,speed): self.v+=FLEX_GAIN*speed/self._peak_unit()
    def step(self):
        dt=1.0/self.SUB
        for _ in range(self.SUB):
            a=-self.W**2*self.x-2*self.Z*self.W*self.v; self.v+=a*dt; self.x+=self.v*dt
        return self.x
if __name__=='__main__':
    import sys
    bg=paper(); w=wall_rgba(1.0); cv2.imwrite(sys.argv[1] if len(sys.argv)>1 else 'wall_test.png',np.hstack([over(bg,w),over(bg,flex(w,16.0))])[...,::-1])
