"""layers/ for the editor and sheet.jpg. Run after render.py."""
import cv2,numpy as np,os,sys,glob,json
from common import *
sys.argv=[sys.argv[0],'--name','scratch','--edl','wide','--silent','--out',os.path.join(SRC,'scratch.mp4')]
L=os.path.join(CELL,'layers'); os.makedirs(L,exist_ok=True)
src_ns={}
exec(open(os.path.join(HERE,'render.py')).read().split('# ---------- edit:')[0],src_ns)   # the functions only, nothing rendered
boy=src_ns['boy']
import glob as _g
for p in _g.glob(os.path.join(L,'*.png')): os.remove(p)
for f in range(70,135,8):
    img,m,h=boy(f); big=cv2.resize(img,(960,720),interpolation=cv2.INTER_LANCZOS4)
    ys,xs=np.where(m>0); x0,x1,y0,y1=xs.min()-4,xs.max()+5,ys.min()-4,ys.max()+5
    cv2.imwrite(os.path.join(L,'boy_f%04d.png'%f),np.dstack([big,m])[y0:y1,x0:x1])
    cv2.imwrite(os.path.join(L,'hands_f%04d.png'%f),np.dstack([big,h])[y0:y1,x0:x1])
stand,pan,J,PW=src_ns['wall_layers'](src_ns['CAM_WIDE']); PAD=src_ns['PAD']
cv2.imwrite(os.path.join(L,'wall_standing_wide.png'),(stand[:,PAD:PAD+960][...,[2,1,0,3]]*255).astype(np.uint8))
x0=int(PAD+J)-2; cv2.imwrite(os.path.join(L,'panel_wide.png'),(pan[:,x0:x0+int(PW)+4][...,[2,1,0,3]]*255).astype(np.uint8))
import shutil; shutil.copy(os.path.join(SRC,'matte','repaired.json'),os.path.join(L,'matte_repaired_frames.json'))
json.dump({'note':'boy_f*.png / hands_f*.png: mirrored cut-outs at 3x source, every 8th frame f70-134 (all frames rebuild from build/matte.py then build/matte2.py), framed at the socks: shoes are not in the matte; alpha is the matte. wall_standing_wide.png and panel_wide.png: screen-space layers of the wide camera; panel rest position x=%.1f, width %.1f px'%(J,PW)},open(os.path.join(L,'README.json'),'w'))
fs=sorted(glob.glob(os.path.join(SRC,'frames-film','*.png'))); idx=np.linspace(0,len(fs)-1,20).round().astype(int)
t=[cv2.resize(cv2.imread(fs[i]),(384,384),interpolation=cv2.INTER_AREA) for i in idx]
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack(t[k:k+5]) for k in range(0,20,5)]),[cv2.IMWRITE_JPEG_QUALITY,86])
