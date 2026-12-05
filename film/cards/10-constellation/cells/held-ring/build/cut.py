#!/usr/bin/env python3
"""cut.py (cell held-ring): GrabCut cut-outs for the four holders (B29 GrabCut; B30 SAM 2 is not installed, so cv2 only).
child: frames 2..60 of clip cd47717f, cut here (this cell needs the stretch where the hand is OFF the door, frames 2..30,
       which no other cell cut); hand point tracked from the matte.
halt:  frames 4..52 of clip 814e3e9c, cut here with the seeding rule written by cell four-sheets (copied, credited).
fire:  the 30 'hold' cut-outs (source frames 28..57 of clip a1ae303e) already cut by cell four-sheets are copied, not re-cut.
mark:  the 320x240 RGBA arm frames cut by cell drawn-trail are copied with their tracked tip.
Writes layers/<world>/*.png and layers/cutouts.json."""
import cv2, numpy as np, json, os, shutil, glob
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); CARD=os.path.abspath(os.path.join(CELL,'..','..'))
SRC=os.path.join(CARD,'sources','four-sheets'); LAY=os.path.join(CELL,'layers')
out={}
def comps(a,frac=0.12):
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    if n<=1: return a
    big=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); keep=np.zeros_like(a)
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]>=frac*st[big,cv2.CC_STAT_AREA]: keep[lab==i]=1
    return keep
def write(world,f,im,a,hand,extra=None):
    ys,xs=np.nonzero(a); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    os.makedirs(f'{LAY}/{world}',exist_ok=True)
    cv2.imwrite(f'{LAY}/{world}/{f:04d}.png',np.dstack([im[y0:y1,x0:x1],a[y0:y1,x0:x1]*255]))
    d=dict(frame=f,bbox=[int(x0),int(y0),int(x1),int(y1)],hand=[round(hand[0]-x0,2),round(hand[1]-y0,2)],area=int(a.sum()))
    if extra: d.update(extra)
    out.setdefault(world,[]).append(d)
# ---- child
prev=None
for f in range(2,61):
    im=cv2.imread(f'{SRC}/fr_child/{f:04d}.png'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    m=np.full(g.shape,cv2.GC_BGD,np.uint8); pf=(g>105).astype(np.uint8)
    pf[:40,170:206]=0; pf[:112,224:]=0; pf[:,262:]=0; pf[:,:96]=0; pf[:26]=0     # door jamb strips and frame edges are not the child
    pf=cv2.morphologyEx(pf,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    m[22:240,96:262]=cv2.GC_PR_BGD; m[(pf>0)&(m==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD
    core=cv2.erode(pf,np.ones((7,7),np.uint8)); m[(core>0)&(m==cv2.GC_PR_FGD)]=cv2.GC_FGD
    ys_,xs_=np.nonzero(core[100:]); hx0=int(np.median(xs_))+4                      # head sits over the shirt: seeded ellipse (hair is darker than the threshold)
    e=np.zeros_like(m); cv2.ellipse(e,(hx0,84),(27,36),0,0,360,1,-1); m[(e>0)&(m!=cv2.GC_FGD)]=cv2.GC_PR_FGD
    e=np.zeros_like(m); cv2.ellipse(e,(hx0,88),(15,22),0,0,360,1,-1); m[e>0]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=comps(a,0.02)
    a[:,236:]=0                                                                    # straight scissor cut at the right
    # hand point: centroid of the 7 leftmost matte columns above the waist (the raised hand when it is up; the near elbow/arm when it is down)
    up=a.copy(); up[150:]=0; up[:,hx0-22:]=0                                       # raised hand: matte left of the head, above the chest
    isup=int(up.sum())>=25
    if not isup: up=a.copy(); up[:150]=0
    cols=np.nonzero(up.any(0))[0]; sel=np.zeros_like(a); sel[:,cols[0]:cols[0]+7]=up[:,cols[0]:cols[0]+7]
    ys,xs=np.nonzero(sel); hand=(float(xs.mean()),float(ys.mean()))
    write('child',f,im,a,hand,dict(hand_src=[round(hand[0],2),round(hand[1],2)],hand_up=isup))
# ---- halt (seeding rule from cells/four-sheets/build/cut.py, at 480x360)
HAND={4:(300,118),12:(262,88),20:(242,95),28:(270,75),36:(245,68),44:(262,70),52:(262,70)}; s=1.5
k=sorted(HAND)
tmp=[]
for f in range(4,53,2):
    im=cv2.resize(cv2.imread(f'{SRC}/fr_halt/{f:04d}.png'),(480,360),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    hx=float(np.interp(f,k,[HAND[i][0] for i in k]))*s; hy=float(np.interp(f,k,[HAND[i][1] for i in k]))*s
    m=np.full(g.shape,cv2.GC_BGD,np.uint8)
    dark=(g<52).astype(np.uint8); dark[:int(60*s)]=0; dark[:,:int(110*s)]=0
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(dark)
    if n<2: continue
    body=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
    near=cv2.dilate(body,np.ones((31,31),np.uint8))
    m[near>0]=cv2.GC_PR_BGD; m[body>0]=cv2.GC_PR_FGD; m[cv2.erode(body,np.ones((9,9),np.uint8))>0]=cv2.GC_FGD
    ys,xs=np.nonzero(body); cx=int(np.median(xs[ys<ys.min()+40])); top=ys.min()
    cv2.ellipse(m,(cx,top-int(14*s)),(int(22*s),int(26*s)),0,0,360,cv2.GC_PR_FGD,-1)
    cv2.ellipse(m,(cx,top-int(18*s)),(int(12*s),int(18*s)),0,0,360,cv2.GC_FGD,-1)
    lm=np.zeros_like(m); cv2.line(lm,(cx+int(18*s),top+int(20*s)),(int(hx),int(hy)),1,int(16*s)); m[(lm>0)&(g<75)]=cv2.GC_FGD
    hm=np.zeros_like(m); cv2.circle(hm,(int(hx),int(hy)),int(17*s),1,-1); m[(hm>0)&(g>120)]=cv2.GC_FGD; m[(hm>0)&(g<=120)&(m==cv2.GC_BGD)]=cv2.GC_PR_BGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=comps(a)
    tmp.append((f,im,a,(hx,hy)))
med=np.median([t[2].sum() for t in tmp])
for f,im,a,h in tmp:
    if 0.75*med<a.sum()<1.3*med: write('halt',f,im,a,h)
# ---- fire: copy four-sheets hold cut-outs
fs=json.load(open(os.path.join(CARD,'cells','four-sheets','layers','cutouts.json')))
os.makedirs(f'{LAY}/fire',exist_ok=True)
for d in fs:
    if d['world']=='fire' and d['kind']=='hold':
        shutil.copy(os.path.join(CARD,'cells','four-sheets','layers',d['id']+'.png'),f"{LAY}/fire/{d['source_frame']:04d}.png")
        out.setdefault('fire',[]).append(dict(frame=d['source_frame'],bbox=d['bbox_work'],hand=d['hand_in_crop'],area=d['area_px'],cut_by='cell four-sheets'))
# ---- mark: copy drawn-trail arm frames, crop to bbox
tr=json.load(open(os.path.join(CARD,'cells','drawn-trail','layers','hand','track.json')))
for p in sorted(glob.glob(os.path.join(CARD,'cells','drawn-trail','layers','hand','h_*.png'))):
    f=int(os.path.basename(p)[2:6]); im=cv2.imread(p,cv2.IMREAD_UNCHANGED); a=(im[...,3]>127).astype(np.uint8)
    if str(f) not in tr['frames'] or a.sum()<200: continue
    write('mark',f,im[...,:3],a,tr['frames'][str(f)]['tip'],dict(cut_by='cell drawn-trail'))
json.dump(out,open(f'{LAY}/cutouts.json','w'),indent=0)
for w in out: print(w,len(out[w]),[d['frame'] for d in out[w]][:60])
print('child hand track',[(d['frame'],d['hand_src'],d['hand_up']) for d in out['child']][::2])
