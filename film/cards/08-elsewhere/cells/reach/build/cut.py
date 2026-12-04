"""Cell reach, step 1: cut-outs. Backbone B29 GrabCut (cv2.grabCut), B31 alpha matting (1 px feather of the
mask edge, alpha only), S039 Occluded Object Foundry records. No SAM model is installed: B30 is NOT run.
Method: one hand-set key polygon per subject, then frame-by-frame propagation: sure foreground = previous
mask eroded, sure background = outside previous mask dilated, the band between decided by grabCut on the
frame's own colours. Every frame is cut separately. Output: sources/reach/cut/<name>/NNNN.png (RGBA at
source resolution, RGB untouched source pixels), layers/<name>_masks.npz, layers/s039_records.json."""
import cv2, numpy as np, json, os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'reach'))
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips'
IDS = dict(toddler='cd47717f-5187-5c9f-a94b-4336c872ccf6', hand='4f70731f-824b-526d-b904-039c22f196dd')

def frame(name, i): return cv2.imread(f'{SRC}/{name}/f{i:04d}.png')

def extract():
    for n, cid in IDS.items():
        os.makedirs(f'{SRC}/{n}', exist_ok=True)
        if not os.path.exists(f'{SRC}/{n}/f0001.png'):
            os.system(f'ffmpeg -v error -y -i {CLIPS}/{cid}.mp4 {SRC}/{n}/f%04d.png')

def poly_mask(pts3, shape):
    m = np.zeros(shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array([(x / 3.0, y / 3.0) for x, y in pts3]).round().astype(np.int32)], 255); return m

def refine(img, prev, er, di, it=3, extra_bg=None, extra_fg=None, hard=False):
    k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    fg = cv2.erode(prev, k(er)); out = cv2.dilate(prev, k(di))
    gc = np.full(prev.shape, cv2.GC_PR_BGD, np.uint8)
    gc[prev > 0] = cv2.GC_PR_FGD; gc[fg > 0] = cv2.GC_FGD; gc[out == 0] = cv2.GC_BGD
    if extra_bg is not None: gc[extra_bg & ((fg == 0) | hard)] = cv2.GC_BGD
    if extra_fg is not None: gc[extra_fg & (out > 0)] = cv2.GC_FGD
    if (gc == cv2.GC_FGD).sum() < 20: return prev
    bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    cv2.grabCut(img, gc, None, bgd, fgd, it, cv2.GC_INIT_WITH_MASK)
    m = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    # keep the largest component, close pinholes
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1: m = np.where(lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
    return cv2.morphologyEx(m, cv2.MORPH_CLOSE, k(1))

# key polygons, set by hand on 3x enlargements (coordinates in 3x pixels)
KEY = dict(
 toddler=(42, [(462,190),(498,140),(540,165),(560,215),(548,262),(600,172),(690,118),(742,140),(778,262),(772,330),
               (742,392),(762,470),(790,620),(800,719),(470,719),(452,640),(382,700),(350,662),(380,620),(440,570),
               (445,480),(500,380),(540,352),(530,282),(480,232)]),
 hand=(17, [(325,0),(420,0),(435,150),(455,300),(492,400),(503,480),(508,522),(472,548),(420,532),(395,490),
            (385,420),(395,330),(360,200),(335,100)]))
RANGE = dict(toddler=(12, 151), hand=(13, 58))
PARAM = dict(toddler=(4, 7), hand=(3, 6))

def run(name):
    k0, pts = KEY[name]; a, b = RANGE[name]; er, di = PARAM[name]
    masks = {}
    img = frame(name, k0); m = refine(img, poly_mask(pts, img.shape), 3, 5, 5); masks[k0] = m
    for rng in (range(k0 + 1, b), range(k0 - 1, a - 1, -1)):
        prev = masks[k0]
        for i in rng:
            img = frame(name, i)
            xb = None; hard = False
            if name == 'hand':   # the trouser leg and the shadows (also the one under the fist) are dark: never arm
                xb = img.max(2) < 62
            else:                # hand-set scene knowledge for the static door: the moulding right of the child, and the
                g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]   # dark shadow on the door
                xb = (xx >= 259) | ((g < 50) & (yy > 115)) | ((g < 50) & (xx < 178) & (yy > 75))
                ys, xs = np.nonzero(prev); cxm = xs.mean()      # the grey door moulding behind his back: mid-grey, right of his middle, below the head
                xb |= (xx > cxm + 8) & (g > 40) & (g < 150) & (yy > 112)
                if i >= 62: xb |= (xx >= 230) & (yy < 112)       # after he has turned, nothing of him is right of x = 230 at head height
                hard = True
            prev = refine(img, prev, er, di, 3, xb, None, hard); masks[i] = prev
    seeds = {}
    if name == 'hand':   # the seed: the pale blob held under the fingertips in source frames 13..24 (it is laid on the soil at about frame 25)
        for i in sorted(masks):
            sm = np.zeros_like(masks[i])
            if i <= 23:
                img = frame(name, i); m = masks[i]; ys, xs = np.nonzero(m); yb = ys.max(); xc = xs[ys > yb - 12].mean()
                yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
                cand = ((img.max(2) > 162) & (abs(yy - yb) <= 7) & (abs(xx - xc) <= 14)).astype(np.uint8)
                n, lab, st, _ = cv2.connectedComponentsWithStats(cand)
                if n > 1:
                    j = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
                    if st[j, cv2.CC_STAT_AREA] >= 3: sm = np.where(lab == j, 255, 0).astype(np.uint8)
            seeds[i] = sm; masks[i] = masks[i] | sm
        np.savez_compressed(f'{CELL}/layers/seed_masks.npz', **{f'{i:04d}': seeds[i] for i in seeds})
        print('seed px per frame', {i: int((seeds[i] > 0).sum()) for i in seeds if i <= 26})
    os.makedirs(f'{SRC}/cut/{name}', exist_ok=True); recs = []
    for i in sorted(masks):
        img = frame(name, i); m = masks[i]
        al = cv2.GaussianBlur(m, (3, 3), 0); al = np.minimum(al, m)       # feather inward only: alpha never exceeds the mask
        rgba = np.dstack([img, al]); cv2.imwrite(f'{SRC}/cut/{name}/{i:04d}.png', rgba)
        ys, xs = np.nonzero(m); h, w = m.shape
        edge = {}
        if name == 'toddler':
            c = np.nonzero(m[h - 1])[0]
            edge = dict(missing='legs and feet below the source frame bottom edge', on_edge='bottom row y=%d' % (h - 1),
                        columns=[int(c.min()), int(c.max())] if len(c) else None)
        else:
            c = np.nonzero(m[0])[0]
            edge = dict(missing='upper arm, shoulder and body beyond the source frame top edge', on_edge='top row y=0',
                        columns=[int(c.min()), int(c.max())] if len(c) else None)
        recs.append(dict(id=f'{name}-{i:04d}', source_clip=IDS[name], source_frame=i, source_time_s=round((i - 1) / 29.97, 3),
                         camera='the source film camera; pose unknown', source_mask_sha1=hashlib.sha1(m.tobytes()).hexdigest()[:16],
                         visible_surface_px=int((m > 0).sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                         missing_region=edge, proposed_unseen_surface=None,
                         completion='none: the truncation is left as the straight source-frame edge or hidden below the film frame'))
    np.savez_compressed(f'{CELL}/layers/{name}_masks.npz', **{f'{i:04d}': masks[i] for i in masks})
    return recs

if __name__ == '__main__':
    extract(); allr = {}
    for n in (sys.argv[1:] or ['toddler', 'hand']):
        allr[n] = run(n); print(n, len(allr[n]))
    p = f'{CELL}/layers/s039_records.json'
    old = json.load(open(p)) if os.path.exists(p) else {}
    old.update(allr); json.dump(old, open(p, 'w'), indent=0)
