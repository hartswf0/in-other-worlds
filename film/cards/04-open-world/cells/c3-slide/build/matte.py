"""B29 GrabCut / B11 hands-occlusion separator (SAM 2 is not installed; this is cv2 only).
The boy is cut out of source frames FA..125 of Let Yourself Go (1940).
Four key frames (54, 76, 100, 120) are traced by hand as polygons read off gridded 4x enlargements
(sources/c3-slide/key1.jpg, key2.jpg). Each key is refined with cv2.grabCut in a narrow band round the traced line.
Every other frame takes the matte of its neighbour toward the nearest key, carried by dense optical flow, and is cut
again with cv2.grabCut in a +-3 px band. Mattes: sources/c3-slide/matte/m%04d.png (8-bit, 3x).
Hands and forearms: sources/c3-slide/matte/h%04d.png = matte pixels right of his trunk at arm height."""
import cv2,numpy as np,os,sys
from common import *
UP=3; FA=44
OUT=os.path.join(SRC,'matte'); os.makedirs(OUT,exist_ok=True)
KEYS={
54:[(176,54),(188,62),(189,75),(184,84),(186,88),(188,92),(195,98),(205,101),(214,102),(219,105),(219,110),(208,111),(196,112),(190,112),(190,118),(192,125),(196,140),(199,160),(197,178),(192,186),(190,190),(192,200),(196,205),(203,207),(204,212),(190,214),(184,208),(182,192),(178,190),(176,205),(180,212),(184,216),(183,221),(166,222),(160,216),(166,205),(165,190),(160,186),(155,170),(152,150),(153,130),(155,118),(153,112),(156,100),(160,90),(166,82),(170,80),(167,72),(165,62),(169,56)],
76:[(176,53),(187,58),(188,66),(186,76),(183,82),(181,86),(181,92),(186,100),(200,106),(215,106),(222,106),(228,108),(228,114),(218,114),(200,114),(184,113),(182,122),(185,128),(185,150),(184,175),(182,188),(178,192),(172,205),(176,215),(185,220),(184,226),(165,224),(150,222),(142,218),(143,210),(152,205),(158,192),(151,188),(150,160),(151,140),(153,125),(154,110),(155,95),(160,84),(168,80),(167,72),(166,62),(170,55)],
100:[(197,57),(205,62),(206,72),(203,78),(202,82),(207,86),(215,90),(222,98),(228,106),(236,108),(244,104),(248,100),(253,100),(254,108),(250,112),(240,117),(232,121),(226,118),(224,125),(222,130),(224,140),(226,160),(224,180),(222,192),(218,198),(214,200),(213,215),(216,228),(222,236),(205,238),(206,225),(204,200),(200,180),(198,198),(190,196),(186,198),(184,215),(182,232),(170,236),(172,220),(174,198),(172,192),(175,170),(178,150),(180,132),(174,126),(172,118),(175,105),(178,95),(184,88),(190,84),(193,80),(189,72),(188,63),(192,57)],
120:[(172,68),(180,72),(183,80),(181,88),(184,88),(192,90),(200,95),(204,102),(207,108),(214,106),(222,102),(227,99),(232,100),(232,108),(226,112),(218,116),(212,120),(208,124),(207,130),(215,132),(225,133),(232,131),(237,134),(236,141),(228,141),(215,138),(208,137),(210,145),(213,165),(212,185),(209,198),(204,201),(204,215),(207,230),(212,238),(196,239),(196,225),(194,202),(188,190),(187,178),(185,198),(172,199),(170,215),(168,235),(158,238),(160,220),(161,199),(157,192),(160,170),(164,150),(168,132),(170,122),(172,108),(174,98),(176,92),(166,84),(165,74),(168,69)],
}
def load(i): return cv2.imread(src(i))
def up(img): return cv2.resize(img,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC)
def band_cut(img,m3,inner,outer,it=2):
    """m3: 0/255 mask at 3x. GrabCut only decides pixels within inner px inside / outer px outside the line (3x px)."""
    ys,xs=np.where(m3>0); x0,x1=max(xs.min()-30,0),min(xs.max()+31,320*UP); y0,y1=max(ys.min()-30,0),min(ys.max()+31,240*UP)
    crop=up(img)[y0:y1,x0:x1]; mm=m3[y0:y1,x0:x1]
    er=cv2.erode(mm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*inner+1,2*inner+1)))
    di=cv2.dilate(mm,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*outer+1,2*outer+1)))
    g=np.full(mm.shape,cv2.GC_BGD,np.uint8); g[di>0]=cv2.GC_PR_BGD; g[mm>0]=cv2.GC_PR_FGD; g[er>0]=cv2.GC_FGD
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    try: cv2.grabCut(crop,g,None,bg,fg,it,cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    r=(((g==cv2.GC_FGD)|(g==cv2.GC_PR_FGD))*255).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(r,8)
    if n>2: r=((lab==1+int(np.argmax(st[1:,4])))*255).astype(np.uint8)
    full=np.zeros((240*UP,320*UP),np.uint8); full[y0:y1,x0:x1]=r
    # below the knickers (legs, socks, shoes: grey on a grey floor) GrabCut drops the legs, so the traced/carried line is kept as it is
    full[198*UP:]=m3[198*UP:]; return full
def key(i):
    m=np.zeros((240*UP,320*UP),np.uint8); cv2.fillPoly(m,[np.array(KEYS[i],np.float32).__mul__(UP).astype(np.int32)],255)
    return band_cut(load(i),m,6,6,3)
def carry(prev_i,prev,i):
    a=cv2.cvtColor(up(load(prev_i)),cv2.COLOR_BGR2GRAY); b=cv2.cvtColor(up(load(i)),cv2.COLOR_BGR2GRAY)
    fl=cv2.calcOpticalFlowFarneback(b,a,None,0.5,4,25,3,7,1.5,0)
    ys,xs=np.mgrid[0:240*UP,0:320*UP].astype(np.float32)
    w=cv2.remap(prev,xs+fl[...,0],ys+fl[...,1],cv2.INTER_LINEAR); w=((w>127)*255).astype(np.uint8)
    return band_cut(load(i),w,5,5,2)
def run():
    ks=sorted(KEYS); M={k:key(k) for k in ks}
    for i in range(FA,F1+1):
        if i in M: continue
    # chains outward from each key to the midpoints
    bounds=[FA,69,89,111,F1+1]   # 54 carries forward to 68: the backward carry from 76 loses his head at 66-67
    for j,k in enumerate(ks):
        p=M[k]
        for i in range(k+1,bounds[j+1]): p=carry(i-1,p,i); M[i]=p
        p=M[k]
        for i in range(k-1,bounds[j]-1,-1): p=carry(i+1,p,i); M[i]=p
    for i in range(FA,F1+1):
        m=M[i]; cv2.imwrite(os.path.join(OUT,'m%04d.png'%i),m)
        g=cv2.cvtColor(up(load(i)),cv2.COLOR_BGR2GRAY)
        ys,xs=np.mgrid[0:240*UP,0:320*UP]
        dark=(m>0)&(g<60)&(ys>125*UP)&(ys<190*UP)
        cx=xs[dark].mean() if dark.sum()>50 else xs[m>0].mean()
        zone=(xs>=cx+22*UP)&(ys>85*UP)&(ys<146*UP)
        if i>=84:   # the wedge of shadowed wall between arm and trunk is darker than skin: take it out of the matte
            wedge=zone&(m>0)&(cv2.GaussianBlur(g,(0,0),1.5)<138)
            m=m.copy(); m[wedge]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
            cv2.imwrite(os.path.join(OUT,'m%04d.png'%i),m)
        h=((m>0)&zone).astype(np.uint8)*255
        cv2.imwrite(os.path.join(OUT,'h%04d.png'%i),h)
def sheet():
    t=[]
    for i in list(range(FA,126,5))[:18]:
        im=up(load(i)); m=cv2.imread(os.path.join(OUT,'m%04d.png'%i),0); h=cv2.imread(os.path.join(OUT,'h%04d.png'%i),0)
        o=im.copy(); o[m<128]=(o[m<128]*0.2+np.array([180,60,200])*0.8).astype(np.uint8); o[h>127,1]=255
        o=o[120:,300:]; cv2.putText(o,str(i),(8,30),0,1,(0,255,255),2); t.append(cv2.resize(o,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA))
    while len(t)%6: t.append(np.zeros_like(t[0]))
    cv2.imwrite(os.path.join(SRC,'mattesheet.jpg'),np.vstack([np.hstack(t[k:k+6]) for k in range(0,len(t),6)]))
if __name__=='__main__':
    run(); sheet()
