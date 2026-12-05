#!/usr/bin/env python3
"""Card 01, The Threshold: the film, r2 (BRANCH B, started from checkpoint r1, promoted). One piece, from the cells' pre-encode frames, layers and sound.

Run:  python3 build/film.py            (then build/proofs.py).  Writes film.mp4 in the card folder.
Promoted from branch-b/ to the card folder as checkpoint r2: cells/call and cells/law in the card folder are now the branch
copies (re-run in the branch); the r1 state of those cells is kept in superseded/r1/.

Branch hypothesis (B): the pictures were read correctly; the staging and the edit told another story. So the puppet, the mattes
and the cells are kept and only this is changed:
  * the knock (0-12 s): ONE rim point (118 deg). Three sets of three quick raps (contact, two exposures of recoil, contact ...),
    every contact the identical pose and on a handmade knock sound; after each set the fist stays on the rim and the head leans
    in (a listening hold). The open-palm reach and its 4 s hold are deleted; the flat-hand piece is never loaded into a pose.
  * who crosses (cell call, branch copy re-run): the dark woman follows to the lens edge, halts there on the tick the light
    woman is wholly gone, and steps back three ticks later.
  * the law (cell law, branch copy re-rendered): a bar on the ring line turns with the ring. The film leaves the cell at its
    frame 238, after the second dive: the car (which left the disc at the man's hat and read as an answer to him) is not in the film.
  * the coda: the same three raps at the same rim point, recoil, listening hold, the arm drops, he stands; the hiss bed, the knocks
    and the cloth run to the cut. The end card keeps the bed.
Unchanged from r1: the push (build/push.py), the stage, hard cuts only, one man through the film, silence while a body is in the lens.
The makers generated no imagery; the origin of the plate (the end-card type) is unknown. No type before the end card; no dissolve; no grading.
"""
import hashlib, json, math, os, subprocess, sys, wave
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); BR = os.path.dirname(HERE); CARD = os.path.dirname(BR)   # branch-global: inputs from the card folder
sys.path.insert(0, os.path.join(CARD, 'cells', 'knock', 'build'))
import world as w                                    # the knock cell's rig, collider and contract (read, not edited)
import push                                          # r1: the push, re-staged

SRC = os.path.join(CARD, 'sources'); OUT = os.path.join(BR, 'sources', 'film'); os.makedirs(OUT, exist_ok=True)   # branch-global: outputs in the branch
KEY = os.path.join(BR, 'frames-film'); os.makedirs(KEY, exist_ok=True)
W = H = 960; FPS = 24; SR = 48000
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
G = json.load(open(os.path.join(CARD, 'ref', 'geometry.json')))['stage_px']
DISC = (G['disc']['c'][0], G['disc']['c'][1], G['disc']['r'])
RING_REG = G['ring_registered']['c']; RING_R = G['ring_registered']['r']; LINE = float(G['ring_registered']['stroke'])

# ---------- segments (film frames) ----------
LAW_N = 238                                            # branch B: the film leaves cell law after the second dive (cell frames 0-237)
CODA0 = 960 + LAW_N; END0 = CODA0 + 168; NF = END0 + 96
SEG = [('knock', 0, 288), ('twins', 288, 624), ('call', 624, 960), ('law', 960, CODA0), ('coda', CODA0, END0), ('endcard', END0, NF)]
TW = {'A': (0, 168), 'B': (168, 336)}

# ---------- branch-global: the re-edit (source film frames of the r2 timeline, [a, b), in order; hard cuts only) ----------
# The r2 timeline is still rendered frame by frame exactly as before; only these ranges are encoded, in this order.
# 'wide' = the locked stage camera. 'medium' = one closer camera station (zoom MED_Z on MED_C), used for the call only:
# the stage (paper, disc, lens, ring line, lost edge) is re-drawn analytically at full resolution in that station; the bodies
# (photographic cut-outs, contours, the man) are taken from the cell's 960 render and enlarged (the cell renderer has no camera).
EDIT = [('knock', 40, 112, 'wide'),            # raise, three raps at one rim point, the lean begins (was 0-288)
        ('pushA', 294, 410, 'wide'),           # run A: the push, the dull stop, the slip, the arms drop (was 288-456)
        ('pushB', 462, 560, 'wide'),           # HARD CUT back to the identical frame (462 == 294 in picture); run B; the lens opens
        ('call', 640, 898, 'medium'),          # cut to the closer station: the child's hand, the women, the crossing, the whistle back
        ('law1', 960, 1049, 'wide'),           # first dive (was 960-1198)
        ('law2', 1068, 1170, 'wide'),          # the ring turns; the same dive ends otherwise
        ('coda', 1224, 1300, 'wide'),          # the man raps three times at the same point; stopped
        ('endcard', 1366, 1462, 'wide')]       # the card, 4.0 s, unchanged
MED_Z = 1.4; MED_C = (508.0, 412.0)
OUT_N = sum(b - a for _, a, b, _ in EDIT)
SRC2OUT = {}
_o = 0
for _lab, _a, _b, _v in EDIT:
    for _f in range(_a, _b): SRC2OUT[_f] = (_o, _lab, _v); _o += 1

RING_START = push.RING_START

# ---------- handmade stage (same analytic edges as cells twins and law) ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dist(cx, cy): return np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
def fill(cx, cy, r): return np.clip(r - dist(cx, cy) + 0.5, 0, 1)
def line(cx, cy, r, wd=LINE): return np.clip(wd / 2 - np.abs(dist(cx, cy) - r) + 0.5, 0, 1)
DISC_A = fill(*DISC)

def stage(ring_c=None, ring_in_front=True):
    """paper, disc with the lens held out, ring line, the disc's lost edge kept as a line. BGR float."""
    img = np.empty((H, W, 3), np.float32); img[:] = PAPER[::-1]
    def over(col, a): img[:] = img * (1 - a[..., None]) + col[::-1] * a[..., None]
    if ring_c is None:
        over(BLACK, DISC_A); return img
    ring_int = fill(ring_c[0], ring_c[1], RING_R - LINE / 2)
    lens = DISC_A * ring_int if ring_in_front else np.zeros_like(DISC_A)
    if not ring_in_front: over(BLACK, line(ring_c[0], ring_c[1], RING_R))      # the ring line lies under the disc
    over(BLACK, DISC_A * (1 - lens))
    if ring_in_front: over(BLACK, line(ring_c[0], ring_c[1], RING_R))
    if ring_in_front: over(BLACK, line(DISC[0], DISC[1], DISC[2] - LINE / 2) * ring_int)
    return img

# ---------- branch-global: the closer camera station ----------
def _stage_at(X, Y, z):
    """the registered stage with the lens held out, evaluated at world coords X, Y (float arrays), antialiased for zoom z. BGR float.
    Same rule as cells/call/build/03_render.py stage()+lines() with the lens open (geometry of that cell)."""
    D = (407.6, 404.1, 228.9); R = (621.3, 397.1, 216.7); L = 4.0
    dD = np.sqrt((X - D[0]) ** 2 + (Y - D[1]) ** 2); dR = np.sqrt((X - R[0]) ** 2 + (Y - R[1]) ** 2)
    a = np.clip((D[2] - dD) * z + 0.5, 0, 1); inr = np.clip((R[2] - dR) * z + 0.5, 0, 1)
    a = a * (1 - inr)
    ring = np.clip((L / 2 - np.abs(dR - R[2])) * z + 0.5, 0, 1); lost = np.clip((L / 2 - np.abs(dD - D[2])) * z + 0.5, 0, 1) * inr
    l = np.maximum(ring, lost)
    img = PAPER[::-1][None, None] * (1 - a[..., None]) + BLACK[::-1][None, None] * a[..., None]
    return img * (1 - l[..., None]) + BLACK[::-1][None, None] * l[..., None]
_REF960 = None; _MEDSTAGE = None
_MED_M = np.float32([[MED_Z, 0, 480 - MED_Z * MED_C[0]], [0, MED_Z, 480 - MED_Z * MED_C[1]]])
def medium(im):
    """im: the 960 wide composite (float BGR) of a call frame. Returns the closer station (uint8-ready float)."""
    global _REF960, _MEDSTAGE
    if _REF960 is None:
        _REF960 = _stage_at(xx, yy, 1.0)
        _MEDSTAGE = _stage_at(MED_C[0] + (xx - 480) / MED_Z, MED_C[1] + (yy - 480) / MED_Z, MED_Z)
    body = (np.abs(im - _REF960).max(2) > 6).astype(np.uint8)            # where anything other than the stage is drawn
    body = cv2.dilate(body, np.ones((7, 7), np.uint8)).astype(np.float32)
    big = cv2.warpAffine(im, _MED_M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(body, _MED_M, (W, H), flags=cv2.INTER_LINEAR); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    return big * m + _MEDSTAGE * (1 - m), float((body > 0).mean())

# ---------- the man: one pose track for the whole film ----------
KT = json.load(open(os.path.join(CARD, 'cells', 'knock', 'trace.json')))
XS = [dict(s['pose']) for s in KT['exposure_sheet']]
REST = XS[0]                                           # stands; attends
KSEQ = XS[8:34]                                        # head lifts ... wind-up, strike, KNOCK 1 (26 exposures; contact is the last)

def tip_of(p): return w.transforms(p)[1]['tip']
def lp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def ease(u): return u * u * (3 - 2 * u)

def recoil(contact, deg, d, dneck):
    """the fist thrown back off the edge along the outward normal by d px, the head jolted by dneck degrees (two-bone solver)."""
    n = (math.cos(math.radians(deg)), math.sin(math.radians(deg))); ct = tip_of(contact)
    p = w.ik(dict(contact), (ct[0] + d * n[0], ct[1] + d * n[1])); p['neck'] = contact['neck'] + dneck; p['profile'] = contact['profile']
    return p

RIM_DEG = 118.0                                        # the one rim point he knocks at, every time (cell knock's first contract call)
SETS = [((38.0, 66.0), 0.50), ((38.0, 66.0), 0.55), ((40.0, 75.0, 100.0), 0.70)]   # per set of three raps: recoil distances (px off the rim), knock peak

def build_track(world, contact):
    """Returns {film_frame: pose} for frames 0..END0-1, and a list of events. 12 poses/s: one pose per 2 frames.
    Every contact is the identical pose `contact` (fist on the rim at RIM_DEG). No flat-hand pose exists in this track."""
    tr = {}; ev = []
    def put(f0, poses):
        for i, p in enumerate(poses):
            tr[f0 + 2 * i] = p; tr[f0 + 2 * i + 1] = p
    def listen(n):                                     # fist stays on the rim; the head leans to the edge and stays there
        out = []
        for i in range(n):
            q = dict(contact); q['neck'] = contact['neck'] + 9.0 * ease(min(1.0, (i + 1) / 4.0)); out.append(q)
        return out
    def drop(n):                                       # off the rim, then the arm falls back to his side (joint angles, eased)
        out = [recoil(contact, RIM_DEG, 22.0, 0.0)]; a = out[0]
        for i in range(1, n):
            u = ease(i / float(n - 1)); q = dict(REST)
            for k in ('torso', 'neck', 'elev', 'flex'): q[k] = a[k] + (REST[k] - a[k]) * u
            out.append(q)
        return out
    def raps(seq, f0, seg, dists, peak, first_is_in_seq=False):
        """three raps; the first contact may already be the last pose of seq."""
        for r in range(3):
            if not (r == 0 and first_is_in_seq):
                seq += [recoil(contact, RIM_DEG, d, -4.0 if d > 30 else -2.0) for d in dists] + [dict(contact)]
            ev.append({'what': 'knock', 'segment': seg, 'film_frame': f0 + 2 * (len(seq) - 1), 'rim_deg': RIM_DEG, 'peak': peak * (1.0 if r == 0 else 0.9)})
    # ---- the knock, 0-12 s ----
    seq = [REST] * 10 + [dict(x) for x in KSEQ[:-1]] + [dict(contact)]
    raps(seq, 0, 'knock', SETS[0][0], SETS[0][1], True); seq += listen(22)
    raps(seq, 0, 'knock', SETS[1][0], SETS[1][1]); seq += listen(24)
    raps(seq, 0, 'knock', SETS[2][0], SETS[2][1]); seq += listen(14)
    seq += drop(10); seq += [REST] * (144 - len(seq)); assert len(seq) == 144, len(seq)
    put(0, seq)
    put(288, [REST] * ((CODA0 - 288) // 2))            # the push, who crosses, the law: he stands, back to us
    # ---- coda: the same three raps at the same point; stopped; listens; the arm drops; he stands until the cut ----
    seq = [REST] * 6 + [dict(x) for x in KSEQ[:-1]] + [dict(contact)]
    raps(seq, CODA0, 'coda', SETS[0][0], 0.55, True); seq += listen(20); seq += drop(10); seq += [REST] * (84 - len(seq)); assert len(seq) == 84, len(seq)
    put(CODA0, seq)
    return tr, ev

_cache = {}
def man_layer(p):
    k = json.dumps(p, sort_keys=True)
    if k not in _cache:
        ls, pts, gaps = w.layers(p, 'wide')
        body = np.zeros((H, W, 4), np.float32)
        for part in ('head', 'torso', 'upper', 'forearm'):
            l = ls[part]; body = l + body * (1 - l[..., 3:4] / 255.0)
        _cache[k] = (body, max(gaps.values()))
    return _cache[k]

# ---------- cell frames (pre-encode PNGs written by the cells' own renderers) ----------
def cell_frame(cell, i):
    if cell == 'knock': p = os.path.join(SRC, 'knock', 'frames-out', 'e_%03d.png' % (i // 2))
    else: p = os.path.join(SRC, cell, 'frames-render', 'f%04d.png' % i)
    im = cv2.imread(p, cv2.IMREAD_COLOR); assert im is not None and im.shape == (H, W, 3), p
    return im

def decoded(cell):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CARD, 'cells', cell, 'scene.mp4'), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)

# ---------- handmade sound ----------
def resonator(burst, f0, tau, dur=0.35):
    t = np.arange(int(dur * SR)) / SR
    return np.convolve(burst, np.exp(-t / tau) * np.sin(2 * np.pi * f0 * t))

def dead_knock(rng):
    """same generator as cell knock: 4 ms noise burst through damped resonators at 88 and 171 Hz, plus a 2 ms tick."""
    n = int(0.004 * SR); b = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.0012 * SR))
    y = resonator(b, 88, 0.030) + 0.45 * resonator(b, 171, 0.014)
    tick = np.convolve(rng.standard_normal(int(0.002 * SR)), np.ones(24) / 24); y[:len(tick)] += 2.0 * tick
    return y / np.abs(y).max()

def read_wav(p):
    f = wave.open(p); assert f.getnchannels() == 1 and f.getframerate() == SR and f.getsampwidth() == 2, p
    return np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0

def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main():
    log = {'film': 'card 01 The Threshold, branch B', 'frames': NF, 'fps': FPS, 'frame_map': {'law_n': LAW_N, 'coda0': CODA0, 'end0': END0, 'nf': NF}, 'segments': [], 'checks': {}}
    # ---- the man's contact pose, computed again here by the contract call (not copied) ----
    Wd = w.World(); h0 = Wd.hash(); Wd.move(dict(REST))
    base = dict(XS[28])                                # torso 0.5, neck 5.0: the stance he knocks from in cell knock
    K = Wd.knock('man', 'disc', 118.0, 'fist', base)
    assert K['result'] == 'stopped_at_edge', K['result']
    contact = dict(K['contact_pose'])
    d = max(abs(contact[k] - XS[33][k]) for k in ('torso', 'neck', 'elev', 'flex'))
    log['checks']['coda_contact_pose_vs_cell_knock_trace_e33_max_deg'] = d; assert d < 0.01
    ENTER = Wd.enter('man', 'disc')
    track, events = build_track(Wd, contact)
    # commit every pose through the collider, in film order
    committed = {}; rejected = []; prev = None
    for f in range(0, END0):
        p = track[f]
        if p is not prev:
            q, res = Wd.move(p)
            if res == 'rejected': rejected.append(f)
            last = q
        committed[f] = last; prev = p
    log['checks']['man_moves_rejected_frames'] = rejected
    disc_mask = w.disc_mask('wide')
    distinct = {}
    for f in range(0, END0): distinct.setdefault(json.dumps(committed[f], sort_keys=True), f)
    max_in_disc = 0; max_gap = 0.0
    for k, f in distinct.items():
        body, gap = man_layer(committed[f]); max_in_disc = max(max_in_disc, int(((body[..., 3] > 0) & disc_mask).sum())); max_gap = max(max_gap, gap)
    log['checks'].update({'man_distinct_poses_whole_film': len(distinct), 'man_matte_px_inside_disc_max': max_in_disc,
                          'man_joint_gap_px_max': max_gap, 'man_moves_rejected': len(rejected), 'enter(man,disc)': ENTER['result'],
                          'world_hash_unchanged_by_enter': ENTER['state_before'] == ENTER['state_after'], 'disc_mask_sha256': Wd.disc_sha(),
                          'disc_mask_sha256_equals_cell_knock': Wd.disc_sha() == KT['disc_mask_sha256_final']})
    assert max_in_disc == 0 and max_gap < 1e-6

    # ---- the push (r1): one snapshot, two runs, one hidden switch ----
    snap = push.snapshot(); runs = {}
    for nm in ('A', 'B'): runs[nm] = push.run(snap)
    assert json.dumps(runs['A'][0]) == json.dumps(runs['B'][0])            # the simulation cannot tell the branches apart
    pframes = [(nm, n, st, nm == 'B') for nm in ('A', 'B') for n, st in enumerate(runs[nm][0])]
    first_overlap = {}
    apart_cx = DISC[0] + DISC[2] + RING_R + LINE / 2
    for nm in ('A', 'B'):
        first_overlap[nm] = next(n for n, st in enumerate(runs[nm][0]) if st['ring_cx'] < apart_cx)
    ptrace = {'snapshot': snap, 'sections': {'A': [0, push.N_RUN], 'B': [push.N_RUN, 2 * push.N_RUN]}, 'body_length_px': push.BODY, 'boy_scale': push.BOY_SCALE,
              'first_overlap_frame': first_overlap, 'run_info': {nm: runs[nm][2] for nm in runs}, 'frames': [],
              'rule': 'ring_cx = min(ring_cx, limit set by the boy matte), clamped at registration; the simulation never reads ring_in_front'}
    lens_reg = (DISC_A * fill(RING_REG[0], RING_REG[1], RING_R - LINE / 2)) > 0.5
    # ---- end card: the card's own type, as a matte of the plate crop ----
    card = cv2.imread(os.path.join(CARD, 'ref', 'card.png'), cv2.IMREAD_COLOR)
    s = 960 / card.shape[0]
    big = cv2.resize(card, (int(round(card.shape[1] * s)), 960), interpolation=cv2.INTER_LANCZOS4)
    xo = int(round((big.shape[1] - 960) / 2)); big = big[:, xo:xo + 960]
    lum = big.astype(np.float32).mean(2); pl = float(np.median(lum))
    ta = np.clip((pl - lum) / (pl - float(BLACK.mean())), 0, 1); ta = np.clip((ta - 0.06) / 0.94, 0, 1)
    rows = np.zeros((H, 1), np.float32)
    for a, b in ((10, 40), (230, 340)): rows[int(a * s):int(b * s)] = 1          # header; wordmark and sentence (geometry.json 'type')
    ta = ta * rows
    reg = stage(RING_REG, True)
    endcard = reg * (1 - ta[..., None]) + BLACK[::-1] * ta[..., None]
    cv2.imwrite(os.path.join(KEY, 'type_matte.png'), (ta * 255).astype(np.uint8))

    # ---- picture ----
    vid = os.path.join(OUT, 'video.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-g', '48', vid], stdin=subprocess.PIPE)
    keep = {0, 70, 72, 288, 294, 462, 336, 348, 360, 372, 384, 396, 410, 455, 456, 504, 528, 380, 548, 564, 578, 620, 623, CODA0 - 1, CODA0, CODA0 + 62, CODA0 + 64, END0 - 1, END0, NF - 1}
    kept = {}; under_man = {'call': 0, 'law': 0}; sha_frames = hashlib.sha256(); edit_log = []; med_body_frac = []
    dec = {c: decoded(c) for c in ('call', 'law')}; cellcheck = {}
    knock_bg = stage((RING_START, RING_REG[1]), False)
    scache = {}; boy_in_ring_or_disc = 0; boy_poses = []
    for name, a, b in SEG:
        for f in range(a, b):
            i = f - a
            if name == 'knock': im = knock_bg.copy()
            elif name == 'twins':
                nm, n, st, front = pframes[i]
                key = (st['ring_cx'], front if st['ring_cx'] < apart_cx else False)
                if key not in scache: scache.clear(); scache[key] = stage((st['ring_cx'], RING_REG[1]), key[1])
                im = scache[key].copy()
                brgb, ba = push.boy_layer(st['boy_src'], st['contact'])
                inside = (ba > 0.5) & ((fill(st['ring_cx'], RING_REG[1], RING_R + LINE / 2) > 0.5) | (DISC_A > 0.5))
                boy_in_ring_or_disc = max(boy_in_ring_or_disc, int(inside.sum()))
                im = brgb + im * (1 - ba[..., None])
                ptrace['frames'].append({'g': i, 'film_frame': f, 'section': nm, 'n': n, 'op': st['op'], 'phase': st['phase'], 'ring_cx': st['ring_cx'], 'ring_in_front': front,
                                         'boy_src': st['boy_src'], 'contact': st['contact'], 'lens_open': bool(front and st['ring_cx'] < apart_cx),
                                         'boy_px_in_ring_or_disc': int(inside.sum()), 'boy_px_on_screen': int((ba > 0.5).sum())})
            elif name in ('call', 'law'):
                im = cell_frame(name, i)
                if i % 12 == 0 and i < len(dec[name]):
                    dd = float(np.abs(im.astype(np.int16) - dec[name][i].astype(np.int16)).mean()); cellcheck.setdefault(name, []).append(dd)
                im = im.astype(np.float32)
            elif name == 'coda': im = reg.copy()
            else: im = endcard.copy()
            if f in committed and name != 'endcard':
                body, _ = man_layer(committed[f]); al = body[..., 3:4] / 255.0
                if name in under_man:
                    m = body[..., 3] > 0
                    under_man[name] = max(under_man[name], int((np.abs(im[m] - PAPER[::-1]).max(1) > 12).sum()) if m.any() else 0)
                im = body[..., :3] + im * (1 - al)
            out = np.clip(im + 0.5, 0, 255).astype(np.uint8)
            if name == 'twins': ptrace['frames'][-1]['sha256'] = hashlib.sha256(out.tobytes()).hexdigest()
            if f in keep: kept[f] = out.copy()
            if f not in SRC2OUT: continue                                  # branch-global: not in the re-edit
            o, lab, view = SRC2OUT[f]
            if view == 'medium':
                mi, bf = medium(im); out = np.clip(mi + 0.5, 0, 255).astype(np.uint8); med_body_frac.append(bf)
            if o % 12 == 0 or o == OUT_N - 1: cv2.imwrite(os.path.join(KEY, 'o_%04d.jpg' % o), cv2.resize(out, (320, 320), interpolation=cv2.INTER_AREA))
            if f in keep or (o > 0 and SRC2OUT.get(f - 1, (None,))[0] != o - 1): cv2.imwrite(os.path.join(KEY, 'out_%04d_src_%04d.png' % (o, f), ), out)
            edit_log.append({'out': o, 'src': f, 'part': lab, 'view': view})
            sha_frames.update(out.tobytes()); enc.stdin.write(out.tobytes())
    enc.stdin.close(); assert enc.wait() == 0
    assert len(edit_log) == OUT_N and [e['out'] for e in edit_log] == list(range(OUT_N))
    log['edit'] = {'list': EDIT, 'out_frames': OUT_N, 'medium': {'zoom': MED_Z, 'centre': MED_C, 'body_px_fraction_max': max(med_body_frac)}}
    ptrace['actions'] = {nm: [st['op'] for st in runs[nm][0]] for nm in runs}
    ptrace['pose_lists'] = {nm: [st['boy_src'] for st in runs[nm][0]] for nm in runs}
    dist_runs = []; cur = 0; prevs = None
    for st in runs['A'][0][::2]:
        cur = cur + 1 if st['boy_src'] != prevs else 1; prevs = st['boy_src']; dist_runs.append(cur)
    ptrace['boy_longest_run_of_consecutive_distinct_poses'] = max(dist_runs)
    ptrace['boy_distinct_mattes_on_screen'] = len({st['boy_src'] for st in runs['A'][0]})
    log['push'] = ptrace
    log['checks']['boy_px_inside_ring_or_disc_max'] = boy_in_ring_or_disc
    log['checks']['cell_png_vs_cell_scene_mp4_mean_abs_diff_max'] = {k: max(v) for k, v in cellcheck.items()}
    log['checks']['px_under_man_not_paper_max'] = under_man
    log['checks']['runA_first_vs_runB_first_pre_encode_max_abs_diff'] = int(np.abs(kept[288].astype(np.int16) - kept[456].astype(np.int16)).max())
    log['checks']['pre_encode_frames_sha256'] = sha_frames.hexdigest()

    # ---- sound: one track ----
    psnd, pinfo = push.make_sound(runs, first_overlap, os.path.join(SRC, 'twins', 'boy.wav')); log['push']['sound'] = pinfo
    lawsnd = read_wav(os.path.join(CARD, 'cells', 'law', 'build', 'sound.wav'))[:LAW_N * 2000].copy(); lawsnd[-96:] *= np.linspace(1, 0, 96)
    parts = [np.zeros(288 * 2000), psnd, read_wav(os.path.join(CARD, 'cells', 'call', 'build', 'sound.wav')), lawsnd]
    assert [len(p) for p in parts] == [288 * 2000, 336 * 2000, 336 * 2000, LAW_N * 2000]
    N = NF * SR // FPS; mix = np.zeros(N); pos = 0
    for p in parts: mix[pos:pos + len(p)] = p; pos += len(p)
    # r1: nothing sounds while a body is in the lens (cells call and law): the mix is cut to silence for those frames
    CT = json.load(open(os.path.join(CARD, 'cells', 'call', 'trace.json'))); LT = json.load(open(os.path.join(CARD, 'cells', 'law', 'trace.json')))
    gate = np.ones(NF, bool)
    for t in CT['ticks']:
        if t['light']['side'] == 'lens' or t['dark']['side'] == 'lens':
            gate[624 + 2 * t['tick']:624 + 2 * t['tick'] + 2] = False
    for fr in LT['frames'][:LAW_N]:
        # a falling or driven body held out by the lens, or the contour boy while the ring carries him into it (cell law frames 238-276)
        if fr['render'].get('held_out_px', 0) > 0 or (238 <= fr['frame'] <= 276 and fr['render'].get('boy_px_in_lens', 0) > 0): gate[960 + fr['frame']] = False
    g = np.repeat(gate.astype(np.float64), SR // FPS); k = np.ones(96) / 96; g = np.minimum(g, np.convolve(g, k, 'same')); g[g < 0.999] = np.minimum(g[g < 0.999], g[g < 0.999] ** 2)
    hard = np.repeat(gate, SR // FPS); g[~hard] = 0.0; mix *= g
    spans = []; f = 0
    while f < NF:
        if not gate[f]:
            e = f
            while e < NF and not gate[e]: e += 1
            spans.append([f, e]); f = e
        else: f += 1
    log['lens_silence_gates_film_frames'] = spans
    rng = np.random.default_rng(190141)                 # seed for the editor's handmade knocks and cloth
    # FORAGED bed under the knock and under the coda and end card: the optical-track hiss of Let Yourself Go (1940), clip 46874a7c,
    # 8.00-8.75 s, looped with 60 ms crossfades at -46 dBFS (the knock cell's recipe, cells/knock/build/02_film.py)
    xw = read_wav(os.path.join(SRC, 'knock', 'src', '46874a7c.wav')); sg = xw[int(8.0 * SR):int(8.75 * SR)].copy(); xf = int(0.06 * SR)
    ramp = np.linspace(0, 1, xf); sg[:xf] *= ramp; sg[-xf:] *= ramp[::-1]
    def bed(n):
        b = np.zeros(n + len(sg)); q = 0
        while q < n: b[q:q + len(sg)] += sg; q += len(sg) - xf
        b = b[:n]; return b * (10 ** (-46 / 20)) / max(1e-9, np.sqrt((b ** 2).mean()))
    # branch-global: the bed is no longer laid on the r2 timeline; it is laid once, continuously, under the whole re-edit (below)
    def gbed(n, dbfs):
        """the same 0.75 s of hiss as grains of random length and start (equal-power 20 ms joins): continuous, without a period."""
        b = np.zeros(n + SR); q = 0; grng = np.random.default_rng(1940); x2 = int(0.02 * SR); r = np.sin(np.linspace(0, np.pi / 2, x2))
        while q < n:
            m = int(grng.uniform(0.15, 0.40) * SR); st = int(grng.integers(0, len(sg) - m)); g = sg[st:st + m].copy()
            g[:x2] *= r; g[-x2:] *= r[::-1]; b[q:q + m] += g; q += m - x2
        b = b[:n]; return b * (10 ** (dbfs / 20)) / max(1e-9, np.sqrt((b ** 2).mean()))
    sg = xw[int(8.0 * SR):int(8.75 * SR)].copy()
    snd = []
    for ev in events:
        if ev['what'] != 'knock': continue
        y = dead_knock(rng) * ev['peak']; i0 = ev['film_frame'] * SR // FPS; mix[i0:i0 + len(y)] += y
        snd.append(dict(ev, sound='dead knock (handmade)', t=ev['film_frame'] / FPS))
    # cloth: one short swish per pose change, level from joint travel (as in cell knock), in the knock and in the coda
    for (fa, fb) in ((0, 288), (CODA0, END0)):
        n = (fb - fa) * 2000; noise = rng.standard_normal(n); F = np.fft.rfft(noise); fr = np.fft.rfftfreq(n, 1 / SR)
        F[(fr < 500) | (fr > 3200)] = 0; cloth = np.fft.irfft(F, n); cloth /= np.abs(cloth).max(); env = np.zeros(n + SR)
        for f in range(fa + 2, fb, 2):
            pa, pb = committed[f - 2], committed[f]
            mv = abs(pb['elev'] - pa['elev']) + abs(pb['flex'] - pa['flex']) + 4 * abs(pb['torso'] - pa['torso']) + abs(pb['neck'] - pa['neck'])
            if mv > 0.01:
                i0 = (f - fa) * SR // FPS; m = int(0.09 * SR); t = np.arange(m) / SR
                env[i0:i0 + m] += min(1.0, mv / 40.0) * np.exp(-t / 0.03) * (1 - np.exp(-t / 0.004))
        mix[fa * 2000:fb * 2000] += 0.055 * cloth * env[:n]
    # ---- branch-global: the re-edit of the sound, on the same ranges as the picture ----
    full = mix; parts = []; joins = []; FADE = int(0.006 * SR)
    for lab, a, b, v in EDIT:
        seg = full[a * 2000:b * 2000].copy(); seg[:FADE] *= np.linspace(0, 1, FADE); seg[-FADE:] *= np.linspace(1, 0, FADE)
        joins.append(sum(len(x) for x in parts) / SR); parts.append(seg)
    mix = np.concatenate(parts); assert len(mix) == OUT_N * 2000
    BED_DB = -42.0
    gb = gbed(len(mix), BED_DB); gb[-SR // 2:] *= np.linspace(1, 0, SR // 2); mix = mix + gb      # under everything, to the end of the card
    # loudness: one linear gain to TARGET LUFS integrated (measured by ffmpeg ebur128 on the mix before the gain)
    TARGET = -23.0
    tmpw = os.path.join(OUT, 'pre_gain.wav'); wf = wave.open(tmpw, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wf.close()
    # levelling: one soft compressor (threshold -28 dBFS, ratio 4, attack 10 ms, release 250 ms) to narrow the range between the
    # events and the bed (r2 LRA was 18 LU); then one linear gain
    COMP = 'acompressor=threshold=0.04:ratio=4:attack=10:release=250:makeup=1'
    tmpc = os.path.join(OUT, 'pre_gain_comp.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpw, '-af', COMP, '-c:a', 'pcm_s16le', tmpc], check=True)
    mix = read_wav(tmpc); os.remove(tmpc)
    wf = wave.open(tmpw, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wf.close()
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmpw, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I0 = float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
    gain = 10 ** ((TARGET - I0) / 20); pk0 = float(np.abs(mix).max())
    gain = min(gain, 10 ** (-1.5 / 20) / pk0)                                                        # never above -1.5 dBFS sample peak
    mix = mix * gain; os.remove(tmpw)
    log['edit']['sound'] = {'joins_s': joins, 'join_fade_s': FADE / SR, 'bed_dbfs_rms': BED_DB, 'bed': 'sources/knock/src/46874a7c.wav 8.00-8.75 s as random grains, the whole re-edit, 0.5 s fade at the end',
                            'compressor': COMP, 'integrated_after_compressor_before_gain_lufs': I0, 'target_lufs': TARGET, 'gain_db': 20 * math.log10(gain)}
    peak = float(np.abs(mix).max()); assert peak < 0.99, peak
    wavp = os.path.join(OUT, 'sound.wav')
    wf = wave.open(wavp, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); wf.close()
    film = os.path.join(BR, 'film.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wavp, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '112k', '-ac', '2',
                    '-movflags', '+faststart', film], check=True)
    cv2.imwrite(os.path.join(BR, 'poster.jpg'), kept[548], [cv2.IMWRITE_JPEG_QUALITY, 90])
    log['checks']['branch_global_runA_first_vs_runB_first_pre_encode_max_abs_diff_294_462'] = int(np.abs(kept[294].astype(np.int16) - kept[462].astype(np.int16)).max())

    # ---- film trace: what every frame range was rendered from ----
    def rng_poses(a, b):
        outp = []; lastk = None
        for f in range(a, b, 2):
            if f not in committed: continue
            k = json.dumps(committed[f], sort_keys=True)
            outp.append({'film_frame': f, 'pose': {kk: (round(v, 3) if not isinstance(v, str) else v) for kk, v in committed[f].items()}, 'new': k != lastk}); lastk = k
        return outp
    for name, a, b in SEG:
        log['segments'].append({'segment': name, 'film_frames': [a, b], 't': [a / FPS, b / FPS],
                                'picture_from': ({'knock': 'build/film.py: stage() + puppet: lead-in poses from cells/knock/trace.json exposure_sheet 8-32, contact pose from World.knock() at 118 deg, recoil poses by ik; branch B choreography (three sets of three raps at one point, listening holds, no flat hand)',
                                                  'twins': 'build/push.py simulation (film_trace.json push.frames) + boy mattes cells/twins/layers/boy + stage(); puppet composited',
                                                  'call': 'sources/call/frames-render/f%04d.png (branch re-run of the runtime: the dark woman follows to the edge), written by cells/call/build/03_render.py from cells/call/trace.json; puppet composited',
                                                  'law': 'sources/law/frames-render/f%04d.png (branch re-render with the ring mark), cell frames 0-237 only, written by cells/law/build/04_render.py; puppet composited',
                                                  'coda': 'build/film.py stage() registered + puppet from World.knock()/World.move()',
                                                  'endcard': 'build/film.py stage() registered + type taken from the plate crop ref/card.png (FORAGED from the project plate V057, not handmade): its darkness, Lanczos-enlarged, is the matte'}[name]),
                                'man_poses': rng_poses(a, b)})
    log['man'] = {'rig': 'cells/knock/layers + cells/knock/build/world.py (B2)', 'knock_call': {k: v for k, v in K.items() if k != 'failed_traversal'},
                  'failed_traversal': K['failed_traversal'], 'enter_call': ENTER, 'events': snd, 'world_hash_initial': h0, 'world_hash_final': Wd.hash()}
    log['sound'] = {'file': 'sources/film/sound.wav', 'sha256': sha(wavp), 'peak': peak,
                    'parts': ['build/film.py (knock: bed + knocks + cloth)', 'build/push.py make_sound()', 'cells/call/build/sound.wav', 'cells/law/build/sound.wav'],
                    'added': snd, 'cloth': 'band-limited noise 500-3200 Hz, 90 ms per pose change, knock and coda', 'bed': 'sources/knock/src/46874a7c.wav 8.00-8.75 s looped, -46 dBFS, film frames 0-288 and CODA0-end (0.5 s fade at the very end)', 'seed': 190141}
    log['inputs_sha256'] = {p: sha(os.path.join(CARD, p)) for p in ['build/push.py', 'cells/twins/layers/boy/index.json', 'cells/knock/trace.json', 'cells/twins/trace.json', 'cells/call/trace.json', 'cells/law/trace.json',
                                                                   'cells/knock/scene.mp4', 'cells/twins/scene.mp4', 'cells/call/scene.mp4', 'cells/law/scene.mp4', 'ref/card.png', 'ref/geometry.json']}
    json.dump(log, open(os.path.join(BR, 'film_trace.json'), 'w'), indent=1)
    print(json.dumps(log['checks'], indent=1)); print('size', os.path.getsize(film))


if __name__ == '__main__':
    main()
