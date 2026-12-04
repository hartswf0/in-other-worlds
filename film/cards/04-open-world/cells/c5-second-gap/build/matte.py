"""B29 GrabCut / B31 matte for the boy, source frames 150-252 of Let Yourself Go (1940). SAM 2 is not installed: cv2 only.
Method is cell c3's (cells/c3-slide/build/matte.py), with new keys: five key frames (152, 176, 200, 224, 246) traced by hand
as polygons read off gridded 6x enlargements (sources/c5-second-gap/key*.jpg); each key refined with cv2.grabCut in a narrow
band round the traced line; every other frame takes the matte of its neighbour toward the nearest key, carried by dense
optical flow, and is cut again with cv2.grabCut in a band. Below the knickers the carried line is kept (grey socks on a grey floor).
A first, fully automatic attempt (plate difference + seeded GrabCut) was looked at and rejected: arms and legs were lost
and pieces of pole and wall were attached (sources/c5-second-gap/mattesheet_auto_rejected.jpg).
Mattes: sources/c5-second-gap/matte/m%04d.png (8-bit, 3x)."""
import cv2,numpy as np,os,sys
from common import *
UP=3; FA,FB=150,252
OUT=os.path.join(SRC,'matte'); os.makedirs(OUT,exist_ok=True)
KEYS={
160:[(155,62),(162,58),(172,58),(177,63),(178,72),(176,80),(172,84),(174,88),(184,89),(190,92),(196,98),(198,106),(201,109),(207,110),(208,117),(202,120),(198,119),(197,128),(198,136),(201,145),(203,165),(204,185),(203,198),(198,203),(199,220),(200,238),(188,238),(187,222),(185,208),(182,206),(181,220),(180,238),(166,238),(167,222),(166,210),(161,205),(159,185),(160,160),(161,142),(157,140),(155,132),(156,122),(155,112),(157,104),(162,97),(166,92),(165,87),(160,84),(155,78),(153,70)],
167:[(158,62),(165,57),(175,57),(180,62),(181,72),(179,80),(174,85),(176,88),(185,90),(190,93),(193,88),(196,82),(203,83),(205,92),(203,100),(207,108),(206,118),(199,120),(196,126),(196,136),(197,150),(198,170),(198,190),(196,200),(190,205),(191,220),(192,238),(180,238),(179,222),(177,208),(174,207),(174,222),(175,238),(162,238),(162,222),(161,208),(159,200),(159,180),(160,160),(161,142),(160,137),(150,137),(139,135),(138,129),(150,127),(158,126),(155,120),(154,112),(157,104),(162,98),(166,93),(166,88),(161,84),(157,76),(156,68)],
152:[(167,60),(176,62),(180,68),(180,78),(178,84),(181,88),(190,91),(200,93),(207,99),(210,106),(214,109),(220,111),(221,118),(214,121),(208,119),(205,125),(205,136),(209,140),(213,155),(217,175),(219,192),(216,201),(210,204),(211,220),(212,238),(200,238),(199,220),(198,203),(193,196),(190,180),(187,196),(184,207),(182,220),(183,238),(170,238),(171,220),(169,208),(165,200),(164,180),(167,160),(170,145),(171,138),(163,137),(159,130),(158,120),(155,112),(156,103),(160,96),(166,91),(163,84),(158,78),(156,70),(160,63)],
176:[(170,56),(180,57),(186,62),(187,70),(184,77),(185,85),(190,89),(196,93),(199,97),(210,88),(217,85),(218,94),(210,99),(203,106),(202,118),(197,120),(192,124),(191,133),(194,140),(196,160),(197,180),(196,192),(192,198),(193,210),(195,222),(186,222),(184,208),(182,208),(182,225),(183,240),(168,240),(168,225),(167,208),(161,205),(160,185),(160,160),(161,140),(162,135),(162,125),(153,130),(140,131),(125,132),(114,131),(113,123),(124,121),(140,123),(152,121),(153,113),(155,103),(158,97),(165,92),(168,87),(168,78),(164,72),(164,62)],
200:[(158,57),(166,57),(171,62),(171,72),(169,80),(172,86),(180,89),(185,93),(188,101),(192,113),(194,124),(191,133),(187,134),(190,148),(194,165),(198,188),(198,198),(190,199),(191,215),(193,238),(181,238),(181,215),(180,196),(172,180),(170,178),(163,195),(159,205),(159,220),(160,238),(147,238),(147,220),(145,203),(143,192),(148,165),(150,140),(152,132),(152,119),(138,121),(120,126),(100,129),(93,128),(92,121),(101,120),(120,117),(136,110),(140,100),(146,94),(154,90),(155,84),(150,82),(149,72),(151,63)],
224:[(100,61),(108,61),(114,66),(115,76),(112,84),(114,89),(122,89),(128,94),(131,101),(132,112),(133,123),(137,134),(141,145),(142,160),(139,178),(142,195),(146,205),(144,215),(146,240),(134,240),(133,220),(132,212),(127,210),(127,225),(128,238),(114,238),(114,220),(114,201),(108,192),(112,175),(112,153),(110,146),(100,146),(97,138),(85,139),(73,137),(71,127),(80,123),(88,124),(94,118),(95,108),(98,98),(102,93),(100,88),(95,86),(94,76),(95,66)],
246:[(62,58),(72,57),(79,61),(80,70),(78,78),(80,84),(84,87),(92,93),(93,112),(94,128),(97,133),(100,142),(99,162),(98,188),(101,195),(108,208),(118,220),(122,228),(113,234),(104,228),(100,238),(88,238),(84,224),(84,205),(80,203),(75,195),(72,162),(72,142),(73,135),(68,134),(60,135),(52,134),(51,124),(56,119),(61,118),(61,97),(66,90),(68,86),(62,86),(59,78),(58,66)],
}
def load(i): return cv2.imread(src(i))
def up(img): return cv2.resize(img,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC)
def band_cut(img,m3,inner,outer,it=2):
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
    full[198*UP:]=m3[198*UP:]; return full
def key(i):
    m=np.zeros((240*UP,320*UP),np.uint8); cv2.fillPoly(m,[(np.array(KEYS[i],np.float32)*UP).astype(np.int32)],255)
    return band_cut(load(i),m,7,7,3)
def carry(prev_i,prev,i):
    a=cv2.cvtColor(up(load(prev_i)),cv2.COLOR_BGR2GRAY); b=cv2.cvtColor(up(load(i)),cv2.COLOR_BGR2GRAY)
    fl=cv2.calcOpticalFlowFarneback(b,a,None,0.5,4,25,3,7,1.5,0)
    ys,xs=np.mgrid[0:240*UP,0:320*UP].astype(np.float32)
    w=cv2.remap(prev,xs+fl[...,0],ys+fl[...,1],cv2.INTER_LINEAR); w=((w>127)*255).astype(np.uint8)
    return band_cut(load(i),w,5,5,2)
def handrules(i,m):
    """REPAIR r1 (critic: slabs of the photographed room rode with him). Hand-stated rules about THIS boy in THESE frames, in source px,
    replacing the flatness rule that render.py used: (1) rows 150-198 are his knickers, which are black: nothing lighter is his there;
    (2) from f172 both arms are forward (left), so above the knickers nothing of his lies more than 6 px behind (right of) the knickers' back line;
    (3) from f212 he leans his face to the pole: in the head rows nothing of his lies more than 7 px in front of his hair."""
    g=cv2.cvtColor(up(load(i)),cv2.COLOR_BGR2GRAY); m=m.copy(); U=UP
    dark=cv2.dilate(((g<72)&(m>0)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*2*U+1,2*2*U+1)))
    r=slice(150*U,198*U); m[r][dark[r]==0]=0
    if i>=172:
        # his back line: in rows 150-158 the run of black knickers that holds the matte's dark centroid; median of its right end
        dk=(g<72)&(m>0); xs_=np.where(dk[150*U:166*U])[1]; ends=[]
        if len(xs_):
            cx=int(np.median(xs_))
            for y in range(150*U,158*U):
                x=cx
                while x<320*U-1 and g[y,x]<80: x+=1
                ends.append(x)
            back=int(np.median(ends))
            m[86*U:150*U,back+(2*U if i>=190 else 6*U):]=0
            if i>=190:
                m[150*U:200*U,back+8*U:]=0; m[200*U:,back+22*U:]=0
                # (2b) his back above the knickers is striped jersey: trim each row from the right while no dark stripe lies within 3 source rows
                gs=cv2.cvtColor(load(i),cv2.COLOR_BGR2GRAY); vmin=cv2.erode(gs,np.ones((7,1),np.uint8))
                for y in range(92,150):
                    xs=np.where(m[y*U]>0)[0]
                    if not len(xs): continue
                    x=xs.max()//U
                    while x>xs.min()//U and vmin[y,x]>100: x-=1
                    m[y*U:(y+1)*U,(x+2)*U:]=0
    if i>=212:
        top=np.where((m>0).any(1))[0].min(); cols=np.where(((g<80)&(m>0))[top:top+16*U].any(0))[0]
        if len(cols): m[:96*U,:max(cols.min()-7*U,0)]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n,lab,st,_=cv2.connectedComponentsWithStats((m>0).astype(np.uint8),8)
    for c in range(1,n):
        if st[c,4]<1500: m[lab==c]=0
    return m
# REPAIR r1: the carried matte lost his forward arm on f185-193 and his fist on f212-219 (seen on 6x enlargements). Traced by hand:
ARM={185:[(110,117),(125,116),(140,110),(150,103),(158,97),(163,102),(163,112),(155,113),(148,118),(135,121),(120,124),(110,124)],
     189:[(110,118),(125,117),(140,112),(152,104),(157,100),(162,104),(163,113),(152,116),(140,121),(125,124),(113,125),(110,124)],
     193:[(101,118),(115,117),(130,113),(145,106),(153,101),(160,108),(160,116),(150,117),(135,122),(120,124),(102,125),(101,122)]}
FIST215=[(75,118),(92,119),(92,126),(75,126)]
def handarm(i,m):
    import json
    poly=None
    if 185<=i<=193:
        a,b=(185,189) if i<=189 else (189,193); w=(i-a)/4.0; poly=(1-w)*np.array(ARM[a],np.float32)+w*np.array(ARM[b],np.float32)
    elif 212<=i<=219:
        S=json.load(open(os.path.join(CELL,'streams','push2.json'))); L={f['src_frame']:f['lead_src_px'] for f in S['frames']}
        poly=np.array(FIST215,np.float32)+np.array([L[i]-L[215],0],np.float32)     # the fist stays on the pole it holds
    if poly is not None:
        m=m.copy(); cv2.fillPoly(m,[(poly*UP).astype(np.int32)],255)
    return m
def run():
    ks=sorted(KEYS); M={k:key(k) for k in ks}
    bounds=[FA,156,164,172,188,212,235,FB+1]
    for j,k in enumerate(ks):
        p=M[k]
        for i in range(k+1,bounds[j+1]): p=carry(i-1,p,i); M[i]=p
        p=M[k]
        for i in range(k-1,bounds[j]-1,-1): p=carry(i+1,p,i); M[i]=p
    for i in range(FA,FB+1): cv2.imwrite(os.path.join(OUT,'m%04d.png'%i),handarm(i,handrules(i,M[i])))
def sheet():
    t=[]
    for i in range(FA,FB+1,3):
        im=up(load(i)); m=cv2.imread(os.path.join(OUT,'m%04d.png'%i),0)
        o=im.copy(); o[m<128]=(o[m<128]*0.25+np.array([180,60,200])*0.75).astype(np.uint8)
        ys_,xs_=np.where(m>0); xa=int(np.clip(xs_.mean()-200,0,560)); o=o[130:,xa:xa+400]; cv2.putText(o,str(i),(8,30),0,1,(0,255,255),2); t.append(cv2.resize(o,None,fx=0.6,fy=0.6,interpolation=cv2.INTER_AREA))
    while len(t)%9: t.append(np.zeros_like(t[0]))
    cv2.imwrite(os.path.join(SRC,'mattesheet.jpg'),np.vstack([np.hstack(t[k:k+9]) for k in range(0,len(t),9)]))
if __name__=='__main__':
    run(); sheet()
