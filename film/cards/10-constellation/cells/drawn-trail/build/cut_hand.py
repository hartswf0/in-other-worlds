"""B29 GrabCut / B31 matte: cut the marker hand frame by frame from clip 6022db06 (no SAM model installed).
Clean plate = median of frames 80..125 (board with no arm). Seed = colour difference to plate; refine with cv2.grabCut;
scissor cut across the forearm at a fixed distance from the tracked tip. Writes layers/hand/h_NNNN.png (RGBA, 320x240 src coords)
and layers/hand/track.json (tip, per source frame)."""
import cv2, numpy as np, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.join(CELL,'..','..','sources','drawn-trail','mk')
OUT=os.path.join(CELL,'layers','hand'); os.makedirs(OUT,exist_ok=True)
F0,F1=6,66; L_CUT=96.0
AX=np.array([118.,-92.]); AX/=np.linalg.norm(AX)   # forearm axis elbow->tip measured on frame 8
def rd(i): return cv2.imread(os.path.join(SRC,f'f_{i+1:04d}.png'))
plate=np.median(np.stack([rd(i) for i in range(80,126,5)]),0).astype(np.uint8)
cv2.imwrite(os.path.join(OUT,'plate.png'),plate)
plab=cv2.cvtColor(plate,cv2.COLOR_BGR2LAB).astype(np.float32)
track={}
prev=None
for i in range(F0,F1+1):
    im=rd(i); lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32)
    d=lab-plab; chroma=np.hypot(d[...,1],d[...,2]); dl=-d[...,0]
    sure=((chroma>14)|(dl>75)).astype(np.uint8)
    prob=((chroma>7)|(dl>45)).astype(np.uint8)
    sure=cv2.morphologyEx(sure,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    prob=cv2.dilate(sure,np.ones((7,7),np.uint8))&prob | sure
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); m[prob>0]=cv2.GC_PR_FGD; m[cv2.erode(sure,np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    m[:, :34][m[:, :34]==cv2.GC_FGD]=cv2.GC_PR_FGD
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    try: cv2.grabCut(im,m,None,bg,fg,3,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
    keep=((lab[...,1]>135)|(lab[...,2]<112)|((lab[...,0]<70)&(chroma>10))).astype(np.uint8)   # skin, blue wristband, or dark: drops the violet-grey cast shadow
    a&=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # keep the component containing the arm (largest)
    n,lb,st,_=cv2.connectedComponentsWithStats(a,8)
    if n>1: a=(lb==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
    ys,xs=np.nonzero(a)
    if len(xs)<150: break
    # marker tip: extreme mask point along the forearm axis, taken among the top of the fist
    proj=xs*AX[0]+ys*AX[1]; k=np.argsort(proj)[-6:]
    tip=np.array([xs[k].mean(),ys[k].mean()])
    # scissor cut: keep within L_CUT of the tip along the axis
    Y,X=np.mgrid[0:240,0:320]; along=(X-tip[0])*AX[0]+(Y-tip[1])*AX[1]
    a[along<-L_CUT]=0
    af=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.3); af=np.clip((af-0.33)/0.34,0,1)   # matte edge (B31, simple feather)
    af[along<-L_CUT]=0
    im=im*(cv2.dilate((af>0).astype(np.uint8),np.ones((13,13),np.uint8))[...,None])   # blank the unused board to keep the layer small; colour kept 6 px beyond the matte
    rgba=np.dstack([im,(af*255).astype(np.uint8)])
    cv2.imwrite(os.path.join(OUT,f'h_{i:04d}.png'),rgba)
    track[i]={'tip':[float(tip[0]),float(tip[1])],'area':int(a.sum())}
json.dump({'axis':AX.tolist(),'L_cut':L_CUT,'frames':track,'clip':'6022db06-27a3-55ab-a513-03d450c8e5d7','fps':29.97},open(os.path.join(OUT,'track.json'),'w'),indent=0)
# check sheet
tiles=[]
for i in sorted(track)[::4]:
    r=cv2.imread(os.path.join(OUT,f'h_{i:04d}.png'),cv2.IMREAD_UNCHANGED); al=r[...,3:]/255.
    c=(r[...,:3]*al+np.array([232,244,251])*(1-al)).astype(np.uint8)
    t=track[i]['tip']; cv2.circle(c,(int(round(t[0])),int(round(t[1]))),3,(0,0,255),1)
    cv2.putText(c,str(i),(4,14),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,0),1); tiles.append(cv2.resize(c,(480,360),interpolation=cv2.INTER_CUBIC))
while len(tiles)%4: tiles.append(np.zeros_like(tiles[0]))
rows=[np.hstack(tiles[k:k+4]) for k in range(0,len(tiles),4)]
cv2.imwrite(os.path.join(CELL,'..','..','sources','drawn-trail','hand_check.jpg'),np.vstack(rows))
print([ (i,[round(v) for v in track[i]['tip']],track[i]['area']) for i in sorted(track)])
