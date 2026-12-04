"""Cell reach, repair r1, step 2: render 13-27 s (336 frames), run the benches, write the records.
B44 Multiplane Parallax, S208 Affordance Probe, S038 Negative Instance Bench, S039 Occluded Object Foundry.
Run cut.py (hand) and cut2.py (toddler, pan) first. Usage: python3 render.py
 -> sources/reach/frames-out/*.png, cells/reach/*.json, layers/control_*.png"""
import os, sys, json, math, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = os.path.join(CARD, 'sources', 'reach'); sys.path.insert(0, CARD)
import stage
W = H = 960; F = stage.F; PAPER = np.array(stage.PAPER, np.float32); GREEN = np.array(stage.GREEN)
OUT = os.path.join(SRC, 'frames-out'); os.makedirs(OUT, exist_ok=True)

# ---------------- S208: the vision-only judgment, written BEFORE anything is rendered ----------------
VISION_ONLY = dict(id='vision-only-0', made_before_render=True, basis='ref/card.png and stage.wall(CARD) looked at as pictures, no actor specified',
    judgment="The round opening looks reachable: it is by far the largest thing on the wall, it starts 3 px above the square's lower edge, "
             "and the bare wall below it is low. Looking only at the picture, anyone standing at the wall can put something through.",
    predicted=dict(toddler='can put something through', grown_hand='can put something through'))
json.dump(VISION_ONLY, open(os.path.join(CELL, 's208_vision_only.json'), 'w'), indent=1)

# ---------------- timeline (cell frames at 24 fps) ----------------
SH = dict(A=(0, 101), C=(101, 133), D=(133, 288), E=(288, 336)); N = 336
def cam_A(i): return stage.cam(150 + 0.7 * i, 240, 1000)                 # toddler under the opening, the whole wall and the lower rim in frame
def cam_D(i): return stage.cam(170 + 0.4 * (i - 133), 205, 1000)         # the hand, the pan near, the opening
def cam_E(i): return stage.cam(170 + 0.4 * (i - 288), 165, 1000)         # the bare opening
SHUTTER = 1.5
json.dump(dict(A_toddler_under_the_opening=dict(first=cam_A(0), last=cam_A(100), glide_world_px_per_frame=0.7),
               D_hand_and_pan=dict(first=cam_D(133), last=cam_D(287), glide_world_px_per_frame=0.4),
               E_bare_opening=dict(first=cam_E(288), last=cam_E(335), glide_world_px_per_frame=0.4), note='all D = 1000 (D_MIN); lateral glide only'),
          open(os.path.join(CELL, 'stations.json'), 'w'), indent=1)

# ---------------- cut-outs (BGRA files -> RGBA arrays; RGB is the untouched source) ----------------
_c = {}
def rgba(path):
    if path not in _c:
        a = cv2.imread(path, cv2.IMREAD_UNCHANGED); _c[path] = a[:, :, [2, 1, 0, 3]].copy()
    return _c[path]
def srcf(name, i): return cv2.imread(f'{SRC}/{name}/f{i:04d}.png')[:, :, ::-1].copy()
def premul(a):
    p = a.astype(np.float32); p[:, :, :3] *= p[:, :, 3:4] / 255.0; return p
def over(frame, pre):
    a = pre[:, :, 3:4] / 255.0; return pre[:, :, :3] + frame * (1 - a)

def place_sub(layer, src_anchor, world_anchor, m, c, d):
    """a cut-out standing square to the camera at depth d >= 0: ONE uniform scale m * stage.scale(c, d), sub-pixel
    translation, bicubic. Returns the premultiplied RGBA float layer in screen space."""
    assert d >= 0.0, 'law of the elsewhere: nothing foraged behind the wall'
    s = m * stage.scale(c, d); x, y = stage.project(world_anchor, c, d)
    M = np.array([[s, 0, x - s * src_anchor[0]], [0, s, y - s * src_anchor[1]]], np.float32)
    return np.clip(cv2.warpAffine(premul(layer), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0), 0, 255)

# ---- toddler: a standee at d = 60 under the opening. Size: his highest fingertip over all frames used is 60.5 world px below the lower rim.
RIM_Y = stage.OP['c'][1] + stage.OP['ry']                    # 224.7
tm = np.load(f'{CELL}/layers/toddler_masks.npz')
def t_src(i): return int(round(24 + i * 29.97 / 24))        # real speed; cell frame 0..100 -> source 24..149
T_TOP = min(int(np.nonzero(tm[f'{t_src(i):04d}'])[0].min()) for i in range(101))
T_M = 0.75; T_D = 60.0; T_Y = RIM_Y + 60.5; T_SX, T_WX = 200.0, 181.0   # source column 200 stands under the opening's centre line
T_BOTTOM = T_Y + (240 - T_TOP) * T_M                         # world y of the source frame's bottom edge (his truncation)

# ---- pan: a standee on a near plane (d = 350), bottom right, between the camera and the wall
P_M = 1.6; P_D = 350.0; P_SRC = (279.0, 153.0); P_W = (260.5, 308.9)
def p_src(i): j = (i - 133) % 58; return 13 + (j if j < 30 else 58 - j)   # source frames 13..42 forward then back (30 distinct frames; the pan does not move in them)

# ---- hand: a rigid plane tilted in depth. d = -K * t, t = (p - P0).N0 - SAG, capped at D_NEAR; the hand slides along its own axis in that plane
BETA = math.radians(25.0)      # the pinch leads: source direction (sin 25, cos 25) is laid along the hand's axis (a rigid rotation)
K = 0.5; D_NEAR = 150.0; ROOT = math.sqrt(1 + K * K); HM = 2.8; SAG = 15.0
PHI = math.radians(60.0); P0 = np.array([stage.OP['c'][0] + stage.OP['rx'] * math.cos(PHI), stage.OP['c'][1] + stage.OP['ry'] * math.sin(PHI)])   # rim point (222.75, 213.85)
_n = np.array([math.cos(PHI) / stage.OP['rx'], math.sin(PHI) / stage.OP['ry']]); N0 = -_n / np.linalg.norm(_n)       # inward normal of the rim at P0
M0 = np.array([N0[1], -N0[0]]); TARGET = np.array([181.0, 175.0]); AX = (TARGET - P0) / np.linalg.norm(TARGET - P0)     # the hand's axis on the wall picture
HU, HW = float(AX @ N0), float(AX @ M0); _h = math.hypot(HU, HW); HU /= _h; HW /= _h
def hand_state(i):
    j = i - 133
    if j < 50: sg = -260 + 220 * j / 50.0
    elif j < 85: sg = -40 + 45 * (j - 50) / 35.0
    elif j < 103: sg = 5 + 61 * (j - 85) / 18.0
    elif j < 115: sg = 66.0
    elif j < 135: sg = 66 - 96 * (j - 115) / 20.0
    else: sg = -30 - 15 * (j - 135) / 20.0
    if j < 103: s = 16 + min(8, int(j * 9 / 103))
    elif j < 115: s = 25 + int((j - 103) * 5 / 12)
    else: s = min(57, 30 + int((j - 115) * 27 / 40))
    return sg, s
_pose = {}
def hand_pose(s):
    """the cut-out of source frame s without its shadow pixels; fingertip anchor; the seed's own pixels (frames <= 24)."""
    if s in _pose: return _pose[s]
    a = rgba(f'{SRC}/cut/hand/{s:04d}.png').copy(); m0 = (a[:, :, 3] > 0).astype(np.uint8)
    m1 = m0.copy(); m1[a[:, :, :3].max(2) < 62] = 0                  # the cast shadow on the soil is not hand
    n, lab, st, _ = cv2.connectedComponentsWithStats(m1); m1 = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    m1 = cv2.morphologyEx(m1, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) & m0   # but the dark creases between the fingers are: put slits up to 4 px back (source pixels, inside the first mask)
    a[m1 == 0, 3] = 0
    ys, xs = np.nonzero(a[:, :, 3] > 127); k = np.argmax(xs * math.sin(BETA) + ys * math.cos(BETA)); xc = float(xs[k]); yb = int(ys[k])   # the foremost point of the pinch
    sm = np.zeros(a.shape[:2], np.uint8)
    if s <= 24:
        yy = np.arange(a.shape[0])[:, None]; cand = ((a[:, :, 3] > 127) & (a[:, :, :3].min(2) > 150) & (yy > yb - 14)).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(cand)
        if n > 1: sm[lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])] = 255
    _pose[s] = (a, sm, xc, float(yb)); return _pose[s]

_uv = np.meshgrid((np.arange(W) - W / 2.0) / F, (np.arange(H) - H / 2.0) / F)
def plane_maps(c, sg, xc, yb):
    """per screen pixel: where the camera ray meets the hand's plane (depth d), and which source pixel lies there."""
    u, v = _uv; cc = np.array([c['cx'], c['cy']]); q = u * N0[0] + v * N0[1]; A = float((cc - P0) @ N0) - SAG
    d = -K * (A + c['D'] * q) / (1 - K * q); flat = d > D_NEAR; d = np.where(flat, D_NEAR, d)
    px = c['cx'] + (c['D'] - d) * u - P0[0]; py = c['cy'] + (c['D'] - d) * v - P0[1]
    t = px * N0[0] + py * N0[1] - SAG; tc = -D_NEAR / K
    U = np.where(flat, tc * ROOT + (t - tc), t * ROOT); Wc = px * M0[0] + py * M0[1]          # in-plane coordinates: rigid, no stretch
    rU = U - (-SAG * ROOT + sg * HU); rW = Wc - sg * HW
    along = rW * HW + rU * HU; across = rW * HU - rU * HW
    cb, sb = math.cos(BETA), math.sin(BETA)
    return d, (xc + (across * cb + along * sb) / HM).astype(np.float32), (yb + (-across * sb + along * cb) / HM).astype(np.float32)
def hand_layer(layer, c, sg, xc, yb, law=True, omask=None):
    d, mx, my = plane_maps(c, sg, xc, yb)
    o = np.clip(cv2.remap(premul(layer), mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=0), 0, 255)
    if law:
        o[d < 0] = 0                       # first clause: nothing foraged behind the wall
        o[omask] = 0                       # second clause: nothing but paper inside the uncovered opening
    return o, d
def tip_model(sg):
    """world x, y, d of the fingertip anchor for slide sg (model state)."""
    Ut = -SAG * ROOT + sg * HU; t = Ut / ROOT; d = -K * t; p = P0 + (t + SAG) * N0 + sg * HW * M0; return float(p[0]), float(p[1]), float(d)

def wall_f(c):
    """stage.wall, with the frozen stage's Lanczos ringing inside the opening reset to exact paper (cells drift and approach do the same)."""
    fr = np.asarray(stage.wall(c, 1.0)).astype(np.float32); m = stage.opening_mask(c, 1.0)
    m = cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; fr[m] = PAPER; return fr
def insert(layer, k, ox, oy):
    im = Image.fromarray(layer).resize((int(layer.shape[1] * k), int(layer.shape[0] * k)), Image.LANCZOS)
    fr = Image.new('RGB', (W, H), stage.PAPER); fr.paste(im, (ox, oy)); return np.asarray(fr).astype(np.float32)

def render(i, law=True, freeze=False):
    """returns frame (uint8 RGB), info. freeze=True keeps every cut-out's pose and slide fixed (first frame of the shot) while the camera moves."""
    info = dict(frame=i)
    if i < 101:
        c = cam_A(i); fr = wall_f(c); s = t_src(0 if freeze else i)
        lay = place_sub(rgba(f'{SRC}/cut2/toddler/{s:04d}.png'), (T_SX, T_TOP), (T_WX, T_Y), T_M, c, T_D); fr = over(fr, lay)
        info.update(shot='A', cam=c, src=s, layers=dict(toddler=lay[:, :, 3] > 127), planes=[dict(id='wall', d=0), dict(id='toddler', d=T_D, src=s)])
    elif i < 133:
        s = int(round(172 + (i - 101) * 29.97 / 24)); fr = insert(srcf('hand', s)[60:210, 170:320], 5.6, 60, 60)
        info.update(shot='C', cam=None, src=s, insert='rectangular print, source crop x170-320 y60-210, 5.6 x source: the pick-up alone')
    elif i < 288:
        c = cam_D(i); fr = wall_f(c); k = 133 if freeze else i
        sg, s = hand_state(k) if not freeze else (40.0, 22); layer, sm, xc, yb = hand_pose(s)
        om = cv2.dilate(stage.opening_mask(c, 1.0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        pre, d = hand_layer(layer, c, sg, xc, yb, law, om); fr = over(fr, pre)
        sl = np.dstack([sm] * 4); sv, _ = hand_layer(sl, c, sg, xc, yb, law, om); su, _ = hand_layer(sl, c, sg, xc, yb, False)
        ps = p_src(k); pan = place_sub(rgba(f'{SRC}/cut2/pan/{ps:04d}.png'), P_SRC, P_W, P_M, c, P_D)
        fr = over(fr, pan)
        seedvis = (sv[:, :, 3] > 127) & ~(pan[:, :, 3] > 127)
        info.update(shot='D', cam=c, slide=sg, src=s, pan_src=ps, tip=tip_model(sg), seed_visible_px=float(seedvis.sum()), seed_total_px=float((su[:, :, 3] > 127).sum()),
                    layers=dict(hand=pre[:, :, 3] > 127, pan=pan[:, :, 3] > 127), pan_rgb=pan, depth=d,
                    planes=[dict(id='wall', d=0), dict(id='hand', d='tilted plane: 0 on the line 15 px inside the rim point, rising 0.5 per world px to 150', src=s), dict(id='pan', d=P_D, src=ps)])
    else:
        c = cam_E(i); fr = wall_f(c); info.update(shot='E', cam=c, planes=[dict(id='wall', d=0)])
    return np.clip(fr + 0.5, 0, 255).astype(np.uint8), info

# ---------------- S038 detectors: pixels and the camera station only ----------------
def detect(fr, c):
    a = fr.astype(int); r = dict(foraged_in_opening=0, hand_in_opening=0, dot=0, seed=0)
    if c is None: return r
    notpaper = np.abs(a - PAPER.astype(int)).sum(2) > 28
    m = cv2.erode(stage.opening_mask(c, 1.0).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    skin = notpaper & (R > 90) & (R - B > 14) & (R - B < 70) & (R - G > 8) & (G > B - 6)
    ochre = np.abs(a - np.array(stage.OCHRE)).sum(2) < 60
    r['foraged_in_opening'] = int((m & notpaper & ~ochre).sum()); r['hand_in_opening'] = int((m & skin).sum()); r['dot'] = int((m & ochre).sum())
    # seed: a pale, nearly neutral blob that is neither paper nor green, touching skin, in the upper left part of the frame (toward the opening)
    green = np.abs(a - GREEN).sum(2) < 110
    pale = notpaper & ~green & (a.min(2) > 150) & (R - B < 26) & (a.max(2) < 236)
    near = cv2.dilate(skin.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    cand = cv2.morphologyEx((pale & near & ~skin).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); cand[650:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(cand); r['seed'] = int(max([st[j, cv2.CC_STAT_AREA] for j in range(1, n)] or [0]))
    return r
TH = dict(foraged_in_opening=1, hand_in_opening=1, dot=1, seed=60)

def main():
    log = []; bench = []; absn = []; s208 = dict(toddler=[], hand=[]); occl = []
    for i in range(N):
        fr, info = render(i); Image.fromarray(fr).save(f'{OUT}/{i:04d}.png'); c = info.get('cam'); det = detect(fr, c)
        if c is not None: absn.append(dict(frame=i, **stage.absence_report(Image.fromarray(fr), c, 1.0)))
        gt = dict(foraged_in_opening='absent', hand_in_opening='absent', dot='absent', seed='absent')
        if info['shot'] == 'C': gt['seed'] = 'ambiguous'
        if info['shot'] == 'D' and info['seed_total_px'] > 0:
            v, t = info['seed_visible_px'], info['seed_total_px']; gt['seed'] = 'positive' if v >= 0.95 * t else ('absent' if v == 0 else 'ambiguous')
        for q in gt:
            bench.append(dict(id=f'{q}@{i:04d}', query=q, frame=i, shot=info['shot'], annotated=gt[q], absent_flag=gt[q] == 'absent', evidence_px=det[q],
                              prediction='positive' if det[q] >= TH[q] else 'absent', revision=2))
        if info['shot'] == 'A':     # S208 toddler, from the rendered frame: highest non-paper pixel below the square, back to world px on his plane
            a = fr.astype(int); y0 = int(stage.project((0, stage.SQ['y1']), c)[1]) + 6; npx = np.abs(a - PAPER.astype(int)).sum(2) > 40; npx[:y0] = False
            top = int(np.nonzero(npx.any(1))[0].min()); wy = c['cy'] + (top - H / 2) / stage.scale(c, T_D)
            rim_s = stage.project((0, RIM_Y), c)[1]
            s208['toddler'].append(dict(frame=i, src=info['src'], top_screen_y=top, top_world_y=round(wy, 2), below_rim_world_px=round(wy - RIM_Y, 2), rim_screen_y=round(rim_s, 1), gap_screen_px=round(top - rim_s, 1),
                                        figure_screen_h=int(H - top)))
        if info['shot'] == 'D':
            ha = info['layers']['hand']; pa = info['pan_rgb'][:, :, 3] >= 254; both = ha & pa
            okp = int((np.abs(fr[both].astype(np.float32) - info['pan_rgb'][:, :, :3][both]).max(1) <= 2).sum()) if both.any() else 0   # where pan is opaque the frame shows the pan
            occl.append(dict(frame=i, hand_px=int(ha.sum()), pan_px=int(pa.sum()), overlap_px=int(both.sum()), overlap_px_showing_the_nearer_plane=okp))
            d = info['depth']; x, y, dt = info['tip']
            s208['hand'].append(dict(frame=i, slide=round(info['slide'], 2), src=info['src'], tip_world_model=[round(x, 2), round(y, 2)], tip_depth_model=round(dt, 2),
                                     drawn_min_depth=round(float(d[ha].min()), 2) if ha.any() else None, seed_visible_px=info['seed_visible_px'], seed_total_px=info['seed_total_px']))
        log.append({k: v for k, v in info.items() if k not in ('layers', 'depth', 'pan_rgb')})
    # ---- S038 control: the deepest frame with the law switched off (hand NOT cut); the bench must flag it
    ci = 133 + 108; frc, inf = render(ci, law=False); Image.fromarray(frc).save(f'{CELL}/layers/control_hand_not_cut_f{ci:04d}.png')
    det = detect(frc, inf['cam']); abc = stage.absence_report(Image.fromarray(frc), inf['cam'], 1.0); ha = inf['layers']['hand']; d = inf['depth']
    dmin = float(d[ha].min()); yx = np.argwhere(ha & (d <= dmin + 0.05))[0]
    control = dict(frame=ci, law='off', detections=det, absence_report=abc, flagged=bool(det['hand_in_opening'] >= 1 and det['foraged_in_opening'] >= 1 and abc['not_paper_px'] > 0),
                   uncut_farthest_hand_pixel_screen_xy=[int(yx[1]), int(yx[0])], uncut_farthest_hand_pixel_depth=round(dmin, 2),
                   how='the uncut hand is found in the control frame by its pixels; the depth of its farthest pixel is read from the plane the ray through that pixel meets')
    # ---- B44: camera stations of the frames actually shown (first and last of each shot), poses frozen so that only the camera moves
    def cenx(m): return float(np.nonzero(m)[1].mean())
    def green_edge(fr, c):
        a = fr.astype(float); row = int(stage.project((0, 64), c)[1]) if stage.project((0, 64), c)[1] > 2 else int(stage.project((0, 70), c)[1])
        w = np.clip(1 - np.abs(a[row] - GREEN).sum(1) / np.abs(PAPER - GREEN).sum(), 0, 1); return float((w * np.arange(W)).sum() / w.sum())
    def acen(alpha): w = alpha.astype(np.float64); return float((w.sum(0) * np.arange(W)).sum() / w.sum())
    par = []
    for shot, (i0, i1) in (('A', (0, 100)), ('D', (133, 287))):
        f0, n0 = render(i0, freeze=True); f1, n1 = render(i1, freeze=True); c0, c1 = n0['cam'], n1['cam']; dcx = c1['cx'] - c0['cx']
        par.append(dict(shot=shot, frames=[i0, i1], plane='wall', d=0, measured_px=round(green_edge(f0, c0) - green_edge(f1, c1), 2), expected_px=round(dcx * stage.scale(c0, 0), 2)))
        if shot == 'A':
            def tod(fr, c):    # from the frame's pixels: darkness-weighted centroid of everything below the square
                a = np.abs(fr.astype(np.float64) - PAPER).sum(2); a[a < 12] = 0; a[:int(stage.project((0, stage.SQ['y1']), c)[1]) + 6] = 0; return float((a.sum(0) * np.arange(W)).sum() / a.sum())
            par.append(dict(shot=shot, frames=[i0, i1], plane='toddler', d=T_D, measured_px=round(tod(f0, c0) - tod(f1, c1), 2), expected_px=round(dcx * stage.scale(c0, T_D), 2)))
        else:
            h0, h1 = n0['layers']['hand'] & ~n0['layers']['pan'], n1['layers']['hand'] & ~n1['layers']['pan']; d0 = n0['depth']
            for nm, lo, hi in (('hand at its cut edge on the rim', 0.0, 5.0), ('hand, d 20-25', 20.0, 25.0), ('hand, d 40-45', 40.0, 45.0), ('hand, d 60-65', 60.0, 65.0)):
                b0 = h0 & (d0 >= lo) & (d0 < hi); b1 = h1 & (n1['depth'] >= lo) & (n1['depth'] < hi)
                if b0.sum() < 300 or b1.sum() < 300: par.append(dict(shot=shot, frames=[i0, i1], plane=nm, not_measured='band hidden by the pan or out of frame in one of the two frames', band_px=[int(b0.sum()), int(b1.sum())])); continue
                dm = float(d0[b0].mean())
                par.append(dict(shot=shot, frames=[i0, i1], plane=nm, d=round(dm, 2), measured_px=round(cenx(b0) - cenx(b1), 2), expected_px=round(dcx * stage.scale(c0, dm), 2), band_px=[int(b0.sum()), int(b1.sum())]))
            def left(al): return float(np.nonzero((al > 127).any(0))[0].min())
            par.append(dict(shot=shot, frames=[i0, i1], plane='pan', d=P_D, how='left edge of the pan (whole pixels)', measured_px=round(left(n0['pan_rgb'][:, :, 3]) - left(n1['pan_rgb'][:, :, 3]), 2), expected_px=round(dcx * stage.scale(c0, P_D), 2)))
    for p in par:
        if 'measured_px' in p: p['error_pct'] = round(100 * abs(p['measured_px'] - p['expected_px']) / p['expected_px'], 2)
    # ---- summaries
    def tally(q):
        t = dict(positive_ok=0, absent_ok=0, false_positive=0, miss=0, ambiguous=0, ambiguous_frames=[], fp_frames=[], miss_frames=[])
        for b in (b for b in bench if b['query'] == q):
            if b['annotated'] == 'ambiguous': t['ambiguous'] += 1; t['ambiguous_frames'].append([b['frame'], b['prediction'], b['evidence_px']])
            elif b['annotated'] == 'positive':
                if b['prediction'] == 'positive': t['positive_ok'] += 1
                else: t['miss'] += 1; t['miss_frames'].append(b['frame'])
            elif b['prediction'] == 'absent': t['absent_ok'] += 1
            else: t['false_positive'] += 1; t['fp_frames'].append(b['frame'])
        return t
    summ = {q: tally(q) for q in TH}
    seedrows = [h for h in s208['hand'] if h['seed_total_px'] > 0]
    cross = next(h for h in seedrows if h['seed_visible_px'] <= 0.5 * h['seed_total_px'] and h['frame'] > 200); gone = next(h for h in seedrows if h['seed_visible_px'] == 0 and h['frame'] > 200)
    tmax = min(s208['toddler'], key=lambda r: r['top_world_y']); deep = min(s208['hand'], key=lambda r: r['tip_depth_model'])
    json.dump(dict(queries=list(TH), thresholds_px=TH, control=control, summary=summ, records=bench), open(f'{CELL}/s038_bench.json', 'w'))
    json.dump(dict(vision_only=VISION_ONLY, lower_rim_world_y=RIM_Y, actors=[
        dict(id='actor-toddler', geometry_world_px=dict(x_under_opening_centre=T_WX, d=T_D, world_px_per_source_px=T_M, visible_height=round((240 - T_TOP) * T_M, 1), truncation_world_y=round(T_BOTTOM, 1),
                 floor_note='his cut-out ends at the source frame edge, below the film frame; stage.FLOOR_Y = 310 is NOT honoured for him (see amendments.md)'),
             ability='stands at the wall and raises one arm; cannot climb; legs not in the source', relation_to_rim='under the opening, below the lower rim',
             proposed_affordance='can put something through', action='reaches up, palm flat on the wall, looks round at us (source frames 24-149, real speed)',
             result=dict(highest_point_world_y=tmax['top_world_y'], at_frame=tmax['frame'], below_rim_world_px=tmax['below_rim_world_px'], gap_on_screen_px=tmax['gap_screen_px'], figure_height_on_screen_px=tmax['figure_screen_h'],
                         outcome='FAILS', evidence='measured from rendered frames (highest non-paper pixel below the square, inverse projection at d = 60)')),
        dict(id='actor-hand', geometry_world_px=dict(rim_point=[round(float(P0[0]), 2), round(float(P0[1]), 2)], axis=[round(float(AX[0]), 3), round(float(AX[1]), 3)], world_px_per_source_px=HM,
                 plane='tilted: d = -0.5 * ((p - rim point) . inward normal - 15), capped at d = 150'),
             ability='reaches along the tilted plane from the room, from behind the pan; arm beyond the source frame edge not in the source', relation_to_rim='enters over the lower right rim',
             proposed_affordance='can put something through', action='carries a seed in its fingertips up to the rim and in, lets go out of sight, withdraws',
             result=dict(deepest_tip_depth_model=deep['tip_depth_model'], at_frame=deep['frame'], uncut_farthest_pixel_depth_from_control_frame=control['uncut_farthest_hand_pixel_depth'], control_frame=control['frame'],
                         drawn_min_depth_in_film_frames=min(h['drawn_min_depth'] for h in s208['hand'] if h['drawn_min_depth'] is not None), outcome='PASSES',
                         evidence='depth of the farthest hand pixel measured on the control frame rendered with the law off; in the film frames no hand pixel is drawn at d < 0'))],
        verdict='vision-only judgment wrong for actor-toddler, right for actor-hand', per_frame=s208), open(f'{CELL}/s208_probe.json', 'w'), indent=0)
    ov = [o for o in occl if o['overlap_px'] > 0]
    json.dump(dict(parallax=par, occlusion=dict(order='painter order by depth: wall (0), toddler (60) / hand (0..150), pan (350)', frames_with_hand_and_pan_overlapping=len(ov),
                   frames_where_every_overlap_pixel_shows_the_pan=sum(1 for o in ov if o['overlap_px_showing_the_nearer_plane'] == o['overlap_px']), per_frame=occl,
                   note='two foraged planes (hand, pan) share shot D; shot A has one foraged plane and the wall'), frames=log), open(f'{CELL}/b44_scene.json', 'w'), indent=0)
    json.dump(dict(frames=absn, max_not_paper_px=max(a['not_paper_px'] for a in absn), frames_checked=len(absn), note='shot C (frames 101-132) is a close print on paper with no opening on screen; not in this list'), open(f'{CELL}/absence.json', 'w'), indent=0)
    cf = cross['frame']; cs = stage.project(tuple(P0), cam_D(cf)); g = 9.81 * 0  # no physics is asserted; candidate fates are stated, not simulated on screen
    lx, ly, ld = deep['tip_world_model'][0], deep['tip_world_model'][1], deep['tip_depth_model']; t_rest = (336 - 236) / 24.0
    json.dump(dict(cell='reach', revision=2, film_frame_offset=312, note='frames below are cell frames (0 = 13.0 s); add 312 for film frames',
        seed=dict(what='the pale seed held in the fingertips in Victory Gardens clip frames 16-24: its own pixels in each pose frame, cut together with the hand (no patch)'),
        crossed=dict(wall_plane_point_world=[round(float(P0[0]), 2), round(float(P0[1]), 2), 0.0], where='the lower right rim of the opening, 60 degrees round from its right-hand point',
                     cell_frame_half_cut=cf, cell_frame_fully_gone=gone['frame'], film_time_s=round(13 + cf / 24.0, 3), screen_xy_at_crossing=[round(cs[0], 1), round(cs[1], 1)]),
        last_modelled_position=dict(world_xyd=[lx, ly, ld], at_cell_frames=[236, 247], status='model state only, never drawn; the hand let go while out of sight (source frames 25-29)'),
        candidate_fates=[
            dict(id='stays', text='stays where it was left', candidate_state_at_cell_end=dict(world_xyd=[lx, ly, ld]), assumes='something there holds it', evidence='none'),
            dict(id='falls', text='falls', candidate_state_at_cell_end=dict(direction=[0, 1], leaves_the_opening_below_world_y=round(RIM_Y, 1), free_fall_world_px_if_1px_is_1cm=round(0.5 * 981 * t_rest ** 2, 0)), assumes='down behind the wall is the same down as in the room', evidence='none'),
            dict(id='rises', text='rises', candidate_state_at_cell_end=dict(direction=[0, -1], leaves_the_opening_above_world_y=round(stage.OP['c'][1] - stage.OP['ry'], 1)), assumes='what is up and what is down can change there', evidence='none')],
        chosen=None, drawn=[], end_state=dict(shutter=SHUTTER, opening='empty', dot=None, hand='withdrawn, fingers loose and empty, out of the last shot'),
        stage_note='stage.wall does not draw a parked shutter (only shutter < 1.0); frames here are rendered with the opening clear'), open(f'{CELL}/handoff.json', 'w'), indent=1)
    print('absence max', max(a['not_paper_px'] for a in absn), 'of', len(absn))
    print('toddler', tmax); print('hand deepest', deep); print('control', control)
    for p in par: print(p)
    for q in summ: print(q, {k: v for k, v in summ[q].items() if not k.endswith('frames')}, 'fp', summ[q]['fp_frames'], 'miss', summ[q]['miss_frames'])
    print('seed ambiguous', summ['seed']['ambiguous_frames'][32:]); print('cross', cf, 'gone', gone['frame'], 'occl', len(ov), sum(1 for o in ov if o['overlap_px_showing_the_nearer_plane'] == o['overlap_px']))
    print('T_TOP', T_TOP, 'T_BOTTOM', T_BOTTOM, 'P0', P0, 'AX', AX, 'tip at 66', tip_model(66.0))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for i in map(int, sys.argv[1:]): Image.fromarray(render(i)[0]).save(f'{OUT}/test_{i:04d}.png')
    else: main()
