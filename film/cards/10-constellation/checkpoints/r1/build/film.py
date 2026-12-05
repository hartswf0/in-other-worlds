#!/usr/bin/env python3
"""film.py (card 10, The Constellation), repair r1. The montage editor's assembly, rebuilt as ONE staged film rather than four cell clips
end to end. Every shot is rendered here from the same world: the four cut-out sets of cell held-ring (cells/held-ring/layers, cut with
cv2.grabCut by cells held-ring and drawn-trail; no SAM, binary mattes) and one band simulation (build/band.py on cell C's stage, copied as
build/stage_c.py) that runs without a break from film 11 s to 52 s. Cameras are cuts and, in the release/return shot, a continuous move
(no cut). No dissolve, fade, wipe, arrow, box, grid or caption is made anywhere in this script.
 A 0-11 s    the four worlds apart, each on its own short piece of line (handmade), each in its own act and its own sound
 B 11-23 s   one open line: the climber takes hold, the fist brings the free end round and joins it; the ring rounds in the wide
 C 23-39 s   held; the climber heaves and the others are dragged; ONE continuous shot: the child lets go (close), the camera pulls out
             while the ring springs out of true and the others are carried, pushes in as the child comes back, pulls out as it rounds
 D 39-52 s   four views: each holder's act in close, cut to the others moved by it in the wide (policeman leans in; fist lets go;
             climber lets go; child pulls)
 K 52-58 s   the handmade card (hard cut from the last card-framing wide)
 usage: film.py [crf]"""
import numpy as np, cv2, json, os, sys, subprocess, hashlib, wave, glob, math, time
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
import band as BD, stage_c as S
LAYD = os.path.join(CARD, 'cells', 'held-ring', 'layers'); SRC = os.path.join(CARD, 'sources')
OUT = os.path.join(SRC, 'editor', 'frames-film-r1'); FPS = 24; SR = 48000; W = 960
PAPER = (251, 244, 232); INK = (30, 30, 24); S0 = 960 / 361.0; LINE = 1.6
GEO = json.load(open(f'{CARD}/ref/geometry.json'))
NF = 1392; SIM0 = 264; SIM1 = SIM0 + BD.NS                       # film frames: sim runs 264..1248
CARDCAM = (S0, 180.5, 180.5)
HOLD = dict(haul=dict(op='HAUL', flip=False, rot=-25.0, height=79.9, src_h=400.0),     # card px heights in the order of the disc radii
            halt=dict(op='HALT', flip=True, rot=0.0, height=46.9, src_h=290.0),
            mark=dict(op='MARK', flip=False, rot=0.0, height=32.3, src_h=96.0),
            child=dict(op='PRESS', flip=True, rot=0.0, height=22.4, src_h=190.0))
ZORD = ['halt', 'mark', 'haul', 'child']
CUT = json.load(open(f'{LAYD}/cutouts.json')); REC = {w: {d['frame']: d for d in CUT[w]} for w in CUT}
GOOD = [191, 192, 193, 194, 205, 206, 207, 211, 212, 213, 214, 215, 217, 218, 219, 220, 221]   # climber drawings with the fist inside the matte (cell C)
MARKD = [d for d in REC['mark'] if d <= 50]; HALTD = sorted(d for d in REC['halt'] if d <= 22)   # later drawings: he turns away and the cut loses the arm (not used)
THR = 1.8; TOL = 0.6
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
def pp(seq, k): n = len(seq); k %= (2 * n - 2); return seq[k] if k < n else seq[2 * n - 2 - k]
_tex = {}
def tex(w, fr):
    if (w, fr) not in _tex: _tex[(w, fr)] = cv2.imread(f'{LAYD}/{w}/{fr:04d}.png', cv2.IMREAD_UNCHANGED)
    return _tex[(w, fr)]
hs = np.array([REC['child'][f]['hand_src'] for f in range(50, 61)]); CH_PIV = [float(np.median(hs[:, 0])), float(np.median(hs[:, 1]))]
def pivot(w, fr):
    d = REC[w][fr]; return [CH_PIV[0] - d['bbox'][0], CH_PIV[1] - d['bbox'][1]] if w == 'child' else list(d['hand'])
# the child's palm distance to the hold point per drawing, read from the matte (cell C's rule)
PD = {}
for fr, d in REC['child'].items():
    a = tex('child', fr)[..., 3] > 127; ys, xs = np.nonzero(a)
    PD[fr] = float(np.sqrt(((xs + d['bbox'][0] - CH_PIV[0]) ** 2 + (ys + d['bbox'][1] - CH_PIV[1]) ** 2).min()))

# ---------------- EXPOSURE SHEET (film frames -> drawing per holder). AUTHORED, frame by frame from the cut sequences.
REL_D = 726; BACK_D = 822            # film frames: the child's palm starts down (reversed source order); the palm starts back up
HAUL_OFF = SIM0 + BD.SCH['haul_off'][0]; HAUL_ON = SIM0 + BD.SCH['haul_off'][1]
def xs_child(f):
    if f < REL_D: return pp(list(range(52, 61)), f // 2)
    if f < REL_D + 36: return 60 - (f - REL_D)                       # 60..25: the palm comes off, he turns to the door
    if f < BACK_D: return max(2, 24 - (f - REL_D - 36) // 2)          # turned away, on twos
    if f < BACK_D + 22: return 38 + (f - BACK_D)                     # 38..59: the palm goes back up
    return pp(list(range(52, 61)), (f - BACK_D) // 2)
def xs_haul(f):
    if f < 60: return 176 + min(f // 4, 14)                          # A1: bent over, coming to his piece
    if f < SIM0: return pp(GOOD[:9], (f - 60) // 3)
    s = f - SIM0
    if s < 40: return 176 + min(s // 3, 14)                          # B: comes to the line (not gripping)
    if s < 64: return GOOD[min((s - 40) * 7 // 24, 6)]                # takes hold
    if s < 300: return pp(GOOD[4:9], (s - 64) // 4)
    if s < 342: return GOOD[7 + min((s - 300) * 10 // 42, 9)]         # C: the heave, he comes up and back on the line
    if s < 468: return pp(GOOD[12:17], (s - 342) // 3)
    if s < 492: return GOOD[16 - (s - 468) // 2]                      # thrown: the rise run backwards, on twos
    if f < HAUL_OFF: return pp(GOOD[4:9], (s - 492) // 3)
    if f < HAUL_ON: return 190 - min((f - HAUL_OFF) // 2, 14)        # D3: lets go, sinks back onto the slope (approach run backwards)
    return GOOD[min((f - HAUL_ON) // 2, 8)] if f < HAUL_ON + 18 else pp(GOOD[4:9], (f - HAUL_ON) // 3)
def xs_halt(f):
    if f < 60: return HALTD[0]
    if f < 114: return HALTD[min(f - 60, len(HALTD) - 1)] if f < 82 else pp(HALTD[-4:], (f - 82) // 3)   # A2: the arm goes up, then holds
    if SIM0 <= f < SIM0 + 22: return HALTD[min(f - SIM0, len(HALTD) - 1)]
    return pp(HALTD[-4:], f // 4)
def xs_mark(f): return pp(MARKD, f if (114 <= f < 162 or SIM0 + 110 <= f < SIM0 + 192) else f // 2)
XS = dict(haul=xs_haul, halt=xs_halt, mark=xs_mark, child=xs_child)

# ---------------- THE BAND (one run)
def simulate():
    home = S.node_home(S.SLOTS['W3']); st = dict(grip=True, peg=home.copy(), re=None, pegs=[], grips=[], first_off=None, first_on=None)
    def press_cb(f, xn):
        if f < 0: return True, home
        F = f + SIM0; up = PD[xs_child(F)] <= THR
        if st['grip'] and not up and st['first_off'] is None: st['grip'] = False; st['first_off'] = f   # the palm leaves the line (read from the matte)
        if not st['grip']:
            if F >= BACK_D:                                           # AUTHORED: he steps to where the line now is
                u = S.ease(S.ramp(F, BACK_D, BACK_D + 10)); st['peg'] = (1 - u) * home + u * xn
            if up and np.linalg.norm(st['peg'] - xn) <= TOL: st['grip'] = True; st['re'] = (f, xn.copy()); st['first_on'] = f
        if st['grip'] and st['re'] is not None:
            u = S.ease(S.ramp(f, st['re'][0], st['re'][0] + BD.REACH)); st['peg'] = (1 - u) * st['re'][1] + u * home
        st['pegs'].append(st['peg'].copy()); st['grips'].append(bool(st['grip']))
        return st['grip'], st['peg']
    L = BD.run(press_cb); L['child_peg'] = np.array(st['pegs']); L['release'] = st['first_off']; L['regrip'] = st['first_on']
    return L

def pegs_at(f, L):
    """pose of each holder at film frame f: pos (card px, the hand), rot (deg), drawing, gripping. Positions come from the band log."""
    out = {}
    if f < SIM0:                                                      # A: apart, each at its own place, on its own piece
        for w, h in HOLD.items():
            i = L['node'][h['op']]; pos = S.node_home(i); rot = h['rot']
            if w == 'haul': u = S.ease(S.ramp(f, 0, 50)); pos = pos + S.pull_dir(i) * 10 * (1 - u); rot = h['rot'] - 6 * (1 - u)
            out[w] = dict(pos=pos, rot=rot, drawing=XS[w](f), grip=True)
        return out
    s = min(f - SIM0, BD.NS - 1); x = L['x'][s]; g = L['grip'][s]; R = L['react'][s]
    for w, h in HOLD.items():
        op = h['op']; i = L['node'][op]; home = S.node_home(i); rot = h['rot']
        if w == 'haul':
            if g[op]: pos = x[i]; out_ = float((x[i] - home) @ S.pull_dir(i)); rot = h['rot'] - 0.8 * out_ - 0.6 * float(np.linalg.norm(x[i] - home))
            elif s < BD.SCH['take'][0]: u = S.ease(S.ramp(s, 6, BD.SCH['take'][0])); pos = home + S.pull_dir(i) * 16 * (1 - u)
            else:                                                     # let go: he is where his hand left the line, sinking back
                k = HAUL_OFF - SIM0 - 1; u = S.ease(S.ramp(s, k, k + 20)); pos = L['x'][k][i] + S.pull_dir(i) * 9 * u; rot = h['rot'] + 8 * u
        elif w == 'mark':
            if not L['joined'][s]: pos = x[L['n'][s] - 1]
            elif g[op]: pos = x[i]
            else: k = SIM0 + BD.SCH['mark_off'][0]; kk = k - SIM0 - 1; u = S.ease(S.ramp(f, k, k + 10)); pos = L['x'][kk][i] + S.radial(i) * 7 * u   # lifted off
            rot = -0.9 * float((x[i] - home) @ np.array([0.0, 1.0])) if L['joined'][s] else 0.0
        elif w == 'child':
            pos = L['child_peg'][s]; rot = 0.0
        else:
            pos = x[i]; rn = float(np.hypot(*R[op])); p0 = float(np.linalg.norm(S.PDES['HALT']))
            rot = float(np.clip(-22.0 * (rn - p0) / p0, -16, 16))
        out[w] = dict(pos=np.asarray(pos, float), rot=rot, drawing=XS[w](f), grip=bool(g[op]))
    return out

def matrix(w, p, cam):
    h = HOLD[w]; t = tex(w, p['drawing']); tw = t.shape[1]; sc = h['height'] / h['src_h']
    def T(a, b): m = np.eye(3); m[0, 2] = a; m[1, 2] = b; return m
    def Sc(a, b): m = np.eye(3); m[0, 0] = a; m[1, 1] = b; return m
    def Rt(d): a = math.radians(d); m = np.eye(3); m[:2, :2] = [[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]; return m
    flip = Sc(-1, 1) @ T(-(tw - 1), 0) if h['flip'] else np.eye(3)
    pv = np.array([*pivot(w, p['drawing']), 1.0]); pvf = flip @ pv
    root = T(W / 2, W / 2) @ Sc(cam[0], cam[0]) @ T(-cam[1], -cam[2])
    return root @ T(*p['pos']) @ Rt(p['rot']) @ Sc(sc, sc) @ T(-pvf[0], -pvf[1]) @ flip

# ---------------- CAMERAS: shot list (film frames). keys: [(frame, scale, cx, cy)], eased between keys; a new shot is a hard cut.
def close_cam(w, k):
    i = {'haul': 96, 'halt': 60, 'mark': 0, 'child': 20}[w]; hp = S.node_home(i); out = hp - np.array([179.7, 143.6]); out /= np.linalg.norm(out)
    c = hp + out * HOLD[w]['height'] * 0.38; return (S0 * k, float(c[0]), float(c[1]))
CW = CARDCAM
CH = close_cam('haul', 2.0); CP = close_cam('halt', 3.6); CM = close_cam('mark', 5.2); CC = close_cam('child', 7.6)
CC_rel = (S0 * 7.6, CC[1] + 4, CC[2] - 4); MED = (S0 * 1.12, 172.0, 150.0)
SHOTS = [  # id, f0, f1, scale-name, keys
 ('A1-climber', 0, 60, 'close', [(0, *CH)]), ('A2-policeman', 60, 114, 'close', [(60, *CP)]), ('A3-fist', 114, 162, 'close', [(114, *CM)]),
 ('A4-child', 162, 210, 'close', [(162, *CC)]), ('A5-apart', 210, 264, 'wide', [(210, *CW)]),
 ('B1-one-line', 264, 300, 'wide', [(264, *CW)]), ('B2-climber-takes', 300, 348, 'close', [(300, *CH)]), ('B3-wide', 348, 372, 'wide', [(348, *CW)]),
 ('B4-fist-brings-end', 372, 462, 'medium', [(372, S0 * 2.3, 150.0, 100.0)]), ('B5-ring-rounds', 462, 552, 'wide', [(462, *CW)]),
 ('C1-held', 552, 576, 'wide', [(552, *CW)]), ('C2-heave', 576, 630, 'close', [(576, *CH)]), ('C3-dragged', 630, 690, 'wide', [(630, *CW)]),
 ('C4-let-go-and-return', 690, 936, 'close>medium>close>wide', [(690, *CC_rel), (752, *CC_rel), (776, *MED), (806, *MED), (826, *CC_rel), (880, *CC_rel), (904, *CW)]),
 ('D1-policeman-leans', 936, 960, 'close', [(936, *CP)]), ('D1w', 960, 1012, 'wide', [(960, *CW)]),
 ('D2-fist-lets-go', 1012, 1030, 'close', [(1012, *CM)]), ('D2w', 1030, 1084, 'wide', [(1030, *CW)]),
 ('D3-climber-lets-go', 1084, 1106, 'close', [(1084, *CH)]), ('D3w', 1106, 1160, 'wide', [(1106, *CW)]),
 ('D4-child-pulls', 1160, 1180, 'close', [(1160, *CC)]), ('D4w', 1180, 1248, 'wide', [(1180, *CW)]),
 ('K-card', 1248, 1392, 'card', None)]
def cam_at(f):
    for sid, a, b, sc, keys in SHOTS:
        if a <= f < b:
            if keys is None: return sid, None
            k = [kk for kk in keys if kk[0] <= f][-1]; nx = [kk for kk in keys if kk[0] > f]
            if not nx: return sid, k[1:]
            u = S.ease((f - k[0]) / (nx[0][0] - k[0])); return sid, tuple((1 - u) * np.array(k[1:]) + u * np.array(nx[0][1:]))
    raise ValueError(f)

# ---------------- A: the four pieces of line, apart (handmade)
PIECE = dict(haul=30.0, halt=24.0, mark=18.0, child=14.0)
def pieces(P):
    out = []
    for w, p in P.items():
        i = {'haul': 96, 'halt': 60, 'mark': 0, 'child': 20}[w]; r = S.radial(i); t = np.array([-r[1], r[0]]); c = p['pos']
        out.append((np.array([c - t * PIECE[w] / 2, c + t * PIECE[w] / 2]), False))
    return out

def spline(P, cl):
    k = len(P)
    if k < 4: return P
    idx = np.arange(k if cl else k - 1); p0 = P[(idx - 1) % k if cl else np.maximum(idx - 1, 0)]; p1 = P[idx]; p2 = P[(idx + 1) % k]; p3 = P[(idx + 2) % k if cl else np.minimum(idx + 2, k - 1)]
    tt = np.array([0, 0.25, 0.5, 0.75])[None, :, None]
    c = 0.5 * ((2 * p1[:, None]) + (-p0 + p2)[:, None] * tt + (2 * p0 - 5 * p1 + 4 * p2 - p3)[:, None] * tt ** 2 + (-p0 + 3 * p1 - 3 * p2 + p3)[:, None] * tt ** 3)
    return c.reshape(-1, 2) if cl else np.vstack([c.reshape(-1, 2), P[-1:]])

def compose(f, L):
    """one frame from the band log, the exposure sheet and the camera. returns image, record, cover mask, B3 region"""
    sid, cam = cam_at(f); P = pegs_at(f, L)
    img = np.full((W, W, 3), PAPER[::-1], np.uint8); cover = np.zeros((W, W), np.uint8); region = None
    root = lambda q: (np.asarray(q) - np.array(cam[1:])) * cam[0] + W / 2
    lw = max(1, int(round(min(LINE * cam[0], 16))))
    if f < SIM0: lines = pieces(P); closed = False
    else:
        s = f - SIM0; n = int(L['n'][s]); closed = bool(L['joined'][s]); lines = [(L['x'][s][:n], closed)]
    keep = np.ones((W, W), bool); inside = None
    for pts, cl in lines:
        scr = spline(root(pts), cl); poly = np.round(scr * 16).astype(np.int32)
        if cl:
            inside = np.zeros((W, W), np.uint8); cv2.fillPoly(inside, [poly], 255, cv2.LINE_8, 4)
            keep = cv2.erode(inside, np.ones((5, 5), np.uint8)) == 0          # ring matte: holders exist only outside the band
        cv2.polylines(img, [poly], cl, INK[::-1], lw, cv2.LINE_AA, 4)
    rec = dict(f=f, shot=sid, camera=[round(float(v), 4) for v in cam], layers=[])
    for w in ZORD:
        p = P[w]; M = matrix(w, p, cam); t = tex(w, p['drawing'])
        col = cv2.warpAffine(t[..., :3], M[:2], (W, W), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        a = cv2.warpAffine(t[..., 3], M[:2], (W, W), flags=cv2.INTER_LINEAR, borderValue=0) >= 128
        a &= keep; img[a] = col[a]; cover[a] = 255
        ys = np.nonzero(a.any(1))[0]
        rec['layers'].append(dict(w=w, file=f'cells/held-ring/layers/{w}/{p["drawing"]:04d}.png', drawing=int(p['drawing']), pos=[round(float(p['pos'][0]), 3), round(float(p['pos'][1]), 3)],
                                  rot=round(float(p['rot']), 3), grip=p['grip'], height_px=int(ys[-1] - ys[0] + 1) if len(ys) else 0,
                                  hand_screen=[round(float(v), 1) for v in root(p['pos'])]))
    if inside is not None:
        k = max(1, lw // 2); inner = cv2.erode(inside, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1)))
        region = cv2.erode(inner, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        if region.any():
            d = np.abs(img[region].astype(np.int32) - np.array(PAPER[::-1])); rec['b3'] = dict(px=int(region.sum()), mean=round(float(d.mean()), 3), cutout_px=int((cover[region] > 0).sum()))
    return img, rec

def end_card():
    """HANDMADE: paper, ring and four flat discs from ref/geometry.json, drawn 4x and reduced. TYPE: the card's own letters, lifted from
    ref/card.png (the plate crop) as ink coverage and laid in ink on the flat paper at the same positions; nothing is re-set or re-worded."""
    k = 4; big = np.full((W * k, W * k, 3), PAPER[::-1], np.uint8); r = GEO['ring']; s = S0 * k
    cv2.circle(big, (int(round(r['cx'] * s)), int(round(r['cy'] * s))), int(round(r['r'] * s)), INK[::-1], int(round(r['stroke_px'] * s)), cv2.LINE_AA)
    for d in GEO['discs']: cv2.circle(big, (int(round(d['cx'] * s)), int(round(d['cy'] * s))), int(round(d['r'] * s)), tuple(d['rgb'][::-1]), -1, cv2.LINE_AA)
    img = cv2.resize(big, (W, W), interpolation=cv2.INTER_AREA).astype(np.float32)
    ref = np.array(Image.open(f'{CARD}/ref/card.png').convert('RGB')).astype(np.float32); lum = ref.mean(2)
    cov = np.clip((225.0 - lum) / (225.0 - 60.0), 0, 1); mask = np.zeros_like(cov); bands = [(16, 36), (233, 275), (286, 317)]
    for a, b in bands: mask[a:b] = 1
    cov = cv2.resize(cov * mask, (W, W), interpolation=cv2.INTER_LANCZOS4); cov = np.clip((cov - 0.08) / 0.84, 0, 1)[..., None]
    img = img * (1 - cov) + np.array(INK[::-1], np.float32) * cov
    return np.clip(img + 0.5, 0, 255).astype(np.uint8), bands

# ---------------- SOUND
def rdw(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768
    if w.getframerate() != SR: raise ValueError(p)
    return a
WAV = dict(haul='held-ring/haul.wav', halt='four-sheets/halt.wav', mark='four-sheets/mark.wav', child='four-sheets/door.wav')
# each world's own sound AT ITS ACT. (world, film seconds in, source seconds start, end, gain). Source spans of one world never overlap.
SOUND = [('haul', 0.0, 0.0, 2.5, 0.9), ('halt', 2.5, 0.0, 2.25, 0.8), ('mark', 4.75, 0.0, 2.0, 0.7), ('child', 6.75, 0.0, 2.0, 0.8),
         ('haul', 12.5, 2.5, 3.5, 0.8), ('mark', 15.5, 2.0, 3.1, 0.6), ('halt', 11.0, 2.3, 2.95, 0.5), ('child', 11.6, 2.0, 2.6, 0.5),
         ('haul', 24.0, 3.6, 5.8, 0.9), ('halt', 26.4, 3.0, 3.6, 0.5), ('mark', 26.5, 3.2, 3.6, 0.45),
         ('child', 30.3, 2.7, 4.1, 0.9), ('haul', 31.6, 5.9, 6.8, 0.7), ('mark', 31.4, 3.65, 3.95, 0.5),
         ('child', 34.3, 4.2, 5.7, 0.9),
         ('halt', 39.3, 3.7, 5.2, 0.9), ('mark', 42.6, 3.95, 4.4, 0.8), ('haul', 45.8, 6.9, 8.4, 0.9), ('child', 48.4, 5.8, 7.3, 0.9)]
def sound(L, recs_k):
    N = NF * SR // FPS; out = np.zeros(N); t = np.arange(N) / SR; used = []
    for w, at, a, b, g in SOUND:
        seg = rdw(f'{SRC}/{WAV[w]}')[int(a * SR):int(b * SR)].copy(); k = int(0.008 * SR); seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k)
        i = int(at * SR); out[i:i + len(seg)] += seg * g; used.append(dict(world=w, wav=f'sources/{WAV[w]}', src_start=a, src_end=b, film_t=at, gain=g))
    # HANDMADE: the band as a string. In A each piece is its own short string (unrelated pitches, plucked once each in A5).
    for j, (w, f0) in enumerate((('haul', 174.6), ('halt', 233.1), ('mark', 311.0), ('child', 415.2))):
        i = int((8.9 + 0.42 * j) * SR); n = int(1.6 * SR); tt = np.arange(n) / SR
        out[i:i + n] += (np.sin(2 * np.pi * f0 * tt) + 0.3 * np.sin(4 * np.pi * f0 * tt)) * np.exp(-tt / 0.35) * 0.10
    # from 11 s: each stretch between neighbouring grips sounds a pitch inversely proportional to its straight length; it sounds only while both ends hold
    order = ['MARK', 'PRESS', 'HALT', 'HAUL']; x = L['x']; node = L['node']; C = 110.0 * np.linalg.norm(S.node_home(96) - S.node_home(0))
    fr_f = np.arange(N) * FPS / SR; sims = np.clip(fr_f - SIM0, 0, BD.NS - 1); vox = []
    for j in range(4):
        a, b = order[j], order[(j + 1) % 4]; fr = np.zeros(BD.NS); on = np.zeros(BD.NS)
        for s in range(BD.NS):
            g = L['grip'][s]; ok = g[a] and g[b] and (L['joined'][s] or (a, b) not in (('HAUL', 'MARK'),)) and (s >= BD.SCH['take'][0] or 'HAUL' not in (a, b))
            fr[s] = C / max(np.linalg.norm(x[s][node[a]] - x[s][node[b]]), 1.0); on[s] = 1.0 if ok else 0.0
        fs = np.interp(sims, np.arange(BD.NS), fr); amp = np.convolve(np.interp(sims, np.arange(BD.NS), on), np.ones(960) / 960, 'same') * (fr_f >= SIM0)
        ph = 2 * np.pi * np.cumsum(fs) / SR; vox.append(dict(stretch=f'{a}-{b}', hz=[round(float(fr.min()), 1), round(float(fr.max()), 1)]))
        out += (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * amp * 0.045 * (fr_f < 1248)
    strain = np.interp(sims, np.arange(BD.NS), np.minimum(L['shape'], 0.4)) * (fr_f >= SIM0) * (fr_f < 1248)
    out += 0.35 * strain * np.sin(2 * np.pi * 55 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    rng = np.random.default_rng(10); strikes = []
    G = np.array([[L['grip'][s][o] for o in order] for s in range(BD.NS)])
    for s in range(1, BD.NS):
        for j in range(4):
            if G[s, j] != G[s - 1, j]:
                i = int((SIM0 + s) * SR / FPS); n = int(0.12 * SR); gg = 0.22 if not G[s, j] else 0.12
                out[i:i + n] += rng.standard_normal(n)[:len(out[i:i + n])] * np.exp(-np.arange(n) / (0.018 * SR))[:len(out[i:i + n])] * gg; strikes.append([SIM0 + s, order[j], bool(G[s, j])])
    # K: the card's four arcs as four steady pitches; one paper strike at the cut
    i0 = 1248 * SR // FPS; nK = N - i0; tk = np.arange(nK) / SR; hzk = {}
    for name, deg in GEO['arcs_deg'].items():
        f0 = 110.0 * 121.0 / deg; hzk[name] = round(f0, 1)
        out[i0:] += (np.sin(2 * np.pi * f0 * tk) + 0.4 * np.sin(4 * np.pi * f0 * tk) + 0.2 * np.sin(6 * np.pi * f0 * tk)) * 0.06 * (0.14 + 1.2 * np.exp(-tk / 1.6))
    n = int(0.12 * SR); out[i0:i0 + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / (0.018 * SR)) * 0.12
    out += 0.004 * np.convolve(rng.standard_normal(N), np.ones(48) / 48, 'same') * 6          # HANDMADE paper tone under everything (keeps the track above -50 dBFS)
    e = int(0.25 * SR); out[-e:] *= np.linspace(1, 0, e) ** 0.5
    out = out / np.abs(out).max() * 0.80
    return out, dict(foraged=used, voices=vox, strikes=strikes, card_hz=hzk)

def main(crf=24):
    t0 = time.time(); os.makedirs(OUT, exist_ok=True)
    for p in glob.glob(OUT + '/*.png'): os.remove(p)
    L = simulate(); L['x'] = L['x'].astype(np.float32).astype(np.float64); L['child_peg'] = L['child_peg'].astype(np.float32).astype(np.float64)   # render from the stored precision so the ledger rebuild is exact
    print('sim', round(time.time() - t0, 1), 's  release', L['release'], 'regrip', L['regrip'])
    np.savez_compressed(f'{HERE}/band_log.npz', x=L['x'].astype(np.float32), n=np.array(L['n']), joined=np.array(L['joined']), shape=np.array(L['shape']),
                        grip=np.array([[L['grip'][s][o] for o in S.OPS] for s in range(BD.NS)]), child_peg=L['child_peg'].astype(np.float32),
                        react=np.array([[L['react'][s][o] for o in S.OPS] for s in range(BD.NS)], np.float32))
    recs = []; card, bands = end_card(); cv2.imwrite(f'{HERE}/end_card.png', card)
    for f in range(NF):
        if f >= 1248:
            cv2.imwrite(f'{OUT}/{f:05d}.png', card); recs.append(dict(f=f, shot='K-card', camera=None, layers=[])); continue
        img, rec = compose(f, L); cv2.imwrite(f'{OUT}/{f:05d}.png', img); rec['sha16'] = hashlib.sha256(img.tobytes()).hexdigest()[:16]; recs.append(rec)
        if f % 200 == 0: print(f, round(time.time() - t0, 1))
    mix, slog = sound(L, None)
    wp = f'{SRC}/editor/film-r1.wav'; w = wave.open(wp, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', OUT + '/%05d.png', '-i', wp, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', str(crf), '-preset', 'slow', '-g', '48',
                    '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', '-shortest', f'{CARD}/film.mp4'], check=True)
    cv2.imwrite(f'{CARD}/poster.jpg', cv2.imread(f'{OUT}/{790:05d}.png'), [cv2.IMWRITE_JPEG_QUALITY, 88])
    log = dict(frames=NF, seconds=NF / FPS, crf=crf, size_bytes=os.path.getsize(f'{CARD}/film.mp4'), shots=[dict(id=a, film_frames=[b, c], scale=d, keys=k) for a, b, c, d, k in SHOTS],
               sim=dict(film_frames=[SIM0, SIM1], schedule=BD.SCH, stage_sha256=L['stage_sha256'], band_log='build/band_log.npz', release_sim=L['release'], regrip_sim=L['regrip'],
                        child_rule=f'PRESS grips iff the child matte comes within {THR} source px of the hold point; coming back, iff the palm is within {TOL} card px of the line'),
               exposure_child=dict(release_drawings_from=REL_D, back_from=BACK_D), sound=slog, type_rows_card_px=bands, end_card_sha16=hashlib.sha256(card.tobytes()).hexdigest()[:16],
               cuts='hard cuts only; the C4 shot is one continuous camera move (no cut); no dissolve, fade or wipe is made anywhere', poster='film frame 790 (ring sprung, pulling out)')
    json.dump(log, open(f'{HERE}/film_log.json', 'w'), indent=1)
    json.dump(recs, open(f'{HERE}/frames.json', 'w'), separators=(',', ':'))
    print('done', round(time.time() - t0, 1), 's', log['size_bytes'])

if __name__ == '__main__': main(int(sys.argv[1]) if len(sys.argv) > 1 else 24)
