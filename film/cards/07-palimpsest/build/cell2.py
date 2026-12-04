#!/usr/bin/env python3
"""r1, montage editor: cell 2 re-made as one locked close framing, plus the two camera moves that
join it to cells 1 and 3 on the one sheet.

Ring 1 is lift's stored ellipse (sheetlib.RING), not re-measured here. Cut-outs are cell put-back's
difference mattes (sources/put-back/rgba, B31), placed at their bench-stabilised source positions by
one similarity; nothing is shifted by hand. Matte cut at alpha 0.3 for every frame of both cups.
Ring 1 lies UNDER the cut-outs (as in lift shot 4); the wheel line is drawn last.
The older pale mark (put-back amendment 2) is not drawn anywhere in r1: it is never laid, so never deleted.

Writes sources/edit/r1/c2/%04d.png, sources/edit/r1/m12/, sources/edit/r1/m23/, state/cell2-r1.json."""
import os, sys, json, hashlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheetlib import *
SP = os.path.join(SRC, 'put-back'); OUT = os.path.join(SRC, 'edit', 'r1')
M = json.load(open(os.path.join(CARD, 'cells/lift/build/measured.json')))
ring = np.array(M['ring1_src'], np.float32); wheel = np.array(M['wheel_contour_src'], np.float32)
RINGV = (76.0, 121.5, 72.0)          # lift shot 4 window (x0, y0, width in source px)
W2 = (86.0, 119.0, 50.0)             # cell 2 locked window: ring 1 is 17.0/50 = 0.34 of frame width
S3 = 371.3 / RING['a']               # cover frame 0: ring semi-axis 371.3 screen px (measured from the build frame)
W3 = (RING['cx'] + 0.5 - (492.97 + 0.5) / S3, RING['cy'] + 0.5 - (294.82 + 0.5) / S3, 960 / S3)
THR = 0.3
def scr(p, win): s = 960 / win[2]; return (p + 0.5 - np.array(win[:2])) * s - 0.5
def lines(win, lw=9.0):
    return line_mask(scr(ring, win), lw), line_mask(scr(wheel, win), lw)
def cut(f, win):
    z = np.load(f'{SP}/rgba/{f:04d}.npz'); a = z['a']; Fg = cv2.medianBlur(z['F'], 3)
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    core = (a > 0.5).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(core, connectivity=8)
    if n > 1:
        big = st[1:, 4].max(); keep = np.zeros(n, bool)
        for k in range(1, n): keep[k] = st[k, 4] >= max(150, 0.08 * big)
        a = a * cv2.dilate(keep[lab].astype(np.uint8), np.ones((5, 5), np.uint8))
    x0, y0, w = win; s = 960 / w
    A = np.float32([[s, 0, -x0 * s + (s - 1) / 2], [0, s, -y0 * s + (s - 1) / 2]])
    au = cv2.warpAffine(a, A, (960, 960), flags=cv2.INTER_CUBIC); Fu = cv2.warpAffine(Fg, A, (960, 960), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    au = cv2.GaussianBlur(au, (0, 0), s * 0.35)
    return np.clip((au - THR) * (s / 1.6) + 0.5, 0, 1), np.clip(Fu, 0, 255)
def frame(f, win, lw=9.0):
    rl, wl = lines(win, lw); img = ink(paper(), rl); vis = int((rl > 0.5).sum()); tot = vis
    if f is not None:
        a, Fg = cut(f, win); img = Fg[..., None] * a[..., None] + img * (1 - a[..., None]); vis = int(((rl > 0.5) & (a < 0.5)).sum())
    img = ink(img, wl)
    return np.clip(img + 0.5, 0, 255).astype(np.uint8), vis, tot
def lerp_win(w0, w1, t):
    t = t * t * (3 - 2 * t); s0, s1 = 960 / w0[2], 960 / w1[2]; s = s0 * (s1 / s0) ** t; w = 960 / s
    # the ring centre travels in a straight line on screen
    c = np.array([RING['cx'] + 0.5, RING['cy'] + 0.5]); p0 = (c - w0[:2]) * s0; p1 = (c - w1[:2]) * s1; p = p0 + (p1 - p0) * t
    return (c[0] - p[0] / s, c[1] - p[1] / s, w)
def main():
    for d in ('c2', 'm12', 'm23'):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True); os.makedirs(os.path.join(OUT, d))
    log = dict(window=W2, alpha_cut=THR, ring='cells/lift/state/strata.json C3_ring1 (lift measured.json ring1_src)', frames=[], moves={})
    # move 1->2: push in from lift's shot-4 window, ring and wheel line only, 20 frames
    for i in range(20):
        im, _, _ = frame(None, lerp_win(RINGV, W2, (i + 1) / 20)); cv2.imwrite(f'{OUT}/m12/{i:04d}.png', im[..., ::-1])
    seq = [(None, 'a bare ring, hold')] * 24
    REV = list(range(258, 230, -2))
    for f in REV: seq += [(f, 'a reversed: the lift run tail-first')] * 2
    seq += [(232, 'a hold: cup back on its ring')] * 22
    for f in REV[::-1]: seq += [(f, 'b forward: the same frames, lifted')] * 2
    seq += [(None, 'b ring still there')] * 14
    for f in range(320, 352, 2): seq += [(f, 'c forward set-down, cup 2')] * 2
    for f in range(352, 400, 2): seq += [(f, 'c cup 2 at rest where the hand left it')] * 2
    for f in range(396, 316, -4): seq += [(f, 'd taken away (set-down frames tail-first, on ones)')]
    seq += [(None, 'd ring alone')] * 10
    last = None
    for i, (f, tag) in enumerate(seq):
        if f != last or i == 0: im, vis, tot = frame(f, W2); last = f
        cv2.imwrite(f'{OUT}/c2/{i:04d}.png', im[..., ::-1])
        log['frames'].append(dict(i=i, src=f, tag=tag, ring1_visible_px=vis, ring1_px=tot, sha=hashlib.sha256(im.tobytes()).hexdigest()[:16]))
    # move 2->3: to the framing of cover's first frame; stroke grows with the scale as cover draws it (16 px)
    for i in range(20):
        t = (i + 1) / 20; im, _, _ = frame(None, lerp_win(W2, W3, t), 9.0 + 7.0 * t * t * (3 - 2 * t)); cv2.imwrite(f'{OUT}/m23/{i:04d}.png', im[..., ::-1])
    log['n'] = len(seq); log['moves'] = dict(m12=dict(frames=20, from_=RINGV, to=W2), m23=dict(frames=20, from_=W2, to=W3))
    json.dump(log, open(os.path.join(CARD, 'state', 'cell2-r1.json'), 'w'), indent=0)
    print('cell2', len(seq))
if __name__ == '__main__': main()
