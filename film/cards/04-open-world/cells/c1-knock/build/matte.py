"""Frame-by-frame matte of the knocking man (Door to Heaven, 1941, clip 9199c819).
Static camera: a clean plate (median of f0-f13, before he enters) gives seeds; cv2.grabCut decides
the uncertain band; alpha is refined by a guided feather. No SAM model is installed (B30 not run).
usage: python3 matte.py [f0 f1]   -> sources/c1-knock/matte/a%04d.png (alpha, source resolution)"""
import cv2, numpy as np, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.abspath(os.path.join(HERE,'../../../sources/c1-knock'))
F0,F1=62,385
HAND_X=474; LEFT_T=8.0; HEAD_T=-9.0; HEAD_R=24
def gray(i): return cv2.cvtColor(cv2.imread(f'{SRC}/src/f{i:04d}.png'),cv2.COLOR_BGR2GRAY).astype(np.float32)
def plate():
    p=f'{SRC}/plate.npy'
    if not os.path.exists(p): np.save(p,np.median(np.stack([gray(i) for i in range(0,14)]),0))
    return np.load(p)
def matte(i,pl):
    bgr=cv2.imread(f'{SRC}/src/f{i:04d}.png'); g=cv2.cvtColor(bgr,cv2.COLOR_BGR2GRAY).astype(np.float32)
    door=cv2.GaussianBlur(pl,(0,0),1.5)>120
    # exposure flicker: gain matched on the door header, black level matched on the far dark wall
    gain=pl[40:70,240:540].mean()/max(g[40:70,240:540].mean(),1)
    off=np.median(pl[60:420,0:110])-np.median(g[60:420,0:110])
    gb=cv2.GaussianBlur(g,(0,0),1.2); pb=cv2.GaussianBlur(pl,(0,0),1.2)
    d_door=gb*gain-pb                      # negative where he (or his shadow) darkens the door
    gw=cv2.GaussianBlur(g,(0,0),3.0)+off; pw=cv2.GaussianBlur(pl,(0,0),3.0)
    d_dark=gw-pw                           # positive where the coat is lighter than the dark wall
    H,W=g.shape; xs=np.arange(W)[None,:].repeat(H,0)
    core=door&(gb*gain<88)                 # coat, hat, sleeve against the white door
    # hand, neck, ear: mid-grey skin on the white door. His cast shadow is the same grey; it is refused by
    # strength (soft shadow darkens the door by less than 30) and by place (the hard shadow strip lies in the
    # door-panel groove at x>=500, and beside the torso below y=330).
    yy=np.arange(H)[:,None].repeat(W,1)
    sleeve=core&(xs<500)
    core|=door&(d_door<-52)&(xs<HAND_X)     # r1: lit shoulder, cuff and fist are far darker than the empty door
    core&=xs<500
    # ...and by edge: skin has outlines the empty door does not; a cast shadow is soft or ends on the door's own mouldings
    e_f=cv2.Canny(np.clip(g*gain,0,255).astype(np.uint8),22,55); e_p=cv2.dilate(cv2.Canny(np.clip(pl,0,255).astype(np.uint8),15,40),np.ones((5,5),np.uint8))
    e_new=cv2.dilate(((e_f>0)&(e_p==0)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)))>0
    hand=door&(d_door<-30)&(xs<HAND_X)&(yy<330)&e_new
    xs_=np.array([1])
    # r1: coat against the dark wall, left of the door. The painted streaks and stars are static, so the plate
    # difference (median-filtered, either sign: coat lighter than wall, or coat covering a star) finds the coat.
    dd=cv2.medianBlur(np.clip((g+off-pl)*4+128,0,255).astype(np.uint8),9).astype(np.float32)/4-32
    left=(~door)&(xs>120)&(xs<300)&((dd>LEFT_T)|(dd<-40))
    left=cv2.morphologyEx(left.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    left=cv2.morphologyEx(left,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))>0
    # r1: head and neck. His lit face is nearly the door's grey, so the dark-on-white rule dropped it when he turned
    # in profile. Find the hat (top of the dark core), take a head box under the crown, and accept there anything
    # even slightly darker than the empty door; close it, fill it, keep what touches the hat or collar.
    head=np.zeros_like(core)
    if os.environ.get('MATTE_DEBUG'): print('rows',np.nonzero(core[:,230:430].sum(1)>8)[0][:3])
    cy=95+np.nonzero(core[95:,230:430].sum(1)>20)[0]
    if len(cy):
        yt=int(cy[0]); cx=np.nonzero(core[yt+4:yt+30,230:430].sum(0)>0)[0]
        if len(cx):
            hx0,hx1=230+int(cx[0]),230+int(cx[-1])
            box=np.zeros_like(core); box[yt+22:yt+108,max(hx0-4,0):hx1+HEAD_R]=True
            dsm=cv2.GaussianBlur(d_door,(0,0),2.0)
            det=(box&door&(dsm<HEAD_T)).astype(np.uint8); cf=np.zeros_like(det)
            # column fill under the crown: from the hat's underside down to the collar (the cheek has the door's grey)
            for x in range(hx0+6,hx1-1):
                col=np.nonzero(core[yt:yt+125,x])[0]
                if len(col)<2: continue
                gaps=np.nonzero(np.diff(col)>1)[0]
                for gi in gaps:
                    if col[gi]<70 and col[gi+1]-col[gi]<75: cf[yt+col[gi]:yt+col[gi+1],x]=1
            cf&=(dsm<-2.0).astype(np.uint8); cf=cv2.morphologyEx(cf,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
            hd=cf|(det&cv2.dilate(cf,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))))   # nose and chin: only next to the filled cheek
            hd=cv2.morphologyEx(hd,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
            hd=cv2.morphologyEx(hd,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
            if os.environ.get('MATTE_DEBUG'): print('hat',yt,hx0,hx1,hd.sum())
            touch=cv2.dilate(core.astype(np.uint8),np.ones((5,5),np.uint8))
            n,lab,st,_=cv2.connectedComponentsWithStats(hd,8)
            for k in range(1,n):
                if st[k,cv2.CC_STAT_AREA]>120 and (touch[lab==k]>0).any(): head[lab==k]=True
    right=np.zeros_like(core)
    cand=cv2.morphologyEx((core|hand|left|right|head).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    cand=cv2.morphologyEx(cand,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    cand[:,205:245]=cv2.morphologyEx(cand,cv2.MORPH_CLOSE,np.ones((1,25),np.uint8))[:,205:245]   # r1: bridge the door-frame edge
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
    if n<2: return np.zeros(g.shape,np.uint8)
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); c2=np.zeros_like(cand)
    for k in range(1,n):
        cxk=st[k,0]+st[k,2]/2
        if k==big or (st[k,cv2.CC_STAT_AREA]>700 and 240<cxk<500 and st[k,1]+st[k,3]<420): c2[lab==k]=1
    cand=c2
    # grabCut decides the uncertain band between sure figure and sure background
    m=np.full(g.shape,cv2.GC_BGD,np.uint8)
    band=cv2.dilate(cand,np.ones((9,9),np.uint8))>0
    m[band]=cv2.GC_PR_BGD; m[cand>0]=cv2.GC_PR_FGD
    m[cv2.erode((cand>0).astype(np.uint8)&((core|left)).astype(np.uint8),np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    m[(cand>0)&hand&(d_door<-40)]=cv2.GC_FGD
    m[cv2.erode(head.astype(np.uint8),np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
    if os.environ.get('MATTE_DEBUG'): print(i,'core',core.sum(),'hand',hand.sum(),'cand',cand.sum(),)
    m[:,HAND_X+2:][~core[:,HAND_X+2:]]=cv2.GC_BGD
    bm=np.zeros((1,65),np.float64); fm=np.zeros((1,65),np.float64)
    feat=np.dstack([np.clip(g*gain,0,255),np.clip(d_door+160,0,255),np.clip(d_dark*4+128,0,255)]).astype(np.uint8)
    try: cv2.grabCut(feat,m,None,bm,fm,2,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    a=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    a[:,205:245]=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((1,25),np.uint8))[:,205:245]
    n,lab,st,_=cv2.connectedComponentsWithStats(a,8)
    for k in range(1,n):
        if st[k,cv2.CC_STAT_AREA]<600 or not (150<st[k,0]+st[k,2]/2<500): a[lab==k]=0
    inv=1-a; n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)
    for k in range(1,n):
        x,y,w,h,ar=st[k]
        if x>0 and y>0 and x+w<W and ar<500: a[lab==k]=1
    a[:,HAND_X:]&=cv2.dilate(sleeve.astype(np.uint8),np.ones((9,9),np.uint8))[:,HAND_X:]   # r1: past the groove only the dark sleeve and its rim survive (shadow slabs refused)
    a=cv2.erode(a,np.ones((3,3),np.uint8))   # pull the cut 1 px inside, off the white door
    return a*255
def refine(a):
    """alpha refine: sub-pixel feather of the binary cut (about 1.5 px ramp)"""
    af=cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),1.0)
    return (np.clip((af-0.3)/0.45,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    a0,a1=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (F0,F1)
    os.makedirs(f'{SRC}/matte',exist_ok=True); pl=plate()
    raw={i:matte(i,pl) for i in range(a0-1,a1+2)}
    for i in range(a0,a1+1):
        # temporal vote on the weak-contrast side only (coat against dark wall), to stop flicker there
        v=np.median(np.stack([raw[i-1],raw[i],raw[i+1]]),0).astype(np.uint8)
        a=raw[i].copy(); a[:,:228]=v[:,:228]
        cv2.imwrite(f'{SRC}/matte/a{i:04d}.png',refine(a))
    print('mattes',a0,a1)
