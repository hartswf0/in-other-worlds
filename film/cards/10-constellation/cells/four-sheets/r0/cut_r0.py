#!/usr/bin/env python3
"""cut.py: GrabCut cut-outs (B29; no SAM model installed) from the four holder clips.
Writes layers/<world>_<frame>.png (RGBA, cropped) and layers/cutouts.json."""
import cv2, numpy as np, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','four-sheets'))
LAY=os.path.join(CELL,'layers'); os.makedirs(LAY,exist_ok=True)
FPS={'fire':29.97,'mark':29.97,'child':29.97,'halt':24.0}
WORK={'fire':(320,240),'mark':(320,240),'child':(320,240),'halt':(480,360)}  # halt source is 1440x1080, cut at 1/3
# hand points keyed by source frame, in 320x240-grid coordinates (read by eye from gridded frames: perceptually judged)
HAND={'fire':{24:(160,135),30:(160,135),45:(150,140),60:(150,140)},
      'mark':{6:(208,62),14:(205,62),22:(207,62),30:(192,62),38:(186,60),46:(190,75)},
      'child':{64:(140,65),78:(135,60),92:(130,65),106:(150,105),120:(142,128),135:(140,130),154:(138,130)},
      'halt':{4:(300,118),12:(262,88),20:(242,95),28:(270,75),36:(245,68),44:(262,70),52:(262,70)}}
RECT={'fire':(0,22,232,218),'mark':(42,40,230,200),'child':(118,22,150,218),'halt':(118,28,200,212)}
ATLAS={'fire':[28,32,36,40,44,48,52,56],'mark':[6,11,16,21,26,31,36,41],
       'child':[64,74,84,94,106,118,130,144],'halt':[6,12,18,22,26,36,42,48]}
CLOSE={'fire':[28,36,44],'mark':[11,26,36],'child':[74,118,144],'halt':[12,26,42]}
HOLD={'fire':list(range(28,58)),'child':list(range(108,138))}
def hand(w,f):
    k=sorted(HAND[w]); xs=[HAND[w][i][0] for i in k]; ys=[HAND[w][i][1] for i in k]
    return float(np.interp(f,k,xs)), float(np.interp(f,k,ys))
def load(w,f):
    im=cv2.imread(f'{SRC}/fr_{w}/{f:04d}.png'); return cv2.resize(im,WORK[w],interpolation=cv2.INTER_AREA)
def matte(w,f):
    im=load(w,f); s=WORK[w][0]/320.0; h,wd=im.shape[:2]
    x,y,rw,rh=[int(v*s) for v in RECT[w]]
    m=np.zeros((h,wd),np.uint8); bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); hx,hy=hand(w,f); hx*=s; hy*=s
    m[:]=cv2.GC_BGD
    if w=='mark':
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); board=(hsv[...,2]>185)&(hsv[...,1]<60)
        pf=(~board).astype(np.uint8); pf=cv2.morphologyEx(pf,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
        m[y:y+rh,x:x+rw]=cv2.GC_PR_BGD; m[(pf>0)&(m==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD
    elif w=='fire':
        # hand-drawn guide polygon round the near man (read by eye from the gridded frame), refined by GrabCut in a band
        P=np.array([(96,33),(118,33),(138,55),(122,60),(117,76),(128,101),(150,118),(170,127),(173,140),(158,146),(120,137),(100,141),(88,150),(101,190),(99,239),(0,239),(0,100),(30,88),(66,70),(80,56)],np.int32)
        poly=np.zeros_like(m); cv2.fillPoly(poly,[P],1)
        out_=cv2.dilate(poly,np.ones((9,9),np.uint8)); in_=cv2.erode(poly,np.ones((7,7),np.uint8))
        m[out_>0]=cv2.GC_PR_BGD; m[poly>0]=cv2.GC_PR_FGD; m[in_>0]=cv2.GC_FGD
    elif w=='child':
        x=min(x,int(hx-16)); pf=(g>105).astype(np.uint8)
        pf[:56,170:206]=0; pf[:112,224:]=0; pf[:,262:]=0; pf[:, :x]=0
        pf=cv2.morphologyEx(pf,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        m[y:y+rh,x:262]=cv2.GC_PR_BGD; m[(pf>0)&(m==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD
        core=cv2.erode(pf,np.ones((7,7),np.uint8)); m[(core>0)&(m==cv2.GC_PR_FGD)]=cv2.GC_FGD
    elif w=='halt':
        dark=(g<52).astype(np.uint8); dark[:int(60*s)]=0; dark[:, :int(110*s)]=0
        dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
        n,lab,st,_=cv2.connectedComponentsWithStats(dark)
        body=(lab==1+int(np.argmax(st[1:,cv2.CC_STAT_AREA]))).astype(np.uint8)
        near=cv2.dilate(body,np.ones((31,31),np.uint8))
        m[near>0]=cv2.GC_PR_BGD; m[body>0]=cv2.GC_PR_FGD; m[cv2.erode(body,np.ones((9,9),np.uint8))>0]=cv2.GC_FGD
        ys,xs=np.nonzero(body); cx=int(np.median(xs[ys<ys.min()+40])); top=ys.min()
        cv2.ellipse(m,(cx,top-int(14*s)),(int(22*s),int(26*s)),0,0,360,cv2.GC_PR_FGD,-1)   # head and cap above the collar
        cv2.ellipse(m,(cx,top-int(18*s)),(int(12*s),int(18*s)),0,0,360,cv2.GC_FGD,-1)
        lm=np.zeros_like(m); cv2.line(lm,(cx+int(18*s),top+int(20*s)),(int(hx),int(hy)),1,int(16*s)); m[(lm>0)&(g<75)]=cv2.GC_FGD
        hm=np.zeros_like(m); cv2.circle(hm,(int(hx),int(hy)),int(17*s),1,-1); m[(hm>0)&(g>120)]=cv2.GC_FGD; m[(hm>0)&(g<=120)&(m==cv2.GC_BGD)]=cv2.GC_PR_BGD
    cv2.grabCut(im,m,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    if n>1:
        big=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); keep=np.zeros_like(a)
        for i in range(1,n):
            if st[i,cv2.CC_STAT_AREA]>=0.12*st[big,cv2.CC_STAT_AREA]: keep[lab==i]=1
        a=keep
    return im,a
def save(w,f,kind,im,a,box=None):
    s=WORK[w][0]/320.0; hx,hy=hand(w,f); hx*=s; hy*=s
    if box is not None:
        bx0,by0,bx1,by1=box; b=np.zeros_like(a); b[max(0,by0):by1,max(0,bx0):bx1]=1; a=a&b
    ys,xs=np.nonzero(a)
    if len(xs)<40: return None
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    rgba=np.dstack([im[y0:y1,x0:x1],(a[y0:y1,x0:x1]*255)])
    name=f'{w}_{f:04d}_{kind}'; cv2.imwrite(f'{LAY}/{name}.png',rgba)
    return dict(id=name,world=w,kind=kind,source_frame=f,source_t=round((f-1)/FPS[w],3),work_scale=s,
                bbox_work=[int(x0),int(y0),int(x1),int(y1)],hand_in_crop=[round(hx-x0,1),round(hy-y0,1)],
                w=int(x1-x0),h=int(y1-y0),area_px=int(a.sum()),area_frac=round(float(a.sum())/(a.shape[0]*a.shape[1]),4),
                method='cv2.grabCut '+{'mark':'INIT_WITH_MASK from HSV board threshold','fire':'INIT_WITH_MASK from one hand-drawn guide polygon, band refined','child':'INIT_WITH_MASK from brightness threshold','halt':'INIT_WITH_MASK from dark-uniform component plus head ellipse and hand disc'}[w]+', 3x3 open, small components dropped'+(', then straight scissor box round the hand' if box else ''))
out=[]
for w in ['fire','mark','child','halt']:
    fr=sorted(set(ATLAS[w])|set(HOLD.get(w,[])))
    for f in fr:
        im,a=matte(w,f); s=WORK[w][0]/320.0
        if f in ATLAS[w]:
            if f in CLOSE[w]:
                hx,hy=hand(w,f); r=int(46*s)
                rec=save(w,f,'close',im,a,(int(hx*s)-r,int(hy*s)-r,int(hx*s)+r,int(hy*s)+r))
            else: rec=save(w,f,'body',im,a)
            if rec: rec['set']='atlas'; out.append(rec)
        if f in HOLD.get(w,[]):
            hx,hy=hand(w,f); r=int((110 if w=='fire' else 62)*s)
            rec=save(w,f,'hold',im,a,(int(hx*s)-r,int(hy*s)-int(r*0.9),int(hx*s)+r,int(hy*s)+int(r*0.9)))
            if rec: rec['set']='hold'; out.append(rec)
    print(w,len([o for o in out if o['world']==w]))
json.dump(out,open(f'{LAY}/cutouts.json','w'),indent=1)
