#!/usr/bin/env python3
"""cut.py - B29 GrabCut / B31 partial alpha. Cuts the man (+camera+tripod) and the boy and the mower
out of 12 fps source frames. No SAM model is installed: seeds come from a luminance key (man: dark on
sky) and a temporal-median background difference (boy: static camera), refined by cv2.grabCut.
Fractional alpha is a key ramp in the boundary band only (reconstruction, not a matting solver).
Outputs layers/{man,boy,mower}_NNN.png (grey+alpha, source resolution, cropped) and layers/index.json.
Run with: python3 build/cut.py   (expects frames from build/extract.sh in sources/who-is-in-front/)"""
import cv2, numpy as np, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','who-is-in-front'))
OUT=os.path.join(CELL,'layers'); os.makedirs(OUT,exist_ok=True)
FAIL=os.path.join(SRC,'fail'); os.makedirs(FAIL,exist_ok=True)
index={'man':[], 'boy':[], 'mower':[], 'note':'grey+alpha PNG at source resolution; origin = top-left of crop in the 640x480 source frame; boy and mower are NOT yet mirrored'}
k3=np.ones((3,3),np.uint8); k5=np.ones((5,5),np.uint8)

def gc(img,seed,it=3):
    m=np.full(seed.shape,cv2.GC_BGD,np.uint8)
    m[cv2.dilate(seed,np.ones((9,9),np.uint8))>0]=cv2.GC_PR_BGD
    m[seed>0]=cv2.GC_PR_FGD
    m[cv2.erode(seed,k3)>0]=cv2.GC_FGD
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    try: cv2.grabCut(img,m,None,bg,fg,it,cv2.GC_INIT_WITH_MASK)
    except cv2.error: return seed
    return ((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD)).astype(np.uint8)*255

def save(name,k,grey,alpha,extra=None):
    ys,xs=np.where(alpha>8); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    rgba=np.dstack([grey[y0:y1,x0:x1]]*3+[alpha[y0:y1,x0:x1]])
    fn=f'{name}_{k:03d}.png'; cv2.imwrite(os.path.join(OUT,fn),rgba)
    rec={'file':fn,'src_frame':k,'x0':int(x0),'y0':int(y0),'w':int(x1-x0),'h':int(y1-y0),'area':int((alpha>127).sum())}
    if extra: rec.update(extra)
    index[name].append(rec)

# ---------------- man: THE PHOTOGRAPHER, frames m050..m075 (clip t = 1 + k/12 s)
for k in range(50,75):
    img=cv2.imread(f'{SRC}/man/m{k:03d}.png'); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    dark=(g<100).astype(np.uint8)*255
    dark[:, :88]=0; dark[:, 270:]=0; dark[320:]=0      # the woman and her cases are left of x=88 in these frames
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark)
    best=1+np.argmax(st[1:,4]); seed=np.zeros_like(dark)
    bx,by,bw,bh=st[best,:4]
    for i in range(1,n):   # keep the main body and any loose piece (tripod leg, hat brim) inside its padded box
        x,y,w,h,a=st[i]
        if i==best or (a>=6 and x>=bx-12 and x+w<=bx+bw+12 and y>=by-12 and y+h<=by+bh+12): seed[lab==i]=255
    m=gc(img,seed)
    m=cv2.bitwise_or(m,cv2.erode(seed,k3))             # grabCut may drop 1-2 px tripod legs: keep the key core
    m[seed==0]&=cv2.dilate(seed,k3)[seed==0]
    ff=m.copy(); msk=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8); cv2.floodFill(ff,msk,(0,0),255); holes=cv2.bitwise_not(ff)
    nh,labh,sth,_=cv2.connectedComponentsWithStats(holes)
    for i in range(1,nh):   # face and hands are lighter than the key: fill small enclosed holes in the upper half only (sky between legs stays open)
        if sth[i,4]<=140 and sth[i,1]+sth[i,3] < by+0.5*bh: m[labh==i]=255
    ys_,xs_=np.where(m[:, :bx+int(0.55*bw)]>0); m[ys_.max()+7:]=0     # tripod shadow on the sand runs below the feet: cut it
    # alpha ramp in boundary band: dark figure on bright sky/sand
    band=cv2.dilate(m,k3)-cv2.erode(m,k3)
    bgL=cv2.dilate(g,np.ones((9,9),np.uint8)).astype(np.float32); fgL=cv2.erode(g,np.ones((9,9),np.uint8)).astype(np.float32)
    a=np.clip((bgL-g)/np.maximum(bgL-fgL,1),0,1)*255
    alpha=np.where(band>0,a,m).astype(np.uint8)
    alpha[cv2.dilate(m,k3)==0]=0
    lost=int(((seed>0)&(m==0)).sum()); gained=int(((seed==0)&(m>0)).sum())
    cv2.imwrite(f'{FAIL}/man_{k:03d}_diff.png',np.dstack([seed,m,alpha]))
    save('man',k,g,alpha,{'seed_lost_px':lost,'grabcut_gained_px':gained})

# ---------------- boy + mower: Health: Your Posture, frames b040..b095 (clip t = 16 + k/12 s), static camera
ks=list(range(40,96))
stack=np.stack([cv2.cvtColor(cv2.imread(f'{SRC}/boy/b{k:03d}.png'),cv2.COLOR_BGR2GRAY) for k in ks])
bgm=np.median(stack,axis=0).astype(np.uint8); cv2.imwrite(f'{SRC}/boy_bg_median.png',bgm)
for k in range(54,90):
    img=cv2.imread(f'{SRC}/boy/b{k:03d}.png'); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    d=cv2.absdiff(g,bgm); d=cv2.GaussianBlur(d,(3,3),0)
    raw=(d>22).astype(np.uint8)*255; raw[:130]=0; raw[400:]=0
    raw=cv2.morphologyEx(raw,cv2.MORPH_CLOSE,k3)
    op=cv2.morphologyEx(raw,cv2.MORPH_OPEN,k5)
    n,lab,st,cen=cv2.connectedComponentsWithStats(op)
    if n<2: continue
    best=1+np.argmax(st[1:,4]); bx,by,bw,bh=[int(v) for v in st[best,:4]]
    if st[best,4]<1500: print('reject',k); continue
    seedb=(cv2.dilate((lab==best).astype(np.uint8)*255,k5)&raw)
    seedb=cv2.morphologyEx(seedb,cv2.MORPH_CLOSE,k5)
    boy=gc(img,seedb); boy=cv2.bitwise_or(boy,cv2.erode(seedb,k3)); boy[cv2.dilate(seedb,k5)==0]=0
    # fill enclosed holes of the boy (dark belt/shadow between arm and body stays as picture, not as hole)
    ff=boy.copy(); h_,w_=ff.shape; msk=np.zeros((h_+2,w_+2),np.uint8); cv2.floodFill(ff,msk,(0,0),255); boy|=cv2.bitwise_not(ff)
    # mower + handle: everything else that differs from the empty lawn, ahead of the boy
    rest=raw.copy(); rest[cv2.dilate(boy,k5)>0]=0
    cx=bx+bw//2
    rest[:, :cx]=0; rest[:by+15]=0; rest[by+bh+25:]=0; rest[:, min(639,bx+bw+250):]=0
    rest=cv2.morphologyEx(rest,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))
    n2,lab2,st2,_=cv2.connectedComponentsWithStats(rest)
    if n2<2: print('reject mower',k); continue
    b2=1+np.argmax(st2[1:,4]); mow=np.zeros_like(rest)
    mx,my,mw,mh=[int(v) for v in st2[b2,:4]]
    for i in range(1,n2):
        x,y,w,h,a=st2[i]
        if i==b2 or (a>=40 and x>=mx-25 and x+w<=mx+mw+25 and y>=my-25 and y+h<=my+mh+25): mow[lab2==i]=255
    ys,xs=np.where(mow>0); hx=int(xs.min()); hy=int(ys[xs<=hx+3].mean())
    def alp(mm):
        band=cv2.dilate(mm,k3)-cv2.erode(mm,k3)
        a=np.clip(d.astype(np.float32)/36.0,0,1)*255
        al=np.where(band>0,np.maximum(a,96*(mm>0)),mm).astype(np.uint8); al[cv2.dilate(mm,k3)==0]=0; return al
    cv2.imwrite(f'{FAIL}/boy_{k:03d}_diff.png',np.dstack([raw,boy,mow]))
    if (mow>0).sum()<250: print('reject mower small',k); continue
    save('boy',k,g,alp(boy),{'hand':[hx,hy]})
    save('mower',k,g,alp(mow),{'hand':[hx,hy]})
json.dump(index,open(os.path.join(OUT,'index.json'),'w'),indent=0)
print({k:len(v) for k,v in index.items() if isinstance(v,list)})
