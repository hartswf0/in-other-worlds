"""Cut the cranking arm out of clip 77a0080e frame by frame (cv2.grabCut, logged seeds; no SAM model is installed),
track hub and grip, and cut one reel for the far/foreground strips. Writes layers/hand_XX.png, layers/reel.png, layers/hand_track.json."""
import cv2, numpy as np, json, os, sys, hashlib, math
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.join(CELL,'..','..','sources','turn'); RAW=os.path.join(SRC,'raw'); LAY=os.path.join(CELL,'layers'); HC=os.path.join(SRC,'handcut'); os.makedirs(HC,exist_ok=True)
N=48; UP=3.4; GAMMA=2.6
hub=[]
for f in range(N):
    g=cv2.cvtColor(cv2.imread(f'{RAW}/f{f+1:04d}.png'),cv2.COLOR_BGR2GRAY)
    c=cv2.HoughCircles(cv2.medianBlur(g,5),cv2.HOUGH_GRADIENT,dp=1.5,minDist=300,param1=120,param2=30,minRadius=55,maxRadius=75)
    hub.append(c[0][0][:3] if c is not None else (np.nan,)*3)
hub=np.array(hub,float); t=np.arange(N)
def robust(y):
    ok=~np.isnan(y)
    for _ in range(4):
        p=np.polyfit(t[ok],y[ok],2); r=np.abs(y-np.polyval(p,t)); ok=(~np.isnan(y))&(r<max(4,2.5*np.nanmedian(r[ok])))
    return np.polyval(p,t), int(ok.sum())
hx,nx=robust(hub[:,0]); hy,ny=robust(hub[:,1]); R=float(np.nanmedian(hub[:,2]))
track=[]; prevmask=None; chk=[]
for f in range(N):
    im=cv2.imread(f'{RAW}/f{f+1:04d}.png'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); H,W=g.shape
    X,Y=np.meshgrid(np.arange(W),np.arange(H))
    x0=hx[f]-118; x1=hx[f]+30
    roi=(X>=x0)&(X<=x1)&(Y>hy[f]-70)
    rr=np.hypot(X-hx[f],Y-hy[f])
    right_face=(X>hx[f]+8)&(rr<R+4)&(Y<hy[f]+10)          # the reel's bright spokes, right of the hub
    cand=((g>120)&roi&~right_face).astype(np.uint8)
    cand=cv2.morphologyEx(cand,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cand)
    core=(g>200)&roi&~right_face
    best=max(range(1,n),key=lambda i:(core&(lab==i)).sum())
    comp=(lab==best)
    gc=np.full((H,W),cv2.GC_BGD,np.uint8)
    gc[cv2.dilate(comp.astype(np.uint8),np.ones((7,7),np.uint8))>0]=cv2.GC_PR_BGD
    gc[comp]=cv2.GC_PR_FGD
    gc[cv2.erode((comp&(g>185)).astype(np.uint8),np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    gc[~roi]=cv2.GC_BGD; gc[g<60]=cv2.GC_BGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65))
    try: cv2.grabCut(im,gc,None,bg,fg,3,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    m=((gc==cv2.GC_FGD)|(gc==cv2.GC_PR_FGD)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1: m=(lab==1+int(np.argmax(st[1:,4]))).astype(np.uint8)
    # grip: mask pixels nearest the hub side (within 46 px of the hub); angle of their centroid about the hub
    near=(m>0)&(rr<=np.percentile(rr[m>0],15))

    gx,gy=X[near].mean(),Y[near].mean()
    ys,xs=np.nonzero(m); bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    # upscale cut-out with alpha (bicubic image, smoothed matte thresholded back to a paper-cut edge)
    crop=im[by0:by1,bx0:bx1]; a=m[by0:by1,bx0:bx1].astype(np.float32)
    pad=4; crop=cv2.copyMakeBorder(crop,pad,pad,pad,pad,cv2.BORDER_REPLICATE); a=cv2.copyMakeBorder(a,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0)
    big=cv2.resize(crop,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC)
    ab=cv2.resize(a,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC); ab=cv2.GaussianBlur(ab,(0,0),2.2)
    ab=np.clip((ab-0.5)*6+0.5,0,1)                     # matte only: tight ramp, erodes ~0 px, no soft halo
    # decontaminate: push edge pixels' colour from the interior (inpaint outward)
    inner=(ab>0.95).astype(np.uint8); big=cv2.inpaint(big,((ab>0.02)&(inner==0)).astype(np.uint8),3,cv2.INPAINT_TELEA)
    big=(255*np.power(big.astype(np.float32)/255,GAMMA)).astype(np.uint8)   # printed down (one tone curve) so the pale arm separates from paper
    rgba=np.dstack([big,(ab*255).astype(np.uint8)])
    cv2.imwrite(f'{HC}/hand_{f:02d}.png',rgba)
    o=lambda px,py:[round((px-bx0+pad)*UP,2),round((py-by0+pad)*UP,2)]
    track.append(dict(src_frame=f,hub_src=[round(hx[f],2),round(hy[f],2)],grip_src=[round(gx,2),round(gy,2)],
        hub_in_cutout=o(hx[f],hy[f]),grip_in_cutout=o(gx,gy),size=[rgba.shape[1],rgba.shape[0]],bbox_src=[int(bx0),int(by0),int(bx1),int(by1)],
        file=f'sources/turn/handcut/hand_{f:02d}.png',sha256=hashlib.sha256(open(f'{HC}/hand_{f:02d}.png','rb').read()).hexdigest()[:16],
        grabcut=dict(roi_x=[round(x0,1),round(x1,1)],fg_seed='g>185 in arm component, eroded 3x3',pr_fg='g>120 component with most g>200 pixels',bg='g<60, outside roi',iters=3,area=int(m.sum()))))
    v=im.copy(); v[m>0]=(0.5*v[m>0]+np.array([0,0,127])).astype(np.uint8); cv2.circle(v,(int(hx[f]),int(hy[f])),2,(0,255,0),-1); cv2.circle(v,(int(gx),int(gy)),2,(255,255,0),-1); chk.append(v)
ang=np.unwrap([math.atan2(tr['grip_src'][1]-tr['hub_src'][1],tr['grip_src'][0]-tr['hub_src'][0]) for tr in track])
for tr,a in zip(track,ang): tr['crank_angle_unwrapped']=round(float(a),4)
# reel cut-out: a frame with the hand below the reel face
f=30; im=cv2.imread(f'{RAW}/f{f+1:04d}.png'); H,W=im.shape[:2]; X,Y=np.meshgrid(np.arange(W),np.arange(H))
S=4.0; cx,cy=hx[f],hy[f]; r=R-1
x0=int(cx-r-3);y0=int(cy-r-3);x1=int(cx+r+4);y1=int(cy+r+4); y1=min(y1,H)
big=cv2.resize(im[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
Xb,Yb=np.meshgrid(np.arange(big.shape[1]),np.arange(big.shape[0]))
a=np.clip(r*S-np.hypot(Xb-(cx-x0)*S,Yb-(cy-y0)*S)+0.5,0,1)
hm=np.zeros((H,W),np.uint8)  # remove the arm where it crosses this reel frame
cv2.imwrite(f'{LAY}/reel.png',np.dstack([big,(a*255).astype(np.uint8)]))
json.dump(dict(tone_curve_gamma=GAMMA,source='77a0080e frames 0..47 (source 29.97 fps)',upscale=UP,reel_radius_src=R,hub_fit_inliers=[nx,ny],
  reel=dict(file='layers/reel.png',src_frame=f,scale=S,centre_in_cutout=[round((cx-x0)*S,1),round((cy-y0)*S,1)],radius=round(r*S,1)),frames=track),open(f'{LAY}/hand_track.json','w'),indent=1)
cv2.imwrite(f'{SRC}/chk/cut.jpg',np.vstack([np.hstack(chk[i:i+12]) for i in range(0,48,12)]))
print('angles',np.round(ang,2).tolist())
