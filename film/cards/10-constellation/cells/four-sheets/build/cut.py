#!/usr/bin/env python3
"""cut.py (repair r1): cut-outs from the four holder clips. B29 GrabCut (cv2.grabCut); no SAM model installed.
fire  = one straight scissor cut round the whole row of men (no matte: the men overlap each other and the trees at 320x240)
mark  = arm (GrabCut) plus the REAL ink within 40 px of the marker tip
child = GrabCut from brightness, head keyed as sure foreground, door stiles keyed as sure background
halt  = GrabCut from the dark uniform, head and hand keyed, cut at 720x540 from the 1440x1080 source
Writes layers/<world>_<frame>_<kind>.png (RGBA, cropped) and layers/cutouts.json. Run build/extract.sh first."""
import cv2, numpy as np, json, os, glob
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','four-sheets'))
LAY=os.path.join(CELL,'layers'); os.makedirs(LAY,exist_ok=True)
for f in glob.glob(LAY+'/*.png'): os.remove(f)
FPS={'fire':29.97,'mark':29.97,'child':29.97,'halt':24.0}
WORK={'fire':(320,240),'mark':(320,240),'child':(320,240),'halt':(720,540)}
# contact points keyed by source frame, 320x240-grid coordinates, read by eye from gridded frames (perceptually judged)
HAND={'fire':{1:(200,222),150:(200,222)},      # a point on the ground line under the row of boots (no hand is on a line in this clip)
      'mark':{6:(208,62),14:(205,62),22:(207,62),30:(192,62),38:(186,60),46:(190,75),60:(190,75)},
      'child':{10:(160,150),26:(155,100),40:(152,62),64:(155,58),78:(152,58),92:(150,62),106:(150,105),120:(142,128),135:(140,130),154:(138,130)},
      'halt':{4:(312,112),6:(310,106),12:(262,90),14:(257,94),20:(246,96),22:(248,97),28:(262,78),36:(245,66),44:(250,68)}}
HEAD={'child':{10:(204,67),40:(217,83),64:(196,79),104:(199,75),110:(204,68),122:(202,71),150:(203,71)},
      'halt':{6:(239,67),14:(197,67),22:(146,69),36:(153,67),44:(153,67)}}
ATLAS={'fire':[4,12,20,26,32,38,46,56],'mark':[6,11,16,21,26,31,36,41,46],
       'child':[10,26,40,64,106,112,118,124,130,144],'halt':[5,6,8,10,12,14,16,18,20]}
CLOSE={'fire':[],'mark':[11,36],'child':[40,118],'halt':[14]}
HOLD={'child':list(range(108,138)),'halt':list(range(4,28))}
def interp(tab,f):
    k=sorted(tab); return float(np.interp(f,k,[tab[i][0] for i in k])), float(np.interp(f,k,[tab[i][1] for i in k]))
def load(w,f):
    im=cv2.imread(f'{SRC}/fr_{w}/{f:04d}.png'); return cv2.resize(im,WORK[w],interpolation=cv2.INTER_AREA)
WEDGE=np.array([(0,10),(125,10),(319,118),(319,204),(150,239),(0,239)],np.int32)   # fire: scissor polygon, by eye
def gc(im,m):
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    cv2.grabCut(im,m,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
    return ((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
def biggest(a,frac=0.12):
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    if n<=1: return a
    big=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); keep=np.zeros_like(a)
    for i in range(1,n):
        if st[i,cv2.CC_STAT_AREA]>=frac*st[big,cv2.CC_STAT_AREA]: keep[lab==i]=1
    return keep
def matte(w,f):
    im=load(w,f); s=WORK[w][0]/320.0; h,wd=im.shape[:2]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    hx,hy=interp(HAND[w],f); hx*=s; hy*=s; m=np.full((h,wd),cv2.GC_BGD,np.uint8); refined=(hx,hy)
    if w=='fire':
        a=np.zeros((h,wd),np.uint8); cv2.fillPoly(a,[WEDGE],1); return im,a,refined
    if w=='mark':
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); board=(hsv[...,2]>185)&(hsv[...,1]<60)
        pf=(~board).astype(np.uint8); pf=cv2.morphologyEx(pf,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
        m[40:240,42:272]=cv2.GC_PR_BGD; m[(pf>0)&(m==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD
        a=gc(im,m); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=biggest(a)
        ink=((hsv[...,2]<150)).astype(np.uint8); disc=np.zeros_like(a); cv2.circle(disc,(int(hx),int(hy)),40,1,-1)
        ink=cv2.dilate(ink&disc,np.ones((2,2),np.uint8))      # the real ink near the tip, kept as found
        return im,(a|ink),refined
    if w=='child':
        x0=int(hx-15); pf=(g>105).astype(np.uint8)
        hcx,hcy=interp(HEAD['child'],f)
        pf[:30,:]=0; pf[:,256:]=0; pf[:, :x0]=0
        pf[:int(hcy+30),int(hcx+24):]=0          # bright door stile right of the head
        pf[:int(hcy-22),int(hcx-20):]=0          # stiles above the head (the raised arm, left of the head, is left alone)
        pf=cv2.morphologyEx(pf,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        m[30:238,x0:256]=cv2.GC_PR_BGD; m[(pf>0)&(m==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD
        core=cv2.erode(pf,np.ones((7,7),np.uint8)); m[(core>0)&(m==cv2.GC_PR_FGD)]=cv2.GC_FGD
        cv2.ellipse(m,(int(hcx),int(hcy)),(21,25),0,0,360,cv2.GC_PR_FGD,-1)
        cv2.ellipse(m,(int(hcx),int(hcy)),(15,19),0,0,360,cv2.GC_FGD,-1)       # head: hair is as dark as the door, so it is keyed
        m[:int(hcy-27),int(hcx-22):]=cv2.GC_BGD
        a=gc(im,m); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); a=biggest(a)
        a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        return im,a,refined
    if w=='halt':
        k=lambda n:int(n*s/1.5)|1
        dark=(g<52).astype(np.uint8); dark[:int(60*s)]=0
        dark[:, :int(60*s)]=0
        dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((k(9),k(9)),np.uint8))
        n,lab,st,cen=cv2.connectedComponentsWithStats(dark)
        best=1+int(np.argmax(st[1:,cv2.CC_STAT_AREA])); body=(lab==best).astype(np.uint8)     # the uniform
        ys,xs=np.nonzero(body); low=ys>np.percentile(ys,55); tcx=float(np.median(xs[low]))     # torso centre column
        col=(np.abs(xs-tcx)<12*s); collar=float(ys[col].min())
        hcx,hcy=tcx+2*s,collar-20*s                                                            # head sits on the collar (tracked, not keyed)
        near=cv2.dilate(body,np.ones((k(25),k(25)),np.uint8))
        m[near>0]=cv2.GC_PR_BGD; m[body>0]=cv2.GC_PR_FGD; m[cv2.erode(body,np.ones((k(9),k(9)),np.uint8))>0]=cv2.GC_FGD
        cv2.ellipse(m,(int(hcx),int(hcy)),(int(20*s),int(29*s)),0,0,360,cv2.GC_PR_BGD,-1)
        cv2.ellipse(m,(int(hcx),int(hcy)),(int(15*s),int(24*s)),0,0,360,cv2.GC_PR_FGD,-1)
        cv2.ellipse(m,(int(hcx),int(hcy+1*s)),(int(11*s),int(19*s)),0,0,360,cv2.GC_FGD,-1)
        m[body>0]=np.where(m[body>0]==cv2.GC_FGD,cv2.GC_FGD,cv2.GC_PR_FGD)
        # sleeve tip: the body pixel farthest right in the upper part; the hand is the bright blob just beyond it
        tipx,tipy=hx,hy
        hm=np.zeros_like(m); cv2.circle(hm,(int(hx),int(hy)),int(26*s),1,-1)      # search round the keyed hand point
        bright=((hm>0)&(g>112)&(body==0)).astype(np.uint8); bright=cv2.morphologyEx(bright,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        refined=(tipx,tipy)
        if bright.sum()>30:
            n2,l2,s2,c2=cv2.connectedComponentsWithStats(bright); b_=1+int(np.argmax(s2[1:,cv2.CC_STAT_AREA])); hb=(l2==b_)
            y2,x2=np.nonzero(hb); refined=(float(x2.mean()),float(y2.mean())); m[hb]=cv2.GC_FGD
            m[(hm>0)&(m==cv2.GC_BGD)]=cv2.GC_PR_BGD
            lm=np.zeros_like(m); cv2.line(lm,(int(hcx+16*s),int(collar+16*s)),(int(refined[0]),int(refined[1])),1,int(15*s)); m[(lm>0)&(g<78)]=cv2.GC_FGD; m[(lm>0)&(m==cv2.GC_BGD)]=cv2.GC_PR_BGD   # sleeve
        a=gc(im,m); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); a=biggest(a,0.02)
        a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
        return im,a,refined
def save(w,f,kind,im,a,hp,box=None):
    s=WORK[w][0]/320.0; hx,hy=hp
    if box is not None:
        bx0,by0,bx1,by1=box; b=np.zeros_like(a); b[max(0,by0):by1,max(0,bx0):bx1]=1; a=a&b
    ys,xs=np.nonzero(a)
    if len(xs)<40: return None
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    rgba=np.dstack([im[y0:y1,x0:x1],(a[y0:y1,x0:x1]*255)])
    name=f'{w}_{f:04d}_{kind}'; cv2.imwrite(f'{LAY}/{name}.png',rgba)
    return dict(id=name,world=w,kind=kind,source_frame=f,source_t=round((f-1)/FPS[w],3),work_scale=s,
                bbox_work=[int(x0),int(y0),int(x1),int(y1)],hand_in_crop=[round(hx-x0,1),round(hy-y0,1)],
                w=int(x1-x0),h=int(y1-y0),area_px=int(a.sum()),
                method={'mark':'cv2.grabCut INIT_WITH_MASK from HSV board threshold; plus real ink (V<150) within 40 px of the tip','fire':'no matte: one straight six-point scissor polygon round the row of men, same polygon every frame','child':'cv2.grabCut INIT_WITH_MASK from brightness threshold, head ellipse keyed foreground, door stiles keyed background, 5x5 close','halt':'cv2.grabCut INIT_WITH_MASK from dark-uniform component, head ellipse and bright hand blob keyed, 7x7 close'}[w]+(', then straight scissor box round the hand' if box else ''))
out=[]
for w in ['fire','mark','child','halt']:
    for f in sorted(set(ATLAS[w])|set(HOLD.get(w,[]))):
        im,a,hp=matte(w,f); s=WORK[w][0]/320.0
        if f in ATLAS[w]:
            if f in CLOSE[w]:
                r=int(52*s); rec=save(w,f,'close',im,a,hp,(int(hp[0])-r,int(hp[1])-r,int(hp[0])+r,int(hp[1])+r))
            else: rec=save(w,f,'body',im,a,hp)
            if rec: rec['set']='atlas'; out.append(rec)
        if f in HOLD.get(w,[]):
            if w=='child':
                r=int(62*s); rec=save(w,f,'hold',im,a,hp,(int(hp[0])-r,int(hp[1])-int(r*0.9),int(hp[0])+r,int(hp[1])+int(r*0.9)))
            else: rec=save(w,f,'hold',im,a,hp)
            if rec: rec['set']='hold'; out.append(rec)
    print(w,len([o for o in out if o['world']==w]))
# the real ink line with the hand gone (source frame 100), for the last shot
im=load('mark',100); hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); a=(hsv[...,2]<150).astype(np.uint8); b=np.zeros_like(a); b[40:84,160:214]=1; a&=b
ys,xs=np.nonzero(a); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
cv2.imwrite(f'{LAY}/mark_0100_ink.png',np.dstack([im[y0:y1,x0:x1],a[y0:y1,x0:x1]*255]))
out.append(dict(id='mark_0100_ink',world='mark',kind='ink',source_frame=100,source_t=round(99/29.97,3),work_scale=1.0,bbox_work=[int(x0),int(y0),int(x1),int(y1)],hand_in_crop=[0,0],w=int(x1-x0),h=int(y1-y0),area_px=int(a.sum()),method='threshold V<150 inside a scissor box; real ink left on the board after the hand has gone',set='line'))
json.dump(out,open(f'{LAY}/cutouts.json','w'),indent=1)
# check sheet
ims=[]
for c in out:
    if c['set']!='atlas' and c['source_frame']%6: continue
    p=cv2.imread(f"{LAY}/{c['id']}.png",-1); z=150/max(p.shape[:2]); p=cv2.resize(p,None,fx=z,fy=z)
    t=np.full((160,160,3),(232,244,251),np.uint8); al=p[...,3:4]/255.; t[:p.shape[0],:p.shape[1]]=(t[:p.shape[0],:p.shape[1]]*(1-al)+p[...,:3]*al).astype(np.uint8)
    cv2.circle(t,(int(c['hand_in_crop'][0]*z),int(c['hand_in_crop'][1]*z)),3,(0,0,255),-1); ims.append(t)
cols=10; rows=(len(ims)+cols-1)//cols; S=np.full((rows*160,cols*160,3),255,np.uint8)
for k,t in enumerate(ims): S[(k//cols)*160:(k//cols)*160+160,(k%cols)*160:(k%cols)*160+160]=t
cv2.imwrite(SRC+'/cuts.jpg',S)
