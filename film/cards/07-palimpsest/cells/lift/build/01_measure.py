# measure static plates, cup box, wheel; debug sheet
import cv2,numpy as np,json,os,subprocess
from common import *
os.makedirs(os.path.join(SRC,'src'),exist_ok=True)
if not os.path.exists(os.path.join(SRC,'src','0001.png')):
    subprocess.run(['ffmpeg','-v','error','-y','-i',CLIP,'-vsync','0',os.path.join(SRC,'src','%04d.png')],check=True)
rest=list(range(44,244,2)); bare=list(range(272,292,2))
R=np.stack([gray(k) for k in rest]).astype(np.float32)
B=np.stack([gray(k) for k in bare]).astype(np.float32)
np.save(os.path.join(SRC,'rest_med.npy'),np.median(R,0)); np.save(os.path.join(SRC,'bare_med.npy'),np.median(B,0))
cv2.imwrite(os.path.join(SRC,'rest_med.png'),cv2.resize(np.median(R,0).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite(os.path.join(SRC,'bare_med.png'),cv2.resize(np.median(B,0).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4))
frac=(R>150).mean(0)
cv2.imwrite(os.path.join(SRC,'rest_frac.png'),cv2.resize((frac*255).astype(np.uint8),None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST))
