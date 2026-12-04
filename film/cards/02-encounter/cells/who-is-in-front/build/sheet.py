#!/usr/bin/env python3
"""sheet.py - contact sheet of clip.mp4 (decoded frames, every 12th + each overlap change)."""
import cv2, numpy as np, json, os, subprocess
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=json.load(open(os.path.join(H,'trace.json')))['frames']
want=sorted(set(list(range(0,336,12))+[r['f'] for r in rows if r['overlap_changed']]))[:32]
p=subprocess.Popen(['ffmpeg','-v','error','-i',os.path.join(H,'clip.mp4'),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
t=[]
for f in range(336):
    b=p.stdout.read(960*960*3)
    if len(b)<960*960*3: break
    if f in want: t.append(cv2.resize(np.frombuffer(b,np.uint8).reshape(960,960,3)[130:690],(480,280),interpolation=cv2.INTER_AREA))
p.stdout.close(); p.wait()
while len(t)%8: t.append(np.full((280,480,3),255,np.uint8))
cv2.imwrite(os.path.join(H,'sheet.jpg'),np.vstack([np.hstack(t[i:i+8]) for i in range(0,len(t),8)]),[cv2.IMWRITE_JPEG_QUALITY,80])
print('sheet frames',want)
