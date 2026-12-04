import cv2,numpy as np,sys
S='/home/user/in-other-worlds/film/cards/07-palimpsest/sources/see-through/'
def man_matte(im,p):
    g0=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g=cv2.GaussianBlur(g0,(5,5),0).astype(np.float32)
    h,w=g.shape; X,Y=np.meshgrid(np.arange(w),np.arange(h))
    gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); grad=np.hypot(gx,gy)
    wallish=((g>p['wall_lo'])&(g<p['wall_hi'])&(grad<p['grad_max'])).astype(np.uint8)
    n,lab=cv2.connectedComponents(wallish,connectivity=4)
    seeds=set(np.unique(lab[0:p['seed_rows'],p['left_guard']:])); seeds.discard(0)
    wall=np.isin(lab,list(seeds))
    wall=cv2.dilate(wall.astype(np.uint8),np.ones((p['grow'],p['grow']),np.uint8))>0
    # dark chair block: dark pixels connected to the left guard column, left of machine
    dark=((g<p['dark_max'])&(X<p['machine_x'])).astype(np.uint8)
    n,lab=cv2.connectedComponents(dark,connectivity=4)
    s2=set(np.unique(lab[p['chair_y']:,p['left_guard']:p['left_guard']+p['chair_w']])); s2.discard(0)
    chair=np.isin(lab,list(s2))&(Y>p['chair_y'])
    bg=wall|chair|(X<p['left_guard'])
    a=(~bg).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    a=(lab==1+st[1:,4].argmax()).astype(np.uint8)
    inv=1-a; n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if st[i,4]<p['hole_max']: a[lab==i]=1
    return a*255
def _clean(a,hole):
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a); a=(lab==1+st[1:,4].argmax()).astype(np.uint8)
    inv=1-a; n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if st[i,4]<hole: a[lab==i]=1
    return a
def man_mattes(ims,p):
    """r1. Per frame: the flood matte (keeps head and hands) united with a cv2.grabCut matte propagated
    from the previous frame (keeps the coat where it merges with the wall). The wall picture left of the
    hair is cut away by one straight vertical cut. Then a temporal fill: a pixel missing in a frame but
    present within p['t'] frames before AND after is put back (removes drop-outs and pops)."""
    out=[]; prev=None
    for im in ims:
        fl=man_matte(im,p['flood'])>0; h,w=fl.shape
        g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(5,5),0)
        if prev is None: prev=fl
        er=cv2.erode(prev.astype(np.uint8),np.ones((p['er'],p['er']),np.uint8))>0
        di=cv2.dilate(prev.astype(np.uint8),np.ones((p['di'],p['di']),np.uint8))>0
        m=np.full((h,w),cv2.GC_BGD,np.uint8); m[di]=cv2.GC_PR_BGD; m[prev]=cv2.GC_PR_FGD; m[er]=cv2.GC_FGD
        cv2.setRNGSeed(0)
        cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),p['iters'],cv2.GC_INIT_WITH_MASK)
        gc=_clean(((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8),p['hole'])>0
        prev=gc; a=fl|gc
        hair=((g<p['hair_max'])&a).astype(np.uint8); hair[p['hair_rows']:,:]=0; hair[:,p['hair_xmax']:]=0
        n,lab,st,_=cv2.connectedComponentsWithStats(hair); hx=0
        if n>1: hx=int(st[1+st[1:,4].argmax(),0])
        out.append((a,hx))
    A=np.array([a for a,_ in out]); n=len(A); res=[]
    for i in range(n):
        before=A[max(0,i-p['t']):i].any(0) if i>0 else A[i]
        after=A[i+1:i+1+p['t']].any(0) if i<n-1 else A[i]
        a=A[i]|(before&after); a[:p['pic_rows'],:max(0,out[i][1]-p['pic_margin'])]=False
        res.append(_clean(a.astype(np.uint8),p['hole'])*255)
    return res
