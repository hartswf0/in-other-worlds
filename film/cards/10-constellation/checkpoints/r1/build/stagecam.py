#!/usr/bin/env python3
"""stagecam.py (film level, card 10). Re-stages cell held-ring's scene package at another camera.
 record(f, cam): pure data for one frame (band nodes, per-layer file, hash, 2x3 matrix) read from cells/held-ring/package + layers.
 composite(rec): image from that data alone. film.py uses both; rebuild_shot.py uses composite() on records read from ledger.json.
 The placement arithmetic is the same as cells/held-ring/build/render.py (pegs, flip, pivot, ring matte); nothing is re-cut here."""
import numpy as np, cv2, json, os, math, hashlib
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CELL = os.path.join(CARD, 'cells', 'held-ring')
PAPER = (251, 244, 232); INK = (30, 30, 24); W = 960; LINE = 1.6
_s = None; _b = None

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def T(x, y): m = np.eye(3); m[0, 2] = x; m[1, 2] = y; return m
def Sc(a, b): m = np.eye(3); m[0, 0] = a; m[1, 1] = b; return m
def Rt(deg): a = math.radians(deg); m = np.eye(3); m[:2, :2] = [[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]; return m

def package():
    global _s, _b
    if _s is None:
        _s = json.load(open(f'{CELL}/package/scene.json')); _b = np.load(f'{CELL}/package/band.npz')
    return _s, _b

def record(f, cam):
    """cam = dict(scale=px per card px, centre=[x, y] card px)"""
    s, B = package(); n = int(B['n'][f])
    root = T(W / 2, W / 2) @ Sc(cam['scale'], cam['scale']) @ T(-cam['centre'][0], -cam['centre'][1])
    rec = dict(sim_frame=int(f), camera=cam, band=dict(source='cells/held-ring/package/band.npz', source_sha=sha(f'{CELL}/package/band.npz'), closed=bool(B['joined'][f]),
               nodes_card_px=[[round(float(a), 4), round(float(b), 4)] for a, b in B['x'][f][:n]], line_card_px=LINE,
               roundness=float(B['shape'][f]), grips=[bool(v) for v in B['grip'][f]]), layers=[])
    for w in ['halt', 'mark', 'haul', 'child']:
        h = s['holders'][w]; p = s['pegs'][w][f]; sc = h['height'] / h['src_h']
        path = f"cells/held-ring/layers/{w}/{p['drawing']:04d}.png"
        tw = cv2.imread(os.path.join(CARD, path), cv2.IMREAD_UNCHANGED).shape[1]
        flip = Sc(-1, 1) @ T(-(tw - 1), 0) if h['flip'] else np.eye(3)
        pv = np.array([p['pivot'][0], p['pivot'][1], 1.0]); pvf = flip @ pv
        M = root @ T(*p['pos']) @ Rt(p['rot']) @ Sc(sc, sc) @ T(-pvf[0], -pvf[1]) @ flip
        rec['layers'].append(dict(id=f'{w}@{f}', world=w, operator=h['op'], file=path, sha256_16=sha(os.path.join(CARD, path)), source_frame=int(p['drawing']),
                                  matrix_2x3=[[float(v) for v in r] for r in M[:2]], mask='alpha channel of the file (cv2 threshold + grabCut, binary), thresholded at 128 after warp; minus the ring matte',
                                  gripping=bool(p['gripping']), grip_card_px=[float(p['pos'][0]), float(p['pos'][1])], parents=[f'SRC-{w}', 'BAND']))
    return rec

def band_screen(rec):
    cam = rec['camera']; x = np.array(rec['band']['nodes_card_px'], np.float64); cl = rec['band']['closed']
    P = (x - np.array(cam['centre'])) * cam['scale'] + W / 2; k = len(P)
    if k >= 4:  # Catmull-Rom through the nodes, as in the cell
        idx = np.arange(k if cl else k - 1); p0 = P[(idx - 1) % k if cl else np.maximum(idx - 1, 0)]; p1 = P[idx]; p2 = P[(idx + 1) % k]; p3 = P[(idx + 2) % k if cl else np.minimum(idx + 2, k - 1)]
        tt = np.array([0, 0.25, 0.5, 0.75])[None, :, None]
        c = 0.5 * ((2 * p1[:, None]) + (-p0 + p2)[:, None] * tt + (2 * p0 - 5 * p1 + 4 * p2 - p3)[:, None] * tt ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3)[:, None] * tt ** 3)
        P = c.reshape(-1, 2) if cl else np.vstack([c.reshape(-1, 2), P[-1:]])
    return P

def composite(rec, want_masks=False):
    cam = rec['camera']; img = np.full((W, W, 3), PAPER[::-1], np.uint8)
    scr = band_screen(rec); poly = np.round(scr * 16).astype(np.int32); lw = rec['band']['line_card_px'] * cam['scale']
    inside = np.zeros((W, W), np.uint8)
    if rec['band']['closed']: cv2.fillPoly(inside, [poly], 255, cv2.LINE_8, 4)
    keep = cv2.erode(inside, np.ones((5, 5), np.uint8)) == 0          # ring matte: holders exist only outside the band
    cv2.polylines(img, [poly], rec['band']['closed'], INK[::-1], max(1, int(round(lw))), cv2.LINE_AA, 4)
    cover = np.zeros((W, W), np.uint8)
    for L in rec['layers']:
        t = cv2.imread(os.path.join(CARD, L['file']), cv2.IMREAD_UNCHANGED); assert sha(os.path.join(CARD, L['file'])) == L['sha256_16'], L['file']
        M = np.array(L['matrix_2x3'], np.float64)
        col = cv2.warpAffine(t[..., :3], M, (W, W), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpAffine(t[..., 3], M, (W, W), flags=cv2.INTER_LINEAR, borderValue=0) >= 128
        a &= keep; img[a] = col[a]; cover[a] = 255
    if want_masks:
        k = max(1, int(round(lw / 2))); inner = cv2.erode(inside, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
        region = cv2.erode(inner, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0     # enclosed region shrunk 6 px
        return img, cover, region
    return img
