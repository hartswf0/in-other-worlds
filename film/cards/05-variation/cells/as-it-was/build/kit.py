"""Reusable run-1 kit (cells 2, 4, 5 may import this: sys.path.insert(0, '<card>/cells/as-it-was/build'); import kit).
Everything a body-drawing call needs comes from trace.json; nothing is drawn that is not a trace entry."""
import os, json, math, random
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
import sys; sys.path.insert(0, CARD)
import stage
KIT = json.load(open(os.path.join(CELL, 'kit.json'))); TRACE = json.load(open(os.path.join(CELL, 'trace.json')))['entries']
BY_ID = {t['id']: t for t in TRACE}; BY_K = {t['src_frame']: t for t in TRACE}
_cache = {}
def sprite(rel):
    if rel not in _cache:
        im = cv2.imread(os.path.join(CELL, rel), cv2.IMREAD_UNCHANGED)
        if im.ndim == 3 and im.shape[2] == 2: im = np.dstack([im[..., 0], im[..., 0], im[..., 0], im[..., 1]])   # stored grey+alpha
        _cache[rel] = im
    return _cache[rel]
def canvas(): return np.full((stage.H, stage.W, 3), stage.PAPER, np.float32)   # RGB float
def _place(img, rgba, pivot_px, world, wscale, cam, mirrored, gain=1.0):
    """composite a grey+alpha cut-out: uniform scale only (no warping). returns the screen position of the pivot and the placed alpha/offset."""
    s, tx, ty = cam; k = wscale * s / 4.0
    spr = rgba[:, ::-1] if mirrored else rgba; px = (rgba.shape[1] - 1 - pivot_px[0]) if mirrored else pivot_px[0]; py = pivot_px[1]
    h, w = spr.shape[:2]; nw, nh = max(1, int(round(w * k))), max(1, int(round(h * k)))
    r = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    sx, sy = world[0] * s + tx, world[1] * s + ty; x0 = int(round(sx - px * nw / w)); y0 = int(round(sy - py * nh / h))
    return r, x0, y0, (x0 + px * nw / w, y0 + py * nh / h)
def _blit(img, col, a, x0, y0):
    H, W = img.shape[:2]; h, w = a.shape; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    aa = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None]; c = col[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0] if isinstance(col, np.ndarray) else np.array(col, np.float32)
    img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - aa) + c * aa
def draw_body(img, tid, cam=(1.0, 0.0, 0.0), world=None, log=None, f=None):
    """the one filled body: photographic cut-out in its own greys, pivot on the trace position."""
    t = BY_ID[tid]; w = world if world is not None else t['world']
    r, x0, y0, piv = _place(img, sprite(t['sprite']), t['pivot_px'], w, t['scale'], cam, t['mirrored'])
    g = r[..., :3].astype(np.float32)[..., ::-1] * t.get('print_gain', 1.0); _blit(img, g, r[..., 3].astype(np.float32) / 255.0, x0, y0)
    if log is not None: log.append(dict(frame=f, kind='body', trace_id=tid, pivot_screen=[round(piv[0], 2), round(piv[1], 2)], cam=list(cam), drawn_len=round(t['length_src'] * t['scale'] * cam[0], 2)))
    return piv
def draw_outline(img, tid, cam=(1.0, 0.0, 0.0), world=None, vel=None, log=None, f=None, wmax=None):
    """an earlier position/version: open dark-green contour of the same matte, heaviest on the trailing side, nothing inside."""
    t = BY_ID[tid]; w = world if world is not None else t['world']; v = vel if vel is not None else t['vel']; o = KIT['outline']
    r, x0, y0, piv = _place(img, sprite(t['sprite']), t['pivot_px'], w, t['scale'], cam, t['mirrored'])
    m = (r[..., 3] > 127).astype(np.uint8); m = np.pad(m, 1); d = cv2.distanceTransform(m, cv2.DIST_L2, 5)[1:-1, 1:-1]
    yy, xx = np.mgrid[0:r.shape[0], 0:r.shape[1]]; th = np.degrees(np.arctan2(yy + y0 - piv[1], xx + x0 - piv[0])); tr = math.degrees(math.atan2(-v[1], -v[0]))
    dl = np.abs((th - tr + 180) % 360 - 180); span = o['span_deg']
    wd = (wmax or o['max_width']) * cam[0] * np.cos(np.radians(np.clip(dl, 0, span) * 90.0 / span)) ** 0.8
    a = np.clip(wd - d + 0.5, 0, 1) * (d > 0) * np.clip(wd, 0, 1)
    _blit(img, tuple(float(c) for c in stage.GREEN), a.astype(np.float32), x0, y0)
    if log is not None: log.append(dict(frame=f, kind='outline', trace_id=tid, pivot_screen=[round(piv[0], 2), round(piv[1], 2)], cam=list(cam)))
def draw_mast(img, cam=(1.0, 0.0, 0.0)):
    M = KIT['mast']; top = sprite(M['top']); sh = sprite(M['shaft']); S = M['scale']; A = M['hold_point_world']
    tipx = M['top_tip_px'][0]; hb = M['hold_below_tip_src']
    # mirrored: world x of tip = A.x + hb.x*S (hold point is hb.x left of the tip in source -> right of... mirrored)
    tip_w = (A[0] + hb[0] * S, A[1] - hb[1] * S)
    r, x0, y0, _ = _place(img, top, (tipx, 0), tip_w, S, cam, True); _blit(img, r[..., :3].astype(np.float32), r[..., 3].astype(np.float32) / 255.0, x0, y0)
    yb = tip_w[1] + top.shape[0] / 4.0 * S; xc = tip_w[0] + (tipx - M['top_raw']['bottom_centre_px']) / 4.0 * S      # mirrored: +x in source is -x on stage
    while yb < 1100:
        r, x0, y0, _ = _place(img, sh, (M['shaft_raw']['top_centre_px'], 0), (xc, yb), S, cam, True); _blit(img, r[..., :3].astype(np.float32), r[..., 3].astype(np.float32) / 255.0, x0, y0)
        yb += sh.shape[0] / 4.0 * S - 1; xc += (M['shaft_raw']['top_centre_px'] - M['shaft_raw']['bottom_centre_px']) / 4.0 * S
def draw_climb(img, tid, cam, log=None, f=None):
    """close shot of the climb: the man with his own stretch of ladder (one cut-out), pivot = the man's centroid on the trace."""
    t = BY_ID[tid]; r, x0, y0, piv = _place(img, sprite(t['ladder_sprite']), t['ladder_pivot_px'], t['world'], t['scale'], cam, False)
    _blit(img, r[..., :3].astype(np.float32)[..., ::-1], r[..., 3].astype(np.float32) / 255.0, x0, y0)
    if log is not None: log.append(dict(frame=f, kind='body', trace_id=tid, pivot_screen=[round(piv[0], 2), round(piv[1], 2)], cam=list(cam), drawn_len=round(t['length_src'] * t['scale'] * cam[0], 2)))
    return piv
def draw_attendant(img, i, cam=(1.0, 0.0, 0.0), log=None, f=None):
    At = KIT['attendant']; fr = At['frames']; n = len(fr); j = i % (2 * n - 2); j = j if j < n else 2 * n - 2 - j; a = fr[j]
    r, x0, y0, piv = _place(img, sprite(a['sprite']), a['feet_px'], At['feet_world'], At['scale'], cam, False)
    _blit(img, r[..., :3].astype(np.float32), r[..., 3].astype(np.float32) / 255.0, x0, y0)
    if log is not None: log.append(dict(frame=f, kind='attendant', trace_id=a['id']))
_JETS = None
def draw_splash(img, t, cam=(1.0, 0.0, 0.0)):
    """HANDMADE splash: seeded jets thrown up from the top of the disc; each jet is an open green stroke (the last part of a ballistic
    droplet path), heavy at its tail and thinning to nothing at its tip. t = frames since the head went in. Draw BEFORE rings and disc."""
    global _JETS
    if _JETS is None:
        rnd = random.Random(KIT['splash']['seed']); _JETS = []
        for i in range(34):
            a = math.radians(-90 + rnd.uniform(-58, 58)); bx = stage.DISC_C[0] - 30 + 0.75 * stage.DISC_R * math.sin(a + math.pi / 2) ; by = stage.DISC_C[1] - stage.DISC_R * 0.72
            sp = rnd.uniform(9, 21); _JETS.append((bx, by, sp * math.cos(a) * 0.55, sp * math.sin(a), rnd.uniform(0, 10), rnd.uniform(2.0, 4.5)))
    s, tx, ty = cam; G = 0.62; big = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR); col = tuple(float(c) for c in stage.GREEN)
    for (bx, by, vx, vy, dly, w0) in _JETS:
        tt = t - dly
        if tt <= 0: continue
        pts = []
        for q in np.linspace(max(0.0, tt - 5.0), tt, 10):
            pts.append(((bx + vx * q) * s + tx, (by + vy * q + 0.5 * G * q * q) * s + ty))
        if pts[-1][1] > (by + 30) * s + ty and vy + G * tt > 0: continue    # fallen back in
        for j in range(len(pts) - 1):
            w = w0 * s * (1 - j / (len(pts) - 1.0))
            if w < 0.35: continue
            cv2.line(big, (int(pts[j][0] * 2 * 16), int(pts[j][1] * 2 * 16)), (int(pts[j + 1][0] * 2 * 16), int(pts[j + 1][1] * 2 * 16)), col, max(1, int(round(w * 2))), cv2.LINE_AA, 4)
    img[:] = cv2.resize(big, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_AREA)
def finish(img, gf, cam=(1.0, 0.0, 0.0)):
    """rings and disc from the frozen stage module, drawn last; gf = GLOBAL frame."""
    from PIL import Image
    im = stage.draw_rings_and_disc(Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)), gf, cam, ss=2)
    return np.asarray(im)
