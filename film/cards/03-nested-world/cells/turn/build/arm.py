"""Repair r1 of the arm. The source frame's bottom edge cuts the forearm on the low poses and the camera pushes in, so a forearm cut from
the footage changes length from pose to pose (critic, r0). Here: (1) FIST: from each grabCut cut-out (cut_hand.py) keep only what lies within
RC px of the fist centre, drop the dark shadow pixels grabCut let in, keep the largest piece. (2) SLEEVE: one handmade cut-paper sleeve shape,
filled with archive film of the same woman's striped blouse (clip frame 1), long enough to run off the frame on every pose.
Writes layers/fist_XX.png, layers/sleeve.png, layers/arm_track.json."""
import cv2, numpy as np, json, os, hashlib, math
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); SRC=os.path.join(CELL,'..','..','sources','turn'); LAY=f'{CELL}/layers'
TR=json.load(open(f'{LAY}/hand_track.json')); UP=TR['upscale']; RC=96.0; NEAR=70.0; DARK=95
out=[]
for fr in TR['frames']:
    f=fr['src_frame']; im=cv2.imread(f'{SRC}/handcut/hand_{f:02d}.png',cv2.IMREAD_UNCHANGED); h,w=im.shape[:2]
    X,Y=np.meshgrid(np.arange(w),np.arange(h)); a=im[:,:,3]>127; g=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2GRAY)
    a&=g>=DARK; a=cv2.morphologyEx(a.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0
    gx,gy=fr['grip_in_cutout']; near=a&(np.hypot(X-gx,Y-gy)<NEAR)
    if near.sum()<50: near=a
    fx,fy=float(X[near].mean()),float(Y[near].mean())
    m=(a&(np.hypot(X-fx,Y-fy)<=RC)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1: m=(lab==1+int(np.argmax(st[1:,4]))).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    ys,xs=np.nonzero(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2); al=np.clip((al-0.5)*5+0.5,0,1)*(im[:,:,3]/255.0>0.3)
    rgba=np.dstack([im[:,:,:3],(al*255).astype(np.uint8)])[y0:y1,x0:x1]
    p=f'{LAY}/fist_{f:02d}.png'; cv2.imwrite(p,rgba)
    hx,hy=fr['hub_in_cutout']
    out.append(dict(src_frame=f,file=f'layers/fist_{f:02d}.png',size=[int(x1-x0),int(y1-y0)],fist=[round(fx-x0,2),round(fy-y0,2)],grip=[round(gx-x0,2),round(gy-y0,2)],
        hub=[round(hx-x0,2),round(hy-y0,2)],crank_angle_unwrapped=fr['crank_angle_unwrapped'],area=int(m.sum()),sha256=hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]))
# sleeve: blouse texture from clip frame 1 (x 2..58, y 118..236), printed down with the same tone curve, inside a handmade tapered shape
raw=cv2.imread(f'{SRC}/raw/f0002.png'); patch=raw[118:236,2:58]
patch=cv2.rotate(patch,cv2.ROTATE_90_CLOCKWISE)                      # stripes run across the sleeve
Ls,Ws=1100,190; reps=int(math.ceil(Ls/(patch.shape[1]*UP)))
strip=np.hstack([patch if k%2==0 else patch[:,::-1] for k in range(reps)])
tex=cv2.resize(strip,None,fx=UP,fy=UP,interpolation=cv2.INTER_CUBIC)[:Ws,:Ls]
tex=cv2.resize(tex,(Ls,Ws)) if tex.shape[0]<Ws else tex
tex=(255*np.power(tex.astype(np.float32)/255,TR['tone_curve_gamma']*0.75)).astype(np.uint8)
rng=np.random.default_rng(5); mask=np.zeros((Ws*4,Ls*4),np.uint8)
# cuff at x=0 (width 112, slightly ragged scissor cut), widening to 176 at the far end; anchor = cuff centre
cy=Ws/2; top=[(x,cy-56-32*x/Ls+rng.uniform(-1.5,1.5)) for x in range(0,Ls+1,55)]; bot=[(x,cy+56+32*x/Ls+rng.uniform(-1.5,1.5)) for x in range(Ls,-1,-55)]
cuff=[(rng.uniform(0,5),y) for y in np.linspace(cy+56,cy-56,7)[1:-1]]
cv2.fillPoly(mask,[np.int32(np.array(top+bot+cuff)*4)],255)
al=cv2.resize(mask,(Ls,Ws),interpolation=cv2.INTER_AREA)
cv2.imwrite(f'{LAY}/sleeve.png',np.dstack([tex,al]))
json.dump(dict(note=__doc__,rc_px=RC,dark_threshold=DARK,sleeve=dict(file='layers/sleeve.png',anchor=[0.0,cy],length=Ls,cuff_width=112,
    texture='clip 77a0080e frame 1, x 2..58, y 118..236 (the blouse), rotated 90 deg, mirrored-tiled, tone curve gamma %.2f'%(TR['tone_curve_gamma']*0.75)),frames=out),open(f'{LAY}/arm_track.json','w'),indent=1)
print('fists',len(out),'areas',min(o['area'] for o in out),max(o['area'] for o in out))
