#!/usr/bin/env python3
"""Cut the boy from Let Yourself Go (1940), clip 46874a7c, one GrabCut per source frame.
No SAM model is installed: segmentation is cv2.grabCut, seeded by a hand-set body guide
(head, torso, knickers, feet, two hands read off ten enlarged keyframes and interpolated between them).
A first attempt with rect-only GrabCut failed (wall and shirt share greys; kept in notes) and is not used.
Out: layers/boy/b####.png (RGBA; source greys untouched; frame enlarged x2.4 Lanczos before the cut),
     layers/boy/m####.png (matte), layers/boy/index.json."""
import cv2, numpy as np, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.join(CELL,'..','..','sources','twins','boy')
OUT=os.path.join(CELL,'layers','boy'); os.makedirs(OUT,exist_ok=True)
SC=2.4
# key: head(cx,cy), torso(x0,y0,x1,y1), pants(x0,y0,x1,y1), feet(x0,y0,x1,y1), left hand, right hand  (source px)
K={147:((175,70),(168,93,214,133),(168,128,220,202),(175,198,214,236),(166,128),(224,125)),
   159:((165,73),(155,93,202,139),(160,133,207,208),(165,204,205,236),(157,130),(202,98)),
   171:((170,67),(153,90,196,136),(158,128,197,206),(168,202,196,236),(128,131),(205,88)),
   186:((173,67),(153,90,202,134),(156,128,199,202),(165,198,196,236),(111,122),(205,92)),
   201:((157,82),(141,96,196,139),(144,133,196,202),(150,198,202,236),(96,122),(196,119)),
   213:((132,67),(120,86,162,139),(129,133,168,212),(129,206,178,238),(78,122),(125,120)),
   219:((113,70),(102,90,147,139),(120,133,152,214),(117,208,147,238),(78,125),(84,120)),
   231:((95,70),(84,86,117,139),(96,133,129,206),(105,200,135,238),(71,131),(74,120)),
   243:((76,67),(64,83,99,136),(78,128,111,206),(84,200,117,238),(58,125),(62,112)),
   252:((63,67),(53,86,90,136),(68,130,102,206),(78,200,120,236),(53,125),(56,112))}
def guide(f):
    ks=sorted(K); f=min(max(f,ks[0]),ks[-1])
    for a,b in zip(ks,ks[1:]):
        if a<=f<=b:
            t=(f-a)/(b-a)
            return [tuple(np.array(p)*(1-t)+np.array(q)*t) for p,q in zip(K[a],K[b])]
FRAMES=list(range(141,165,3))+list(range(165,254,2))
P=lambda p:(int(round(p[0]*SC)),int(round(p[1]*SC)))
idx={}
for f in FRAMES:
    im=cv2.imread(os.path.join(SRC,'f%04d.png'%f))
    big=cv2.resize(im,None,fx=SC,fy=SC,interpolation=cv2.INTER_LANCZOS4)
    h,w=big.shape[:2]; g=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY)
    head,torso,pants,feet,lh,rh=guide(f)
    prior=np.zeros((h,w),np.uint8); core=np.zeros((h,w),np.uint8)
    cv2.circle(prior,P(head),int(13*SC),255,-1); cv2.circle(core,P(head),int(7*SC),255,-1)
    for bx,shr in ((torso,0.22),(pants,0.2)):
        x0,y0,x1,y1=bx; cv2.rectangle(prior,P((x0,y0)),P((x1,y1)),255,-1)
        dx=(x1-x0)*shr; dy=(y1-y0)*0.1; cv2.rectangle(core,P((x0+dx,y0+dy)),P((x1-dx,y1-dy)),255,-1)
    x0,y0,x1,y1=feet; cv2.rectangle(prior,P((x0,y0)),P((x1,y1)),255,-1)
    cv2.line(prior,P((head[0],head[1]+8)),P(((torso[0]+torso[2])/2,torso[1]+6)),255,int(10*SC))
    sl=(torso[0]+5,torso[1]+10); sr=(torso[2]-5,torso[1]+10)
    cv2.line(prior,P(sl),P(lh),255,int(9*SC)); cv2.line(prior,P(sr),P(rh),255,int(9*SC))
    cv2.circle(prior,P(lh),int(6*SC),255,-1); cv2.circle(prior,P(rh),int(6*SC),255,-1)
    cv2.line(core,P(sl),P(lh),255,int(2*SC)); cv2.line(core,P(sr),P(rh),255,int(2*SC))
    tc=((torso[0]+torso[2])/2,(torso[1]+torso[3])/2); pc=((pants[0]+pants[2])/2,(pants[1]+pants[3])/2)
    cv2.line(core,P(head),P(tc),255,int(5*SC)); cv2.line(core,P(tc),P(pc),255,int(5*SC))  # neck and waist stay joined
    far=cv2.dilate(prior,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(9*SC)|1,int(9*SC)|1)))
    mask=np.full((h,w),cv2.GC_BGD,np.uint8)
    mask[far>0]=cv2.GC_PR_BGD; mask[prior>0]=cv2.GC_PR_FGD; mask[core>0]=cv2.GC_FGD
    mask[(g<55)&(cv2.erode(prior,np.ones((7,7),np.uint8))>0)]=cv2.GC_FGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65))
    cv2.grabCut(big,mask,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
    a=((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(a,8)
    if n>1: a=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a,8)
    if n>1: a=(lab==1+np.argmax(st[1:,cv2.CC_STAT_AREA])).astype(np.uint8)
    ys,xs=np.nonzero(a); bx0,by0,bx1,by1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    al=cv2.GaussianBlur(a*255,(3,3),0)
    rgba=np.dstack([big,al])[by0:by1,bx0:bx1]
    cv2.imwrite(os.path.join(OUT,'b%04d.png'%f),rgba); cv2.imwrite(os.path.join(OUT,'m%04d.png'%f),al[by0:by1,bx0:bx1])
    idx[f]={'src_frame':f,'src_time_s':round(f/29.97,3),'scale':SC,'bbox_in_scaled_frame':[int(bx0),int(by0),int(bx1),int(by1)],
            'area':int(a.sum()),'lh':[P(lh)[0]-int(bx0),P(lh)[1]-int(by0)],'rh':[P(rh)[0]-int(bx0),P(rh)[1]-int(by0)],
            'method':'cv2.grabCut GC_INIT_WITH_MASK, 5 iterations, seeds from interpolated hand-set body guide'}
json.dump(idx,open(os.path.join(OUT,'index.json'),'w'),indent=1)
print(len(idx),'mattes')
