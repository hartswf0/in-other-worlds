import cv2,numpy as np,os,json
H=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.join(H,'..'); SRCD=os.path.join(H,'../../../sources/put-back')
PAPER=(249,241,230); BLACK=(29,22,7)
REF=236
def load_raw():
    return [cv2.imread(f'{SRCD}/frames-src/{i+1:04d}.png',0) for i in range(490)]
def bench_offsets(F):
    """sub-pixel offset of the fixed bench (tray) against frame REF; frames where the tray is hidden take the nearest good value."""
    tpl=F[REF][85:135,2:50].astype(np.float32); off=np.full((490,2),np.nan); sc=np.zeros(490)
    for f in range(490):
        r=cv2.matchTemplate(F[f][70:150,0:70].astype(np.float32),tpl,cv2.TM_CCOEFF_NORMED)
        _,mx,_,(x,y)=cv2.minMaxLoc(r); dx=dy=0.
        if 0<x<r.shape[1]-1: a,b,c=r[y,x-1],r[y,x],r[y,x+1]; dx=0.5*(a-c)/(a-2*b+c+1e-9)
        if 0<y<r.shape[0]-1: a,b,c=r[y-1,x],r[y,x],r[y+1,x]; dy=0.5*(a-c)/(a-2*b+c+1e-9)
        sc[f]=mx
        if mx>0.93 and abs(x+dx-2)<3 and abs(y+dy-15)<3: off[f]=(x+dx-2,y+dy-15)
    good=np.where(~np.isnan(off[:,0]))[0]
    for f in range(490):
        if np.isnan(off[f,0]): off[f]=off[good[np.argmin(np.abs(good-f))]]
    return off,sc
def stabilise(F,off):
    S=[]
    for f in range(490):
        M=np.float32([[1,0,-off[f,0]],[0,1,-off[f,1]]])
        S.append(cv2.warpAffine(F[f],M,(320,240),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
    return S
