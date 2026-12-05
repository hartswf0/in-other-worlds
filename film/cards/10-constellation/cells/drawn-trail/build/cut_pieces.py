"""Scissor-cut (straight rectangle) pieces: each world's own hold on the line, from one frame of its clip, at source resolution,
untinted. RGBA. r1: larger, nameable pieces (critic repair), sized near the card's disc ratio 23.5 : 13.8 : 9.5 : 6.6."""
import cv2, numpy as np, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.join(CELL,'..','..','sources','drawn-trail'); OUT=os.path.join(CELL,'layers','pieces'); os.makedirs(OUT,exist_ok=True)
P=[ # rect = x0,y0,x1,y1 in source px; world_len = width on the card in card px
 dict(name='men_row',world='W1',clip='a1ae303e-48f4-5f26-b72f-95387e00539a',dir='fire',frame=89,fps=29.97,clip_start=547.314,rect=(60,88,300,216),world_len=90.0,
      shows='the row of crouched men in helmets, bodies and legs braced in a line on grass (they are firing pistols; the nearest pistol hand is inside the cut)'),
 dict(name='cop_halt',world='W4',clip='814e3e9c-8cee-567f-a8b8-63531e36fd1b',dir='cop',frame=9,fps=24.0,clip_start=126.542,rect=(640,170,1340,560),world_len=52.0,
      shows='the policeman, head and shoulders, with his flat palm raised to halt'),
 dict(name='child_door',world='W3',clip='cd47717f-5187-5c9f-a94b-4336c872ccf6',dir='child',frame=29,fps=29.97,clip_start=90.324,rect=(118,14,254,118),world_len=26.0,
      shows="the toddler's head and the palm pressed flat on the door"),
]
meta=[]
for p in P:
    im=cv2.imread(os.path.join(SRC,p['dir'],f"f_{p['frame']+1:04d}.png")); x0,y0,x1,y1=p['rect']
    strip=im[y0:y1,x0:x1]; H,W=strip.shape[:2]
    a=np.full((H,W),255,np.uint8); a[0,:]=a[-1,:]=128; a[:,0]=a[:,-1]=128
    cv2.imwrite(os.path.join(OUT,p['name']+'.png'),np.dstack([strip,a]))
    m={k:p[k] for k in ('name','world','clip','frame','fps','rect','world_len','shows')}
    m['source_time_s']=round(p['clip_start']+p['frame']/p['fps'],3); m['size']=[W,H]; m['world_h']=round(p['world_len']*H/W,2); meta.append(m)
json.dump(meta,open(os.path.join(OUT,'pieces.json'),'w'),indent=1)
for old in ('men_line','kerb','door_edge'):
    q=os.path.join(OUT,old+'.png')
    if os.path.exists(q): os.remove(q)
big=[cv2.resize(cv2.imread(os.path.join(OUT,m['name']+'.png')),(900,int(900*m['size'][1]/m['size'][0])),interpolation=cv2.INTER_CUBIC) for m in meta]
cv2.imwrite(os.path.join(SRC,'pieces_check.jpg'),np.vstack(big))
print(meta)
