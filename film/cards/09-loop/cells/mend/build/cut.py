#!/usr/bin/env python3
"""Cell 'mend': cut the 1956 glass rod (clip b9bbcf68) and the 1956 spider (clip 8a8be5c4) out of the footage, frame by frame.
B29 GrabCut + B31 matte feather; no SAM model is installed (B30 not run). Also measures the real thread's spring-back (S111 reference).
Rerun: python3 build/cut.py   (extracts frames with ffmpeg into sources/mend if absent)"""
import os, sys, json, glob, math, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = CARD + '/sources/mend'; CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips'
ROD_ID = 'b9bbcf68-2f2a-504d-820d-f7053de9821f'; SP_ID = '8a8be5c4-8f70-54bc-a26c-af72609fd628'
for name, cid in (('rod', ROD_ID), ('spider', SP_ID)):
    os.makedirs(f'{SRC}/{name}', exist_ok=True)
    if not glob.glob(f'{SRC}/{name}/*.png'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CLIPS}/{cid}.mp4', f'{SRC}/{name}/%04d.png'], check=True)
os.makedirs(CELL + '/layers/rod', exist_ok=True); os.makedirs(CELL + '/layers/spider', exist_ok=True)
log = dict(method='cv2.grabCut (GC_INIT_WITH_MASK, 3 iterations) seeded from a geometric/top-hat prior, largest component kept, 1.2 px Gaussian feather on alpha; no SAM model installed', rod=[], spider=[])

# ---------------- rod: frames 9..130 (it advances along its own axis through the web) ----------------
ROD_FR = list(range(10, 131, 2))
def rod_axis(g):
    th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    bw = (th > 28).astype(np.uint8) * 255
    L = cv2.HoughLinesP(bw, 1, np.pi / 360, 60, minLineLength=110, maxLineGap=14)
    best = None
    if L is not None:
        for x0, y0, x1, y1 in np.asarray(L).reshape(-1, 4):
            if y1 < y0: x0, y0, x1, y1 = x1, y1, x0, y0
            ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            if 40 < ang < 62:
                ln = math.hypot(x1 - x0, y1 - y0)
                if best is None or ln > best[0]: best = (ln, x0, y0, x1, y1, ang)
    return best, th
rod_rows = []
for fi in ROD_FR:
    im = cv2.imread(f'{SRC}/rod/{fi:04d}.png'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    best, th = rod_axis(g)
    if best is None: continue
    _, x0, y0, x1, y1, ang = best
    d = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))]); n = np.array([-d[1], d[0]])
    p0 = np.array([x0, y0], float)
    # the Hough line is one bright edge of the rod; find the rod centre by the profile across the axis
    ss = np.arange(-40, 420, 1.0); best_off = 0; best_v = -1
    for off in np.arange(-14, 14.5, 1.0):
        pts = p0[None] + ss[:, None] * d[None] + off * n[None]
        ok = (pts[:, 0] >= 0) & (pts[:, 0] < 640) & (pts[:, 1] >= 0) & (pts[:, 1] < 480)
        v = th[pts[ok, 1].astype(int), pts[ok, 0].astype(int)].astype(float).mean() if ok.sum() > 50 else 0
        # centre = between two bright edges: score a 13 px wide band
        if v > best_v: best_v, best_off = v, off
    # tip: walk down the axis; last place where a 16 px band still holds sharp bright pixels
    band = lambda s: [th[int(q[1]), int(q[0])] if (0 <= q[0] < 640 and 0 <= q[1] < 480) else 0 for q in (p0 + s * d + o * n for o in range(-9, 10))]
    prof = np.array([np.max(band(s)) for s in np.arange(0, 700, 1.0)])
    run = np.convolve((prof > 30).astype(float), np.ones(14) / 14, 'same')
    idx = np.nonzero(run > 0.5)[0]
    # last index of the first contiguous run starting near the hough segment
    tip_s = 0
    for s in range(int(np.hypot(x1 - x0, y1 - y0)) - 5, 699):
        if run[s] < 0.35: tip_s = s; break
    tip = p0 + tip_s * d
    rod_rows.append(dict(src=fi, ang=ang, tip=tip.tolist(), p0=p0.tolist()))
# robust axis: median angle; edge offset resolved by grabCut inside a generous band
angs = np.array([r['ang'] for r in rod_rows]); A = float(np.median(angs))
d = np.array([math.cos(math.radians(A)), math.sin(math.radians(A))]); n = np.array([-d[1], d[0]])
kept = []
for r in rod_rows:
    if abs(r['ang'] - A) > 4: continue
    fi = r['src']; im = cv2.imread(f'{SRC}/rod/{fi:04d}.png'); tip = np.array(r['tip'])
    yy, xx = np.mgrid[0:480, 0:640]; rel = np.stack([xx - tip[0], yy - tip[1]], -1).astype(np.float32)
    along = rel @ d; across = rel @ n
    m = np.full((480, 640), cv2.GC_BGD, np.uint8)
    m[(np.abs(across) < 15) & (along < 8)] = cv2.GC_PR_BGD
    m[(np.abs(across) < 9) & (along < 4)] = cv2.GC_PR_FGD
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); th = cv2.morphologyEx(g, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    m[(np.abs(across) < 9) & (along < 4) & (th > 40)] = cv2.GC_FGD
    try:
        cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK)
    except cv2.error: continue
    fg = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    nlab, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    if nlab < 2: continue
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); fg = (lab == k).astype(np.uint8)
    if fg.sum() < 1500: continue
    # true tip = furthest matte pixel along the axis
    al = along[fg > 0]; tip_true = tip + float(al.max()) * d
    alpha = cv2.GaussianBlur(fg.astype(np.float32) * 255, (0, 0), 1.2)
    # canonical layer: rotate so the rod points straight down (+y), tip at (60, 560) in a 120x600 strip
    R = cv2.getRotationMatrix2D((float(tip_true[0]), float(tip_true[1])), A - 90, 1.0); R[:, 2] += np.array([60, 560]) - tip_true
    rgba = np.dstack([im, alpha.astype(np.uint8)])
    out = cv2.warpAffine(rgba, R, (120, 600), flags=cv2.INTER_LINEAR, borderValue=0)
    widths = (out[..., 3] > 128).sum(1); vis = np.nonzero(widths > 3)[0]
    if len(vis) < 80: continue
    cv2.imwrite(f'{CELL}/layers/rod/{fi:04d}.png', out)
    kept.append(dict(src=fi, tip_src=[round(float(v), 1) for v in tip_true], visible_len=int(560 - vis.min()), mean_width=round(float(widths[vis].mean()), 1), area=int(fg.sum())))
log['rod'] = dict(axis_deg=A, frames=kept, canonical='120x600 RGBA, rod pointing down, tip at (60,560)')
print('rod mattes', len(kept))

# ---------------- spider: frames 398..452 (r1: background-difference prior, grey patches dropped, shape jumps rejected) ----------------
for q in glob.glob(CELL + '/layers/spider/*.png'): os.remove(q)
prev = None; sp = []; cand = []
K3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)); K5 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); K7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
for fi in range(398, 453):
    im = cv2.imread(f'{SRC}/spider/{fi:04d}.png'); g8 = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); g = g8.astype(np.float32)
    bgl = cv2.GaussianBlur(g, (0, 0), 25); hp = g - bgl
    sm = cv2.GaussianBlur(hp, (0, 0), 6); yy, xx = np.mgrid[0:480, 0:640]
    if prev is not None: sm = sm - 0.15 * np.hypot(xx - prev[0], yy - prev[1])
    else: sm[:, 330:] = -99; sm[:120] = -99
    cy, cx = np.unravel_index(np.argmax(sm), sm.shape); prev = (cx, cy)
    # the spider is lighter than the water behind it: difference from a wide median of the frame (the median does not see legs)
    bgm = cv2.medianBlur(g8, 81).astype(np.float32); diff = cv2.GaussianBlur(g, (0, 0), 0.8) - bgm
    rr = np.hypot(xx - cx, yy - (cy - 25))
    light = ((diff > 11) & (rr < 135)).astype(np.uint8)
    core = (np.hypot((xx - cx) / 30.0, (yy - (cy - 28)) / 52.0) < 1).astype(np.uint8)            # abdomen and cephalothorax (dark stripes included)
    seed = cv2.morphologyEx(light | core, cv2.MORPH_CLOSE, K5)
    nlab, lab = cv2.connectedComponents(seed); seed = (lab == lab[cy, cx]).astype(np.uint8)
    m = np.full((480, 640), cv2.GC_BGD, np.uint8); m[cv2.dilate(seed, K7) > 0] = cv2.GC_PR_BGD; m[seed > 0] = cv2.GC_PR_FGD
    m[(seed > 0) & (diff > 22)] = cv2.GC_FGD; m[np.hypot(xx - cx, yy - cy) < 14] = cv2.GC_FGD
    try: cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 3, cv2.GC_INIT_WITH_MASK)
    except cv2.error: continue
    fg = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    # drop the grey background component: a matte pixel must be lighter than the water or belong to the body core
    fg = fg & ((diff > 7).astype(np.uint8) | cv2.erode(core, K5))
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, K3)
    nlab, lab = cv2.connectedComponents(fg); fg = (lab == lab[cy, cx]).astype(np.uint8) if lab[cy, cx] else fg * 0
    cand.append((fi, im, fg, cx, cy))
# reject shape jumps: a matte whose overlap (IoU, abdomen-aligned) with BOTH its kept neighbours' shapes is low, or whose area is far from the running median
def canon(fg, cx, cy): return cv2.warpAffine(fg, np.float32([[1, 0, 170 - cx], [0, 1, 195 - cy]]), (340, 340))
areas = np.array([c[2].sum() for c in cand], float); med = np.median(areas); rejected = []
keep = []
for i, (fi, im, fg, cx, cy) in enumerate(cand):
    c = canon(fg, cx, cy)
    if not (0.6 * med < areas[i] < 1.5 * med): rejected.append(dict(src=fi, why='area %d against median %d' % (areas[i], med))); continue
    if keep:
        pc = keep[-1][5]; iou = (c & pc).sum() / max(1, (c | pc).sum())
        if iou < 0.42 and fi - keep[-1][0] <= 2: rejected.append(dict(src=fi, why='IoU %.2f with previous kept matte' % iou)); continue
    keep.append((fi, im, fg, cx, cy, c))
for fi, im, fg, cx, cy, c in keep:
    alpha = cv2.GaussianBlur(fg.astype(np.float32) * 255, (0, 0), 0.8)
    rgba = np.dstack([im, alpha.astype(np.uint8)])
    out = cv2.warpAffine(rgba, np.float32([[1, 0, 170 - cx], [0, 1, 195 - cy]]), (340, 340), borderValue=0)
    cv2.imwrite(f'{CELL}/layers/spider/{fi:04d}.png', out)
    ys, xs = np.nonzero(c)
    sp.append(dict(src=fi, abdomen=[int(cx), int(cy)], area=int(fg.sum()), half_width_layer_px=[int(170 - xs.min()), int(xs.max() - 170)], extent_y_layer_px=[int(ys.min()), int(ys.max())]))
log['spider'] = dict(frames=sp, rejected=rejected, canonical='340x340 RGBA, abdomen at (170,195), head up',
                     method='seed = lighter than an 81 px median of the frame by 11 grey levels, joined to an elliptical body core, component holding the abdomen; cv2.grabCut from that seed; pixels within 7 levels of the water dropped unless in the core; 3 px opening; frames whose shape jumps (IoU with the previous kept matte under 0.42, or area outside 0.6-1.5 of the median) rejected')
print('spider mattes', len(sp), 'rejected', len(rejected), rejected)
json.dump(log, open(CELL + '/layers/mattes.json', 'w'), indent=1)

# contact sheets of the mattes on paper
def sheet(dirname, out, w, h, cols):
    ps = sorted(glob.glob(f'{CELL}/layers/{dirname}/*.png')); ims = []
    for p in ps[::max(1, len(ps) // 48)][:48]:
        a = cv2.imread(p, cv2.IMREAD_UNCHANGED); al = a[..., 3:4] / 255.0
        c = (np.array([231, 242, 250]) * (1 - al) + a[..., :3] * al).astype(np.uint8); c = cv2.resize(c, (w, h)); cv2.putText(c, p[-8:-4], (2, 12), 0, 0.4, (0, 0, 255), 1); ims.append(c)
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]))
sheet('rod', SRC + '/sheets/cut_rod.jpg', 80, 400, 12); sheet('spider', SRC + '/sheets/cut_spider.jpg', 220, 220, 8)
