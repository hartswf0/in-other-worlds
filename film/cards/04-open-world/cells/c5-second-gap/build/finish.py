"""Contact sheet, reusable layers, ledger. Run after render.py and prove.py."""
import cv2,numpy as np,json,os
from common import *
import wall as W, ring as R
tmp=os.path.join(SRC,'frames-film'); L=os.path.join(CELL,'layers'); os.makedirs(L,exist_ok=True)
run=json.load(open(os.path.join(CELL,'records','run_film.json'))); C=run['constants']; NF=len(run['frames'])
ids=list(range(0,103,6))+[110,150]+list(range(C['plan_first'],C['walk_first'],7))+list(range(C['walk_first'],C['walk_first']+C['n_walk'],6))+[NF-20,NF-1]
t=[cv2.resize(cv2.imread(os.path.join(tmp,'%04d.png'%i)),(240,240),interpolation=cv2.INTER_AREA) for i in ids]
while len(t)%8: t.append(np.full_like(t[0],255))
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack(t[k:k+8]) for k in range(0,len(t),8)]),[cv2.IMWRITE_JPEG_QUALITY,82])
# boy cut-outs (source resolution x3, RGBA, not mirrored), every 8th source frame
for f in range(150,253,8):
    img=cv2.resize(cv2.imread(src(f)),(960,720),interpolation=cv2.INTER_CUBIC); m=cv2.imread(os.path.join(SRC,'matte','m%04d.png'%f),0)
    ys,xs=np.where(m>0); cv2.imwrite(os.path.join(L,'boy2_f%04d.png'%f),np.dstack([img,m])[ys.min():ys.max()+1,xs.min():xs.max()+1])
# ring pieces at 4.4 px per card px (RGBA, green paper)
m=R.pieces(4.4); tex=cv2.resize(W.wall_rgba(1.0)[70:860,60:850,:3],(960,960),interpolation=cv2.INTER_CUBIC)
for k,a in m.items(): cv2.imwrite(os.path.join(L,'ring_%s.png'%k),(np.dstack([tex[...,::-1],a])*255).astype(np.uint8))
cv2.imwrite(os.path.join(L,'ring_two_gaps_empty.png'),cv2.imread(os.path.join(tmp,'%04d.png'%(NF-1))))
json.dump({'boy2_f*.png':'the boy, second push, Let Yourself Go (1940) clip 46874a7c, source frames as named, 3x source px, RGBA, not mirrored, with the r1 hand rules and hand-traced arm (matte.py)',
 'walker/w00-w27.png':'the man from above WITH his cast shadow (man%02d.png = the man alone, 8-bit matte, same geometry); only 00-23 are used;, Third Avenue El clip 14c8b94b f0-23, turned a quarter turn, RGBA; anchors and measured walk speed in walker/anchors.json',
 'ring_upper|lower|left|right.png':'the card ring as four pieces from build/ring.py at 4.4 px per card px, RGBA, HANDMADE','ring_two_gaps_empty.png':'last frame of the cell'},open(os.path.join(L,'README.json'),'w'),indent=1)
