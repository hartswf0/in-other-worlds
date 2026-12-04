# wheel contour (ring A source), cup-foot ring (ring 1), S126 substrate measurements
import cv2,numpy as np,json,os
from common import *
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
bare=np.load(os.path.join(SRC,'bare_med.npy')).astype(np.uint8)
# --- wheel head: GrabCut with a box seed on the bare-wheel median plate (frames 272-290)
bgr=cv2.cvtColor(bare,cv2.COLOR_GRAY2BGR); m=np.zeros(bare.shape,np.uint8)
zone=np.zeros(bare.shape,np.uint8); cv2.ellipse(zone,(114,170),(70,36),0,0,360,1,-1)
sm=cv2.GaussianBlur(bare,(0,0),1.2)
inside=float(np.median(sm[166:176,70:160])); outside=float(np.percentile(sm[zone>0],8)); T=(inside+outside)/2
seed=cv2.morphologyEx(((sm>T)&(zone>0)).astype(np.uint8),cv2.MORPH_OPEN,K(3))
m[:]=cv2.GC_BGD; m[zone>0]=cv2.GC_PR_BGD; m[seed>0]=cv2.GC_PR_FGD; m[cv2.erode(seed,K(4))>0]=cv2.GC_FGD
cv2.grabCut(bgr,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
print('wheel levels',inside,outside,T)
w=((m==1)|(m==3)).astype(np.uint8); w=cv2.morphologyEx(w,cv2.MORPH_OPEN,K(3))
n,lab,st,_=cv2.connectedComponentsWithStats(w); w=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
w[192:]=0   # pedestal below the wheel head is not part of the head
cv2.imwrite(os.path.join(SRC,'wheel_matte.png'),w*255)
def contour_up(mask_f,up=8):
    big=cv2.resize(mask_f.astype(np.float32),None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(big,(0,0),up*0.6)
    cs,_=cv2.findContours((big>0.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)[:,0,:].astype(np.float32)
    return (c+0.5)/up-0.5, big
wc,_=contour_up(cv2.GaussianBlur(w.astype(np.float32),(0,0),2.0))
# --- cup at rest: mean of per-frame GrabCut cup mattes over resting frames 44..244
ks=list(range(44,246,2))
P=np.mean([cv2.imread(os.path.join(SRC,'seg',f'{k:04d}.png'),0)==2 for k in ks],0)
cc,_=contour_up(P)
# foot: half-level threshold matte on the median resting plate (foot grey against wheel grey), box x96..128 y157..172
rest=np.load(os.path.join(SRC,'rest_med.npy'))
fb=rest[157:172,96:128]; foot_lv=float(np.percentile(fb,97)); wheel_lv=float(np.median(rest[169:172,98:126])); Tf=(foot_lv+wheel_lv)/2
fm=np.zeros(rest.shape,np.float32); fm[159:172,96:128]=(rest[159:172,96:128]>Tf)
n_,lab_,st_,_=cv2.connectedComponentsWithStats(fm.astype(np.uint8)); fm=(lab_==1+np.argmax(st_[1:,4])).astype(np.float32)
cv2.imwrite(os.path.join(SRC,'foot_matte.png'),(fm*255).astype(np.uint8))
up=8
soft=np.zeros(rest.shape,np.float32); soft[159:172,96:128]=np.clip((rest[159:172,96:128]-Tf)/8+0.5,0,1); soft*=cv2.dilate(fm,K(1))
big=cv2.GaussianBlur(cv2.resize(soft,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC),(0,0),up*0.4); mb=(big>0.5)
ys=np.nonzero(mb.any(1))[0]; ybot=ys.max(); wid=mb.sum(1)
rows=np.arange((ys.min()+ybot)//2,ybot+1); ymaj=rows[np.argmax(wid[rows])]   # widest row of the lower half of the foot blob (upper half merges into the bowl)
xs=np.nonzero(mb[ymaj])[0]; cx=(xs.min()+xs.max())/2
low=np.array([[x, np.nonzero(mb[:,x])[0].max()] for x in range(xs.min(),xs.max()+1)],np.float32)
low=low[low[:,1]>=ymaj]
ref=np.stack([2*cx-low[:,0],2*ymaj-low[:,1]],1)   # point reflection through the foot centre: INFERRED far side
ring=np.vstack([low,ref]); ring=(ring+0.5)/up-0.5
ring_staircase=ring.copy()
# REPAIR r1: ring 1 = axis-aligned ellipse least-squares fitted to the MEASURED lower arc only (x^2, x, y^2, y terms);
# the far half of the ellipse is INFERRED (the foot's far edge is hidden by the bowl in every resting frame).
lo=(low+0.5)/up-0.5; X_,Y_=lo[:,0]-lo[:,0].mean(),lo[:,1]-lo[:,1].mean()
c_,_,_,_=np.linalg.lstsq(np.stack([X_*X_,X_,Y_*Y_,Y_],1),np.ones(len(lo)),rcond=None)
A_,B_,C_,D_=c_; ex=-B_/(2*A_); ey=-D_/(2*C_); k_=1+A_*ex*ex+C_*ey*ey; ea=float(np.sqrt(k_/A_)); eb=float(np.sqrt(k_/C_))
ex+=lo[:,0].mean(); ey+=lo[:,1].mean()
res=np.abs(((lo[:,0]-ex)/ea)**2+((lo[:,1]-ey)/eb)**2-1)
th=np.linspace(0,2*np.pi,241)[:-1]; ring=np.stack([ex+ea*np.cos(th),ey+eb*np.sin(th)],1).astype(np.float32)
ell=dict(cx=float(ex),cy=float(ey),a=ea,b=eb,aspect=eb/ea,n_arc_points=int(len(lo)),arc_x_range=[float(lo[:,0].min()),float(lo[:,0].max())],
  max_abs_residual=float(res.max()),measured_half='lower (y > cy): fitted to measured foot edge',inferred_half='upper (y < cy): continuation of the fitted ellipse, not seen')
print('ring ellipse',ell)
foot={'cx':float((cx+0.5)/up-0.5),'cy':float((ymaj+0.5)/up-0.5),'half_width':float((xs.max()-xs.min())/2/up),'half_depth':float((ybot-ymaj)/up),
      'threshold':Tf,'foot_level':foot_lv,'wheel_level':wheel_lv,'resting_frames':[44,244],'n_frames':len(ks)}
# --- S126: gate weave (subpixel, tray region, vs frame 150), vignette, dirt
ref_g=gray(150).astype(np.float32); x0,y0,x1,y1=6,96,78,160
weave={}
for k in range(18,256,2):
    (dx,dy),r=cv2.phaseCorrelate(ref_g[y0:y1,x0:x1],gray(k).astype(np.float32)[y0:y1,x0:x1],cv2.createHanningWindow((x1-x0,y1-y0),cv2.CV_32F))
    weave[k]=[round(dx,3),round(dy,3),round(r,3)]
W=np.array([v[:2] for v in weave.values()])
import importlib.util
vig={}
for k in (14,44,150,244,268):
    g=gray(k).astype(np.float32); vig[k]={'backdrop_mean_top_left':round(float(g[20:60,20:150].mean()),1),'corner_tl':round(float(g[6:20,8:30].mean()),1),'top_mid':round(float(g[6:20,150:170].mean()),1),'corner_tr':round(float(g[6:20,290:312].mean()),1)}
dirt={}
for k in range(16,268,2):
    a,b,c=[gray(j).astype(np.int16) for j in (k-2,k,k+2)]
    d=(np.abs(b-a)>28)&(np.abs(b-c)>28)&(np.abs(a-c)<8)
    n,lab,st,_=cv2.connectedComponentsWithStats(d.astype(np.uint8))
    sp=[[int(st[i,0]),int(st[i,1]),int(st[i,4])] for i in range(1,n) if st[i,4]<=12]
    if sp: dirt[k]=sp
json.dump({'wheel_contour_src':wc.round(2).tolist(),'wheel_bbox':[float(wc[:,0].min()),float(wc[:,1].min()),float(wc[:,0].max()),float(wc[:,1].max())],
 'cup_rest_contour_src':cc.round(2).tolist(),'ring1_src':ring.round(2).tolist(),'ring1_ellipse':ell,'ring1_staircase_r0':ring_staircase.round(2).tolist(),'foot':foot,
 'ring1_note':'axis-aligned ellipse least-squares fitted to the measured lower arc of the foot matte (resting frames 44-244); the upper half is the inferred continuation',
 'gate_weave':{'per_frame_dx_dy_response':weave,'std_px':W.std(0).round(3).tolist(),'range_px':[W.min(0).round(3).tolist(),W.max(0).round(3).tolist()]},
 'vignette':vig,'single_frame_specks':dirt,'specks_frames':len(dirt),'specks_total':sum(len(v) for v in dirt.values())},
 open(os.path.join(CELL,'build','measured.json'),'w'))
print(foot, 'wheel',wc.min(0),wc.max(0),'weave std',W.std(0),'specks',len(dirt))
v=cv2.cvtColor(cv2.resize(bare,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4),cv2.COLOR_GRAY2BGR)
r=cv2.resize(np.load(os.path.join(SRC,'rest_med.npy')).astype(np.uint8),None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4); v2=cv2.cvtColor(r,cv2.COLOR_GRAY2BGR)
for img in (v,v2):
    cv2.polylines(img,[np.int32((wc+0.5)*4)],True,(0,255,255),1); cv2.polylines(img,[np.int32((ring+0.5)*4)],True,(0,0,255),1); cv2.polylines(img,[np.int32((cc+0.5)*4)],True,(0,255,0),1)
cv2.imwrite(os.path.join(SRC,'contours_debug.jpg'),np.hstack([v,v2])[400:800])
