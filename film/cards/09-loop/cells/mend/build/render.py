#!/usr/bin/env python3
"""Cell 'mend' (film frames 960-1271): picture, sound, state, proofs.  Rerun:  python3 build/cut.py && python3 build/render.py
Needs: state/line.json, cells/stuck/line_stuck.json, cells/cross/line_cross.json, layers/ from build/cut.py, the clip cache."""
import os, sys, json, math, wave, subprocess, glob, hashlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = CARD + '/sources/mend'; STATE = CARD + '/state'; CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips'
sys.path.insert(0, HERE); import sim
NF = sim.NF; F0 = sim.F0; SR = 48000; SPF = 2000
PAPER = np.array([231, 242, 250], np.float32); BLACK = np.array([24, 29, 30], np.float32)       # BGR, from ref/card.png
SHOTS = [(0, 120, 'closeA'), (120, 156, 'wide'), (156, 236, 'travel'), (236, 288, 'closeC'), (288, 312, 'wide')]
def shot_of(f): return [s for s in SHOTS if s[0] <= f < s[1]][0][2]
F_ARR, F_ATT, F_CA, F_GO = 178, 208, 242, 280        # spider reaches the left end / attaches at the right end / rule starts / spider walks on
CELLPX = 8; GRID_PAD = 64            # r1: the grid origin and size are derived from the broken line and the silk (build_world), not fixed
SPAN_W = 14.0; SILK_W = 3.0; SS = 1.9; DROP = 240.0; STRIDE = 9.0
REACH_BAND = (104, 115)              # spider mattes used: those whose line-side legs reach 104-115 layer px from the body axis (layers/mattes.json)
WIDE_M = np.array([[1 / 3, 0, -62.0], [0, 1 / 3, 0.0]])     # whole sheet at 1/3, moved 62 px left: the same whole-sheet framing cell 3 ends on
UPSTREAM = ['state/line.json', 'cells/stuck/line_stuck.json', 'cells/cross/line_cross.json', 'cells/cross/handover_cross.json', 'cells/cross/clip.mp4']
def upstream_hashes(): return {u: hashlib.sha256(open(CARD + '/' + u, 'rb').read()).hexdigest()[:16] for u in UPSTREAM}
def loop_centre(L):
    apex = json.load(open(CARD + '/cells/cross/handover_cross.json'))['apex']
    P = np.array([[q['x'], q['y']] for k, q in enumerate(L) if not q.get('on_old_track') and q['x'] > apex[0] + 100 and k < len(L) // 2]); return (P.min(0) + P.max(0)) / 2

def stamp(mask, a, b, wa, wb):
    r0, r1 = wa / 2, wb / 2
    cv2.circle(mask, (int(round(b[0] * 16)), int(round(b[1] * 16))), max(1, int(round(r1 * 16))), 255, -1, cv2.LINE_AA, 4)
    if a is None: return
    d = b - a; L = np.hypot(*d)
    if L < 0.05 or L > 600: return
    n = np.array([-d[1], d[0]]) / L
    poly = np.array([a + n * r0, b + n * r1, b - n * r1, a - n * r0])
    cv2.fillConvexPoly(mask, np.round(poly * 16).astype(np.int32), 255, cv2.LINE_AA, 4)

def base_mask(removed):
    """all ink laid by cells 1-3, minus the samples the chain replaces (the logged break)"""
    m = np.zeros((2880, 2880), np.uint8); prev = None
    for s in json.load(open(STATE + '/line.json')):
        if s.get('cell') != 'round': continue
        b = np.array([s['x'], s['y']]); stamp(m, prev[0] if prev is not None and prev[2] == s.get('stroke') else None, b, prev[1] if prev is not None else s['width'], s['width']); prev = (b, s['width'], s.get('stroke'))
    prev = None
    for s in json.load(open(CARD + '/cells/stuck/line_stuck.json')):
        if s.get('on_old_track'): prev = None; continue
        b = np.array([s['x'], s['y']]); stamp(m, prev[0] if prev is not None else None, b, prev[1] if prev is not None else s['width'], s['width']); prev = (b, s['width'])
    prev = None; rem = set(removed)
    for k, s in enumerate(json.load(open(CARD + '/cells/cross/line_cross.json'))):
        if not s.get('contact', True) or k in rem: prev = None; continue
        w = s['width'] if not s.get('on_old_track') else min(s['width'], 56.0)
        b = np.array([s['x'], s['y']]); stamp(m, prev[0] if prev is not None else None, b, prev[1] if prev is not None else w, w); prev = (b, w)
    # r1: outside the stretch the chain replaces, the mask is made pixel-identical to the ink cell 3 ends on (sources/cross/final_mask.png, when on disk)
    cp = CARD + '/sources/cross/final_mask.png'
    if os.path.exists(cp):
        c = cv2.imread(cp, 0); L = json.load(open(CARD + '/cells/cross/line_cross.json')); near = np.zeros((2880, 2880), np.uint8)
        for k in list(removed) + [sim.K_A, sim.K_B]: cv2.circle(near, (int(L[k]['x']), int(L[k]['y'])), 70, 255, -1)
        if not removed: near[:] = 0
        m = np.where(near > 0, m, c)
    return m

_r = np.random.RandomState(9)
TOOTH = cv2.GaussianBlur(_r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 1.6) * 16      # same handmade paper tooth as cell 3 (same seed)
TOOTH += cv2.GaussianBlur(_r.uniform(-1, 1, (2880, 2880)).astype(np.float32), (0, 0), 14) * 26
def rotm(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
def aff(Lm, src_pt, dst_pt): return np.hstack([Lm, (np.asarray(dst_pt) - Lm @ np.asarray(src_pt)).reshape(2, 1)])
def over(fr, rgba, M, cover):
    w = cv2.warpAffine(rgba, M.astype(np.float64), (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    a = w[..., 3:4].astype(np.float32) / 255
    fr[:] = fr * (1 - a) + w[..., :3].astype(np.float32) * a; np.maximum(cover, a[..., 0], out=cover)
def pp(seq, k):
    n = len(seq); k = k % (2 * n - 2); return seq[k if k < n else 2 * n - 2 - k], (k if k < n else 2 * n - 2 - k)
def polylen(P): return np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
def at_arc(P, arc, s): s = np.clip(s, 0, arc[-1]); return np.array([np.interp(s, arc, P[:, 0]), np.interp(s, arc, P[:, 1])])
def click(dur, f_hz, dec, noise, seed):
    m = int(dur * SR); tt = np.arange(m) / SR; rr = np.random.default_rng(seed)
    return (np.sin(2 * np.pi * f_hz * tt) * (1 - noise) + rr.normal(0, 1, m) * noise) * np.exp(-tt / dec)

# ------------------------------------------------------------------ the world ------------------------------------------------------------------
def build_world(spider=True, links=True):
    r = sim.run_chain(); rows = r['rows']; H, W = r['H'], r['W']; n = len(H); brk = r['brk']; j = brk['segment']; Xf = rows[-1]['X']
    if not links:                                            # B13 ablation: no spring-damper recoil, the ends are simply at rest from the break on
        for q in rows[brk['frame']:]: q['X'] = Xf.copy()
    tipL, tipR = Xf[j].copy(), Xf[j + 1].copy()
    L = r['line']
    LOOP_C = loop_centre(L); KA, KB = sim.K_A, sim.K_B
    A = np.array([[L[k]['x'], L[k]['y']] for k in range(KB + 10, KB, -1)] + [p for p in Xf[:j + 1]]); arcA = polylen(A)
    C = np.array([p for p in Xf[j + 1:]] + [[L[k]['x'], L[k]['y']] for k in range(KA - 1, max(2, KA - 40), -1)]); arcC = polylen(C)
    def outn(P, arc, s):
        t = at_arc(P, arc, s + 6) - at_arc(P, arc, s - 6); t /= (np.hypot(*t) + 1e-9); nn = np.array([-t[1], t[0]]); p = at_arc(P, arc, s)
        return (nn if nn @ (p - LOOP_C) > 0 else -nn), t
    # contact offset: body axis to the line's centreline, so that the longest line-side leg tip lies on the centreline and the shortest used on the outer edge
    OFFC = REACH_BAND[1] * SS - 12.0
    w = dict(r=r, rows=rows, H=H, W=W, n=n, brk=brk, j=j, Xf=Xf, tipL=tipL, tipR=tipR, spider=spider, loop_c=LOOP_C, offc=OFFC)
    down = np.array([0.0, 1.0])
    hold = np.zeros((NF, 2)); tgt = np.zeros((NF, 2)); head = np.zeros((NF, 2)); sC = 0.0
    sA1 = arcA[-1] - 14.0; vA = min(11.5, sA1 / (F_ARR - 120)); F_DROP = F_ARR + 10; nnA, tA = outn(A, arcA, sA1)
    for f in range(NF):
        if f < F_ARR:                                             # walking the outside of the line, legs on its outer edge
            s_ = sA1 - vA * (F_ARR - f); nn, t = outn(A, arcA, s_); hold[f] = at_arc(A, arcA, s_); tgt[f] = hold[f] + nn * OFFC; head[f] = t
        elif f < F_DROP:                                          # at the broken end: lets itself down on a thread
            u = sim.smooth((f - F_ARR) / (F_DROP - F_ARR)); hold[f] = tipL; tgt[f] = at_arc(A, arcA, sA1) + nnA * OFFC * (1 - u) + (tipL + down * DROP - at_arc(A, arcA, sA1)) * u; head[f] = tA
        elif f < F_ATT:                                           # swings across the gap and hauls up to the hanging right end
            u = sim.smooth((f - F_DROP) / (F_ATT - F_DROP)); hold[f] = tipL + (tipR - tipL) * u
            tgt[f] = hold[f] + down * (DROP * (1 - u) + 90.0 * u + 60 * math.sin(math.pi * u)); head[f] = tA * (1 - u) + np.array([0.3, -1.0]) * u; head[f] /= np.hypot(*head[f])
        else:                                                     # round to the outside of the old line and away along it (slowly while the rule runs)
            v = 7.0 if f < F_CA - 10 else (2.0 if f < F_GO else 2.0 + 9.0 * sim.smooth((f - F_GO) / 6.0))
            sC += v; nn, t = outn(C, arcC, sC); hold[f] = at_arc(C, arcC, sC); q = sim.smooth(sC / 150.0); tgt[f] = (tipR + down * 90.0) * (1 - q) + (hold[f] + nn * OFFC) * q; head[f] = t
    body = sim.bob_follow(tgt[120:]) if links else tgt[120:].copy()
    body = np.vstack([np.repeat(body[:1], 120, 0), body])
    # leg cycle: the cut-out advances one source matte per STRIDE sheet px its body actually travels (no travel, no step)
    dist = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(body, axis=0).T))]); src_step = dist / STRIDE
    w.update(hold=hold, tgt=tgt, body=body, head=head, src_step=src_step, F_DROP=F_DROP)
    # ---- thread: taut to the spider while crossing, then a chain between the two ends
    cross_path = np.vstack([tipL[None], body[F_ARR:F_ATT + 1]]); plen = polylen(cross_path)[-1]; chord = float(np.hypot(*(tipR - tipL)))
    slack = float(min(1.25, max(1.02, plen / chord)))
    relax = sim.thread_relax(np.array([tipL, body[F_ATT], tipR]), slack=slack * chord / (np.hypot(*(body[F_ATT] - tipL)) + np.hypot(*(tipR - body[F_ATT]))), frames=F_CA - F_ATT + 60, grav=3.0, c=0.9) if spider else None
    w.update(thread=relax, slack=slack, paid_out=float(plen), chord=chord)
    # ---- cell grid: placed round the broken line and the silk as they now lie (r1: derived, with assertions)
    T0 = relax[F_CA - F_ATT] if spider else np.array([tipL, tipR]); allp = np.vstack([Xf, T0])
    GX0 = int(math.floor((allp[:, 0].min() - GRID_PAD) / CELLPX) * CELLPX); GY0 = int(math.floor((allp[:, 1].min() - GRID_PAD) / CELLPX) * CELLPX)
    GW = int(math.ceil((allp[:, 0].max() + GRID_PAD - GX0) / CELLPX)); GH = int(math.ceil((allp[:, 1].max() + GRID_PAD - GY0) / CELLPX))
    hi = np.zeros((GH * CELLPX, GW * CELLPX), np.uint8); o = np.array([GX0, GY0])
    for i in range(n):
        ok = i > 0 and r['segok'][i - 1]; stamp(hi, (Xf[i - 1] - o) if ok else None, Xf[i] - o, W[i - 1] if ok else W[i], W[i])
    occ = hi.reshape(GH, CELLPX, GW, CELLPX).mean((1, 3)) > 127
    g = np.where(occ, sim.INK, sim.PAPER).astype(np.uint8)
    cell = lambda p: (int((p[0] - GX0) // CELLPX), int((p[1] - GY0) // CELLPX))
    a_cell, b_cell = cell(Xf[2]), cell(Xf[n - 3])
    for nm, c in (('a', a_cell), ('b', b_cell)):
        assert 0 <= c[0] < GW and 0 <= c[1] < GH, f'anchor {nm} {c} is off the {GW}x{GH} grid'
        assert g[c[1], c[0]] == sim.INK, f'anchor {nm} {c} is not on ink'
    w['grid'] = dict(origin=[GX0, GY0], size=[GW, GH], cell_px=CELLPX)
    dense = None
    if spider:
        T = relax[F_CA - F_ATT]; arcT = polylen(T); dense = np.array([at_arc(T, arcT, s) for s in np.arange(0, arcT[-1] + 1, 2.0)])
        cs = [cell(p) for p in dense]
        for c0, c1 in zip(cs[:-1], cs[1:]):
            for (x, y) in sim.bres(c0, c1):
                if g[y, x] == sim.PAPER: g[y, x] = sim.THREAD
        w['thread_rest_speed'] = float(np.hypot(*(relax[F_CA - F_ATT] - relax[F_CA - F_ATT - 1]).T).max())
    hist, carried = sim.run_growth(g, a_cell, b_cell)
    w.update(grid0=g, hist=hist, carried=carried, a_cell=a_cell, b_cell=b_cell, dense=dense, cell=cell)
    return w

def grid_at(w, f):
    if f < F_CA: return w['hist'][0]
    return w['hist'][min(len(w['hist']) - 1, (f - F_CA) // 2 + 1)]

# ------------------------------------------------------------------ picture ------------------------------------------------------------------
def load_layers():
    rod_meta = json.load(open(CELL + '/layers/mattes.json'))['rod']['frames']
    rod = [cv2.imread(f"{CELL}/layers/rod/{m['src']:04d}.png", cv2.IMREAD_UNCHANGED) for m in rod_meta if m['visible_len'] >= 470 and m['mean_width'] >= 9]
    sm = json.load(open(CELL + '/layers/mattes.json'))['spider']['frames']
    use = [m['src'] for m in sm if REACH_BAND[0] <= m['half_width_layer_px'][0] <= REACH_BAND[1]]
    spd = [cv2.imread(f"{CELL}/layers/spider/{k:04d}.png", cv2.IMREAD_UNCHANGED) for k in use]; load_layers.spider_src = use
    return rod, spd

def camera(w, f, cam_state):
    kind = shot_of(f)
    if kind == 'wide': return WIDE_M.copy(), 1 / 3
    if kind == 'closeA': return aff(1.25 * np.eye(2), w['H'][w['r']['mid']] + np.array([0.0, 60.0]), [480.0, 480.0]), 1.25
    if kind == 'travel':
        c = w['body'][f] * 0.6 + w['hold'][f] * 0.4
        cam_state['c'] = c if cam_state.get('shot') != 'travel' else cam_state['c'] + 0.22 * (c - cam_state['c']); cam_state['shot'] = 'travel'
        return aff(1.0 * np.eye(2), cam_state['c'], [480.0, 480.0]), 1.0
    mid = (w['tipL'] + w['tipR']) / 2
    return aff(1.25 * np.eye(2), mid + np.array([120.0, 0.0]), [480.0, 480.0]), 1.25

def render(w, outdir=None, write=None, base=None, layers=None, measure=True):
    rows = w['rows']; n = w['n']; W = w['W']; r = w['r']; rod, spd = layers; meas = []; cam_state = {}
    inward = r['inward']
    for f in range(NF):
        if write is not None and f not in write: continue
        M, z = camera(w, f, cam_state); kind = shot_of(f)
        if kind == 'wide':
            mk = cv2.warpAffine(cv2.resize(base, (960, 960), interpolation=cv2.INTER_AREA), np.float64([[1, 0, WIDE_M[0, 2]], [0, 1, 0]]), (960, 960)); tw = cv2.warpAffine(cv2.resize(TOOTH, (960, 960), interpolation=cv2.INTER_AREA) * 2.2, np.float64([[1, 0, WIDE_M[0, 2]], [0, 1, 0]]), (960, 960), borderMode=cv2.BORDER_REFLECT)
        else:
            mk = cv2.warpAffine(base, M, (960, 960), flags=cv2.INTER_LINEAR); tw = cv2.warpAffine(TOOTH, M, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        tf = lambda p: M[:, :2] @ np.asarray(p) + M[:, 2]
        X = rows[f]['X']; brk = w['brk']; broken = f > brk['frame'] or (f == brk['frame'])
        for i in range(n):
            ok = i > 0 and not (broken and i - 1 == w['j'])
            stamp(mk, tf(X[i - 1]) if ok else None, tf(X[i]), (W[i - 1] if ok else W[i]) * z, W[i] * z)
        new_ink = 0
        if w['spider'] and f >= F_ARR:
            if f < F_ATT: T = np.array([w['tipL'], w['body'][f] + (w['tipL'] - w['body'][f]) / (np.hypot(*(w['tipL'] - w['body'][f])) + 1e-9) * min(40.0, np.hypot(*(w['tipL'] - w['body'][f])))])
            else: T = w['thread'][min(f - F_ATT, F_CA - F_ATT)]
            for a, b in zip(T[:-1], T[1:]): stamp(mk, tf(a), tf(b), max(1.3, SILK_W * z), max(1.3, SILK_W * z))
            if f >= F_CA:
                g = grid_at(w, f); prevp = None
                for p in w['dense']:
                    cx, cy = w['cell'](p)
                    if g[cy, cx] == sim.INK: stamp(mk, prevp, tf(p), SPAN_W * z, SPAN_W * z); prevp = tf(p)
                    else: prevp = None
        a = (mk.astype(np.float32) / 255)[..., None]
        fr = (PAPER + tw[..., None] * 0.22) * (1 - a) + BLACK * a
        cover = np.zeros((960, 960), np.float32); rod_on = False; sp_on = False; rod_k = None; sp_k = None
        d = rows[f]['depth']
        if kind == 'closeA' and d > -420:
            tip = rows[f]['rod'] + inward * sim.ROD_R - inward * 500.0 * (1 - sim.smooth(f / 6.0))
            img, rod_k = pp(rod, f); th = math.pi + math.atan2(inward[0], -inward[1]) + math.radians(7)
            Mr = aff(2.2 * rotm(th), [60.0, 556.0], tf(tip)); over(fr, img, Mr, cover); rod_on = True
        if w['spider'] and f >= 120:
            img, sp_k = pp(spd, int(w['src_step'][f])); hd = w['head'][f]
            ang = math.atan2(hd[0], -hd[1])                                           # layer 'up' is the spider's head
            cam_state['ang'] = ang if 'ang' not in cam_state else cam_state['ang'] + 0.25 * math.atan2(math.sin(ang - cam_state['ang']), math.cos(ang - cam_state['ang']))
            sway = 0.004 * float((w['body'][f] - w['tgt'][f]) @ np.array([-hd[1], hd[0]]))
            side = np.array([hd[1], -hd[0]]) @ (w['loop_c'] - w['body'][f])                 # the layer's left legs face the line when this is positive
            if side < 0 and f < F_ARR or (side < 0 and f >= F_ATT + 20): img = np.ascontiguousarray(img[:, ::-1]); flipped = True
            else: flipped = False
            Ms = aff(SS * z * rotm(cam_state['ang'] + sway), [169.0 if flipped else 170.0, 175.0], tf(w['body'][f])); over(fr, img, Ms, cover); sp_on = True
        xs = np.nonzero(cover.max(0) > 0.5)[0]; ys = np.nonzero(cover.max(1) > 0.5)[0]
        meas.append(dict(f=f, film=f + F0, shot=kind, rod=rod_on, rod_src=rod_k, spider=sp_on, spider_src=sp_k, body_w=int(xs.max() - xs.min() + 1) if len(xs) else 0, body_h=int(ys.max() - ys.min() + 1) if len(ys) else 0, lamp=1.0, flipped=bool(sp_on and flipped)))
        if outdir:
            cv2.imwrite(f'{outdir}/{f:04d}.png', np.clip(fr, 0, 255).astype(np.uint8))
            if kind == 'wide': cv2.imwrite(f'{outdir}/cover_{f:04d}.png', (cover * 255).astype(np.uint8)); cv2.imwrite(f'{outdir}/ink_{f:04d}.png', mk)
    return meas

# ------------------------------------------------------------------ sound ------------------------------------------------------------------
def sound(w, meas, spd):
    n = NF * SPF; rows = w['rows']; t = np.arange(n) / SR; rng = np.random.default_rng(4)
    up = lambda v: np.interp(np.arange(n) / SPF, np.arange(NF) + 0.5, v)
    bf = w['brk']['frame']
    strain = up([q['peak_strain'] if q['f'] <= bf else 0 for q in rows]); spdv = up([min(q['speed'], 60) for q in rows]); mid = up([q['disp'][w['r']['mid']] if q['f'] <= bf else 0 for q in rows])
    whole = up([1.0 if q['f'] < bf else 0.0 for q in rows])
    # the line as a string: pitch rises with its strain (the picture's own number), level follows how far and how fast it is moved
    fq = 440.0 * np.sqrt(1 + 2.2 * strain); ph = 2 * np.pi * np.cumsum(fq) / SR
    lvl = np.minimum(1.0, mid / 110.0) * 0.5 + np.minimum(1.0, spdv / 30.0) * 0.6
    lvl = np.convolve(lvl, np.ones(400) / 400, 'same') * whole
    trem = 1 + 0.25 * np.convolve(rng.normal(0, 1, n), np.ones(900) / 900, 'same') * 30
    tone = sum(np.sin(h * ph * (1 + 0.0007 * h * h)) / h ** 1.3 for h in range(1, 7)) * lvl * trem * 0.22
    # rod on the line: grain read at the rod's travel, gated by its contact force
    depth = up([q['depth'] for q in rows]); force = up([min(q['contact_force'], 4000) / 4000 for q in rows])
    tab = rng.normal(0, 1, 40000); tab = tab - np.convolve(tab, np.ones(9) / 9, 'same'); idx = ((depth + 1000) * 28).astype(int) % 40000
    dv = np.abs(np.gradient(depth)) * SR / 24.0
    creak = tab[idx] * np.sqrt(force) * np.minimum(1.0, dv / 10.0) * 0.16
    ev = np.zeros(n)
    def place(x, at, gain):
        a = int(at); b = min(n, a + len(x))
        if a < n: ev[a:b] += x[:b - a] * gain
    place(click(0.30, 620, 0.035, 0.35, 70) + 0.8 * click(0.30, 2600, 0.012, 0.7, 71), bf * SPF + w['brk']['sub'] * SPF // sim.SUB, 0.6)     # the snap
    rattle = up([min(q['speed'], 60) / 60 if q['f'] > bf else 0 for q in rows]); rat = tab[(np.arange(n) // 3) % 40000] * rattle ** 2 * 0.10
    # spider steps: where the cut-out's own legs move most between source frames (measured on the mattes), one tick per such source frame
    al = [s[..., 3].astype(np.float32) for s in spd]; e = np.array([0] + [np.abs(al[k] - al[k - 1]).mean() for k in range(1, len(al))])
    peaks = set(k for k in range(1, len(e) - 1) if e[k] >= e[k - 1] and e[k] > e[k + 1] and e[k] > np.median(e)); last = None; steps = []
    for m in meas:
        if m['spider'] and m['spider_src'] in peaks and m['spider_src'] != last:
            place(click(0.05, 3100, 0.006, 0.75, 80 + m['f']), m['f'] * SPF, 0.16 if m['shot'] != 'wide' else 0.08); steps.append(m['f'])
        last = m['spider_src']
    # the rule: one small tick per cell that turns to ink
    for s in range(1, len(w['hist'])):
        k = int((w['hist'][s] != w['hist'][s - 1]).sum())
        if k: place(click(0.04, 1750, 0.008, 0.4, 200 + s), (F_CA + 2 * (s - 1)) * SPF, 0.05 * min(3, k))
    # the mended span carries: the tone comes back thinner (two partials instead of six, lower)
    thin = np.zeros(n)
    if w['carried'] is not None:
        fcar = F_CA + 2 * (w['carried'] - 1); env = np.clip((t - fcar / 24.0) / 0.25, 0, 1)
        thin = (np.sin(2 * np.pi * 440 * t) + 0.35 * np.sin(2 * np.pi * 880.6 * t)) * env * 0.06 * (1 + 0.3 * np.convolve(rng.normal(0, 1, n), np.ones(1200) / 1200, 'same') * 30)
    # r1 foraged bed: the 1942 track is dropped (cell 2 measured speech-like statistics in it). Bed = the stretch cells 2 and 3 now use:
    # optical-track surface noise from 'Going Steady?' (1951), clip e3bb83b5, 5.0-6.5 s, laid forward, backward, forward. Speech check in proof.py.
    bed = bed_stem(n)
    stems = dict(tone=tone, creak=creak, events=ev, rattle=rat, thin=thin, bed=bed)
    mix = sum(stems.values()); mix *= min(1.0, 0.97 / np.abs(mix).max())
    return mix, stems, dict(steps=steps, snap_frame=bf, carried_frame=(F_CA + 2 * (w['carried'] - 1)) if w['carried'] else None)

BEDP = SRC + '/bed_e3bb83b5.wav'
def bed_stem(n):
    if not os.path.exists(BEDP):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CLIPS + '/e3bb83b5-32cd-56ae-a49f-b377cc6853f2.mp4', '-vn', '-ac', '1', '-ar', str(SR), BEDP], check=True)
    wv = wave.open(BEDP); gs = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768
    q0 = gs[int(5.0 * SR):int(6.5 * SR)].copy(); pal = []; cur = q0
    while sum(len(x) for x in pal) < n + len(q0): pal.append(cur); cur = cur[::-1]
    bed = np.concatenate(pal)[len(q0) // 4:len(q0) // 4 + n].copy(); return bed * (0.05 / (np.sqrt((bed ** 2).mean()) + 1e-9))

def continuity(w, base):
    """r1 assertion: the ink this cell opens on is the ink cell 3 ends on."""
    out = dict(upstream=upstream_hashes(), chain_fitted_to_cross_mask=bool(sim.load_chain.fitted)); full = base_mask([]); cp = CARD + '/sources/cross/final_mask.png'
    m0 = base.copy(); H, W = w['H'], w['W']
    for i in range(len(H)): stamp(m0, H[i - 1] if i else None, H[i], W[i - 1] if i else W[i], W[i])
    a = m0 > 127; b = full > 127; out['frame0_vs_all_upstream_samples'] = dict(differing_px=int((a ^ b).sum()), ink_px=int(b.sum()), iou=round(float((a & b).sum() / (a | b).sum()), 5))
    if os.path.exists(cp):
        c = cv2.imread(cp, 0) > 127; out['frame0_vs_cross_final_mask'] = dict(differing_px=int((a ^ c).sum()), ink_px=int(c.sum()), iou=round(float((a & c).sum() / (a | c).sum()), 5), cross_mask_sha=hashlib.sha256(open(cp, 'rb').read()).hexdigest()[:16],
                                                    cross_mask_mtime=os.path.getmtime(cp), cross_clip_mtime=os.path.getmtime(CARD + '/cells/cross/clip.mp4'))
        assert out['frame0_vs_cross_final_mask']['iou'] > 0.995, out
    else: out['frame0_vs_cross_final_mask'] = 'sources/cross/final_mask.png absent (git-ignored); only the sample-level comparison was made'
    assert out['frame0_vs_all_upstream_samples']['iou'] > 0.99, out
    return out

def encode(frames_dir, wav, out, crf=21, pat='%04d.png'):
    cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', frames_dir + '/' + pat]
    if wav: cmd += ['-i', wav, '-c:a', 'aac', '-b:a', '128k', '-shortest']
    subprocess.run(cmd + ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', str(crf), '-preset', 'slow', out], check=True)

if __name__ == '__main__':
    FR = SRC + '/frames-mend'; os.makedirs(FR, exist_ok=True)
    for p in glob.glob(FR + '/*.png'): os.remove(p)
    layers = load_layers(); w = build_world(); base = base_mask(w['r']['removed'])
    cont = continuity(w, base); json.dump(cont, open(CELL + '/continuity.json', 'w'), indent=1); print('continuity', cont)
    meas = render(w, FR, base=base, layers=layers)
    mix, stems, sinfo = sound(w, meas, layers[1])
    wp = SRC + '/mend_mix.wav'; wv = wave.open(wp, 'w'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((mix * 32767).astype(np.int16).tobytes()); wv.close()
    encode(FR, wp, CELL + '/clip.mp4')
    np.savez_compressed(SRC + '/world.npz', X=np.array([q['X'] for q in w['rows']]), H=w['H'], W=w['W'], body=w['body'], hold=w['hold'], thread=np.array(w['thread'][F_CA - F_ATT]), dense=w['dense'], grid0=w['grid0'], gridF=w['hist'][-1], grid_origin=np.array(w['grid']['origin']))
    json.dump(dict(meas=meas, sound=sinfo, shots=SHOTS, rms={k: float(np.sqrt((v ** 2).mean())) for k, v in stems.items()}), open(CELL + '/frame_measures.json', 'w'))
    # B13 ablation kept: links off (ends at rest at once, spider body rigidly on its target), frames 92-150 and 170-215
    FR2 = SRC + '/frames-links-off'; os.makedirs(FR2, exist_ok=True)
    for p in glob.glob(FR2 + '/*.png'): os.remove(p)
    w_off = build_world(links=False); sel = list(range(92, 150)) + list(range(170, 216)); render(w_off, FR2, write=set(sel), base=base, layers=layers)
    for i, f in enumerate(sel): os.replace(f'{FR2}/{f:04d}.png', f'{FR2}/n{i:04d}.png')
    encode(FR2, None, CELL + '/control_links_off.mp4', crf=27, pat='n%04d.png')
    # contact sheet
    ids = [2, 14, 20, 26, 40, 54, 60, 70, 88, 96, 99, 102, 108, 118, 124, 140, 158, 172, 180, 190, 200, 208, 220, 232, 238, 246, 254, 262, 270, 284, 292, 300, 306, 311, 311]
    ims = []
    for i in ids[:35]:
        im = cv2.resize(cv2.imread(f'{FR}/{i:04d}.png'), (274, 274), interpolation=cv2.INTER_AREA); ims.append(im)
    cv2.imwrite(CELL + '/sheet.jpg', np.vstack([np.hstack(ims[k:k + 7]) for k in range(0, 35, 7)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    print('rendered', len(meas), 'break', w['brk']['frame'], 'seg', w['j'], 'carried step', w['carried'], 'steps', len(w['hist']), 'slack', w['slack'])
