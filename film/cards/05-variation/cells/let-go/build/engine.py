"""Card 05, cell let-go. One engine for run 1 (immutable revision r1) and the branch (r2).
S270 Counterfactual Deed Switch: history revisions, deed slot, old/new pair, recomputed dependencies.
S218 Clinamen Experiment Engine: one bounded parameter (horizontal push-off speed scale), ballistic model, sweep.
B38 Dynamic Pose Selection: <=10 real poses, DP decoder with transition cost and minimum holds.
Everything drawn is a cut-out from clip 55c605ed (FORAGED) or built here (HANDMADE: paper, outlines, disc, rings)."""
import os, sys, json, math, hashlib
import numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.abspath(os.path.join(HERE, '../../..'))
SRC = os.path.join(CARD, 'sources/let-go'); sys.path.insert(0, CARD)
import stage
W = H = 960; G0 = 312                      # scene starts at global frame 312
PAPER = np.array(stage.PAPER, np.float32); GREEN = np.array(stage.GREEN, np.float32)
KB = 0.5                                   # cut-outs are 4x source; world body scale = 2x source
MAST_TIP = (170.0, 40.0); FOOT = (188.0, 208.0)
STAND0, STAND1, FL0, FL1 = 278, 299, 300, 452
DEED = 48                                  # run clock of the deed (push-off)
T1 = 72                                    # run-1 flight frames from deed to the disc centre
VY0 = -1.5
CAM_WIDE = (1.0, 0.0, 0.0); CAM_HEAD = (2.6, -150 * 2.6, -50 * 2.6); CAM_DISC = (1.9, -480 * 1.9, -170 * 1.9)
ATT_FEET = (892.0, 522.0); KA = 190.0 / 496.0

# ------------------------------------------------------------------ kit
_meta = json.load(open(SRC + '/diver/diver.json')); _img = {}
def pose_img(k):
    if k not in _img: _img[k] = cv2.imread(SRC + '/diver/d%04d.png' % k, cv2.IMREAD_UNCHANGED)
    return _img[k]
def pose_meta(k):
    m = _meta[str(k)]; ax = np.array(m['ax']);
    if ax[0] < 0: ax = -ax                 # feet -> head points right after the flip
    return dict(c=np.array([m['cx'], m['cy']]), ang=math.degrees(math.atan2(ax[1], ax[0])), L=m['length4'] * KB)
def foot_point(k):
    a = pose_img(k)[:, :, 3] > 128; ys, xs = np.nonzero(a); i = np.argsort(ys - xs)[-12:]
    return np.array([xs[i].mean(), ys[i].mean()])
def stand_frame(r): return STAND0 + int(r * (STAND1 - STAND0 + 1) / DEED)
def stand_pos(k): return np.array(FOOT) + KB * (pose_meta(k)['c'] - foot_point(k))     # centroid when feet are pinned
P0 = np.array(FOOT) + KB * (pose_meta(FL0)['c'] - foot_point(STAND1))                 # where the flight begins
VX1 = (stage.DISC_C[0] - P0[0]) / T1
GRAV = 2 * (stage.DISC_C[1] - P0[1] - VY0 * T1) / T1 ** 2

# ------------------------------------------------------------------ S218: the ballistic model (baseline rule)
def pos(s, t): return np.array([P0[0] + s * VX1 * t, P0[1] + VY0 * t + 0.5 * GRAV * t * t])
def vel(s, t): return np.array([s * VX1, VY0 + GRAV * t])
def vel_ang(s, t): v = vel(s, t); return math.degrees(math.atan2(v[1], v[0]))
def t_cross():                                   # time the centroid reaches the disc's centre height (same for every s)
    return (-VY0 + math.sqrt(VY0 ** 2 + 2 * GRAV * (stage.DISC_C[1] - P0[1]))) / GRAV
def t_exit(): return int(math.ceil((-VY0 + math.sqrt(VY0 ** 2 + 2 * GRAV * (H + 110 - P0[1]))) / GRAV))
def run1_src(t): return FL0 + int(round(t * (FL1 - FL0) / T1))

# ------------------------------------------------------------------ B38: pose library + DP decoder
def library():
    ks = list(range(FL0, FL1 + 1)); ang = np.array([pose_meta(k)['ang'] for k in ks])
    targets = np.linspace(ang.min(), ang.max(), 9); lib = [STAND1]            # protected key pose: the let-go
    for a in targets:
        k = ks[int(np.argmin(np.abs(ang - a)))]
        if k not in lib: lib.append(k)
    return lib
def axis_of_velocity():
    """Learned from run 1: body-axis angle as a function of velocity direction (pose angle of run 1's frame at time t
    against run 1's velocity angle at t), made monotone."""
    va = np.array([vel_ang(1.0, t) for t in range(T1 + 1)]); pa = np.array([pose_meta(run1_src(t))['ang'] for t in range(T1 + 1)])
    pa = np.maximum.accumulate(pa); return va, pa
def target_angle(s, t):
    va, pa = axis_of_velocity(); v = vel_ang(s, t)
    return float(np.interp(v, va, pa)) + max(0.0, v - va[-1])                  # beyond run 1's range: follow the velocity
def decode(s, n, lam=0.04, kappa=1.5, sigma=10.0, minhold=3):
    lib = library(); A = [pose_meta(k)['ang'] for k in lib]; P = len(lib); INF = 1e18
    tgt = [target_angle(s, t) for t in range(n)]
    em = np.array([[((A[p] - tgt[t]) / sigma) ** 2 for p in range(P)] for t in range(n)])
    tr = np.array([[0 if p == q else kappa + lam * abs(A[p] - A[q]) for q in range(P)] for p in range(P)])
    # state = (pose, hold index 0..minhold-1) ; hold index minhold-1 means "held at least minhold frames"
    D = np.full((n, P, minhold), INF); B = np.zeros((n, P, minhold, 2), int)
    D[0, 0, 0] = em[0, 0]                                                       # t=0 pinned to the protected let-go pose
    for t in range(1, n):
        for p in range(P):
            for h in range(minhold):
                if D[t - 1, p, h] >= INF: continue
                h2 = min(h + 1, minhold - 1); c = D[t - 1, p, h] + em[t, p]
                if c < D[t, p, h2]: D[t, p, h2] = c; B[t, p, h2] = (p, h)
                if h == minhold - 1:
                    for q in range(P):
                        if q == p: continue
                        c = D[t - 1, p, h] + tr[p, q] + em[t, q]
                        if c < D[t, q, 0]: D[t, q, 0] = c; B[t, q, 0] = (p, h)
    p = int(np.argmin(D[n - 1, :, minhold - 1])); h = minhold - 1; path = []
    for t in range(n - 1, -1, -1):
        path.append(p); p, h = B[t, p, h]
    path = path[::-1]
    return dict(library=lib, lib_angles=A, target=tgt, path=[lib[i] for i in path], err=[A[i] - tgt[t] for t, i in enumerate(path)],
                cost=float(D[n - 1].min()))

# ------------------------------------------------------------------ S270: revisions
def make_revision(rid, s, parent=None):
    n = t_exit() + 1; tc = t_cross(); xc = pos(s, tc)[0]
    in_disc = abs(xc - stage.DISC_C[0]) < stage.DISC_R - 20
    rev = dict(id=rid, parent=parent, deed_slot='push_off@run_clock_%d' % DEED, deed=dict(horizontal_push_speed_scale=s, vx_px_per_frame=s * VX1),
               prefix='run clock 0..%d: stand frames %d..%d, feet pinned at %s' % (DEED - 1, STAND0, STAND1, list(FOOT)))
    if rid == 'r1':
        rev['flight'] = [run1_src(t) for t in range(T1 + 1)]; rev['t_end'] = T1
        rev['pose_rule'] = 'authoritative performance: source frames 300..452 in order'
    else:
        d = decode(s, (T1 + 1) if in_disc else n); rev['decode'] = d; rev['flight'] = d['path']; rev['t_end'] = T1 if in_disc else n - 1
        rev['pose_rule'] = 'B38 decoder over %d poses' % len(d['library'])
    rev['landing'] = dict(t=tc, x=float(xc), y=float(stage.DISC_C[1]), in_disc=bool(in_disc))
    rev['events'] = [dict(e='let_go', run_clock=DEED)]
    if in_disc:
        rev['events'] += [dict(e='entry', run_clock=DEED + T1), dict(e='splash', run_clock=DEED + T1, frames=34), dict(e='ring_emit', run_clock=DEED + T1)]
    else:
        rev['events'] += [dict(e='passes_disc_height', run_clock=DEED + int(round(tc)), x=float(xc)), dict(e='leaves_paper_bottom', run_clock=DEED + n - 1)]
    rev['trail'] = [t for t in range(6, rev['t_end'] + 1, 6)]
    rev['ring_count_after'] = 1 if in_disc else 0
    return rev

def body_state(rev, r):
    """-> (source frame, world centroid, velocity) or None when no body exists at run clock r."""
    s = rev['deed']['horizontal_push_speed_scale']
    if r < DEED: k = stand_frame(r); return k, stand_pos(k), np.array([1.0, 0.0])
    t = r - DEED
    if t > rev['t_end']: return None
    if rev['id'] == 'r1' and t >= T1: return None
    return rev['flight'][t], pos(s, t), vel(s, t)

# ------------------------------------------------------------------ drawing
def warp(rgba, k, pivot, world, cam):
    s, tx, ty = cam; ks = k * s
    M = np.float32([[ks, 0, (world[0] - k * pivot[0]) * s + tx], [0, ks, (world[1] - k * pivot[1]) * s + ty]])
    return cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_AREA if ks < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
def over(canvas, rgba):
    a = rgba[:, :, 3:4].astype(np.float32) / 255.0; canvas[:] = canvas * (1 - a) + rgba[:, :, 2::-1].astype(np.float32) * a
_oc = {}
def outline_mask(k, world, v, cam):
    """Open contour of pose k: heaviest on the trailing side, nothing on the leading side (as the card draws its discs)."""
    key = (k, round(float(world[0]), 2), round(float(world[1]), 2), cam)
    if key in _oc: return _oc[key]
    SS = 2; a = warp(pose_img(k), KB, pose_meta(k)['c'], world, cam)[:, :, 3]
    a = cv2.resize(a, (W * SS, H * SS), interpolation=cv2.INTER_LINEAR); m = (a > 110).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); out = np.zeros((H * SS, W * SS), np.uint8)
    if cs:
        c = max(cs, key=cv2.contourArea)[:, 0, :].astype(np.float32); cen = c.mean(0); vh = v / (np.linalg.norm(v) + 1e-9)
        d = (c - cen) @ vh; half = max(1.0, np.abs(d).max())
        w = 5.0 * cam[0] * SS * np.clip(0.2 - d / half, 0, 1) ** 0.8             # 0..5 px at wide scale
        for (x, y), wi in zip(c, w):
            if wi > 0.6: cv2.circle(out, (int(x), int(y)), max(1, int(round(wi / 2))), 255, -1, cv2.LINE_AA)
    out = cv2.resize(out, (W, H), interpolation=cv2.INTER_AREA); _oc[key] = out; return out
_mast = None
def mast_layer(cam):
    global _mast
    if _mast is None:
        a = cv2.imread(SRC + '/mast/mast_a.png', cv2.IMREAD_UNCHANGED); b = cv2.imread(SRC + '/mast/mast_b.png', cv2.IMREAD_UNCHANGED)
        ys, xs = np.nonzero(a[:14, :, 3] > 128); tipx = float(xs.mean()) if len(xs) else a.shape[1] / 2
        ysb, xsb = np.nonzero(a[-40:, :, 3] > 128); botx = float(xsb.mean()); ysc, xsc = np.nonzero(b[:40, :, 3] > 128); topbx = float(xsc.mean())
        _mast = (a, b, tipx, botx, topbx)
    a, b, tipx, botx, topbx = _mast; lay = np.zeros((H, W, 4), np.float32)
    def add(img, piv, world):
        w = warp(img, KB, piv, world, cam).astype(np.float32); al = w[:, :, 3:4] / 255.0
        lay[:, :, :3] = lay[:, :, :3] * (1 - al) + w[:, :, :3] * al; lay[:, :, 3:4] = np.maximum(lay[:, :, 3:4], w[:, :, 3:4])
    add(a, (tipx, 0), MAST_TIP); y = MAST_TIP[1] + KB * a.shape[0]; x = MAST_TIP[0] + KB * (botx - tipx)
    while y < H + 10: add(b, (topbx, 0), (x, y)); y += KB * b.shape[0]       # the lower lattice section, repeated down to the paper edge
    return lay.astype(np.uint8)
_mc = {}; _ac = {}
def att_img(i):
    if i not in _ac: _ac[i] = cv2.imread(SRC + '/att/a%02d.png' % i, cv2.IMREAD_UNCHANGED)
    return _ac[i]
def att_index(f):                               # 48 distinct frames on twos, palindrome (no pop)
    j = (f // 2) % 94; return j if j < 48 else 94 - j

def render(rev, r, cam, gframe, trail_static=(), show_ring_disc=True, attendant=True, att_f=None, ss=3):
    """One frame. rev: the revision performed; r: run clock; trail_static: [(revision, upto_t or None)] outlines already on the paper."""
    canvas = np.empty((H, W, 3), np.float32); canvas[:] = PAPER
    ol = np.zeros((H, W), np.uint8)
    def trail(rv, upto):
        s = rv['deed']['horizontal_push_speed_scale']
        for t in rv['trail']:
            if upto is not None and t > upto: break
            k = rv['flight'][t] if t < len(rv['flight']) else rv['flight'][-1]
            np.maximum(ol, outline_mask(k, pos(s, t), vel(s, t), cam), out=ol)
    for rv, upto in trail_static: trail(rv, upto)
    if r >= DEED: trail(rev, r - DEED - 3)                       # own trail: an outline is left once the body has moved on
    a = ol[:, :, None].astype(np.float32) / 255.0; canvas[:] = canvas * (1 - a) + GREEN * a
    if cam not in _mc: _mc[cam] = mast_layer(cam)
    over(canvas, _mc[cam])
    if attendant:
        im = att_img(att_index(gframe if att_f is None else att_f)); over(canvas, warp(im, KA, (im.shape[1] / 2, im.shape[0]), ATT_FEET, cam))
    st = body_state(rev, r); drawn = None
    if st is not None:
        k, p, v = st; over(canvas, warp(pose_img(k), KB, pose_meta(k)['c'], p, cam)); drawn = (int(k), [float(p[0]), float(p[1])])
    for e in rev['events']:
        if e['e'] == 'splash' and 0 <= r - e['run_clock'] < e['frames']:
            i = r - e['run_clock']; pth = SRC + '/splash/s%02d.png' % (i + 6)
            if os.path.exists(pth):
                im = cv2.imread(pth, cv2.IMREAD_UNCHANGED); over(canvas, warp(im, 0.6, (im.shape[1] / 2, im.shape[0]), (stage.DISC_C[0], stage.DISC_C[1] - 60), cam))
    img = Image.fromarray(np.clip(canvas + 0.5, 0, 255).astype(np.uint8))
    if show_ring_disc: img = stage.draw_rings_and_disc(img, gframe, cam, ss=ss)
    return np.asarray(img), drawn

def sha(a): return hashlib.sha256(a.tobytes()).hexdigest()
