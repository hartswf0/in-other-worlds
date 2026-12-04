"""Climb (192-265), mast (frames 300 and 392), splash (512-700), attendant (520-704 step 4).
threshold + hand rules (rail cut line, hand polygon, difference matte) + cv2.grabCut.  No SAM model is installed."""
from common import *
for d in ('climb', 'attendant'): os.makedirs(os.path.join(LAY, d), exist_ok=True)
def sheet(dirn, ks, out, cell=200, cols=10):
    tiles = []
    for k in ks:
        im = cv2.imread(os.path.join(LAY, dirn, 'f%03d.png' % k), -1); t = np.full((cell, cell, 3), (232, 244, 251), np.uint8)
        if im is None: continue
        h, w = im.shape[:2]; s = min(1.0, (cell - 10) / max(h, w)); im = cv2.resize(im, None, fx=s, fy=s); h, w = im.shape[:2]
        a = im[..., 3:4] / 255.0; y0 = (cell - h) // 2; x0 = (cell - w) // 2; t[y0:y0 + h, x0:x0 + w] = (t[y0:y0 + h, x0:x0 + w] * (1 - a) + im[..., :3] * a).astype(np.uint8)
        cv2.putText(t, str(k), (4, 14), 0, 0.45, (0, 0, 200), 1); tiles.append(t)
    while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(os.path.join(SRC, out), np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]), [1, 85])
def mast_cols(dark, lo=0.45):
    """columns of the mast: dark in a large share of all rows"""
    f = dark.mean(0); xs = np.nonzero(f > lo * f.max())[0]; return xs
# ---------- climb: the man is right of the mast's right rail
out = {}; prev = np.array([180.0, 150.0])
for k in range(193, 266):
    g = raw(k); dark = (g < 120).astype(np.uint8)
    band = dark[:, 130:230]; f = cv2.GaussianBlur(band.mean(0).reshape(1, -1).astype(np.float32), (0, 0), 1).ravel(); xs = np.nonzero(f > 0.35)[0]
    rail = 130 + int(xs.max()) if len(xs) else int(prev[0]) - 6
    m = dark.copy(); m[:, :rail + 2] = 0
    win = np.zeros_like(m); cv2.rectangle(win, (rail, int(prev[1]) - 26), (rail + 30, int(prev[1]) + 26), 1, -1); m &= win
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2: print('climb lost', k); continue
    b = 1 + np.argmax(st[1:, 4]); m0 = (lab == b).astype(np.uint8)
    if m0.sum() < 60: print('climb small', k); continue
    ys, xs = np.nonzero(m0); box = (max(0, xs.min() - 6), max(0, ys.min() - 6), min(320, xs.max() + 7), min(240, ys.max() + 7))
    L, al = refine(g, m0, box)
    c, ang, ln, wd = axis_of(al); cs = np.array([box[0], box[1]]) + c / UP; prev = 0.6 * prev + 0.4 * cs
    save_la(os.path.join(LAY, 'climb', 'f%03d.png' % k), L, al)
    # the same man with his stretch of ladder (for the close shot): dark threshold in a hand window around him
    wx0, wx1, wy0, wy1 = max(0, rail - 26), min(320, rail + 30), max(0, int(cs[1]) - 62), min(240, int(cs[1]) + 62)
    dk = (g[wy0:wy1, wx0:wx1] < 108).astype(np.float32)
    full = np.zeros(g.shape, np.float32); full[box[1]:box[3], box[0]:box[2]] = cv2.resize(al, (box[2] - box[0], box[3] - box[1]), interpolation=cv2.INTER_AREA) / 255.0
    dk = np.maximum(dk, full[wy0:wy1, wx0:wx1])
    yy = np.arange(wy1 - wy0, dtype=np.float32)[:, None]; dk = dk * np.clip(yy / 10.0, 0, 1) * np.clip((wy1 - wy0 - 1 - yy) / 10.0, 0, 1)
    LG = cv2.resize(g[wy0:wy1, wx0:wx1], None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC); LA = np.clip(cv2.GaussianBlur(cv2.resize(dk, None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR), (0, 0), 1.0) * 1.4 * 255, 0, 255).astype(np.uint8)
    os.makedirs(os.path.join(LAY, 'climb_ladder'), exist_ok=True); save_la(os.path.join(LAY, 'climb_ladder', 'f%03d.png' % k), LG, LA)
    out[k] = dict(src_frame=k, box=[int(v) for v in box], pivot_px=[round(float(c[0]), 2), round(float(c[1]), 2)], centroid_src=[round(float(cs[0]), 2), round(float(cs[1]), 2)], rail_x=rail,
                  ladder_pivot_px=[round(float((cs[0] - wx0) * UP), 2), round(float((cs[1] - wy0) * UP), 2)],
                  angle=round(ang, 2), length_src=round(ln / UP, 2), width_src=round(wd / UP, 2), area=int((al > 127).sum()), method='threshold<120 + hand rule (cut at the mast right rail) + largest component + grabCut')
json.dump(out, open(os.path.join(SRC, 'climb_raw.json'), 'w'), indent=0); sheet('climb', sorted(out)[::2], 'dbg_climb.jpg')
# ---------- mast: top from frame 300 (spire, head, the place he stands), shaft from frame 392
fl = {int(k): v for k, v in json.load(open(os.path.join(SRC, 'flight_raw.json'))).items()}
def mast_piece(k, name, cut_left):
    g = raw(k); dark = (g < 150).astype(np.uint8); dark[:, :cut_left] = 0
    f = dark.mean(0); xc = int(np.argmax(np.convolve(f, np.ones(14), 'same'))); x0, x1 = max(cut_left, xc - 16), min(320, xc + 16)
    m = np.zeros_like(dark); m[:, x0:x1] = dark[:, x0:x1]; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    for i in range(1, n):
        if st[i, 4] < 6: m[lab == i] = 0
    ys, xs = np.nonzero(m); box = (x0, int(ys.min()), x1, int(ys.max()) + 1)
    G = cv2.resize(g[box[1]:box[3], box[0]:box[2]], None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    A = cv2.resize(m[box[1]:box[3], box[0]:box[2]].astype(np.float32), None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
    A = np.clip(cv2.GaussianBlur(A, (0, 0), 1.0) * 1.6 * 255, 0, 255).astype(np.uint8); save_la(os.path.join(LAY, name), G, A)
    return dict(src_frame=k, box=[int(v) for v in box], xc=xc, method='threshold<150 in the mast column band, specks removed; diver side cut by hand line')
cx300 = fl[300]['centroid_src'][0]
mt = mast_piece(300, 'mast_top.png', int(cx300 + 16)); ms = mast_piece(392, 'mast_shaft.png', 270)
json.dump(dict(top=mt, shaft=ms, diver300_centroid_src=fl[300]['centroid_src']), open(os.path.join(SRC, 'mast_raw.json'), 'w')); print('mast', mt, ms)
# ---------- splash: a luma key and a difference matte of frames 512-700 were both tried and rejected (bright spray on bright ground: the matte took the whole band). See notes.md.
# ---------- attendant: hand-cut polygon (drawn on frame 560), shifted to each frame's dark core, then grabCut inside it
POLY = np.array([(165, 42), (172, 42), (175, 50), (173, 56), (186, 62), (189, 80), (185, 98), (184, 112), (181, 135), (179, 158), (160, 158), (160, 135), (157, 112), (157, 98), (154, 80), (156, 62), (164, 56), (162, 50)], np.float32)
def core_x(g): 
    d = (g[100:118, 140:215] < 80).astype(np.float32); xs = np.nonzero(d.sum(0) > 4)[0]; return 140 + xs.mean() if len(xs) else None
cx0 = core_x(raw(560)); out = {}
for k in range(520, 705, 4):
    g = raw(k); cx = core_x(g)
    if cx is None: continue
    P = POLY + np.array([cx - cx0, 0]); m0 = np.zeros(g.shape, np.uint8); cv2.fillPoly(m0, [P.astype(np.int32)], 1)
    x0, y0, x1, y1 = int(P[:, 0].min()) - 8, 34, int(P[:, 0].max()) + 9, 166
    L, al = refine(g, m0, (x0, y0, x1, y1), iters=1)
    hard = cv2.resize(m0[y0:y1, x0:x1], None, fx=UP, fy=UP, interpolation=cv2.INTER_NEAREST); hard = cv2.dilate(hard, np.ones((9, 9), np.uint8))
    al = (al * cv2.GaussianBlur(hard.astype(np.float32), (0, 0), 2) * np.clip((196.0 - cv2.GaussianBlur(L, (0, 0), 1.5).astype(np.float32)) / 30.0, 0, 1)).astype(np.uint8)   # hand key: drop the bright ground caught inside the polygon
    if (al > 127).sum() < 0.5 * hard.sum(): al = np.clip(cv2.GaussianBlur(cv2.resize(m0[y0:y1, x0:x1], None, fx=UP, fy=UP).astype(np.float32), (0, 0), 2) * 255, 0, 255).astype(np.uint8); how = 'hand polygon only (grabCut collapsed)'
    else: how = 'hand polygon + grabCut'
    save_la(os.path.join(LAY, 'attendant', 'f%03d.png' % k), L, al)
    ys, xs = np.nonzero(al > 127); out[k] = dict(src_frame=k, box=[x0, y0, x1, y1], feet_px=[float(xs[ys > ys.max() - 30].mean()), float(ys.max())], top_px=float(ys.min()), area=int((al > 127).sum()), method=how)
json.dump(out, open(os.path.join(SRC, 'attendant_raw.json'), 'w'), indent=0); sheet('attendant', sorted(out), 'dbg_att.jpg', 260, 12)
print('climb', len(json.load(open(os.path.join(SRC, 'climb_raw.json')))), 'attendant', len(out))
