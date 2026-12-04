"""Drawing for cell chorus. Outlines are HANDMADE from FORAGED mattes: an opaque paper shape with an open green edge
(heaviest on the trailing side, nothing on the leading side), laid one over the other in index order, as the card lays its discs.
The filled body, mast, attendant, splash, rings and disc come from cell 1's kit and the frozen stage module."""
import os, math, hashlib
import numpy as np, cv2
from score import *
_A = {}; _C1 = None
def asset_alpha(a):
    if a['id'] not in _A:
        im = cv2.imread(os.path.join(CARD, a['path']), cv2.IMREAD_UNCHANGED); al = im[..., -1]
        if a['source'] == 'c3':        # keep the largest component only (the body)
            n, lab, st, _ = cv2.connectedComponentsWithStats((al > 127).astype(np.uint8)); al = al * (lab == 1 + np.argmax(st[1:, 4]))
        _A[a['id']] = np.ascontiguousarray(al[:, ::-1] if a['mirrored'] else al).astype(np.float32) / 255.0
    return _A[a['id']]
def c1_at(c, corpus):
    global _C1
    if _C1 is None: _C1 = [a for a in corpus['assets'] if a['source'] == 'c1']
    return min(_C1, key=lambda a: abs(a['phase'] - c))
def placement(inst, corpus, byid):
    """-> (asset, scale world px per sprite px, rotation deg). c1/c2 are drawn at the kit scale in their own attitude;
    c3 (another body) is scaled to the run-1 body length at that phase and turned onto its axis, then the S102 rotation is added."""
    a = byid[inst['asset']]; k = kit.KIT['stage_px_per_src_px'] / 4.0; rot = 0.0
    if a['source'] == 'c3':
        r = c1_at(inst['c'], corpus); k *= r['length_px'] / a['length_px']; rot = ((r['axis_deg'] - a['axis_deg'] + 90) % 180) - 90
    return a, k, rot + inst['rot']
def warp_alpha(al, pivot, world, k, rot, cam):
    s, tx, ty = cam; sc = k * s; h, w = al.shape; R = int(math.ceil(math.hypot(h, w) * sc / 2 + 6 * s + 4))
    sx, sy = world[0] * s + tx, world[1] * s + ty; x0, y0 = int(math.floor(sx)) - R, int(math.floor(sy)) - R
    M = cv2.getRotationMatrix2D((float(pivot[0]), float(pivot[1])), -rot, sc); M[0, 2] += sx - x0 - pivot[0]; M[1, 2] += sy - y0 - pivot[1]
    return cv2.warpAffine(al, M, (2 * R, 2 * R), flags=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC), x0, y0, (sx - x0, sy - y0)
def blit(img, col, a, x0, y0):
    H, W = img.shape[:2]; h, w = a.shape; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    aa = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None]; img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - aa) + np.array(col, np.float32) * aa
WMAX = 3.0; SPAN = 150.0
def draw_instance(img, inst, corpus, byid, cam, mask=None):
    a, k, rot = placement(inst, corpus, byid); al, x0, y0, piv = warp_alpha(asset_alpha(a), a['pivot'], inst['world'], k, rot, cam)
    al = np.clip(al, 0, 1); m = (al > 0.5).astype(np.uint8)
    if m.sum() < 4 or inst['width'] <= 0.01: return
    d = cv2.distanceTransform(np.pad(m, 1), cv2.DIST_L2, 5)[1:-1, 1:-1]
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; th = np.degrees(np.arctan2(yy - piv[1], xx - piv[0])); v = inst['vel']
    tr = math.degrees(math.atan2(-v[1], -v[0])); dl = np.abs((th - tr + 180) % 360 - 180)
    wd = WMAX * inst['width'] * cam[0] * np.cos(np.radians(np.clip(dl, 0, SPAN) * 90.0 / SPAN)) ** 0.8
    line = (np.clip(wd - d + 0.5, 0, 1) * (d > 0) * np.clip(wd, 0, 1)).astype(np.float32)
    blit(img, stage.PAPER, al * min(1.0, inst['width'] * 3), x0, y0)          # the paper shape: bare inside, covers what lies under it
    blit(img, stage.GREEN, line, x0, y0)
    if mask is not None:
        one = np.zeros(mask.shape, np.float32)[..., None]; blit(mask[..., None], (0.0,), (al > 0.5).astype(np.float32), x0, y0); blit(mask[..., None], (1.0,), (line > 0.5).astype(np.float32), x0, y0)
def body_tid(k):
    k = int(round(k))
    while k not in kit.BY_K: k -= 1
    return kit.BY_K[k]['id']
def render_frame(st, corpus, byid, p, cam=None, parts=('outlines', 'mast', 'attendant', 'body', 'splash', 'stage'), mask=None):
    cam = tuple(st['cam']) if cam is None else cam; f = st['frame']; img = kit.canvas()
    if 'outlines' in parts:
        for inst in st['instances']: draw_instance(img, inst, corpus, byid, cam, mask)
    if 'mast' in parts: kit.draw_mast(img, cam)
    if 'attendant' in parts: kit.draw_attendant(img, f // 3, cam)
    if 'body' in parts: kit.draw_body(img, body_tid(st['body']['k']), cam, world=st['body']['world'])
    if 'splash' in parts and f >= p['splash_from']: kit.draw_splash(img, f - p['splash_from'], cam)
    if 'stage' in parts: return kit.finish(img, st['global_frame'], cam)
    return np.clip(img, 0, 255).astype(np.uint8)
def outline_mask(st, corpus, byid):
    """wide-shot binary mask of the outline edges of one frame (measurement layer)."""
    m = np.zeros((stage.H, stage.W), np.float32); img = kit.canvas()
    for inst in st['instances']: draw_instance(img, inst, corpus, byid, (1.0, 0.0, 0.0), m)
    return m > 0.5
