"""Executor of display lists: flat circles and premultiplied cut-outs under a camera (scale k about a stage point).
The camera belongs to the edit, not to the world."""
import cv2, numpy as np
W=H=960; PAPER=(251,243,234)
def view(k,c): return np.array([[k,0,W/2-k*c[0]],[0,k,H/2-k*c[1]],[0,0,1.0]])
def load_rgba(path):
    im=cv2.imread(path,cv2.IMREAD_UNCHANGED).astype(np.float32); a=im[...,3:4]/255.0; return np.dstack([im[...,:3]*a,a])
def render(ops,V,images):
    img=np.empty((H,W,3),np.float32); img[:]=(PAPER[2],PAPER[1],PAPER[0])
    for op in ops:
        if op[0]=='circle':
            _,x,y,r,col=op; p=V@np.array([x,y,1.0]); k=V[0,0]
            cv2.circle(img,(int(round(p[0]*16)),int(round(p[1]*16))),int(round(r*k*16)),(col[2],col[1],col[0]),-1,cv2.LINE_AA,4)
        else:
            _,key,M=op; M3=np.vstack([np.array(M,float),[0,0,1]]); Mv=(V@M3)[:2]
            w=cv2.warpAffine(images[key],Mv,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
            a=w[...,3:4]; img[:]=w[...,:3]+img*(1-a)
    return np.clip(img+0.5,0,255).astype(np.uint8)
