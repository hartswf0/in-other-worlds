"""Contact sheet of clip.mp4: 48 frames, every 6th, 8 x 6."""
import cv2, os, glob
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
cap=cv2.VideoCapture(f'{CELL}/clip.mp4'); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
import numpy as np
pick=fr[::6][:48]; t=[cv2.resize(f,(240,240),interpolation=cv2.INTER_AREA) for f in pick]
while len(t)%8: t.append(np.full((240,240,3),255,np.uint8))
cv2.imwrite(f'{CELL}/sheet.jpg',np.vstack([np.hstack(t[i:i+8]) for i in range(0,len(t),8)]),[cv2.IMWRITE_JPEG_QUALITY,88])
print('frames',len(fr))
