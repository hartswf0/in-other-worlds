"""Cut the two shoes (with a trimmed cuff stub) out of every frame of clip f97abd9f.
cv2.grabCut seeded from a darkness threshold (SAM 2 is not installed), closed-form edge matte,
RGBA cut-out, sole-contact points. Writes working files to sources/bank (git-ignored) and chain_raw.json."""
import cv2, numpy as np, json, hashlib, os, sys
CARD='/home/user/in-other-worlds/film/cards/06-bridge/'
S=CARD+'sources/bank/'; TRIM=62; BAND=30
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
def shoe_masks(im, prev):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    dark=cv2.morphologyEx((g<50).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark); keep=np.zeros_like(dark)
    for i in range(1,n):
        if st[i,4]>300: keep[lab==i]=1
    m=np.full(g.shape,cv2.GC_BGD,np.uint8)
    m[cv2.dilate(keep,np.ones((9,9),np.uint8))>0]=cv2.GC_PR_BGD
    m[cv2.dilate(keep,np.ones((3,3),np.uint8))>0]=cv2.GC_PR_FGD
    m[cv2.erode(keep,np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(im,m,None,bg,fg,3,cv2.GC_INIT_WITH_MASK)
    a=((m==1)|(m==3)).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # fill holes (specular highlights inside the shoe)
    ff=a.copy(); h,w=a.shape; mk=np.zeros((h+2,w+2),np.uint8); pad=cv2.copyMakeBorder(ff,1,1,1,1,cv2.BORDER_CONSTANT,value=0)
    mk2=np.zeros((h+4,w+4),np.uint8); cv2.floodFill(pad,mk2,(0,0),2); a=(pad[1:-1,1:-1]!=2).astype(np.uint8)
    # split left / right shoe
    cols=a.sum(0).astype(float); xs=np.nonzero(cols)[0]
    if prev is None: lo,hi=xs.min()+40,xs.max()-40
    else: lo,hi=int(prev[0]),int(prev[1])
    lo,hi=min(lo,hi-4),max(hi,lo+4)
    # the split column: fewest shoe pixels in the LOWER part of the frame between the two shoe centres
    ys=np.nonzero(a.sum(1))[0]; ybot=ys.max()
    lowcols=a[max(0,ybot-70):ybot+1].sum(0).astype(float)
    sm=np.convolve(lowcols,np.ones(5)/5,'same'); cut=lo+int(np.argmin(sm[lo:hi+1]))
    L=a.copy(); L[:,cut:]=0; R=a.copy(); R[:,:cut]=0
    out=[]
    for k,mm in (('L',L),('R',R)):
        n,lab,st,cen=cv2.connectedComponentsWithStats(mm)
        if n<2: out.append(None); continue
        i=1+int(np.argmax(st[1:,4])); mm=(lab==i).astype(np.uint8)
        out.append(mm)
    return g,out,cut
def add_cuff(g,mm,HB=46):
    """trim the leg TRIM px above the sole; add the trouser cuff: bright smooth pixels in the band just above the shoe."""
    ys,xs=np.nonzero(mm); ybot=ys.max()
    # shoe body = dark mask rows within 46 px of the sole (above that the dark is trouser leg / shadow)
    body=mm.copy(); body[:max(0,ybot-HB)]=0; TRIM=HB+16
    bys,bxs=np.nonzero(body); x0,x1=bxs.min(),bxs.max(); ytop=bys.min()
    gb=cv2.medianBlur(g,5)
    band=np.zeros_like(mm); band[max(0,ybot-TRIM):ytop+14, x0+6:x1-6]=1
    cuff=((gb>176)|(g<50)).astype(np.uint8)&band
    cuff[:]=0   # cuff attempt abandoned: trousers and floor are the same grey; see proof.md
    cuff=cv2.morphologyEx(cuff,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    allm=(body|cuff).astype(np.uint8)
    allm=cv2.morphologyEx(allm,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(allm)
    best=max(range(1,n),key=lambda i:(lab==i)[body>0].sum()); allm=(lab==best).astype(np.uint8)
    allm[:max(0,ybot-TRIM)]=0
    return allm,body
def matte(g,mask):
    """closed-form alpha in a 1 px boundary band: alpha=(B-I)/(B-F), B and F local means of sure bg / sure fg."""
    k=np.ones((3,3),np.uint8); fgc=cv2.erode(mask,k); bgc=1-cv2.dilate(mask,k); unk=1-fgc-bgc
    gf=g.astype(np.float32)
    def lm(sel):
        s=cv2.boxFilter(gf*sel,-1,(9,9),normalize=False); c=cv2.boxFilter(sel.astype(np.float32),-1,(9,9),normalize=False)
        return s/np.maximum(c,1),c
    F,cf=lm(fgc); B,cb=lm(bgc)
    al=mask.astype(np.float32).copy()
    ok=(unk>0)&(cf>0)&(cb>0)&(np.abs(B-F)>25)
    al[ok]=np.clip((B[ok]-gf[ok])/(B[ok]-F[ok]),0,1)
    # outside pixels of the band may only be partially opaque; inside ones at least half
    al[(unk>0)&(mask>0)]=np.maximum(al[(unk>0)&(mask>0)],0.5); al[(unk>0)&(mask==0)]=np.minimum(al[(unk>0)&(mask==0)],0.5)
    return (al*255+0.5).astype(np.uint8)
def contacts(alpha_full,body):
    """sole line = longest edge of the lower convex hull of the shoe body; ankle = top-centre of the cut-out."""
    cs,_=cv2.findContours(body,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)
    hull=cv2.convexHull(c)[:,0,:].astype(float); cy=hull[:,1].mean(); best=None
    for i in range(len(hull)):
        p,q=hull[i],hull[(i+1)%len(hull)]
        if (p[1]+q[1])/2<=cy: continue
        d=np.hypot(*(q-p))
        if best is None or d>best[0]: best=(d,p,q)
    _,p,q=best
    if p[0]>q[0]: p,q=q,p
    ys,xs=np.nonzero(alpha_full>127); top=ys.min(); ax=xs[ys<=top+2].mean()
    bys,bxs=np.nonzero(body)
    return dict(sole_a=[float(p[0]),float(p[1])],sole_b=[float(q[0]),float(q[1])],sole_mid=[float((p[0]+q[0])/2),float((p[1]+q[1])/2)],
                low=[float(bxs[bys==bys.max()].mean()),float(bys.max())],ankle=[float(ax),float(top)],
                body_bbox=[int(bxs.min()),int(bys.min()),int(bxs.max()),int(bys.max())])
if __name__=='__main__':
    for d in ('mask','matte','cut'): os.makedirs(S+d,exist_ok=True)
    rec=[]; prev=None
    for f in range(1,302):
        fp=S+'shoes/%04d.png'%f; im=cv2.imread(fp); g,ms,cut=shoe_masks(im,prev); cens=[]
        for k,mm in zip('LR',ms):
            if mm is None or mm.sum()<600: cens.append(None); continue
            full,body=add_cuff(g,mm,74 if k=='L' else 46); al=matte(g,full)
            mp=S+'mask/%04d%s.png'%(f,k); cv2.imwrite(mp,full*255)
            ap=S+'matte/%04d%s.png'%(f,k); cv2.imwrite(ap,al)
            ys,xs=np.nonzero(al); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
            rgba=np.dstack([im[y0:y1,x0:x1],al[y0:y1,x0:x1]]); cp=S+'cut/%04d%s.png'%(f,k); cv2.imwrite(cp,rgba)
            c=contacts(al,body); bys,bxs=np.nonzero(body); cens.append(bxs.mean())
            rec.append(dict(frame=f,shoe=k,frame_sha=sha(fp),mask_sha=sha(mp),matte_sha=sha(ap),cut_sha=sha(cp),crop=[int(x0),int(y0),int(x1),int(y1)],
                            mask_px=int(full.sum()),body_px=int(body.sum()),split_col=int(cut),**c))
        if cens[0] is not None and cens[1] is not None: prev=(cens[0],cens[1])
    json.dump(rec,open(S+'chain_raw.json','w')); print(len(rec))
