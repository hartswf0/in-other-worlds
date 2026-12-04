#!/usr/bin/env python3
"""B31: bench plate, trimap, fractional alpha, foreground estimation, for every stabilised unique frame.
Method: difference matting against the empty-bench plate (no SAM; cv2/numpy only).
 trimap: sure-bg  d < T0 ; sure-fg d > T1 ; unknown between -> alpha = (d-T0)/(T1-T0)
 foreground colour: F = (I - (1-a)B)/a  (decontamination of the dark bench out of the edge pixels)
Hair (dark on a dark ground) carries no usable difference and is NOT recovered: stated in proof.md."""
from common import *
T0,T1=8.,20.
S=[cv2.imread(f'{SRCD}/stab/{f:04d}.png',0).astype(np.float32) for f in range(490)]
use=list(range(288,358,2))   # the dark-exposure stretch of the print; other frames are brought to it by a per-frame gain and offset
p10=np.percentile(np.stack([S[f] for f in use]),10,axis=0)
B=np.minimum(p10,78.)
B[:, :60]=p10[:, :60]                       # tray and bowl: static bright bench furniture, keyed out
bare=np.median(np.stack([S[f] for f in range(290,312,2)]),0)
bmin=np.min(np.stack([cv2.GaussianBlur(S[f],(0,0),0.8) for f in range(288,318,2)]),0)
B[118:190,62:160]=np.maximum(B[118:190,62:160],bmin[118:190,62:160])   # bare wheel head with its pale ring (minimum over the bare-wheel frames, so the passing arm is not in it)
furn=cv2.dilate((np.percentile(np.stack([S[f] for f in range(60,240,4)]),30,axis=0)[:, :90]>88).astype(np.uint8),np.ones((7,7),np.uint8)); furn[118:]=0; furn[:, :62][p10[:, :62]>100]=1; B[:, :90][furn>0]=255.   # static bright bench furniture (tray, bowl) is never foreground
B=cv2.GaussianBlur(B,(0,0),0.5)
np.save(f'{SRCD}/plate.npy',B); np.save(f'{SRCD}/bare.npy',bare)
os.makedirs(f'{SRCD}/rgba',exist_ok=True)
def refs(I): return float(np.median(I[10:55,30:140])), float(np.percentile(I[98:122,8:44],90))
w0,t0=refs(np.median(np.stack([S[f] for f in (352,354,356)]),0))
sc=json.load(open(f'{CELL}/state/stabilisation.json'))['scores']; gains={}
for f in range(0,490,2):
    I=S[f]; w,t=refs(I)
    g=(t-w)/(t0-w0) if sc[f]>0.93 else 1.0   # tray hidden by her arm: those frames are already in the dark stretch
    g=float(np.clip(g,0.4,1.5)); o=w-g*w0; gains[f]=[g,o]
    I=(I-o)/g                                  # frame brought to the plate's exposure (print fog removed)
    d=I-B
    a=np.clip((d-T0)/(T1-T0),0,1)
    # remove specks: keep components of the sure/unknown region that contain sure-fg and have area
    m=(a>0).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m,connectivity=8)
    keep=np.zeros(n,bool)
    for k in range(1,n):
        if st[k,4]>=40 and (a[lab==k]>=1).sum()>=12: keep[k]=True
    a=a*keep[lab]
    # edge cleaning: soft smudges of wheel sheen that are not attached to a solid core are dropped
    core=(a>0.6).astype(np.uint8); n2,l2,s2,c2=cv2.connectedComponentsWithStats(core,connectivity=8); k2=np.zeros(n2,bool)
    for k in range(1,n2):
        x,y,w_,h_,ar=s2[k]
        furniture = x+w_<92 and 80<y and y+h_<118 and ar<160     # leftover corner of the fixed tray
        sheen = y>=126 and 40<=x and x+w_<=168 and float(I[l2==k].mean())<128   # wheel-head sheen, darker than cup or skin
        if ar>=60 and not furniture and not sheen: k2[k]=True
    core=k2[l2].astype(np.uint8)
    a=a*cv2.dilate(core,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    a[:, :14]=0
    Fg=np.where(a>0.02,(I-(1-a)*B)/np.maximum(a,0.02),I); Fg=np.clip(np.minimum(Fg,cv2.dilate(I,np.ones((3,3),np.uint8))),0,255)   # recovered colour may not exceed the brightest real neighbour: stops light specks at thin-alpha edges
    np.savez_compressed(f'{SRCD}/rgba/{f:04d}.npz',a=a.astype(np.float32),F=Fg.astype(np.float32))
json.dump(gains,open(f'{CELL}/state/exposure.json','w')); print('mattes done',[ (f,np.round(gains[f],2).tolist()) for f in (190,236,258,300,352,420)])
