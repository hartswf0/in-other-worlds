#!/usr/bin/env python3
"""cut.py (cell four-views, repair r1): re-cuts two worlds to the body outline with cv2.grabCut (no SAM model is installed).
  fire  : the NEAR man only, source frames 34..57 of fr_fire. Prior = one hand-plotted polygon round him on frame 40 (he hardly
          moves in these frames); sure-foreground = polygon eroded 5 px, sure-background = outside polygon dilated 3 px.
  child : source frames 37..108 of fr_child. Prior = everything lighter than the dark door (blurred grey > 78) joined to or near the
          shirt, minus the bright door strips (found per frame from the rows above the head), closed with a 13 px disc;
          grabCut then decides inside a 7 px band either side of that outline.
Writes RGBA cut-outs to ../layers/<world>_NNNN.png and ../layers/layers.json (bbox in source px, area). Pixels are not altered."""
import os, json, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = os.path.join(CARD, 'sources', 'four-sheets'); LAY = os.path.join(CELL, 'layers')
FIRE_POLY = np.array([(0,118),(20,100),(45,88),(62,80),(78,74),(80,63),(88,52),(100,42),(118,39),(131,45),(141,58),(128,63),(113,67),(111,80),(105,92),(109,104),(114,118),
                      (126,127),(141,131),(158,133),(167,141),(162,152),(146,152),(128,149),(112,146),(101,144),(99,152),(97,170),(96,200),(97,239),(0,239)], np.int32)

def largest(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    if n <= 1: return m
    return lab == (1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])))

def fill(m):
    h, w = m.shape; pad = np.pad((~m).astype(np.uint8), 1, constant_values=1); cv2.floodFill(pad, None, (0, 0), 2); return m | (pad[1:-1, 1:-1] == 1)

def gc(im, fg_sure, fg_prob, bg_sure, it=4):
    mk = np.full(im.shape[:2], cv2.GC_PR_BGD, np.uint8); mk[fg_prob] = cv2.GC_PR_FGD; mk[bg_sure] = cv2.GC_BGD; mk[fg_sure] = cv2.GC_FGD
    cv2.grabCut(im, mk, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
    return (mk == cv2.GC_FGD) | (mk == cv2.GC_PR_FGD)

def save(world, f, im, m, meta):
    m = fill(largest(m)); a = (m * 255).astype(np.uint8); a = cv2.GaussianBlur(a, (3, 3), 0)       # one-pixel soft edge, nothing else
    ys, xs = np.nonzero(a > 0); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    cv2.imwrite(os.path.join(LAY, '%s_%04d.png' % (world, f)), np.dstack([im[y0:y1, x0:x1], a[y0:y1, x0:x1]]))
    meta.setdefault(world, []).append(dict(frame=f, bbox=[int(x0), int(y0), int(x1), int(y1)], area=int(m.sum())))

def main():
    os.makedirs(LAY, exist_ok=True)
    for p in os.listdir(LAY):
        if p.endswith('.png') or p == 'layers.json': os.remove(os.path.join(LAY, p))
    meta = {}
    poly = np.zeros((240, 320), np.uint8); cv2.fillPoly(poly, [FIRE_POLY], 255)
    k = lambda n: np.ones((n, n), np.uint8)
    for f in range(34, 58):
        im = cv2.imread(os.path.join(SRC, 'fr_fire', '%04d.png' % f))
        m = gc(im, cv2.erode(poly, k(11)) > 0, poly > 0, cv2.dilate(poly, k(7)) == 0)
        m &= cv2.dilate(poly, k(7)) > 0; save('fire', f, im, m, meta)
    for f in range(37, 109):
        im = cv2.imread(os.path.join(SRC, 'fr_child', '%04d.png' % f)); g = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (5, 5), 0)
        # the bright door strips: columns that are bright in the top rows (always above the child's head); each runs down until it darkens
        strips = np.zeros((240, 320), bool); colb = cv2.dilate((g[2:22].mean(0) > 110).astype(np.uint8)[None], k(7))[0] > 0
        for x in np.nonzero(colb)[0]:
            run = np.nonzero(g[:, x] < 85)[0]; y1 = int(run[0]) if len(run) else 240; strips[:min(y1 + 2, 128 if x > 215 else 36), x] = True
        cand = (g > 78) & ~strips; cand[:, :100] = False; cand[:, 236:] = False
        n, lab, st, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); body = lab == big
        near = cv2.dilate(body.astype(np.uint8), k(25)) > 0
        for c in range(1, n):
            if c != big and st[c, cv2.CC_STAT_AREA] > 30 and (near & (lab == c)).any(): body |= lab == c
        body = fill(cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0) & ~strips
        sure = cv2.erode(body.astype(np.uint8), k(7)) > 0; bgs = ~(cv2.dilate(body.astype(np.uint8), k(7)) > 0) | strips
        m = gc(im, sure, body, bgs, 4) & ~strips
        m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, k(3)) > 0
        save('child', f, im, m, meta)
    json.dump(dict(note='cut in cell four-views (repair r1) with cv2.grabCut; bbox in source pixels of the 320x240 frames', **meta), open(os.path.join(LAY, 'layers.json'), 'w'))
    print({w: len(v) for w, v in meta.items()})

if __name__ == '__main__': main()
