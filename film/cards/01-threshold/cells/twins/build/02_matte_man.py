#!/usr/bin/env python3
"""Held pose of the knocking man (Door to Heaven, 1941, clip 9199c819, t=2.0 s). Stand-in: the knock cell's
hinged puppet was not available when this cell was built. cv2.grabCut seeded by a hand-set hat ellipse and coat polygon."""
import cv2, numpy as np, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
im=cv2.imread(os.path.join(CELL,'..','..','sources','twins','man','f0009.png'))
h,w=im.shape[:2]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
prior=np.zeros((h,w),np.uint8)
cv2.ellipse(prior,(335,172),(72,42),0,0,360,255,-1)
cv2.fillPoly(prior,[np.array([(195,310),(285,222),(385,222),(450,290),(505,345),(505,385),(440,400),(470,480),(195,480)])],255)
core=cv2.erode(prior,np.ones((41,41),np.uint8))
far=cv2.dilate(prior,np.ones((25,25),np.uint8))
mask=np.full((h,w),cv2.GC_BGD,np.uint8); mask[far>0]=cv2.GC_PR_BGD; mask[prior>0]=cv2.GC_PR_FGD; mask[core>0]=cv2.GC_FGD
mask[(g>150)]=cv2.GC_BGD   # the white door is never the man
cv2.ellipse(mask,(335,172),(50,26),0,0,360,int(cv2.GC_FGD),-1); cv2.rectangle(mask,(308,190),(362,232),int(cv2.GC_FGD),-1)  # hat and neck stay joined
bg=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(im,mask,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
a=((mask==1)|(mask==3)).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(a,8); a=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
ys,xs=np.nonzero(a); x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
rgba=np.dstack([im,cv2.GaussianBlur(a*255,(3,3),0)])[y0:y1,x0:x1]
rgba=cv2.resize(rgba,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4)
os.makedirs(os.path.join(CELL,'layers','man'),exist_ok=True)
cv2.imwrite(os.path.join(CELL,'layers','man','man_held.png'),rgba)
json.dump({'src_frame_at_4fps':9,'src_time_s':2.0,'bbox_src':[int(x0),int(y0),int(x1),int(y1)],'scale':1.5,
 'method':'cv2.grabCut GC_INIT_WITH_MASK, hand-set hat ellipse + coat polygon'},open(os.path.join(CELL,'layers','man','index.json'),'w'),indent=1)
print(rgba.shape)
