"""B29 GrabCut, second pass (r1 repair; SAM 2 is not installed, this is cv2 only).
The first pass (matte.py: 4 hand-traced keys carried by optical flow) left room inside the line. This pass keeps the first
pass ONLY as a region of interest and decides every pixel again from the frame itself:
  feature image (3 channels at 3x): grey, grey blurred, local texture energy (the jersey stripes, hair edge, hands)
  sure background: outside the ROI; and inside it, flat mid-grey wall (local sd < FLAT) with no dark/bright extreme
  sure foreground: the black knickers and hair (grey < DARK, above the floor line), strong stripe texture inside the first-pass line
  cv2.grabCut decides the rest. Then: largest component + components touching it, holes closed.
Writes sources/c3-slide/matte/n%04d.png (body) and g%04d.png (hands and forearms: matte toward the panel edge beyond the trunk)."""
import cv2,numpy as np,os,sys,json
from common import *
EDGE={q['src_frame']:q['edge_src_px'] for q in json.load(open(os.path.join(CELL,'streams','push1.json')))['frames']}
UP=3; FA=44; OUT=os.path.join(SRC,'matte')
def feat(f):
    g=cv2.resize(cv2.imread(src(f),0),(320*UP,240*UP),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    b=cv2.GaussianBlur(g,(0,0),4); hp=g-cv2.GaussianBlur(g,(0,0),2.5)
    tx=np.sqrt(cv2.GaussianBlur(hp*hp,(0,0),3.5))
    return g,b,tx
def cut(f,m0=None):
    if m0 is None: m0=cv2.imread(os.path.join(OUT,'m%04d.png'%f),0)
    g,b,tx=feat(f)
    roi=cv2.dilate(m0,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))>0
    core=cv2.erode(m0,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
    ys,xs=np.mgrid[0:240*UP,0:320*UP]
    floor_y=212*UP
    dark=(g<52)&roi&(ys<floor_y)
    # keep dark blobs that overlap the first-pass core substantially (knickers, hair), not the telephone or the gap
    n,lab,st,_=cv2.connectedComponentsWithStats(dark.astype(np.uint8),8); dk=np.zeros_like(dark)
    for c in range(1,n):
        if st[c,4]>150 and (core&(lab==c)).sum()>0.45*st[c,4]: dk|=(lab==c)
    stripe=(tx>13)&core&(ys<floor_y)
    flat=(tx<3.2)&(b>95)&(b<235)&(np.abs(g-b)<7)
    flat=cv2.erode(flat.astype(np.uint8),np.ones((5,5),np.uint8))>0
    gc=np.full(g.shape,cv2.GC_BGD,np.uint8)
    gc[roi]=cv2.GC_PR_BGD; gc[roi&(m0>0)]=cv2.GC_PR_FGD
    gc[roi&flat]=cv2.GC_BGD
    gc[dk|stripe]=cv2.GC_FGD
    img=np.dstack([g,b,np.clip(tx*8,0,255)]).astype(np.uint8)
    y,x=np.where(roi); x0,x1,y0,y1=max(x.min()-20,0),x.max()+21,max(y.min()-20,0),y.max()+21
    bg=np.zeros((1,65)); fg=np.zeros((1,65)); sub=gc[y0:y1,x0:x1].copy()
    try: cv2.grabCut(np.ascontiguousarray(img[y0:y1,x0:x1]),sub,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
    except cv2.error as e: print('gc fail',f)
    r=np.zeros(g.shape,np.uint8); r[y0:y1,x0:x1]=((sub==cv2.GC_FGD)|(sub==cv2.GC_PR_FGD))*255
    r[flat]=0
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    n,lab,st,_=cv2.connectedComponentsWithStats(r,8)
    if n>1:
        big=1+int(np.argmax(st[1:,4])); r=((lab==big)*255).astype(np.uint8)
    kn=(r>0)&(g<60)&(ys>ys[r>0].min()+60*UP); ky,kx=np.where(kn)
    if len(ky):      # room seen past his hip (a dark sofa) fuses with the knickers: limit their right side by their own upper part
        up_=ky<ky.min()+0.4*(ky.max()-ky.min()); lim=np.percentile(kx[up_],98)+6*UP
        r[(ys>ky.min())&(xs>lim)&(g<75)]=0
        r[(ys>ky.min())&(xs>EDGE[f]*UP+2*UP)&(g<90)]=0     # the room is only ever seen right of the panel edge
    core_r=r.copy()   # jersey + knickers, clean
    yy,xx=np.where(core_r>0); top=yy.min(); jx0,jx1=xx[yy<top+40*UP].min(),xx[yy<top+40*UP].max()
    kn=(core_r>0)&(g<60); ky,kx=np.where(kn); kbot=ky.max() if len(ky) else yy.max(); kx0,kx1=(kx.min(),kx.max()) if len(kx) else (jx0,jx1)
    flat2=(tx<3.0)&(b>95)&(np.abs(g-b)<6)
    # head: the dark hair blob above the jersey + what the first pass traced between hair and jersey, minus flat wall + neck fill
    dh=((g<70)&(ys<top+4*UP)&(ys>top-40*UP)&(xs>jx0-22*UP)&(xs<jx1+22*UP)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(dh,8); hair=np.zeros(g.shape,bool)
    best=None
    for c in range(1,n):
        if st[c,4]>250 and st[c,3]<34*UP and st[c,2]<34*UP and (best is None or st[c,4]>st[best,4]): best=c
    if best is not None: hair=lab==best
    head=hair|((m0>0)&(ys<top+6*UP)&~flat2)
    if hair.any():
        hy,hx=np.where(hair); hb=hy.max()
        for x in range(hx.min(),hx.max()+1):       # neck: fill straight down from the hair to the jersey where the gap is short
            col=np.where(hair[:,x])[0]; cj=np.where(core_r[:,x]>0)[0]
            if len(col) and len(cj) and 0<cj.min()-col.max()<16*UP and g[col.max():cj.min(),x].mean()>120: head[col.max():cj.min(),x]=True
    # arms: the first-pass line at arm height, minus flat wall (the wedge between arm and trunk is flat wall)
    n2,lab2,st2,_=cv2.connectedComponentsWithStats(flat2.astype(np.uint8),4)
    bigflat=np.isin(lab2,[c for c in range(1,n2) if st2[c,4]>500])      # wall; flat patches inside an arm are small
    bigflat=cv2.dilate(bigflat.astype(np.uint8),np.ones((5,5),np.uint8))>0
    arms=(m0>0)&(ys>top-2*UP)&(ys<kbot-30*UP)&~bigflat&~(core_r>0)
    # arms, second detector (r1): whatever is not flat wall between the trunk and the tracked panel edge, attached to the trunk
    ex=EDGE[f]*UP; cxk=kx.mean() if len(kx) else xx.mean()
    box=(xs>cxk)&(xs<ex+3*UP)&(ys>top+4*UP)&(ys<kbot-24*UP)
    wallv=np.median(g[box&bigflat]) if (box&bigflat).sum()>200 else 150.
    cand=box&~(core_r>0)&(g>max(wallv+20,160))      # skin is the brightest thing between his trunk and the edge
    strip=(xs>ex-3*UP)
    left=cand&(xs>ex-9*UP)&(xs<=ex-3.5*UP); rows=cv2.dilate(left.any(1).astype(np.uint8)[:,None],np.ones((4*UP+1,1),np.uint8))[:,0]>0
    cand&=~strip|rows[:,None]
    cand=cv2.morphologyEx(cand.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n3,lab3,st3,_=cv2.connectedComponentsWithStats(cand,8); near=cv2.dilate(core_r,np.ones((25,25),np.uint8))>0; a2=np.zeros(g.shape,bool)
    for c in range(1,n3):
        if st3[c,4]>150 and (near&(lab3==c)).any() and st3[c,3]<60*UP: a2|=(lab3==c)
    arms=cv2.morphologyEx(arms.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))>0
    if f>=98: arms|=a2
    if os.environ.get('DBG'): print(f,'wallv',wallv,'ex',ex/UP,'cxk',cxk/UP,'top',top/UP,'kbot',kbot/UP,'cand',int(cand.sum()),'comps',[(int(st3[c,4]),bool((near&(lab3==c)).any()),int(st3[c,3])) for c in range(1,n3)])
    # legs: dark socks against the light wall foot, black shoes against the floor
    fy=208*UP
    legs=(g<90)&(ys<fy)&(ys>kbot-4*UP)&(xs>kx0-6*UP)&(xs<kx1+6*UP)
    legs=cv2.morphologyEx(legs.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    # shoes: black, below the floor line, only under a leg column and at most 9 source px deep
    lc=legs[fy-3*UP:fy].any(0); lc=cv2.dilate(lc.astype(np.uint8)[None],np.ones((1,6*UP+1),np.uint8))[0]>0
    legs|=(g<46)&(ys>=fy)&(ys<fy+9*UP)&lc[None,:]
    if hair.any():       # neck, when the head hangs forward: hull of the hair's lower edge and the collar, bright pixels only
        col=(g>165)&(core_r>0)&(ys<top+10*UP)
        if col.any():
            pts=np.argwhere(hair&(ys>hb-5*UP))[:,::-1].tolist()+np.argwhere(col)[:,::-1].tolist()
            hull=cv2.convexHull(np.array(pts,np.int32)); hm=np.zeros(g.shape,np.uint8); cv2.fillConvexPoly(hm,hull,1)
            head|=(hm>0)&(g>125)&~bigflat
    r=((core_r>0)|head|arms|legs).astype(np.uint8)*255; _c['arms']=arms
    r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n,lab,st,_=cv2.connectedComponentsWithStats(r,8)
    if n>1:
        big=1+int(np.argmax(st[1:,4])); r=((lab==big)*255).astype(np.uint8)
    # close holes
    inv=cv2.bitwise_not(r); n,lab,st,_=cv2.connectedComponentsWithStats(inv,4)
    for c in range(1,n):
        if st[c,4]<500 and st[c,0]>0 and st[c,1]>0: r[lab==c]=255
    return r
_c={}
def hands(f,r):
    """hands and forearms = matte on the panel-edge side of the trunk at arm height. Trunk column = knickers centroid."""
    g,b,tx=feat(f); ys,xs=np.mgrid[0:240*UP,0:320*UP]
    dk=(r>0)&(g<60)&(ys>125*UP)&(ys<195*UP); cx=xs[dk].mean() if dk.sum()>50 else xs[r>0].mean()
    h=(r>0)&_c['arms']&(xs>cx+6*UP)
    return cv2.morphologyEx(h.astype(np.uint8)*255,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
def repair(fs):
    """Temporal repair (r1). The source is telecined: two frames in five are blended fields and the per-frame detectors drop
    the body or the arm on some of them. A dropped frame is cut again FROM ITS OWN PIXELS, using a neighbouring frame's matte
    only to say where to look. Returns the list of repaired frames (recorded in the ledger)."""
    N={f:cv2.imread(os.path.join(OUT,'n%04d.png'%f),0) for f in fs}; H={f:cv2.imread(os.path.join(OUT,'g%04d.png'%f),0) for f in fs}
    an={f:int((N[f]>0).sum()) for f in fs}; ah={f:int((H[f]>0).sum()) for f in fs}; done=[]
    for f in fs:
        nb=[g for g in range(f-3,f+4) if g in an and g!=f]
        if an[f]<0.85*np.median([an[g] for g in nb]):
            g2=min((g for g in nb if an[g]>=0.9*np.median([an[q] for q in nb])),key=lambda g:abs(g-f))
            r=cut(f,N[g2]); h=hands(f,r); N[f]=r; H[f]=h; an[f]=int((r>0).sum()); ah[f]=int((h>0).sum()); done.append((f,'body',g2))
    for f in fs:
        nb=[g for g in range(f-3,f+4) if g in ah and g!=f]; med=np.median([ah[g] for g in nb])
        if med>800 and ah[f]<0.6*med:
            good=sorted((g for g in nb if ah[g]>=0.8*med),key=lambda g:abs(g-f))[:2]
            if not good: continue
            U=np.zeros_like(H[f])
            for g in good: U|=H[g]
            roi=cv2.dilate(U,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))>0
            gg,b,tx=feat(f); core=(N[f]>0)&~(H[f]>0)
            inner=gg[(U>0)]; ring=gg[roi&~(U>0)&~core]
            if len(inner)<50 or len(ring)<50: continue
            hi=np.percentile(inner,60); lo=np.median(ring)
            if hi-lo<14: continue
            skin=roi&(gg>(hi+lo)/2)&~core
            skin=cv2.morphologyEx(skin.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
            n,lab,st,_=cv2.connectedComponentsWithStats(skin,8); keep=np.zeros(skin.shape,bool); near=cv2.dilate(N[f],np.ones((25,25),np.uint8))>0
            for c in range(1,n):
                if st[c,4]>150 and st[c,3]<60*UP and (near&(lab==c)).any(): keep|=(lab==c)
            if keep.sum()>ah[f]:
                H[f]=((H[f]>0)|keep).astype(np.uint8)*255; N[f]=((N[f]>0)|keep).astype(np.uint8)*255; done.append((f,'arm',good))
    for f in fs:
        cv2.imwrite(os.path.join(OUT,'n%04d.png'%f),N[f]); cv2.imwrite(os.path.join(OUT,'g%04d.png'%f),H[f])
    json.dump(done,open(os.path.join(OUT,'repaired.json'),'w')); print('repaired',done)
if __name__=='__main__':
    fs=range(66,F1+1) if len(sys.argv)<2 else [int(a) for a in sys.argv[1:]]
    t=[]
    for f in fs:
        r=cut(f); h=hands(f,r)
        cv2.imwrite(os.path.join(OUT,'n%04d.png'%f),r); cv2.imwrite(os.path.join(OUT,'g%04d.png'%f),h)
        if False or len(sys.argv)>1:
            im=cv2.resize(cv2.imread(src(f)),(960,720),interpolation=cv2.INTER_CUBIC); o=im.copy()
            o[r==0]=(o[r==0]*0.25+np.array([170,60,190])*0.75).astype(np.uint8)
            c,_=cv2.findContours(h,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); cv2.drawContours(o,c,-1,(0,255,0),1)
            ys,xs=np.where(r>0); cx=int(xs.mean()); o=o[130:720,max(0,cx-170):max(0,cx-170)+340]; cv2.putText(o,str(f),(5,25),0,0.8,(0,255,255),2); t.append(o)
    if len(sys.argv)<2: repair(list(fs))
    while len(t)%7: t.append(np.zeros_like(t[0]))
    if t: cv2.imwrite(os.path.join(SRC,'n_over.jpg'),np.vstack([np.hstack(t[k:k+7]) for k in range(0,len(t),7)]))
