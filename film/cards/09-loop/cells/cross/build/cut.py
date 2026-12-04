#!/usr/bin/env python3
"""Frame-by-frame cut-outs from 'Winter in Den Haag' (1922), clip f1c85218 (1440x1080, silent, 25 fps).
B29 GrabCut (cv2.grabCut, mask-initialised) + B31 alpha matting (a simple local matte: see matte()).
No SAM model is installed (B30 not run). Rerun: python3 build/cut.py
Layers written (RGBA, 720x540 source space, cropped) to sources/cross/layers/, every 6th copied to cells/cross/layers/:
  layers/skate/NNNN.png  shot E, source frames 334-387: one boot on a long speed-skate blade (boot + blade, no trouser)
  layers/cuff/NNNN.png   shot E: the trouser cuff above the boot (spring link 1)
  layers/boot2/NNNN.png  shot D, source frames 250-331: the front laced boot with its white blade (the second foot)
  layers/hem/NNNN.png    shot D: the hem of the skirt (spring link 2)
"""
import cv2, numpy as np, os, json, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'cross'))
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/f1c85218-f24c-5b8c-ab06-6279bd4a2c43.mp4'
FULL = SRC + '/full'
if not os.path.exists(FULL + '/f_0250.png'):
    os.makedirs(FULL, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CLIP, '-vf', "select='gte(n,249)',scale=720:540", '-vsync', '0',
                    '-start_number', '250', FULL + '/f_%04d.png'], check=True)
P = lambda pts: np.array(pts, np.int32)
# polygons in 720x540 source space, read off gridded frames (sources/cross/sheets/grid_290.jpg, grid_360.jpg)
E_BOOT = P([(188, 292), (182, 278), (240, 248), (345, 188), (392, 150), (498, 150), (508, 250), (502, 278), (430, 288), (300, 296)])
E_BLADE = P([(116, 312), (535, 318), (536, 330), (116, 326)])
E_STAN = [P([(195, 296), (212, 296), (205, 314), (190, 314)]), P([(285, 296), (310, 296), (300, 314), (282, 314)]), P([(440, 290), (475, 290), (470, 316), (448, 316)])]
E_CUFF = P([(345, 0), (535, 0), (508, 118), (500, 160), (392, 152), (352, 60)])
E_PROB = P([(100, 300), (170, 270), (330, 170), (335, 0), (545, 0), (520, 260), (548, 310), (548, 338), (100, 334)])
D_BOOT = P([(338, 0), (438, 0), (450, 120), (463, 200), (466, 296), (455, 305), (400, 300), (385, 262), (330, 300), (175, 306), (165, 292), (175, 280), (255, 238), (312, 168), (332, 90)])
D_BLADE = P([(143, 364), (160, 330), (200, 322), (300, 318), (470, 310), (482, 345), (150, 368)])
D_PROB = P([(128, 372), (155, 276), (250, 228), (300, 160), (325, 0), (446, 0), (472, 200), (474, 300), (492, 340), (488, 356), (140, 378)])
D_HEM = P([(548, 0), (720, 0), (720, 236), (668, 238), (604, 178), (562, 108)])
D_HEMP = P([(535, 0), (720, 0), (720, 250), (660, 250), (590, 190), (548, 120)])

def gc(img, sure, prob, iters=4):
    m = np.full(img.shape[:2], cv2.GC_BGD, np.uint8)
    cv2.fillPoly(m, [prob], cv2.GC_PR_FGD)
    er = np.zeros(img.shape[:2], np.uint8)
    for s in sure: cv2.fillPoly(er, [s], 255)
    er = cv2.erode(er, np.ones((5, 5), np.uint8))
    m[er > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
    cv2.grabCut(img, m, None, bg, fg, iters, cv2.GC_INIT_WITH_MASK)
    return ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)

def matte(img, hard):
    """B31, simple form: in a 3 px band around the GrabCut edge, alpha = how far the pixel's grey is from the local
    ice grey toward the local body grey; solid inside, zero outside. Keeps a cut-paper edge, not a feather."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    k = np.ones((7, 7), np.uint8)
    inner = cv2.erode(hard, k); outer = cv2.dilate(hard, k)
    band = (outer > 0) & (inner == 0)
    fgm = cv2.blur(g * inner, (15, 15)) / (cv2.blur(inner.astype(np.float32), (15, 15)) + 1e-3)
    bgi = (1 - outer).astype(np.float32)
    bgm = cv2.blur(g * bgi, (15, 15)) / (cv2.blur(bgi, (15, 15)) + 1e-3)
    a = np.clip((g - bgm) / (fgm - bgm + np.sign(fgm - bgm + 1e-6) * 1e-3), 0, 1)
    al = hard.astype(np.float32)
    al[band] = np.where(hard[band] > 0, np.maximum(a[band], 0.6), np.minimum(a[band], 0.4) * 0)
    return cv2.GaussianBlur(al, (0, 0), 0.6)

def save(img, al, path, box):
    x0, y0, x1, y1 = box
    rgba = np.dstack([img, (al * 255).astype(np.uint8)])[y0:y1, x0:x1]
    cv2.imwrite(path, rgba)

log = []
for name in ('skate', 'cuff', 'boot2', 'hem'): os.makedirs(f'{SRC}/layers/{name}', exist_ok=True)
EBOX = (100, 130, 550, 340); CBOX = (330, 0, 550, 170); DBOX = (120, 0, 500, 380); HBOX = (530, 0, 720, 260)
for i in range(334, 388):
    img = cv2.imread(f'{FULL}/f_{i:04d}.png')
    h = gc(img, [E_BOOT, E_BLADE, E_CUFF] + E_STAN, E_PROB)
    al = matte(img, h)
    cm = np.zeros(h.shape, np.uint8); cv2.fillPoly(cm, [P([(330, 0), (550, 0), (550, 122), (500, 160), (392, 152), (330, 120)])], 1)
    save(img, al * (1 - cm), f'{SRC}/layers/skate/{i:04d}.png', EBOX)
    save(img, al * cm, f'{SRC}/layers/cuff/{i:04d}.png', CBOX)
    log.append(dict(src_frame=i, layer='skate+cuff', method='cv2.grabCut mask-init 4 iters + local matte', area_px=int(h.sum())))
for i in range(250, 332):
    img = cv2.imread(f'{FULL}/f_{i:04d}.png')
    h = gc(img, [D_BOOT, D_BLADE], D_PROB)
    lim = np.zeros(h.shape, np.uint8); cv2.fillPoly(lim, [D_PROB], 1)      # the rear boot is excluded by this hand-drawn limit
    save(img, matte(img, h * lim), f'{SRC}/layers/boot2/{i:04d}.png', DBOX)
    hh = gc(img, [D_HEM], D_HEMP)
    save(img, matte(img, hh), f'{SRC}/layers/hem/{i:04d}.png', HBOX)
    log.append(dict(src_frame=i, layer='boot2+hem', method='cv2.grabCut mask-init 4 iters + local matte; rear boot excluded by polygon', area_px=int(h.sum()), hem_area_px=int(hh.sum())))
json.dump(dict(boxes=dict(skate=EBOX, cuff=CBOX, boot2=DBOX, hem=HBOX), source_space=[720, 540], frames=log), open(f'{CELL}/layers/mattes.json', 'w'), indent=0)
# the full sequences live in sources/cross/layers (git-ignored, regenerated here); every 6th matte is kept in the cell for the editor
import shutil
for name in ('skate', 'cuff', 'boot2', 'hem'):
    os.makedirs(f'{CELL}/layers/{name}', exist_ok=True)
    for q in sorted(os.listdir(f'{SRC}/layers/{name}'))[::6]: shutil.copy(f'{SRC}/layers/{name}/{q}', f'{CELL}/layers/{name}/{q}')
print('cut', len(log))
