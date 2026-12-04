#!/usr/bin/env python3
"""S198 measurement: cup-1 and cup-2 foot centres in bench/wheel-stabilised source px.
Run only after predictions.json is frozen. Writes ../state/measure_raw.json."""
import cv2,numpy as np,json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(H,'../../../sources/put-back/frames-src')
F=[cv2.imread(f'{SRC}/{i+1:04d}.png',0) for i in range(490)]
REF=236
tpl=F[REF][85:135,2:50].astype(np.float32)
def sub(r,loc):
    x,y=loc; dx=dy=0.0
    if 0<x<r.shape[1]-1:
        a,b,c=r[y,x-1],r[y,x],r[y,x+1]; dx=0.5*(a-c)/(a-2*b+c+1e-9)
    if 0<y<r.shape[0]-1:
        a,b,c=r[y-1,x],r[y,x],r[y+1,x]; dy=0.5*(a-c)/(a-2*b+c+1e-9)
    return x+dx,y+dy
def bench(f):
    r=cv2.matchTemplate(F[f][70:150,0:70].astype(np.float32),tpl,cv2.TM_CCOEFF_NORMED)
    _,mx,_,loc=cv2.minMaxLoc(r); x,y=sub(r,loc); return float(x-2),float(y-15),float(mx)
def foot(f):
    """foot centre: sub-pixel left/right edges of the stem in the lowest 3 bright rows, and its bottom edge."""
    g=cv2.GaussianBlur(F[f],(0,0),0.7).astype(np.float32)
    roi=g[110:180,70:150]
    cupv=np.percentile(roi,97); bg=np.percentile(roi,30); t=(cupv+bg)/2
    m=(roi>t).astype(np.uint8)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    k=1+np.argmax(st[1:,4]); m=(lab==k)
    ys=np.where(m.any(1))[0]; yb=ys.max()
    # stem rows: rows within 4 of bottom
    xs=[]
    for y in range(yb-3,yb):
        row=roi[y]; cols=np.where(m[y])[0]; l,r=cols.min(),cols.max()
        # subpixel crossing of t
        le=l-(row[l]-t)/(row[l]-row[l-1]+1e-9); re=r+(row[r]-t)/(row[r]-row[r+1]+1e-9)
        xs.append(((le+re)/2,re-le))
    cx=np.mean([a for a,_ in xs]); w=np.mean([b for _,b in xs])
    col=roi[:,int(round(cx))]; ybs=yb+(col[yb]-t)/(col[yb]-col[yb+1]+1e-9)
    return float(70+cx),float(110+ybs),float(w)
out={'ref_frame':REF,'frames':{}}
for name,rng in (('cup1',range(60,240,2)),('cup2',range(352,490,2))):
    rows=[]
    for f in rng:
        bx,by,sc=bench(f); fx,fy,w=foot(f)
        rows.append(dict(f=f,bench=[bx,by],score=sc,foot_raw=[fx,fy],foot=[fx-bx,fy-by],w=w))
    out['frames'][name]=rows
    a=np.array([r['foot'] for r in rows]); b=np.array([r['bench'] for r in rows]); ws=np.array([r['w'] for r in rows])
    print(name,len(rows),'median',np.median(a,0).round(2),'std',a.std(0).round(2),'MAD',np.median(np.abs(a-np.median(a,0)),0).round(2),'bench std',b.std(0).round(2),'min score',min(r['score'] for r in rows),'stem w',np.median(ws).round(2))
    for r in rows[::9]: print('  ',r['f'],np.round(r['foot'],2),np.round(r['bench'],2),round(r['w'],1))
os.makedirs(os.path.join(H,'../state'),exist_ok=True)
json.dump(out,open(os.path.join(H,'../state/measure_raw.json'),'w'))
