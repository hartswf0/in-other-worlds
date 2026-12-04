#!/usr/bin/env python3
"""B29 + B31: cut the man(+camera+tripod), the boy and the mower from every source frame used.
cv2.grabCut seeded by a box and scribbles derived from a clean background plate
(static camera: per-pixel max for the dark man on sky, temporal median for the boy).
No SAM model is installed. Then trimap -> fractional alpha by difference matting against the
plate, foreground decontamination, premultiplied storage.
Usage: cut.py [--frames]   (re-extracts source frames with ffmpeg if --frames)"""
import cv2, numpy as np, json, os, sys, subprocess, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
ROOT=os.path.dirname(os.path.dirname(CELL)); SRC=os.path.join(ROOT,'sources','two-shots')
CLIPS='/home/user/hartswf0/cineosis-lab/lab/clips'
MAN_CLIP='b51dad21-c55a-5eed-9e41-ddd50c11eba3'; BOY_CLIP='0f8a091e-f966-5adb-831a-d3ad8f0eea94'
MAN_T0=1.5; BOY_T0=17.5; FPS=30000/1001
LAY=os.path.join(CELL,'layers'); FAIL=os.path.join(LAY,'failure-masks')
for d in (LAY+'/man',LAY+'/boy',LAY+'/mower',FAIL,SRC+'/man',SRC+'/boy'): os.makedirs(d,exist_ok=True)

def extract():
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(MAN_T0),'-t','11','-i',f'{CLIPS}/{MAN_CLIP}.mp4','-start_number','0',SRC+'/man/f%04d.png'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(BOY_T0),'-t','7.5','-i',f'{CLIPS}/{BOY_CLIP}.mp4','-start_number','0',SRC+'/boy/f%04d.png'],check=True)

_REF={}
def load(n,i):
    I=cv2.imread(f'{SRC}/{n}/f{i:04d}.png',cv2.IMREAD_GRAYSCALE)
    if n=='boy':   # gate weave of +-1.4 px (measured): register every frame to f120 on the house (rows 0-140)
        if n not in _REF: _REF[n]=cv2.imread(f'{SRC}/{n}/f0120.png',cv2.IMREAD_GRAYSCALE).astype(np.float32)
        (dx,dy),_=cv2.phaseCorrelate(_REF[n][:140],I[:140].astype(np.float32))
        if abs(dx)<4 and abs(dy)<4:
            I=cv2.warpAffine(I,np.float32([[1,0,-dx],[0,1,-dy]]),(640,480),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return I

# pose lists: source frame indices used (see build.py SHOTS)
MAN_FR=sorted(set(list(range(60,122,2))+list(range(124,168,2))))   # f46-58: joined to the ridge shadow (rejected); f>=170: the woman passes behind him (not used)
BOY_FR=list(range(100,187,2))   # r1: f57-99 rejected (white shirt against the white house wall: the cut fragments); f189 is past the source cut

def grab(img3,box,fg_seed,bg_seed,iters=4):
    m=np.full(img3.shape[:2],cv2.GC_BGD,np.uint8)
    x0,y0,x1,y1=box; m[y0:y1,x0:x1]=cv2.GC_PR_BGD
    m[fg_seed>0]=cv2.GC_FGD; m[bg_seed>0]=cv2.GC_BGD
    pr=(fg_seed==0)&(bg_seed==0); pr[:y0]=0; pr[y1:]=0; pr[:,:x0]=0; pr[:,x1:]=0
    bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
    m2=m.copy(); m2[pr&(m2==cv2.GC_PR_BGD)]=cv2.GC_PR_FGD if False else cv2.GC_PR_BGD
    cv2.grabCut(img3,m2,None,bgd,fgd,iters,cv2.GC_INIT_WITH_MASK)
    return ((m2==cv2.GC_FGD)|(m2==cv2.GC_PR_FGD)).astype(np.uint8)

def islands(mask,min_area=6):
    """remove background islands (holes are legitimate: between tripod legs) and stray specks."""
    n,l,st,_=cv2.connectedComponentsWithStats(mask,8)
    keep=np.zeros_like(mask); removed=np.zeros_like(mask)
    if n<2: return keep,removed
    main=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
    md=cv2.dilate((l==main).astype(np.uint8),np.ones((9,9),np.uint8))
    for k in range(1,n):
        c=(l==k)
        if k==main or (st[k,cv2.CC_STAT_AREA]>=min_area and (md[c]>0).any()): keep[c]=1
        else: removed[c]=1
    return keep,removed

def matte(I,B,hard,band=2,clamp=10):
    """B31. trimap: sure fg = erode(hard), sure bg = outside dilate(hard), unknown = band.
    alpha in unknown = (I-B)/(F-B) with B the clean plate and F the nearest sure-foreground value.
    Decontaminated F = (I-(1-a)B)/a, pulled to the nearest interior value where a is small."""
    k=np.ones((3,3),np.uint8)
    sure=cv2.erode(hard,k,iterations=1); outer=cv2.dilate(hard,k,iterations=band)
    tri=np.zeros_like(hard); tri[outer>0]=128; tri[sure>0]=255
    If=I.astype(np.float32); Bf=B.astype(np.float32)
    # nearest sure-fg colour
    seedm=sure if sure.sum()>20 else hard
    _,lab=cv2.distanceTransformWithLabels((1-seedm).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.nonzero(seedm); lut=np.zeros(lab.max()+1,np.float32)
    lut[lab[ys,xs]]=If[ys,xs]; Fn=lut[lab]
    Fn=cv2.blur(Fn,(3,3))*0+Fn
    den=Fn-Bf; a=np.where(np.abs(den)>12,(If-Bf)/np.where(np.abs(den)<1e-3,1,den),hard.astype(np.float32))
    a=np.clip(a,0,1); a[tri==255]=1; a[tri==0]=0
    # thin structures (legs, handle): the hard mask is the witness; keep at least 0.5 there
    a=np.where((hard>0)&(tri==128),np.maximum(a,0.55),a)
    F=np.where(a>0.6,(If-(1-a)*Bf)/np.maximum(a,1e-3),Fn); F=np.where(tri==255,If,F)
    lo=np.minimum(Fn,If)-clamp; hi=np.maximum(Fn,If)+clamp
    if clamp<10: lo=Fn-clamp; hi=Fn+clamp   # r1 (boy): edge foreground is held to the nearest interior value
    F=np.clip(np.clip(F,lo,hi),0,255)
    return tri,a,F

def save_layer(name,i,a,F,meta):
    ys,xs=np.nonzero(a>0)
    if len(ys)==0: return None
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    la=np.dstack([np.clip(F,0,255).astype(np.uint8),(a*255+.5).astype(np.uint8)])[y0:y1,x0:x1]
    p=f'{LAY}/{name}/{name}_{i:04d}.png'
    from PIL import Image; Image.fromarray(np.ascontiguousarray(la),'LA').save(p,optimize=True)   # straight (unassociated) LA; build.py premultiplies
    meta[f'{name}_{i:04d}']={'src_frame':i,'bbox':[int(x0),int(y0),int(x1),int(y1)],
        'sha1':hashlib.sha1(open(p,'rb').read()).hexdigest()[:16],'area':float(a.sum())}

def cut_man(meta,stats):
    idx=list(range(40,233,2))   # camera is static (measured, phase correlation <=1.2 px) only up to f232
    plate=np.max(np.stack([cv2.GaussianBlur(load('man',i),(3,3),0) for i in idx]),0)
    plate=np.maximum(plate,cv2.medianBlur(plate,5))
    cv2.imwrite(SRC+'/man_plate.png',plate)
    prev=None; fused=[]
    for i in MAN_FR:
        I=load('man',i); d=plate.astype(np.int16)-I
        dark=(cv2.GaussianBlur(I,(3,3),0)<88).astype(np.uint8); weak=((I<125)&(d>25)).astype(np.uint8)
        dark[:,:7]=0; dark[:,636:]=0; dark[476:]=0
        n,l,st,cen=cv2.connectedComponentsWithStats(dark,8)
        near=lambda k: prev is None or abs(cen[k][0]-prev[0])<60   # temporal continuity: a woman with cases enters at the left and is not used
        cands=[k for k in range(1,n) if st[k,1]<200 and st[k,3]>80 and st[k,2]>12 and st[k,2]<300 and near(k)]
        if not cands:   # feet fused with the ridge shadow: cut along the ridge from a foot point found under the torso
            Y,X=np.mgrid[0:480,0:640]
            up=dark[:170]; xc=int(np.median(np.nonzero(up)[1])) if prev is None else prev[0]
            rows=dark[:,max(0,xc-10):xc+10].any(1); r=np.nonzero(rows)[0]; gaps=np.nonzero(np.diff(r)>3)[0]
            yf=int(r[gaps[0]] if len(gaps) else r[-1]); yf=min(yf,prev[1]+6) if prev is not None else yf
            dark[(np.abs(X-xc)>16)&(Y>yf-4+0.30*(X-xc))]=0; dark[Y>yf+3+0.30*(X-xc)]=0; fused.append(i)
            n,l,st,cen=cv2.connectedComponentsWithStats(dark,8)
            cands=[k for k in range(1,n) if st[k,1]<200 and st[k,3]>80 and st[k,2]>12 and near(k)]
        # temporal continuity: the blob nearest the last foot point is the man (a woman with cases enters at the left and is not used)
        best=max(cands,key=lambda k:st[k,4]) if prev is None else min(cands,key=lambda k:abs(cen[k][0]-prev[0]))
        comp=(l==best).astype(np.uint8)
        # the ridge shadow joins him at the feet and is not him: cut it along the ridge (slope 0.30, measured from frames)
        cnt=cv2.blur(comp.sum(0).astype(np.float32)[None,:],(15,1))[0]; xc=int(np.argmax(cnt))
        yf=int(np.nonzero(comp[:,max(0,xc-12):xc+12].any(1))[0].max())
        Y,X=np.mgrid[0:480,0:640]
        ridge=(Y>yf+5+0.30*(X-xc))|(X<7)
        comp[ridge]=0; prev=(xc,yf)
        n,l,st,cen=cv2.connectedComponentsWithStats(comp,8); comp=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
        zone=cv2.dilate(comp,np.ones((9,9),np.uint8)); zone[ridge]=0
        ys,xs=np.nonzero(zone); box=(max(0,xs.min()-4),max(0,ys.min()-4),min(640,xs.max()+5),min(480,ys.max()+5))
        fg=cv2.erode(comp,np.ones((3,3),np.uint8))*(I<70); bg=((I>150)|(zone==0)).astype(np.uint8)
        img3=cv2.merge([I,plate,np.clip(d*2,0,255).astype(np.uint8)])
        m=np.full(I.shape,cv2.GC_BGD,np.uint8); m[zone>0]=cv2.GC_PR_BGD; m[(weak>0)&(zone>0)]=cv2.GC_PR_FGD
        m[fg>0]=cv2.GC_FGD; m[bg>0]=cv2.GC_BGD
        bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
        cv2.grabCut(img3,m,None,bgd,fgd,3,cv2.GC_INIT_WITH_MASK)
        hard=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
        # ridge shadow under the feet is not the man: cut soft dune shadow (diff small and not dark)
        hard[(I>120)]=0; hard[ridge]=0; hard|=fg.astype(np.uint8)
        hard,rem=islands(hard)
        tri,a,F=matte(I,plate,hard)
        save_layer('man',i,a,F,meta)
        fm=np.zeros((480,640,3),np.uint8); fm[...,1]=hard*160; fm[...,2]=rem*255; fm[...,0]=((weak>0)&(hard==0)&(zone>0))*255
        cv2.imwrite(f'{FAIL}/man_{i:04d}.png',fm[box[1]:box[3],box[0]:box[2]],[cv2.IMWRITE_PNG_COMPRESSION,9])
        stats.append({'layer':'man','frame':i,'box':box,'area':int(hard.sum()),'removed_island_px':int(rem.sum()),
                      'rejected_weak_px':int(((weak>0)&(hard==0)&(zone>0)).sum()),'unknown_band_px':int((tri==128).sum()),'fused_with_ridge_shadow':i in fused})

def boy_split(I,plate):
    """B29 for one registered boy frame -> (boy mask, mower handle mask, reel mask, info, removed, rejected)."""
    d=I.astype(np.int16)-plate; ad=np.abs(d).astype(np.uint8); db=cv2.GaussianBlur(ad,(3,3),0)
    weak=(db>14).astype(np.uint8); strong=(db>40).astype(np.uint8); weak[:,:6]=0; weak[:,634:]=0
    n,l,st,cen=cv2.connectedComponentsWithStats(cv2.dilate(weak,np.ones((7,7),np.uint8)),8)
    best=1+np.argmax(st[1:,4]); zone=(l==best).astype(np.uint8)
    img3=cv2.merge([I,plate,np.clip(ad.astype(np.int16)*2,0,255).astype(np.uint8)])
    m=np.full(I.shape,cv2.GC_BGD,np.uint8); m[zone>0]=cv2.GC_PR_BGD; m[(weak>0)&(zone>0)]=cv2.GC_PR_FGD
    m[(strong>0)&(zone>0)]=cv2.GC_FGD; m[(db<8)]=cv2.GC_BGD
    bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
    cv2.grabCut(img3,m,None,bgd,fgd,3,cv2.GC_INIT_WITH_MASK)
    hard=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
    hard=cv2.morphologyEx(hard,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    rejected=((weak>0)&(hard==0)&(zone>0)).astype(np.uint8)
    # --- the boy: bright body core grown inside the cut, bounded on the mower side by the core's right edge per row
    bright=((I>105)&(hard>0)).astype(np.uint8)
    core=cv2.morphologyEx(bright,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    n2,l2,s2,_=cv2.connectedComponentsWithStats(core,8)
    big=1+np.argmax(s2[1:,4]); bx0=s2[big,0]-25; bx1=s2[big,0]+s2[big,2]+25
    core=np.isin(l2,[k for k in range(1,n2) if s2[k,4]>120 and s2[k,0]>=bx0 and s2[k,0]+s2[k,2]<=bx1]).astype(np.uint8)
    rightmost=np.full(480,-1)
    for yy in range(480):
        r=np.nonzero(core[yy])[0]
        if len(r): rightmost[yy]=r.max()
    have=np.nonzero(rightmost>=0)[0]
    for yy in range(480):
        if rightmost[yy]<0: rightmost[yy]=rightmost[have[np.argmin(np.abs(have-yy))]]
    rightmost=cv2.blur(rightmost.astype(np.float32)[:,None],(1,9))[:,0]
    X=np.arange(640)[None,:]; Y=np.arange(480)[:,None]; left=(X<=rightmost[:,None]+7).astype(np.uint8)
    boy=core.copy()
    for _ in range(14): boy=cv2.dilate(boy,np.ones((3,3),np.uint8))&hard&left
    boy=((boy>0)|((hard>0)&(left>0))).astype(np.uint8)
    n3,l3,s3,_=cv2.connectedComponentsWithStats(boy,8); boy=(l3==1+np.argmax(s3[1:,4])).astype(np.uint8)
    # --- REPAIR r1: the lawn shadow under his feet is not the boy. Below the knee line a dark pixel is kept
    #     only if a light (trouser / shoe-top) pixel of the cut lies within 6 px above it (a shoe is ~6 px high here).
    ys,xs=np.nonzero(boy); y0,y1=ys.min(),ys.max(); knee=int(y0+0.72*(y1-y0))
    light=((I>=112)&(boy>0)).astype(np.uint8)
    reach=np.zeros_like(light)
    for dy in range(0,7): reach[dy:]|=light[:480-dy] if dy else light
    reach=cv2.dilate(reach,np.ones((1,3),np.uint8))
    shadow=((boy>0)&(I<112)&(Y>knee)&(reach==0)).astype(np.uint8)
    # and anything darker than the lawn plate there (a cast shadow darkens; a shoe on sunlit lawn is the only other dark thing)
    boy[shadow>0]=0
    boy=cv2.morphologyEx(boy,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    boy,_r=islands(boy,40)     # the head may hang by a 1-2 px neck: pieces of 40 px or more within 4 px of the body stay
    # --- REPAIR r1: his sunlit face against the white house wall is too close to the plate for the difference seeds:
    #     in a head box, anything clearly darker than the bright wall joins the cut.
    ys,xs=np.nonzero(boy); y0,y1=ys.min(),ys.max(); hh=int(0.17*(y1-y0)); hx=np.nonzero(boy[y0:y0+hh])[1]
    hb=np.zeros_like(boy); hb[max(0,y0-5):y0+hh,int(hx.min())-6:int(hx.max())+16]=1
    face=((hb>0)&(plate>150)&(d<-14)).astype(np.uint8)
    boy|=cv2.morphologyEx(face,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
    boy=cv2.morphologyEx(boy,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    boy,_r=islands(boy,40)
    boy=cv2.medianBlur(boy,5)
    removed=((hard>0)&(left>0)&(boy==0)).astype(np.uint8)
    # --- REPAIR r1: the mower is cut on its own, seeded along the handle line from the hands.
    bd=cv2.dilate(boy,np.ones((5,5),np.uint8))
    info={'handle_px':0,'reel_px':0,'handle_cover':0.0}
    handle=np.zeros_like(boy); reel=np.zeros_like(boy)
    Hn=np.array(hands(boy),np.float32)
    dbf=cv2.GaussianBlur(ad,(5,5),0).astype(np.float32); dbf[bd>0]=0
    def ray(th,t):
        x=Hn[0]+np.cos(th)*t; y=Hn[1]+np.sin(th)*t
        return cv2.remap(dbf,x.astype(np.float32)[None],y.astype(np.float32)[None],cv2.INTER_LINEAR)[0]
    ts=np.arange(10,105,1.0)
    ths=np.radians(np.arange(12,62,0.5)); sc=[np.minimum(ray(th,ts),40).mean() for th in ths]
    th=float(ths[int(np.argmax(sc))]); dirv=np.array([np.cos(th),np.sin(th)],np.float32)
    # reel centre: along the handle line, where the difference to the lawn plate has most energy in a 22 px disc
    k22=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)).astype(np.float32); en=cv2.filter2D(np.minimum(dbf,45),-1,k22/k22.sum())
    tt=np.arange(120,196,1.0); xs_=Hn[0]+dirv[0]*tt; ys_=Hn[1]+dirv[1]*tt; inb=(xs_<625)&(ys_<470)
    if not inb.any(): return boy,handle,reel,info,removed,rejected
    ev=cv2.remap(en,xs_.astype(np.float32)[None],ys_.astype(np.float32)[None],cv2.INTER_LINEAR)[0]; ev[~inb]=0
    L=float(tt[int(np.argmax(ev))])+14; C=Hn+dirv*L
    line=np.zeros_like(boy); cv2.line(line,(int(Hn[0]),int(Hn[1])),(int(C[0]),int(C[1])),1,3)
    handle=((line>0)&(bd==0)).astype(np.uint8)   # the handle is a straight stick: the fitted line itself is the sure-foreground scribble (3 px)
    lp=ray(th,np.arange(6,L-34,1.0)); cover=float((lp>7).mean())
    outer=np.zeros_like(boy); cv2.ellipse(outer,(int(C[0]),int(C[1])),(46,31),0,0,360,1,-1)
    inner=np.zeros_like(boy); cv2.ellipse(inner,(int(C[0]),int(C[1])),(30,19),0,0,360,1,-1)
    m=np.full(I.shape,cv2.GC_BGD,np.uint8); m[outer>0]=cv2.GC_PR_BGD
    m[(outer>0)&(db>9)]=cv2.GC_PR_FGD; m[(inner>0)&(db>22)]=cv2.GC_FGD; m[(outer>0)&(db<4)]=cv2.GC_BGD; m[bd>0]=cv2.GC_BGD
    if (m==cv2.GC_FGD).sum()>30:
        bgd=np.zeros((1,65)); fgd=np.zeros((1,65))
        cv2.grabCut(img3,m,None,bgd,fgd,3,cv2.GC_INIT_WITH_MASK)
        reel=((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)
        reel=cv2.morphologyEx(reel,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
        n5,l5,s5,_=cv2.connectedComponentsWithStats(reel,8)
        if n5>1:
            main=1+np.argmax(s5[1:,4]); md=cv2.dilate((l5==main).astype(np.uint8),np.ones((7,7),np.uint8))
            reel=np.isin(l5,[k for k in range(1,n5) if k==main or (s5[k,4]>=12 and (md[l5==k]>0).any())]).astype(np.uint8)
            reel=cv2.morphologyEx(reel,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
            ff=reel.copy(); h_,w_=ff.shape; msk=np.zeros((h_+2,w_+2),np.uint8); cv2.floodFill(ff,msk,(0,0),1); reel|=(1-ff)   # holes filled
            reel=cv2.morphologyEx(reel,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    reel[handle>0]=0
    info={'handle_px':int(handle.sum()),'reel_px':int(reel.sum()),'handle_cover':cover,'hands':[float(Hn[0]),float(Hn[1])],'theta_deg':float(np.degrees(th)),
          'reel_c':[float(C[0]),float(C[1])],'handle_len':L}
    return boy,handle,reel,info,removed,rejected

def hands(b):
    """the forward-most point of the boy between 28% and 55% of his height (source px)."""
    ys,xs=np.nonzero(b); y0,y1=ys.min(),ys.max(); o=int(y0+0.28*(y1-y0)); band_=b[o:int(y0+0.55*(y1-y0))]
    yy,xx=np.nonzero(band_); k=np.argmax(xx); return int(xx[k]), int(yy[k]+o)

REEL_MIN=1500; REEL_MAX=3600; COVER_MIN=0.35
def cut_boy(meta,stats):
    idx=list(range(54,192,2))
    st_=np.stack([load('boy',i) for i in idx]); plate=np.median(st_,0).astype(np.uint8)
    cv2.imwrite(SRC+'/boy_plate.png',plate)
    res={}
    for i in BOY_FR:
        I=load('boy',i); res[i]=(I,)+boy_split(I,plate)
    ok=lambda i: res[i][4]['handle_cover']>=COVER_MIN and REEL_MIN<=res[i][4]['reel_px']<=REEL_MAX
    good=[i for i in BOY_FR if ok(i)]
    for i in BOY_FR:
        I,boy,handle,reel,info,removed,rejected=res[i]
        tri,a,F=matte(I,plate,cv2.erode(boy,np.ones((3,3),np.uint8)),band=1,clamp=6)   # r1: 1 px erosion before matting; edge foreground clamped to the interior
        save_layer('boy',i,a,F,meta)
        src=i; how='own frame'
        if ok(i):
            mk=((handle|reel)>0).astype(np.uint8); tri,am,Fm=matte(I,plate,mk,band=1); am=np.where(boy>0,0,am)
        else:
            # REJECTED pose: the mower is not printed from this frame. It is tracked from the nearest sound frame:
            # that frame's whole mower layer, moved so that its hands-end of the handle sits on this frame's hands.
            j=min(good,key=lambda g:abs(g-i)); Ij,bj,hj,rj,ij=res[j][:5]; src=j
            mk=((hj|rj)>0).astype(np.uint8); tri,am,Fm=matte(Ij,plate,mk,band=1); am=np.where(bj>0,0,am)
            (xa,ya),(xb,yb)=hands(boy),hands(bj); dx,dy=int(xa-xb),int(ya-yb)
            rot=(info.get('theta_deg',ij['theta_deg'])-ij['theta_deg']) if info.get('handle_cover',0)>=0.6 else 0.0   # turn about the hands to this frame's handle angle when that is measurable
            M=cv2.getRotationMatrix2D((float(xb),float(yb)),-rot,1.0); M[0,2]+=dx; M[1,2]+=dy
            am=cv2.warpAffine(am,M,(640,480),flags=cv2.INTER_LINEAR); Fm=cv2.warpAffine(Fm,M,(640,480),flags=cv2.INTER_LINEAR); am=np.where(boy>0,0,am)
            how=f'tracked from f{j} (own cut rejected: handle cover {info["handle_cover"]:.2f}, reel {info["reel_px"]} px), shifted ({dx},{dy}), turned {rot:.1f} deg'
        save_layer('mower',i,am,Fm,meta); meta[f'mower_{i:04d}']['pixels_from_src_frame']=src; meta[f'mower_{i:04d}']['how']=how
        ys,xs=np.nonzero((boy|handle|reel|removed)>0); box=(max(0,xs.min()-6),max(0,ys.min()-6),min(640,xs.max()+6),min(480,ys.max()+6))
        fm=np.zeros((480,640,3),np.uint8); fm[...,1]=boy*170; fm[...,0]=(am>0.5)*255; fm[...,2]=removed*255
        fm[...,2]=np.maximum(fm[...,2],rejected*110)
        cv2.imwrite(f'{FAIL}/boy_{i:04d}.png',fm[box[1]:box[3],box[0]:box[2]],[cv2.IMWRITE_PNG_COMPRESSION,9])
        stats.append({'layer':'boy+mower','frame':i,'box':box,'boy_area':int(boy.sum()),'mower_area':int((am>0.5).sum()),'own_handle_px':info['handle_px'],'own_handle_cover':round(info['handle_cover'],2),'own_reel_px':info['reel_px'],
                      'mower_own_cut_accepted':bool(ok(i)),'mower_pixels_from':src,'removed_shadow_or_island_px':int(removed.sum()),'rejected_weak_px':int(rejected.sum())})

if __name__=='__main__':
    if '--frames' in sys.argv or not os.path.exists(SRC+'/man/f0046.png'): extract()
    meta={}; stats=[]
    cut_man(meta,stats); cut_boy(meta,stats)
    # r1: a boy pose whose matte is more than 6% shorter than the median of its neighbours has lost its head: rejected, not printed
    hs={i:meta[f'boy_{i:04d}']['bbox'][3]-meta[f'boy_{i:04d}']['bbox'][1] for i in BOY_FR}
    rej=[i for k,i in enumerate(BOY_FR) if hs[i]<0.94*np.median([hs[j] for j in BOY_FR[max(0,k-4):k+5]])]
    rej=sorted(set(rej+[152]))   # f152: rejected by eye on the contact sheet (head lost against the dark tree, mower misplaced)
    BOY_OK=[i for i in BOY_FR if i not in rej]; print('boy poses rejected (head lost):',rej)
    json.dump({'boy_frames_cut':BOY_FR,'boy_frames_rejected_head_lost':rej,'note':'LA PNGs: L = decontaminated foreground luminance (straight), A = fractional alpha. bbox is in 640x480 source pixels. Boy and mower are stored unmirrored; build.py mirrors them (declared).',
               'man_frames':MAN_FR,'boy_frames':BOY_OK,'source_fps':FPS,'man_t0':MAN_T0,'boy_t0':BOY_T0,'layers':meta},open(LAY+'/layers.json','w'),indent=0)
    json.dump(stats,open(FAIL+'/stats.json','w'),default=int)
    print(len(MAN_FR),len(BOY_FR),len(meta))
