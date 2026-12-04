"""S039 check: every cut-out pixel with alpha > 0 has exactly the RGB of the same pixel of its source frame;
alpha never exceeds the grabCut mask. Also copies the cut-outs to layers/ for the editor."""
import cv2, numpy as np, json, os, glob, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); SRC = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'reach'))
res = {}
import shutil
for n in ('toddler', 'hand', 'pan'):
    shutil.rmtree(f'{CELL}/layers/{n}', ignore_errors=True); D = 'cut' if n == 'hand' else 'cut2'
    masks = np.load(f'{CELL}/layers/{n}_masks.npz'); bad = 0; tot = 0; over = 0
    os.makedirs(f'{CELL}/layers/{n}', exist_ok=True)
    for k in masks.files:
        a = cv2.imread(f'{SRC}/{D}/{n}/{k}.png', cv2.IMREAD_UNCHANGED); s = cv2.imread(f"{SRC}/{'hand' if n == 'pan' else n}/f{k}.png"); op = a[:, :, 3] > 0
        bad += int((a[:, :, :3][op] != s[op]).any(1).sum()); tot += int(op.sum()); over += int((op & (masks[k] == 0)).sum())
        b = a.copy(); b[~op] = 0; cv2.imwrite(f'{CELL}/layers/{n}/{k}.png', b, [cv2.IMWRITE_PNG_COMPRESSION, 9])   # transparent pixels zeroed to keep the folder small
    res[n] = dict(frames=len(masks.files), opaque_px=tot, px_not_equal_to_source=bad, px_outside_mask=over)
res['seed'] = 'no patch: the seed is the pale pixels at the pinch in each hand pose frame 16-24, inside the hand mask, cut together with the hand'
res['hand_render_note'] = 'render.py drops the cast-shadow pixels (max channel < 62) from the hand cut-outs and keeps dark creases up to 4 px wide; it only removes pixels, it adds none'
res['render_resampling'] = 'Lanczos (print) and bicubic (standees, tilted plane) resampling of these pixels; no inpainting, no completion, no fill'
json.dump(res, open(f'{CELL}/s039_verify.json', 'w'), indent=1); print(res)
