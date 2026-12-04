"""The man seen from straight above: Third Avenue El clip 14c8b94b, source frames 0-23, cut out frame by frame.
SAM 2 is not installed; this is colour rules + cv2.grabCut. Rules: his jacket is blue-grey (strict rule: blue over red),
which gives the shoulder line and a centre; below the shoulder line, inside a window round that centre, everything that is
neither bright pavement nor black shadow is offered to GrabCut as his (jacket, trousers, red bag); above the shoulder line
only his head is his: a 15 px disc at the head offset measured on frames 0-10, where the head lies on bright pavement.
His cast shadow (black, to his right) is left out: a paper cut-out has no photographed shadow.
Each cut-out is turned a quarter turn (as a paper cut-out is turned on a table) so that he walks to the left, and saved as
RGBA in layers/walker/w%02d.png with its anchor (matte centroid) in layers/walker/anchors.json.
His ground speed is measured: pavement registration (camera pan) + matte centroid."""
import cv2,numpy as np,os,json
from common import *
N=28; OUT=os.path.join(CELL,'layers','walker'); os.makedirs(OUT,exist_ok=True)
anch=[]; prev=None; prevy=None; cents=[]; pans=[(0.0,0.0)]; sheet=[]; HOFF=[]; COFF=[]; HKIND=[]; HC=[]; gprev=None
ys,xs=np.mgrid[0:480,0:640]
for PASS,f in [(0,f) for f in range(5,11)]+[(-1,None)]+[(1,f) for f in range(N)]:
    if f is None: prev=None; prevy=None; gprev=None; continue
    im=cv2.imread(el(f)); b,g,r=[im[...,i].astype(np.int32) for i in range(3)]; V=np.maximum(np.maximum(b,g),r)
    red=(r>g+35)&(r>90)
    strict=((V>50)&(V<150)&(b>=r+3)&(b-r<45)&(xs>170)&(xs<470)&(ys>10)&(ys<330)).astype(np.uint8)
    strict=cv2.morphologyEx(strict,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); strict=cv2.morphologyEx(strict,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(strict,8)
    best=max(range(1,n),key=lambda c: st[c,4] if (prev is None or np.hypot(*(cen[c]-prev))<40) else 0)
    x,y,w,h,a=st[best]; prev=cen[best]; cx0=cen[best][0]
    if prevy is not None and y<prevy-6: y=prevy-3      # the steps joined the jacket: keep the shoulder line moving as before
    prevy=y
    loose=((V>58)&(V<150)&(np.abs(b-r)<45))|red
    win=(np.abs(xs-cx0)<58)&(ys>=y)&(ys<y+215)
    cand=(loose&win).astype(np.uint8); cand=cv2.morphologyEx(cand,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); cand=cv2.morphologyEx(cand,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    n2,lab2,st2,_=cv2.connectedComponentsWithStats(cand,8); body=lab2==lab2[int(cen[best][1]),int(cen[best][0])] if lab2[int(cen[best][1]),int(cen[best][0])]>0 else lab2==1+int(np.argmax(st2[1:,4]))
    col=(V>175)&(np.abs(xs-cen[best][0])<34)&(ys>=y-14)&(ys<y+9)   # his white collar, just above the shoulder line
    colc=np.array([xs[col].mean(),ys[col].mean()]) if col.sum()>12 else None
    hb=((V<115)&(r>b+5)&~red).astype(np.uint8); hb=cv2.morphologyEx(hb,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    if PASS==1 and f<5: hc=np.array(cen[best])+np.median(np.array(HOFF),0)   # frames 0-4: the hair rule fails (head darker); offset from frames 5-10
    elif f<=10:      # head on bright pavement: the dark-brown blob just above the shoulder line
        hb[~((ys>=y-62)&(ys<y+2)&(xs>x-5)&(xs<x+w*0.7))]=0
        nh,lh,sh_,ch=cv2.connectedComponentsWithStats(hb,8); hc=ch[1+int(np.argmax(sh_[1:,4]))]
    else:          # head over the brown steps: predicted from the jacket (median offset on frames 5-10), then re-found as the dark hair blob there
        hc=np.array(cen[best])+np.median(np.array(HOFF),0)
    if PASS==0:
        HOFF.append(np.array(hc)-np.array(cen[best]))
        if colc is not None: COFF.append(np.array(hc)-colc)
        continue
    if f>10 and colc is not None: hc=colc+np.median(np.array(COFF),0)   # REPAIR r1: head registered on the collar, not on the jacket centre
    HKIND.append('collar' if (f>10 and colc is not None) else 'rule')
    HC.append(np.array(hc,float))
    head=(xs-hc[0])**2+(ys-hc[1])**2<(16 if f<=20 else 13)**2   # f21+: head over the black stairwell; a hair-sized disc of source pixels at the predicted place
    hair=((V<100)&~red&((xs-hc[0])**2+(ys-hc[1])**2<21**2)).astype(np.uint8); hair=cv2.morphologyEx(hair,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    nh2,lh2,sh2,ch2=cv2.connectedComponentsWithStats(hair,8)
    if nh2>1:
        c2=1+int(np.argmax(sh2[1:,4]))
        if f<=20 and 250<sh2[c2,4]<1000 and np.hypot(*(ch2[c2]-hc))<9: head=cv2.dilate((lh2==c2).astype(np.uint8),np.ones((5,5),np.uint8))>0; hc=ch2[c2]   # REPAIR r1: his real hair outline, not a disc
    neck=(np.abs(xs-hc[0])<9)&(ys>=hc[1])&(ys<=y+16)
    m=np.full((480,640),cv2.GC_BGD,np.uint8)
    m[cv2.dilate(win.astype(np.uint8),np.ones((9,9),np.uint8))>0]=cv2.GC_PR_BGD
    m[cv2.dilate(body.astype(np.uint8),np.ones((3,3),np.uint8))>0]=cv2.GC_PR_FGD
    m[cv2.erode(body.astype(np.uint8),np.ones((7,7),np.uint8))>0]=cv2.GC_FGD
    m[(V<52)&~red]=cv2.GC_BGD; m[(V>165)&~head]=cv2.GC_BGD
    m[(ys<y)]=cv2.GC_BGD
    m[(ys<y+14)&(cv2.dilate((lab==best).astype(np.uint8),np.ones((9,9),np.uint8))==0)]=cv2.GC_BGD   # REPAIR r1: the grey step edge at shoulder height is not his
    m[head|neck]=cv2.GC_FGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(im,m,None,bg,fg,2,cv2.GC_INIT_WITH_MASK)
    k=(((m==1)|(m==3))*255).astype(np.uint8)
    k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st3,_=cv2.connectedComponentsWithStats((k>0).astype(np.uint8),8); k=((lab==1+int(np.argmax(st3[1:,4])))*255).astype(np.uint8)
    # REPAIR r1: his cast shadow is kept (it is what says "seen from above"): black pixels touching him, to his right, inside a hand-set window
    dk=((V<62)&~red&(k==0)&(xs>cen[best][0]-15)&(xs<cen[best][0]+128)&(ys>hc[1]-14)&(ys<y+222)).astype(np.uint8)
    dk=cv2.morphologyEx(dk,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); ns,ls,ss,_=cv2.connectedComponentsWithStats(dk,8)
    near=cv2.dilate(k,np.ones((11,11),np.uint8))>0; shadow=np.zeros_like(k)
    for c in range(1,ns):
        if ss[c,4]>150 and (near&(ls==c)).any(): shadow[ls==c]=255
    shadow=cv2.morphologyEx(shadow,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); shadow[k>0]=0
    yy,xx=np.where(k>0); cx,cy=float(cen[best][0]),float(cen[best][1]); cents.append((cx,cy))   # anchor = centre of his jacket (steadier than the whole matte)
    yy,xx=np.where((k>0)|(shadow>0))
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    if gprev is not None:
        (dx,dy),_=cv2.phaseCorrelate(gprev[150:470,0:150],gray[150:470,0:150]); pans.append((dx,dy))
    gprev=gray
    x0,x1,y0,y1=xx.min()-4,xx.max()+5,yy.min()-4,min(yy.max()+5,480)
    al=cv2.GaussianBlur(np.maximum(k,shadow),(0,0),0.8); y0=max(y0,0); x0=max(x0,0)
    rot=cv2.rotate(np.dstack([im[y0:y1,x0:x1],al[y0:y1,x0:x1]]),cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imwrite(os.path.join(OUT,'man%02d.png'%f),cv2.rotate(k[y0:y1,x0:x1],cv2.ROTATE_90_COUNTERCLOCKWISE))
    cv2.imwrite(os.path.join(OUT,'w%02d.png'%f),rot)
    anch.append({'src_frame':f,'anchor_xy':[float(cy-y0),float((x1-x0)-1-(cx-x0))],'size':[rot.shape[1],rot.shape[0]],'matte_area_px':int((k>0).sum()),'shadow_area_px':int((shadow>0).sum())})
    o=im.copy(); o[(k==0)&(shadow>0)]=(o[(k==0)&(shadow>0)]*0.5+np.array([0,200,0])*0.5).astype(np.uint8); kk=(k==0)&(shadow==0); o[kk]=(o[kk]*0.3+np.array([180,60,200])*0.7).astype(np.uint8); o=o[0:400,150:480]; cv2.putText(o,str(f),(5,22),0,0.7,(0,255,255),2); sheet.append(o)
c=np.array(cents); p=np.cumsum(np.array(pans),0); gpos=c-p; v=np.diff(gpos,axis=0)
json.dump({'frames':anch,'ground_speed_src_px_per_frame':float(np.hypot(np.median(v[:23,0]),np.median(v[:23,1]))),'ground_speed_note':'median over frames 0-23 of the per-frame step of the jacket centre minus pavement registration (the mean is 4.9). The r0 figure (8.2) used the whole-matte centroid and was too high; checked by hand on the platform edge: about 70 px in 12 frames','ground_velocity_median':[float(np.median(v[:,0])),float(np.median(v[:,1]))],
           'body_length_src_px':float(np.median([a['size'][0] for a in anch])),'note':'pavement registration is on the left pavement strip; speed is a measurement of his walk relative to the ground in source px per source frame'},open(os.path.join(OUT,'anchors.json'),'w'),indent=0)
d24=(gpos[23]-gpos[0])/23.0; print('v',np.median(v,0),'mean over 0-23',d24,'wid',[a['size'][1] for a in anch],'len',[a['size'][0] for a in anch])
sh=sheet[::2]; cv2.imwrite(os.path.join(SRC,'walkersheet.jpg'),np.vstack([np.hstack(sh[:7]),np.hstack(sh[7:14])]))

# stride period: man mattes registered on the jacket anchor, frame 0..3 against frame T..T+3
def reg(i):
    m=cv2.imread(os.path.join(OUT,'man%02d.png'%i),0); ax,ay=anch[i]['anchor_xy']; c=np.zeros((300,500),np.uint8)
    M=np.array([[1,0,250-ax],[0,1,150-ay]],np.float32); return cv2.warpAffine(m,M,(500,300))>127
per={}
for T in range(20,N-1):
    v=[]
    for i in range(0,N-T):
        a,b=reg(i),reg(i+T); v.append(float((a&b).sum()/max((a|b).sum(),1)))
    per[T]=float(np.mean(v))
d=json.load(open(os.path.join(OUT,'anchors.json'))); d['stride_period_iou']=per; d['stride_period_frames']=max(per,key=per.get); json.dump(d,open(os.path.join(OUT,'anchors.json'),'w'),indent=0)
print('period IoU',per); print(HKIND)
