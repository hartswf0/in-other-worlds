import os, cv2, json, hashlib, numpy as np, time
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD=os.path.dirname(os.path.dirname(CELL))
SRC=os.path.join(CARD,'sources','cover')
CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'
STOCK=os.path.join(SRC,'loc','02577u.tif')   # Library master scan, 4230x3348
BED_CLIP='/home/user/hartswf0/cineosis-lab/lab/clips/'+[f for f in os.listdir('/home/user/hartswf0/cineosis-lab/lab/clips') if f.startswith('acefc60e')][0]
STOCK_Y=(3160,3288); STOCK_X0=2300   # plain bottom margin of the sheet, below the watermark frame, above the white backing (rows checked by median luminance)
PAPER=(249,241,230); BLACK=(29,22,7); OCHRE=(188,136,46)
THRESH=88          # grey level: pool is darker than this (after 5x5 Gaussian)
STREAM_X=(120,200)   # source columns in which the stream falls
HL=74             # grey level above which a pixel in the stream columns over the pool is the stream's lit surface, not lacquer
OPEN_W=33          # horizontal opening width (source px) that severs the falling stream from the pool
def src_path(k): return os.path.join(SRC,'src',f'{k+1:04d}.png')
def gray(k): return cv2.imread(src_path(k),0)
def sha(b): return hashlib.sha256(b).hexdigest()
def sha_file(p): return sha(open(p,'rb').read())
def sha_arr(a): return sha(np.ascontiguousarray(a).tobytes())
EVENTS=os.path.join(CELL,'build','events.jsonl')
def log(activity, used, generated, **params):
    """tool event, written by the code that did the work at the moment it did it"""
    with open(EVENTS,'a') as f:
        f.write(json.dumps(dict(t=round(time.time(),3),activity=activity,agent='python3/cv2 '+cv2.__version__,used=used,generated=generated,params=params))+'\n')
SHADOW_T=60         # stricter level inside the beaker's own cast shadow, which is on the disc before any lacquer is
_sz=None
def shadow_zone():
    global _sz
    if _sz is None:
        g=cv2.GaussianBlur(gray(8),(5,5),0)
        z=((g<125)).astype(np.uint8); z[:140]=0
        _sz=cv2.dilate(z,np.ones((9,9),np.uint8)).astype(bool)
    return _sz
def pool_matte(k, thresh=THRESH, open_w=OPEN_W):
    """sample stage: dark-pool matte of source frame k (0-based). threshold -> hole fill -> sever the stream -> regrow inside the threshold"""
    g=cv2.GaussianBlur(gray(k),(5,5),0)
    m=(g<np.where(shadow_zone(),min(thresh,SHADOW_T),thresh)).astype(np.uint8)
    m[:, :6]=0; m[:, -6:]=0            # the print's black side borders
    ff=m.copy(); ff=cv2.copyMakeBorder(ff,1,1,1,1,cv2.BORDER_CONSTANT,value=0)
    cv2.floodFill(ff,None,(0,0),2); m=((ff[1:-1,1:-1]!=2)).astype(np.uint8)      # fill specular holes
    o=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((1,open_w),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(o,8)
    best=None
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if y<=1 or y+h>=238 or a<150: continue      # beaker / vignette corners
        if best is None or a>st[best][4]: best=i
    if best is None: return np.zeros_like(m)
    core=(lab==best).astype(np.uint8)
    allowed=m.copy()
    ys,xs=np.nonzero(core)
    for x in range(STREAM_X[0],STREAM_X[1]):          # the falling stream: dark, but above the pool
        col=np.nonzero(core[:,x])[0]
        top=col.min() if len(col) else ys.min()
        allowed[:top,x]=0
    allowed[:ys.min(),:]=0
    cur=core
    while True:                                       # geodesic regrowth inside the thresholded set
        nxt=cv2.dilate(cur,np.ones((3,3),np.uint8))&allowed|cur
        if (nxt==cur).all(): break
        cur=nxt
    cs,_=cv2.findContours(cur,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    out=np.zeros_like(m); cv2.drawContours(out,[max(cs,key=cv2.contourArea)],-1,1,-1)
    return out
