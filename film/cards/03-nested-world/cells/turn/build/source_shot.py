"""Full-frame source shot: clip 77a0080e frames 0..74 at their own speed (29.97 -> 24 fps by nearest frame: 60 ticks, 60 distinct frames),
square crop x 62..302, enlarged 4x (Lanczos). No grade."""
import cv2, os
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE); SRC=os.path.join(CELL,'..','..','sources','turn')
out=os.path.join(SRC,'frames-source'); os.makedirs(out,exist_ok=True); used=[]
for t in range(60):
    f=int(round(t*29.97/24)); used.append(f)
    im=cv2.imread(f'{SRC}/raw/f{f+1:04d}.png')[:, 62:302]
    cv2.imwrite(f'{out}/s{t:04d}.png',cv2.resize(im,(960,960),interpolation=cv2.INTER_LANCZOS4))
print('source shot: ticks 60, distinct source frames',len(set(used)),'range',used[0],used[-1])
