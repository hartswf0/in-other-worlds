import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
FR=os.path.join(SRC,'frames-cover'); fr=list(range(0,264,11))[:24]
ims=[cv2.resize(cv2.imread(os.path.join(FR,f'{f:04d}.png')),(320,320),interpolation=cv2.INTER_AREA) for f in fr]
cv2.imwrite(os.path.join(CELL,'sheet.jpg'),np.vstack([np.hstack(ims[r*6:r*6+6]) for r in range(4)]),[cv2.IMWRITE_JPEG_QUALITY,88])
