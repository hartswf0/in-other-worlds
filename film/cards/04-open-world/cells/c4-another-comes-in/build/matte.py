"""matte.py KEY -- frame-by-frame cut-out by propagated GrabCut (cv2). No SAM model is installed.
First frame: GrabCut from a hand-set rectangle (+ hand-set sure-background boxes). Every later frame: the previous
matte eroded = sure figure, a band round it = to be decided, beyond the band = sure background; GrabCut decides the band.
Source frames are only read. Writes sources/c4-another-comes-in/matte/KEY/mNNNN.png (source resolution, 8 bit)."""
import sys,cv2,numpy as np,os,json
from common import *
CFG=json.load(open(os.path.join(HERE,'matte_cfg.json')))
def run(key):
    c=CFG[key]; out=os.path.join(SRC,'matte',key); os.makedirs(out,exist_ok=True)
    k=c.get('work_scale',1.0); prev=None
    for f in c['frames']:
        img0=cv2.imread(raw(c['raw'],f)); H,W=img0.shape[:2]
        img=cv2.resize(img0,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k!=1 else img0
        h,w=img.shape[:2]; m=np.full((h,w),cv2.GC_BGD,np.uint8)
        bg=np.zeros((1,65)); fg=np.zeros((1,65))
        if prev is None or f in c.get('reinit',{}):
            r=c['reinit'][str(f)] if prev is not None else c['rect']
            x0,y0,x1,y1=[int(v*k) for v in r]; m[y0:y1,x0:x1]=cv2.GC_PR_FGD
            for b in c.get('core',[]):
                a0,b0,a1,b1=[int(v*k) for v in b]; m[b0:b1,a0:a1]=cv2.GC_FGD
        else:
            e=c.get('erode',9); d=c.get('grow',21)
            core=cv2.erode(prev,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e)))
            band=cv2.dilate(prev,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d,d)))
            m[band>0]=cv2.GC_PR_BGD; m[prev>0]=cv2.GC_PR_FGD; m[core>0]=cv2.GC_FGD
        if c.get('wall_hsv') and prev is not None:
            hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV); wallc=np.zeros((h,w),bool)
            for lo,hi in c['wall_hsv']: wallc|=cv2.inRange(hsv,np.array(lo,np.uint8),np.array(hi,np.uint8))>0
            wallc=cv2.morphologyEx(wallc.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
            m[wallc&(m!=cv2.GC_FGD)]=cv2.GC_BGD
        if c.get('dark_bg'):
            thr,ymin=c['dark_bg']; g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); ys=np.arange(h)[:,None]
            m[(g<thr)&(ys>ymin*k)]=cv2.GC_BGD
        for b in c.get('fgbox',[]):
            if b[0]<=f<=b[1]:
                a0,b0,a1,b1=[int(v*k) for v in b[2:]]; m[b0:b1,a0:a1]=cv2.GC_FGD
        for b in c.get('bg',[]):
            if b[0]<=f<=b[1]:
                a0,b0,a1,b1=[int(v*k) for v in b[2:]]; m[b0:b1,a0:a1]=cv2.GC_BGD
        cv2.grabCut(img,m,None,bg,fg,c.get('iters',4),cv2.GC_INIT_WITH_MASK)
        mm=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)*255
        mm=cv2.morphologyEx(mm,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        n,lab,st,_=cv2.connectedComponentsWithStats(mm,8)
        if n>1:
            big=st[1:,4].max()
            for j in range(1,n):
                if st[j,4]<c.get('keep_frac',0.08)*big: mm[lab==j]=0
        # fill holes
        inv=cv2.bitwise_not(mm); n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)
        for j in range(1,n):
            x,y,ww,hh,a=st[j]
            if x>0 and y>0 and x+ww<w and y+hh<h and a<c.get('hole',400): mm[lab==j]=255
        prev=mm
        cv2.imwrite(os.path.join(out,'m%04d.png'%f),cv2.resize(mm,(W,H),interpolation=cv2.INTER_LINEAR))
    # sheet
    fs=c['frames'][::max(1,len(c['frames'])//24)][:24]; ims=[]
    for f in fs:
        im=cv2.imread(raw(c['raw'],f)); mk=cv2.imread(os.path.join(out,'m%04d.png'%f),0)
        v=np.full_like(im,(234,243,251)); a=(mk/255.)[...,None]; v=(im*a+v*(1-a)).astype(np.uint8)
        v=cv2.resize(v,(320,240)); cv2.putText(v,str(f),(4,16),0,0.5,(0,0,255),1); ims.append(v)
    while len(ims)%8: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(os.path.join(SRC,'msheet_%s.jpg'%key),np.vstack([np.hstack(ims[r:r+8]) for r in range(0,len(ims),8)]))
if __name__=='__main__': run(sys.argv[1])
