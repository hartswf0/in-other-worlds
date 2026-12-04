#!/usr/bin/env python3
"""Cut-outs for the house cell (B20 drawings). GrabCut (cv2) inside a scissor outline; no SAM model is installed.
Writes ../layers/: set.png (RGBA, screen hole alpha 0), screen_matte.png (L), hand_<srcframe>.png (RGBA drawings on the hand peg)."""
import cv2, numpy as np, os, json
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.join(HERE,".."); SRC=os.path.join(CELL,"..","..","sources","house")
L=os.path.join(CELL,"layers"); os.makedirs(L,exist_ok=True)
def frame(i): return Image.open(os.path.join(SRC,"tv",f"{i+1:04d}.png")).convert("RGB")   # i = 0-based source frame
# ---------- television set, from the close view of the set (source frame 530) ----------
SET_SCALE=3.0; SET_BOX=(70,10,314,240)   # source px
SET_POLY=[(74,14),(262,13),(311,25),(308,196),(300,200),(297,231),(288,231),(280,206),(92,206),(86,238),(78,238),(76,200)]
SCREEN=dict(cx=188.5,cy=97.0,a=60.0,b=48.5,n=3.4)   # superellipse of the tube face, source px (measured on a gridded enlargement)
def build_set():
    im=frame(530).crop(SET_BOX); w,h=im.size; S=SET_SCALE
    big=im.resize((int(w*S),int(h*S)),Image.LANCZOS)
    ss=4; m=Image.new("L",(big.width*ss,big.height*ss),0)
    ImageDraw.Draw(m).polygon([((x-SET_BOX[0])*S*ss,(y-SET_BOX[1])*S*ss) for x,y in SET_POLY],fill=255)
    m=m.resize(big.size,Image.LANCZOS)
    yy,xx=np.mgrid[0:big.height,0:big.width].astype(np.float32)
    sx=xx/S+SET_BOX[0]; sy=yy/S+SET_BOX[1]
    v=(np.abs((sx-SCREEN["cx"])/SCREEN["a"])**SCREEN["n"]+np.abs((sy-SCREEN["cy"])/SCREEN["b"])**SCREEN["n"])
    matte=(v<=1.0)                       # hard binary matte: the screen inset
    a=np.asarray(m).copy(); a[matte]=0
    rgba=np.dstack([np.asarray(big),a]); Image.fromarray(rgba,"RGBA").save(os.path.join(L,"set.png"))
    Image.fromarray((matte*255).astype(np.uint8)).save(os.path.join(L,"screen_matte.png"))
    ys,xs=np.nonzero(matte); return dict(size=list(big.size),screen_bbox=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1])
# ---------- hand with remote, frame by frame from the third shot ----------
HAND_BOX=(104,152,200,236); HAND_SCALE=6.8
HULL=[(117,172),(128,160),(150,154),(180,156),(196,166),(193,186),(186,198),(190,214),(170,234),(124,234),(117,206)]
HAND_FRAMES=[744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,760,762,763,764,766,768,769,770,772,774,775,776,778]
def cut_hand(i):
    im=frame(i).crop(HAND_BOX); w,h=im.size; S=HAND_SCALE
    big=np.asarray(im.resize((int(w*S),int(h*S)),Image.LANCZOS))
    hull=Image.new("L",(big.shape[1],big.shape[0]),0)
    ImageDraw.Draw(hull).polygon([((x-HAND_BOX[0])*S,(y-HAND_BOX[1])*S) for x,y in HULL],fill=255)
    hull=np.asarray(hull)>0
    bgr=cv2.cvtColor(big,cv2.COLOR_RGB2BGR)
    lum=big.astype(np.float32).mean(2); r=big[...,0].astype(np.float32); g=big[...,1].astype(np.float32); b=big[...,2].astype(np.float32)
    mask=np.full(big.shape[:2],cv2.GC_BGD,np.uint8)
    mask[hull]=cv2.GC_PR_BGD
    mask[hull&(lum>105)]=cv2.GC_PR_FGD                 # pale skin and the grey remote
    mask[hull&(lum>150)&(b>=g-6)]=cv2.GC_FGD           # skin reads blue-white in this faded print; the dress is greener
    mask[hull&(lum<60)]=cv2.GC_BGD
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    cv2.grabCut(bgr,mask,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
    m=((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1:
        k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m=(lab==k).astype(np.uint8)
    # paper-cut edge: smooth the outline, then threshold (hard edge, 1px antialias)
    return big,m
def cut_all():
    """Per-frame GrabCut masks are unstable on a 96x84 px source (edges boil, one pose loses a hand).
    So the drawings share ONE scissor outline: the union of all per-frame GrabCut masks, dilated and smoothed.
    Each drawing is the real frame seen through that outline, registered on the hand peg."""
    cuts={i:cut_hand(i) for i in HAND_FRAMES}
    u=np.zeros_like(next(iter(cuts.values()))[1])
    for big,m in cuts.values(): u|=m
    u=cv2.dilate(u,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    u=cv2.morphologyEx(u,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
    sm=cv2.GaussianBlur(u.astype(np.float32),(0,0),6.0); a=np.clip((sm-0.5)*8+0.5,0,1)
    Image.fromarray((a*255).astype(np.uint8)).save(os.path.join(L,"hand_outline.png"))
    cov={}
    for i,(big,m) in cuts.items():
        Image.fromarray(np.dstack([big,(a*255).astype(np.uint8)]),"RGBA").save(os.path.join(L,f"hand_{i}.png"))
        cov[i]=round(float(m.mean()),3)
    return cov
if __name__=="__main__":
    info=build_set(); cov=cut_all()
    json.dump(dict(set=info,set_scale=SET_SCALE,set_box=SET_BOX,screen=SCREEN,hand_box=HAND_BOX,hand_scale=HAND_SCALE,hand_frames=HAND_FRAMES,hand_alpha_coverage=cov,
                   method="cv2.grabCut per frame inside a hand-drawn hull; the union of the per-frame masks, dilated and smoothed, is the one scissor outline all hand drawings share; superellipse matte for the screen; no SAM model installed"),
              open(os.path.join(L,"cutouts.json"),"w"),indent=1)
    print(info,cov)
    # check sheet on paper
    fs=HAND_FRAMES[::3]; sh=Image.new("RGB",(5*520,2*460),(251,243,234))
    for k,i in enumerate(fs[:10]):
        h=Image.open(os.path.join(L,f"hand_{i}.png")); sh.paste(h,((k%5)*520,(k//5)*460),h)
    sh.save(os.path.join(SRC,"hand_check.jpg"),quality=85)
    s=Image.open(os.path.join(L,"set.png")); p=Image.new("RGB",s.size,(251,243,234)); p.paste(s,(0,0),s); p.save(os.path.join(SRC,"set_check.jpg"),quality=85)
