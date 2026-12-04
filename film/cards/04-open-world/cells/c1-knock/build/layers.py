"""layers.py -- reusable cut-outs for the editor: the knocker as an RGB video + an alpha video (same 264 frames, 640x480, 24 fps),
four RGBA stills, the wall flat and the closed plan ring."""
import cv2, numpy as np, json, os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import render as R, wall as W
L=f'{R.CELL}/layers'; T=f'{R.SRC}/layers-tmp'; os.makedirs(L,exist_ok=True); os.makedirs(T,exist_ok=True)
lum=[]
for u in range(R.N):
    rgb,a=R.man(u); cv2.imwrite(f'{T}/c{u:04d}.png',rgb[...,::-1]); cv2.imwrite(f'{T}/a{u:04d}.png',a)
    lum.append(float(rgb.mean(2)[a>200].mean()))
    if u in (20,30,90,200,240): cv2.imwrite(f'{L}/knocker_u{u:03d}.png',np.dstack([rgb[...,::-1],a]))
for k,n in (('c','knocker_rgb'),('a','knocker_alpha')):
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',f'{T}/{k}%04d.png','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',f'{L}/{n}.mp4'],check=True)
w=W.wall_rgba(1.0); cv2.imwrite(f'{L}/wall_wide.png',np.dstack([(w[...,:3][...,::-1]*255).astype(np.uint8),(w[...,3]*255).astype(np.uint8)]))
r=R.ring_layer(); cv2.imwrite(f'{L}/ring_closed_plan.png',np.dstack([(r[...,:3][...,::-1]*255).astype(np.uint8),(r[...,3]*255).astype(np.uint8)]))
open(f'{L}/README.md','w').write("""# layers (cell c1-knock)

- `knocker_rgb.mp4` + `knocker_alpha.mp4`: the man, 264 frames, 640x480, 24 fps; frame u = film frame 72+u. Alpha is luminance of the second file. Source frames are listed in `build/blows.json` (`unique_src_frames`). Place with screen = (src - (80,0)) * 2 for the wide outside camera.
- Frames from u 244 on are not used in the cell (the source starts to dissolve; pale ghosts appear in the cut): do not use them.
- `knocker_u020.png` ... : five RGBA stills of the same cut.
- `wall_wide.png`: the green flat on transparent ground, wall space = 960x960 outside camera (from `build/wall.py`).
- `ring_closed_plan.png`: the closed plan ring at 3.4x, centred (480,480).
All cut with cv2.grabCut and plate difference; no SAM model is installed.
""")
print('lum by u (every 12):',[round(v) for v in lum[::12]], 'last 12:',[round(v) for v in lum[-12:]])
