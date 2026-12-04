"""B11 tracking engineer. Track the REAL sliding wall panel in Let Yourself Go (1940), frames 0-125.
Two independent measurements, both in a band of rows above the boy's head (he is never in it):
  A. 1-D registration of the panel's own wood grain between consecutive frames (sub-pixel, parabola on the correlation peak)
  B. the bright trailing edge of the panel (a ridge), located per frame once it is in frame
A gives the displacement stream; B is the check and gives the absolute position of the edge his hands hold.
Writes streams/push1.json."""
import cv2,numpy as np,json,os,sys
from common import *
y0,y1=BAND
P=[]
for i in range(F0,F1+1):
    g=cv2.imread(src(i),0).astype(np.float32); P.append(g[y0:y1].mean(0))
P=np.array(P)
def hp(p): return p-cv2.GaussianBlur(p[None],(0,0),6)[0]
# B: trailing edge ridge (brightest narrow column right of the boy's head band), sub-pixel centroid
edgeB={}
prev=None
for f in range(60,F1+1):
    p=P[f]; h=hp(p)
    lo,hi=(200,318) if prev is None else (max(0,int(prev)-8),min(318,int(prev)+5))
    x=lo+int(np.argmax(h[lo:hi+1]))
    if h[x]>12 and p[x]>150:
        w=np.clip(h[x-2:x+3],0,None); xs=np.arange(x-2,x+3); edgeB[f]=float((w*xs).sum()/w.sum()); prev=edgeB[f]
# A: grain registration. window = panel interior, following the accumulated shift
def shift(a,b,lo,hi,rng=6):
    best=[]
    for s in range(-rng,rng+1):
        aa=a[lo:hi]; bb=b[lo+s:hi+s]
        if lo+s<0 or hi+s>len(b): best.append(-1); continue
        aa=aa-aa.mean(); bb=bb-bb.mean(); best.append(float((aa*bb).sum()/(np.linalg.norm(aa)*np.linalg.norm(bb)+1e-6)))
    k=int(np.argmax(best)); s=k-rng
    if 0<k<2*rng:
        a0,b0,c0=best[k-1],best[k],best[k+1]; den=a0-2*b0+c0
        if abs(den)>1e-9: s+=0.5*(a0-c0)/den
    return s,best[k]
LEAD0=237.0   # leading (left) edge of the panel at rest, read from the x-t slice of the band
d=np.zeros(F1+1); conf=np.ones(F1+1)
for f in range(1,F1+1):
    lead=LEAD0+d[f-1]; lo=int(lead+6); hi=int(min(312,lead+100))
    s,c=shift(hp(P[f-1]),hp(P[f]),lo,hi); d[f]=d[f-1]+s; conf[f]=c
d[np.abs(d)<0.0]=0
# rest noise: before the panel moves (f0-48) the registration should read ~0
rest=d[:49]; 
# join: after the edge is in frame use B directly (it is where his hands are); A before that
fs=sorted(edgeB); xB=np.array([edgeB[f] for f in fs]); dA=np.array([d[f] for f in fs])
off=np.median(xB-dA)   # trailing edge at rest, in source px (may be off-frame)
resid=xB-(dA+off)
edge=np.array([edgeB[f] if f in edgeB else off+d[f] for f in range(F1+1)])
# before the edge enters the frame (f<fs[0]) the grain registration A carries it, rescaled so that it meets B exactly
# at the first B frame (A drifts by a few px over the off-frame part: see check). The rest position is therefore an
# extrapolation (evidence: measured for f>=fs[0], extrapolated before).
f_in=fs[0]; d0=float(np.median(d[30:50])); dz=d-d0
start=max(f for f in range(f_in) if abs(dz[f])<0.7)+1; dz[:start]=0
g=(edgeB[f_in]-off)/dz[f_in]
# REPAIR r1. After the edge has entered the frame, frames on which B finds no ridge (the source is a 24 fps film
# telecined to 29.97: these are the blended fields, two in every five) are filled by LINEAR INTERPOLATION between the
# neighbouring B values, never by the rescaled A (r0 did that and the panel jumped back 4-16 px: a bug).
# Those frames are marked 'interp' in the stream and are model invention, not measurement.
edge=np.zeros(F1+1); how=['']*(F1+1)
fsB=np.array(fs,float); xBv=np.array([edgeB[f] for f in fs])
for f in range(F1+1):
    if f in edgeB: edge[f]=edgeB[f]; how[f]='B'
    elif f>f_in: edge[f]=float(np.interp(f,fsB,xBv)); how[f]='interp'
    elif f<start: edge[f]=off; how[f]='rest'
    else: edge[f]=off+g*dz[f]; how[f]='A_rescaled'
INTERP=[f for f in range(F1+1) if how[f]=='interp']; AFR=[f for f in range(F1+1) if how[f]=='A_rescaled']
out={'id':'push1','what':'per-frame horizontal position of the real sliding panel, Let Yourself Go (1940) clip 46874a7c',
 'source_clip':BOY.split('/')[-1],'source_fps':29.97,'band_rows':list(BAND),
 'method':{'A':'1-D grain registration in band (sub-pixel)','B':'trailing bright edge ridge centroid in band',
   'join':'how=B: edge measured directly. how=interp: no ridge found (telecine blend), linear interpolation between neighbouring B frames (INVENTED, not measured). how=A_rescaled: before the edge enters the frame (f<%d) rest_edge+g*A with g=%.3f chosen so that A meets B at the first B frame (measured displacement, authored scale). how=rest: before first motion.'%(f_in,g)},
 'interpolated_frames':INTERP,'A_rescaled_frames':AFR,'g':float(g),
 'rest_edge_src_px':float(off),'track_stop_travel_src_px':float((off-edge).max()),'first_moving_frame':start,
 'check':{'frames_with_B':[fs[0],fs[-1]],'n_B':len(fs),'A_minus_B_px_unscaled':{'median_abs':float(np.median(np.abs(resid))),'max_abs':float(np.abs(resid).max())},
          'rest_noise_px_f0_48':{'max_abs':float(np.abs(rest).max())}},
 'frames':[{'i':f-F0,'src_frame':f,'edge_src_px':round(float(edge[f]),3),'travel_src_px':round(float(off-edge[f]),3),'how':how[f],
            'A_d':round(float(d[f]),3),'A_conf':round(float(conf[f]),3),'B_edge':(round(edgeB[f],3) if f in edgeB else None)} for f in range(F0,F1+1)]}
os.makedirs(os.path.join(CELL,'streams'),exist_ok=True)
json.dump(out,open(os.path.join(CELL,'streams','push1.json'),'w'),indent=0)
print('rest edge',off,'start',start,'check',out['check'])
print([ (f, round(float(off-edge[f]),1)) for f in range(40,126,5)])
print('interp',INTERP,'A',AFR[:2],AFR[-2:]); tv=off-edge; print('max backward step before stop',float((tv[:-1]-tv[1:])[:112].max()))
