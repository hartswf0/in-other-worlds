"""Cut the hand and pencil out of Caught Mapping (1940), clip c3c494ef, all 182 frames.
B29 GrabCut (cv2.grabCut, mask-initialised from luminance + hand-set regions); B30 SAM 2 is NOT installed
and not used; B31 alpha matting is a 1-px Gaussian feather of the binary cut (not a learned matte).
Writes layers/hand/NNNN.png (RGBA, source size 320x240) and layers/hand/track.json (pencil tip per frame, src px)."""
import cv2, numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.join(CELL, '..', '..', 'sources', 'proposal', 'cm'); OUT = os.path.join(CELL, 'layers', 'hand'); os.makedirs(OUT, exist_ok=True)
# hand-set anchors (read off gridded enlargements, sources/proposal/look1.jpg)
TIP_DRAW, TIP_LIFT = (150.0, 119.0), (147.0, 62.0)      # pencil tip in frame 10 and frame 150
def load(i): return cv2.imread(os.path.join(SRC, '%04d.png' % i))
def shift(ref, cur, roi):
    x0, y0, x1, y1 = roi
    a = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32); b = cv2.cvtColor(cur, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32)
    (dx, dy), _ = cv2.phaseCorrelate(a, b, cv2.createHanningWindow((x1 - x0, y1 - y0), cv2.CV_32F)); return dx, dy
def tip_refine(g, guess, r=10):
    """the tip is the leftmost point of the dark-ish graphite/wood cone near the guess: take the darkest 3x3 mean in a window."""
    x, y = int(round(guess[0])), int(round(guess[1])); w = cv2.blur(g, (3, 3))[max(0, y - r):y + r, max(0, x - r):x + r]
    return guess
track = {}; ref_d, ref_l = load(10), load(150)
for i in range(1, 183):
    im = load(i); g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.0)
    if i <= 119: dx, dy = shift(ref_d, im, (150, 40, 320, 200)); tip = (TIP_DRAW[0] + dx, TIP_DRAW[1] + dy); phase = 'draw'
    elif i >= 123: dx, dy = shift(ref_l, im, (150, 0, 320, 200)); tip = (TIP_LIFT[0] + dx, TIP_LIFT[1] + dy); phase = 'lift'
    else:
        u = (i - 119) / 4.0; tip = (TIP_DRAW[0] + (TIP_LIFT[0] - TIP_DRAW[0]) * u, TIP_DRAW[1] + (TIP_LIFT[1] - TIP_DRAW[1]) * u); phase = 'blur'
    if abs(dx) > 60 or abs(dy) > 60 if phase != 'blur' else False:
        phase = 'blur'; tip = (TIP_DRAW[0], TIP_DRAW[1] - 10)
    m = np.full(g.shape, cv2.GC_PR_BGD, np.uint8)
    m[g < 105] = cv2.GC_PR_FGD; m[(g < 62)] = cv2.GC_FGD; m[g > 150] = cv2.GC_BGD
    m[:, :int(tip[0]) - 6] = cv2.GC_BGD                      # nothing of the hand is left of the pencil tip
    top_bg_x = 196 if phase == 'draw' else int(176 + (dx if phase == 'lift' else 0))                # the dark table edge above the map, left of the hand
    m[:40, :top_bg_x] = cv2.GC_BGD
    if phase == 'lift': m[12:40, :top_bg_x + 8] = cv2.GC_BGD
    m[205:, :] = cv2.GC_BGD                                   # below the hand: map and the cast shadow
    # the pencil shaft from tip toward the hand: sure foreground along a thin hand-set line
    end = (tip[0] + 34, tip[1] - 17) if phase != 'lift' else (tip[0] + 40, tip[1] - 14)
    if phase != 'blur': cv2.line(m, (int(tip[0] + 1), int(tip[1])), (int(end[0]), int(end[1])), int(cv2.GC_FGD), 3)
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(im, m, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
    fgm = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    fgm = cv2.morphologyEx(fgm, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fgm, 8)
    keep = np.zeros_like(fgm)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_LEFT] + st[k, cv2.CC_STAT_WIDTH] >= 318 and st[k, cv2.CC_STAT_AREA] > 800: keep[lab == k] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))   # bright nail/knuckle notch
    ff = np.zeros((242, 322), np.uint8); inv = (1 - keep).astype(np.uint8); cv2.floodFill(inv, ff, (0, 120), 2); keep[inv == 1] = 1   # fill holes
    if phase != 'blur': cv2.line(keep, (int(tip[0] + 1), int(tip[1])), (int(end[0]), int(end[1])), 1, 3)
    a = cv2.GaussianBlur(keep.astype(np.float32) * 255, (0, 0), 0.7)
    im = im.copy(); im[a < 1] = 0                            # no source pixels kept outside the matte (smaller files, nothing hidden)
    rgba = np.dstack([im, a.astype(np.uint8)]); cv2.imwrite(os.path.join(OUT, '%04d.png' % i), rgba)
    track[i] = dict(tip=[round(tip[0], 2), round(tip[1], 2)], phase=phase, area=int(keep.sum()))
json.dump(track, open(os.path.join(OUT, 'track.json'), 'w'), indent=0)
print('cut', len(track), 'frames; area min/max', min(t['area'] for t in track.values()), max(t['area'] for t in track.values()))
