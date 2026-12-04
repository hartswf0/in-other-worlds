"""Card 05, cell let-go, revision 1 (repair). One engine for run 1 (immutable revision r1 = cell 1's published trace and kit)
and the branches (control s=1.00, sweep values, chosen deviation). Everything is drawn through cells/as-it-was/build/kit.py:
cell 1's mast, stand point, body scale, attendant, outline rule and cut-outs. This cell cuts nothing of its own.
S270: revisions, deed slot, recomputed dependencies (arc, poses, landing, events, trail, ring emission list).
S218: ballistic model FITTED by least squares to cell 1's trace (wide flight frames only), one bounded parameter.
B38: <=10 real kit poses, dynamic-programming decoder with transition cost, minimum and maximum holds."""
import os, sys, json, math, hashlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(HERE, '../../..'))
SRC = os.path.join(CARD, 'sources/let-go'); C1 = os.path.join(CARD, 'cells/as-it-was'); C1SRC = os.path.join(CARD, 'sources/as-it-was')
sys.path.insert(0, CARD); sys.path.insert(0, os.path.join(C1, 'build'))
import stage, kit
W = H = 960; G0 = 312; T = kit.KIT['timing']
C0 = T['stand'][0]                 # scene frame j shows cell-1 run clock c = C0 + j  (60 + j): no ellipsis anywhere in the scene
DEED_C = T['flight_from']          # 84: the push-off (deed slot)
DEED = DEED_C - C0                 # scene frame of the deed: 24
RATE = T['src_per_frame']
CAM_WIDE = (1.0, 0.0, 0.0); CAM_DISC = tuple(T['cams']['close_disc']); CAM_HEAD = (2.6, -286.0, 52.0)
STAGE_EMIT = list(stage.RING_EMIT)
def nearest(k):
    while k not in kit.BY_K: k -= 1
    return k
def run1_k(c):                     # cell 1's own schedule (04_render.py src_k), copied
    if c < DEED_C: return nearest(286 + int(round((c - 60) * 14 / 23.0)))
    return nearest(min(503, 300 + int(round((c - DEED_C) * RATE))))
OUT_K = [nearest(k) for k in range(kit.KIT['outline']['first'], 477, kit.KIT['outline']['every'])]   # run-1 outline trail: 15 poses

# ------------------------------------------------------------------ S218: model fitted to the run-1 trace
FIT_C = list(range(DEED_C, 200))   # the wide flight frames of cell 1 (the rest, 200-243, is held out and used to test the landing)
def fit_model():
    t = np.array([c - DEED_C for c in FIT_C], float); P = np.array([kit.BY_K[run1_k(c)]['world'] for c in FIT_C])
    ax, rx, *_ = np.linalg.lstsq(np.stack([np.ones_like(t), t], 1), P[:, 0], rcond=None)
    ay, ry, *_ = np.linalg.lstsq(np.stack([np.ones_like(t), t, t * t], 1), P[:, 1], rcond=None)
    res = np.hypot(ax[0] + ax[1] * t - P[:, 0], ay[0] + ay[1] * t + ay[2] * t * t - P[:, 1])
    return dict(x0=float(ax[0]), vx=float(ax[1]), y0=float(ay[0]), vy0=float(ay[1]), g=float(2 * ay[2]), n=len(t), resid_rms=float(np.sqrt((res ** 2).mean())), resid_max=float(res.max()))
M = fit_model()
def pos(s, t): return np.array([M['x0'] + s * M['vx'] * t, M['y0'] + M['vy0'] * t + 0.5 * M['g'] * t * t])
def vel(s, t): return np.array([s * M['vx'], M['vy0'] + M['g'] * t])
def vel_ang(s, t): v = vel(s, t); return math.degrees(math.atan2(v[1], v[0]))
def t_at_y(y): return (-M['vy0'] + math.sqrt(M['vy0'] ** 2 + 2 * M['g'] * (y - M['y0']))) / M['g']
T_CROSS = t_at_y(stage.DISC_C[1])
T_RIM = T['splash_from'] - DEED_C; T_RING = T['ring'] - DEED_C     # run-1 offsets of splash and ring from the deed (same fall, same clock)

# ------------------------------------------------------------------ B38
def phi(k): a = kit.BY_K[k]['angle_stage']; return a if a > 90 else a + 180.0        # unwrapped axis angle: 127 (leaning) .. 230 (entering)
FLIGHT_K = [k for k in sorted(kit.BY_K) if 300 <= k <= 476 and 'substituted_from' not in kit.BY_K[k]]
def library():
    lib = [300]                                                   # protected key pose: the let-go
    ks = [k for k in FLIGHT_K if k < 446]; ang = np.array([phi(k) for k in ks])
    for a in np.linspace(138, 216, 6):
        k = ks[int(np.argmin(np.abs(ang - a)))]
        if k not in lib: lib.append(k)
    for k in (464, 470, 476):                                     # the sunlit late drawings (kit prints them down by 0.55)
        k = nearest(k)
        if k not in lib: lib.append(k)
    return lib
def axis_of_velocity():
    ks = FLIGHT_K; va = np.array([math.degrees(math.atan2(kit.BY_K[k]['vel'][1], kit.BY_K[k]['vel'][0])) for k in ks])
    pa = np.maximum.accumulate(np.array([phi(k) for k in ks])); return va, pa
_VA, _PA = axis_of_velocity()
def target_angle(s, t):
    v = vel_ang(s, t); return float(np.interp(v, _VA, _PA)) + max(0.0, v - _VA[-1])    # beyond run 1's range: follow the velocity
def decode(s, n, lam=0.04, kappa=1.5, sigma=10.0, minhold=6, maxhold=18):
    """Viterbi over (pose, frames held so far). A pose must be held minhold..maxhold frames; minhold 6 makes A-B-A inside 6 frames impossible."""
    lib = library(); A = [phi(k) for k in lib]; P = len(lib); INF = 1e18
    tgt = [target_angle(s, t) for t in range(n)]
    em = np.array([[((A[p] - tgt[t]) / sigma) ** 2 for p in range(P)] for t in range(n)])
    tr = np.array([[0 if p == q else kappa + lam * abs(A[p] - A[q]) for q in range(P)] for p in range(P)])
    D = np.full((n, P, maxhold), INF); B = np.zeros((n, P, maxhold, 2), int); D[0, 0, 0] = em[0, 0]
    for t in range(1, n):
        for p in range(P):
            for h in range(maxhold):
                d = D[t - 1, p, h]
                if d >= INF: continue
                if h + 1 < maxhold and d + em[t, p] < D[t, p, h + 1]: D[t, p, h + 1] = d + em[t, p]; B[t, p, h + 1] = (p, h)
                if h + 1 >= minhold:
                    c = d + tr[p] + em[t]; c[p] = INF; c[:p] = INF                      # the turn never runs backwards ...
                    if p >= P - 2: c[p - 1] = d + tr[p, p - 1] + em[t, p - 1]              # ... except between neighbours among the last three (entering) drawings
                    better = c < D[t, :, 0]
                    for q in np.nonzero(better)[0]: D[t, q, 0] = c[q]; B[t, q, 0] = (p, h)
    last = D[n - 1].copy(); last[:, :2] = INF                      # the final hold is at least 3 frames
    p, h = np.unravel_index(int(np.argmin(last)), last.shape); cost = float(last[p, h]); path = []
    for t in range(n - 1, -1, -1):
        path.append(int(p)); p, h = B[t, p, h]
    path = path[::-1]
    return dict(library=lib, lib_angles=A, target=tgt, path=[lib[i] for i in path], err=[A[i] - tgt[t] for t, i in enumerate(path)], cost=cost,
                params=dict(lam=lam, kappa=kappa, sigma=sigma, minhold=minhold, maxhold=maxhold))

# ------------------------------------------------------------------ S270: revisions
def make_r1():
    return dict(id='r1', parent=None, source='cells/as-it-was/trace.json + kit.json (cell 1, not re-made here)', deed_slot='push_off@cell_clock_%d' % DEED_C,
                deed=dict(horizontal_push_speed_scale=1.0), pose_rule='authoritative performance: trace entries in cell 1\'s own schedule',
                events=[dict(e='let_go', c=DEED_C), dict(e='splash', c=T['splash_from'], frames=kit.KIT['splash']['frames']), dict(e='ring_emit', c=T['ring'])],
                trail=[dict(k=k) for k in OUT_K], ring_emit_global=[T['ring']])
def make_branch(rid, s, parent='r1', global_offset=G0 - C0):
    xc = float(pos(s, T_CROSS)[0]); in_disc = abs(xc - stage.DISC_C[0]) < stage.DISC_R - 20
    n = (T['cell_frames'] - DEED_C) if in_disc else int(math.ceil(t_at_y(H + 80))) + 1
    d = decode(s, n)
    rev = dict(id=rid, parent=parent, deed_slot='push_off@cell_clock_%d' % DEED_C, deed=dict(horizontal_push_speed_scale=s, vx_px_per_frame=s * M['vx']),
               prefix='cell clock %d..%d: cell 1\'s stand, trace entries 286..299, unchanged' % (C0, DEED_C - 1), decode=d, flight=d['path'], t_end=n - 1,
               pose_rule='B38 decoder over %d kit poses' % len(d['library']), landing=dict(t=T_CROSS, x=xc, y=float(stage.DISC_C[1]), in_disc=bool(in_disc)))
    ev = [dict(e='let_go', c=DEED_C)]
    if in_disc: ev += [dict(e='entry', c=DEED_C + int(round(T_CROSS))), dict(e='splash', c=DEED_C + T_RIM, frames=kit.KIT['splash']['frames']), dict(e='ring_emit', c=DEED_C + T_RING)]
    else: ev += [dict(e='passes_disc_height', c=DEED_C + int(round(T_CROSS)), x=xc), dict(e='leaves_paper_bottom', c=DEED_C + n - 1)]
    rev['events'] = ev
    rev['trail'] = [dict(t=int(round(i * kit.KIT['outline']['every'] / RATE))) for i in range(1, 60) if int(round(i * 12 / RATE)) <= n - 1]   # same rule as run 1: one outline per 12 source frames of fall
    # ring emission list for the film as this revision leaves it: history (run 1's ring) + this revision's own ring events. Nothing is read from stage.RING_EMIT.
    rev['ring_emit_global'] = [T['ring']] + [e['c'] + global_offset for e in ev if e['e'] == 'ring_emit']
    return rev

def body_state(rev, c):
    """-> (trace id, world, vel) of the one filled body at cell clock c."""
    if rev['id'] == 'r1' or c < DEED_C: t = kit.BY_K[run1_k(c)]; return t['id'], None, None
    t = c - DEED_C; s = rev['deed']['horizontal_push_speed_scale']
    if t > rev['t_end']:
        if not rev['landing']['in_disc']: return None
        t = rev['t_end']
    tt = min(t, T_CROSS) if rev['landing']['in_disc'] else t
    return kit.BY_K[rev['flight'][t]]['id'], pos(s, tt), vel(s, tt)

def render(rev, c, cam, gf, history=(), layers=('trail', 'mast', 'attendant', 'body', 'splash', 'rings'), log=None):
    """One frame at cell clock c, global frame gf. history: earlier revisions whose complete outline trails are already on the paper."""
    img = kit.canvas(); L = set(layers)
    if 'trail' in L:
        for rv in history:
            for o in rv['trail']: kit.draw_outline(img, kit.BY_K[o['k']]['id'], cam)
        if rev['id'] == 'r1':
            k = run1_k(c)
            for ko in range(kit.KIT['outline']['first'], 477, kit.KIT['outline']['every']):
                if k >= ko + 6 and c >= DEED_C: kit.draw_outline(img, kit.BY_K[nearest(ko)]['id'], cam)
        else:
            s = rev['deed']['horizontal_push_speed_scale']
            for o in rev['trail']:
                if c - DEED_C >= o['t'] + 5 and o['t'] <= (T_CROSS if rev['landing']['in_disc'] else 1e9):
                    kit.draw_outline(img, kit.BY_K[rev['flight'][o['t']]]['id'], cam, world=pos(s, o['t']), vel=vel(s, o['t']))
    if 'mast' in L: kit.draw_mast(img, cam)
    if 'attendant' in L: kit.draw_attendant(img, c // 3, cam)
    drawn = None
    if 'body' in L:
        st = body_state(rev, c)
        if st is not None:
            tid, w, v = st; kit.draw_body(img, tid, cam, world=w); drawn = (tid, [round(float(x), 2) for x in (w if w is not None else kit.BY_ID[tid]['world'])])
    if 'splash' in L:
        for e in rev['events']:
            if e['e'] == 'splash' and c >= e['c']: kit.draw_splash(img, c - e['c'], cam)
    if 'rings' in L:
        emits = [g for h in history for g in h['ring_emit_global']] if rev['id'] != 'r1' else []
        emits = sorted(set(emits + rev['ring_emit_global']))
        stage.RING_EMIT = emits + [10 ** 9] * (4 - len(emits))          # in memory, for this draw only: the list recomputed from the revisions
        try: out = kit.finish(img, gf, cam)
        finally: stage.RING_EMIT = STAGE_EMIT
    else: out = np.clip(img, 0, 255).astype(np.uint8)
    return out, drawn
def sha(a): return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
