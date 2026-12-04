"""Cell reach, repair r1, step 1b: the toddler recut (source frames 24-112) and the pan cut-out.
Backbone B29 GrabCut (cv2.grabCut) + B31 (1 px inward feather, alpha only). No SAM model is installed: B30 NOT run.
Toddler method: twelve hand-set head ellipses (read off gridded 3.4x enlargements, every 8th frame, interpolated
linearly), grabCut deciding only the band between 0.72 and 1.15 of the ellipse; body and arm = the bright blob
(shirt and skin against the dark door) joined to it; the two bright door strips are kept out by hand-set column
rules and by a static model of the right strip. RGB is never touched. Pan: one hand-set ellipse + grabCut band,
every frame cut separately (source frames 13-42, where the pan stands still and no hand is in it)."""
import cv2, numpy as np, json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.abspath(os.path.join(CELL, '..', '..', 'sources', 'reach'))
IDS = dict(toddler='cd47717f-5187-5c9f-a94b-4336c872ccf6', hand='4f70731f-824b-526d-b904-039c22f196dd')
def frame(name, i): return cv2.imread(f'{SRC}/{name}/f{i:04d}.png')
KEYS = {24: (214, 79, 34, 43), 32: (210, 78, 36, 43), 40: (221, 88, 30, 42), 48: (218, 84, 32, 43), 56: (203, 80, 43, 42),
        64: (197, 80, 38, 49), 72: (189, 80, 36, 49), 80: (187, 80, 37, 49), 88: (184, 78, 38, 48), 96: (191, 77, 38, 50),
        104: (203, 78, 37, 50), 112: (206, 82, 37, 50), 122: (210, 81, 36, 50), 150: (210, 82, 36, 50)}
def ell(i):
    ks = sorted(KEYS); a = max(k for k in ks if k <= i); b = min(k for k in ks if k >= i)
    if a == b: return KEYS[a]
    t = (i - a) / (b - a); return tuple(KEYS[a][j] * (1 - t) + KEYS[b][j] * t for j in range(4))
def emask(shape, e, k):
    m = np.zeros(shape, np.uint8); cv2.ellipse(m, (int(round(e[0])), int(round(e[1]))), (int(round(e[2] * k)), int(round(e[3] * k))), 0, 0, 360, 255, -1); return m > 0
def fill(m):
    h, w = m.shape; ff = np.zeros((h + 2, w + 2), np.uint8); inv = (m == 0).astype(np.uint8) * 255; pad = cv2.copyMakeBorder(inv, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=255)
    cv2.floodFill(pad, None, (0, 0), 0); return m | pad[1:-1, 1:-1]
def toddler():
    A, B = 24, 150; G = {i: cv2.cvtColor(frame('toddler', i), cv2.COLOR_BGR2GRAY).astype(np.int32) for i in range(A, B + 1)}
    bgR = np.median(np.stack([G[i] for i in range(70, 101)]), 0)      # the right door strip while his head is left of it
    yy, xx = np.mgrid[0:240, 0:320]; masks = {}; recs = []
    for i in range(A, B + 1):
        img = frame('toddler', i); g = G[i]; e = ell(i); cx, cy, rx, ry = e
        ysh = cy + 0.78 * ry
        bright = g > 150
        body = bright & (yy >= ysh - 8) & (xx <= 252) & (xx >= 120)
        body &= (xx <= cx + rx + 10)
        if i >= 56: body &= ~((xx >= 224) & (np.abs(g - bgR) < 14) & (g < 215))
        arm = (g > 95) & (xx < min(cx - 0.55 * rx, 186)) & (xx >= 118) & (yy >= 30) & ~((xx >= 177) & (yy < 60))
        seedm = (body | arm).astype(np.uint8) * 255
        seedm = cv2.morphologyEx(seedm, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        gc = np.full(g.shape, cv2.GC_BGD, np.uint8)
        gc[emask(g.shape, e, 1.04)] = cv2.GC_PR_FGD; gc[emask(g.shape, e, 0.72)] = cv2.GC_FGD
        gc[emask(g.shape, (cx, cy + 0.55 * ry, 0.5 * rx, 0.62 * ry), 1.0)] = cv2.GC_FGD      # the neck, in shadow between head and collar
        gc[(yy < 26)] = cv2.GC_BGD
        gc[seedm > 0] = cv2.GC_FGD
        bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65)); cv2.grabCut(img, gc, None, bgd, fgd, 3, cv2.GC_INIT_WITH_MASK)
        m = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); keep = np.zeros_like(m)
        for j in range(1, n):       # the main body, plus a detached raised hand if motion blur has thinned the wrist
            if j == big or (st[j, cv2.CC_STAT_AREA] > 60 and st[j, cv2.CC_STAT_LEFT] < cx - 0.5 * rx and st[j, cv2.CC_STAT_TOP] > 30): keep[lab == j] = 255
        m = fill(keep); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        masks[i] = m
        al = np.minimum(cv2.GaussianBlur(m, (3, 3), 0), m); os.makedirs(f'{SRC}/cut2/toddler', exist_ok=True)
        cv2.imwrite(f'{SRC}/cut2/toddler/{i:04d}.png', np.dstack([img, al]))
        ys, xs = np.nonzero(m); c = np.nonzero(m[239])[0]
        recs.append(dict(id=f'toddler-{i:04d}', source_clip=IDS['toddler'], source_frame=i, source_time_s=round((i - 1) / 29.97, 3), camera='the source film camera; pose unknown',
            source_mask_sha1=hashlib.sha1(m.tobytes()).hexdigest()[:16], visible_surface_px=int((m > 0).sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
            missing_region=dict(missing='legs and feet below the source frame bottom edge', on_edge='bottom row y=239', columns=[int(c.min()), int(c.max())] if len(c) else None),
            occluded_by_self='the far arm and the far side of the head and body (turned away from the source camera)',
            proposed_unseen_surface=None, completion='none: the truncation is hidden below the film frame'))
    np.savez_compressed(f'{CELL}/layers/toddler_masks.npz', **{f'{i:04d}': masks[i] for i in masks}); return recs
PAN_E = (279, 153, 39, 33)   # hand-set: centre and radii of the pan (source px) incl. rim, without the handle
def pan():
    yy, xx = np.mgrid[0:240, 0:320]; masks = {}; recs = []
    for i in range(13, 43):
        img = frame('hand', i); gc = np.full(img.shape[:2], cv2.GC_BGD, np.uint8)
        gc[emask(gc.shape, PAN_E, 1.25)] = cv2.GC_PR_BGD; gc[emask(gc.shape, PAN_E, 1.02)] = cv2.GC_PR_FGD; gc[emask(gc.shape, PAN_E, 0.8)] = cv2.GC_FGD; gc[:, 314:] = cv2.GC_BGD      # the source's black right border
        bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65)); cv2.grabCut(img, gc, None, bgd, fgd, 3, cv2.GC_INIT_WITH_MASK)
        m = np.where((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.where(lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8)
        m = fill(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))); masks[i] = m
        al = np.minimum(cv2.GaussianBlur(m, (3, 3), 0), m); os.makedirs(f'{SRC}/cut2/pan', exist_ok=True); cv2.imwrite(f'{SRC}/cut2/pan/{i:04d}.png', np.dstack([img, al]))
        ys, xs = np.nonzero(m)
        recs.append(dict(id=f'pan-{i:04d}', source_clip=IDS['hand'], source_frame=i, source_time_s=round((i - 1) / 29.97, 3), camera='the source film camera; pose unknown',
            source_mask_sha1=hashlib.sha1(m.tobytes()).hexdigest()[:16], visible_surface_px=int((m > 0).sum()), bbox=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
            missing_region=dict(missing='the far outside wall and the underside of the pan; the handle (left out of the matte by choice); seeds under the top layer'),
            proposed_unseen_surface=None, completion='none'))
    np.savez_compressed(f'{CELL}/layers/pan_masks.npz', **{f'{i:04d}': masks[i] for i in masks}); return recs
if __name__ == '__main__':
    p = f'{CELL}/layers/s039_records.json'; old = json.load(open(p))
    old['toddler'] = toddler(); old['pan'] = pan(); json.dump(old, open(p, 'w'), indent=0); print({k: len(v) for k, v in old.items()})
