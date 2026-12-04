import cv2, numpy as np, sys
S='/home/user/in-other-worlds/film/cards/06-bridge/sources/bank/'
def seg(im):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    dark=cv2.morphologyEx((g<50).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark)
    keep=np.zeros_like(dark)
    for i in range(1,n):
        if st[i,4]>300: keep[lab==i]=1
    ys,xs=np.nonzero(keep)
    m=np.full(g.shape,cv2.GC_PR_BGD,np.uint8)
    ymid=int(np.percentile(ys,35))
    m[:ymid, max(0,xs.min()-6):xs.max()-30]=cv2.GC_PR_FGD
    m[cv2.dilate(keep,np.ones((5,5),np.uint8))>0]=cv2.GC_PR_FGD
    m[cv2.erode(keep,np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    m[min(239,ys.max()+5):,:]=cv2.GC_BGD
    m[:, :max(0,xs.min()-25)]=cv2.GC_BGD; m[:, min(319,xs.max()+8):]=cv2.GC_BGD
    bg=np.zeros((1,65)); fg=np.zeros((1,65))
    cv2.grabCut(im,m,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
    return ((m==1)|(m==3)).astype(np.uint8), keep
if __name__=='__main__':
    out=[]
    for f in (1,60,75,130,150,200):
        im=cv2.imread(S+'shoes/%04d.png'%f); a,k=seg(im)
        o=im.copy(); o[a==0]=(232,244,251); out.append(o)
    cv2.imwrite(S+'segtest.png',cv2.resize(np.vstack([np.hstack(out[:3]),np.hstack(out[3:])]),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4))
