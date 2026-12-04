"""Wide-shot matte of the spectators (Space Ship Takeoff 1937, clip 07a81b62).
Only people are kept: dark silhouettes against their bright screen (luminance matte),
plus lit forearms/hands found as moving, locally-darker pixels attached to the silhouettes.
No SAM model is installed; this is cv2 thresholding + connected components.
One pipeline for arms-down and arms-up frames (so the false-trigger test is fair)."""
import cv2, numpy as np, os
SRC='/home/user/in-other-worlds/film/cards/04-open-world/sources/c2-show-of-hands/raw/f%04d.png'
X0,X1,Y0,Y1=150,494,40,430          # crop: the part of the row backed by the bright screen; y=430 is the balcony rail
DOWN=(122,421); UP=(488,598)         # source shots (cuts measured at f121/122, f422/423, f487/488; screen fades after f598)
THR=48
_cache={}
def gray(i):
    if i not in _cache:
        g=cv2.imread(SRC%i,0)[Y0:Y1,X0:X1]
        g=cv2.GaussianBlur(g,(3,3),0).astype(np.float32)
        _cache[i]=(g, g-cv2.GaussianBlur(g,(0,0),12))
    return _cache[i]
def shot_of(i):
    return DOWN if DOWN[0]<=i<=DOWN[1] else UP
def matte(i,R=10):
    g,hp=gray(i); lo,hi=shot_of(i)
    idx=[j for j in range(i-R,i+R+1,2) if lo<=j<=hi]
    tm=np.median(np.stack([gray(j)[1] for j in idx]),0)
    dif=np.abs(hp-tm)
    mv=(dif>20).astype(np.uint8)
    loc=cv2.dilate(g,np.ones((41,41),np.uint8))
    rel=((g<0.62*loc)&(dif>8)).astype(np.uint8)
    mv=cv2.morphologyEx(mv|rel,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    d=(g<THR).astype(np.uint8); d[0:25]=0
    H=d.shape[0]; d[H-110:]=1
    n,lab=cv2.connectedComponents(d,connectivity=8)
    d=np.isin(lab,np.unique(lab[H-1])).astype(np.uint8)
    near=cv2.dilate(d,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(45,45)))
    u=((d>0)|((mv>0)&(near>0))).astype(np.uint8); u[0:25]=0
    u=cv2.morphologyEx(u,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab=cv2.connectedComponents(u,connectivity=8)
    m=np.isin(lab,np.unique(lab[H-1])).astype(np.uint8)
    return m, d      # m: full matte (silhouette + lit arms); d: dark silhouette only
def rgb(i):
    return cv2.imread(SRC%i)[Y0:Y1,X0:X1]
