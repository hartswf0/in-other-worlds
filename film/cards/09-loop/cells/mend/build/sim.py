#!/usr/bin/env python3
"""Cell 'mend' simulation: S111 spring chain (press, press, part), B13 spring-damper ends / spider bob / thread,
S160 cell engine (Life check first), S162 constructed growth rule, S206 paired run.  Pure numpy; no picture here.
All lengths in sheet px (2880 sheet), time in film frames (24 fps), unit node mass."""
import os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
NF = 312; F0 = 960
SPACING = 12.0; HALF_ARC = 282.0   # the chain is the stretch of the second loop within 282 sheet px of arc either side of its lowest point
def chain_window():
    """r1: the chain follows the CURRENT cells/cross/line_cross.json: lowest first-lap sample of the second loop (right of the apex in
    handover_cross.json), then HALF_ARC of arc either way. No fixed sample indices."""
    L = json.load(open(CARD + '/cells/cross/line_cross.json')); apex = json.load(open(CARD + '/cells/cross/handover_cross.json'))['apex']
    lap1 = [k for k, s in enumerate(L) if not s.get('on_old_track') and s.get('contact', True) and s['x'] > apex[0] + 100 and k < len(L) // 2]
    kb = max(lap1, key=lambda k: L[k]['y'])
    P = np.array([[s['x'], s['y']] for s in L]); arc = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    ka = min(k for k in lap1 if k <= kb and arc[kb] - arc[k] <= HALF_ARC); kc = max(k for k in lap1 if k >= kb and arc[k] - arc[kb] <= HALF_ARC)
    assert all(k in lap1 for k in range(ka, kc + 1)) and kc - ka >= 16
    return ka, kc, kb
K_A, K_B, K_BOTTOM = chain_window()
# ---- S111 parameters (stated before the run; see proof.md for which were adjusted and why)
KG = 0.5         # paper grip per node (1/frame^2)
BEND = 78.0      # bending stiffness in displacement space
KS0 = 20.0       # stretch stiffness of a segment of mean width
CDAMP = 0.5      # viscous damping (1/frame): the B13 link damping
GRAV = 14.0      # px/frame^2, down the sheet (+y), acts only on nodes the paper no longer holds
D_PEEL = 130.0   # grip fails (irreversibly) when a node is carried further than this from its place
EPS_BREAK = 0.85 # a segment parts when its strain exceeds this
ROD_R = 14.0; KC = 40.0
SUB = 48
BOUND_PX = 1.0; BOUND_FRAMES = 24      # stability criterion: after release every node is back within 1 px inside 24 frames
PRESSES = [dict(start=8, push=10, depth=70.0, hold=3, out=4), dict(start=46, push=11, depth=120.0, hold=3, out=4), dict(start=84, rate=13.0)]
REST_DEPTH = -70.0                     # rod tip parked this far outside the line between presses

def smooth(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def load_chain():
    L = json.load(open(CARD + '/cells/cross/line_cross.json'))
    seg = L[K_A:K_B + 1][::-1]                                 # left to right
    P = np.array([[s['x'], s['y']] for s in seg]); Wd = np.array([s['width'] for s in seg])
    # the second lap lies on the same track with its own width (drawn at min(width,56) by cell 3): the line's weight there is the larger
    lap2 = [s for s in L[K_B + 1:] if s.get('on_old_track')]
    if lap2:
        Q = np.array([[s['x'], s['y']] for s in lap2]); wq = np.minimum(np.array([s['width'] for s in lap2]), 56.0)
        for i, p in enumerate(P):
            d = np.hypot(*(Q - p).T); j = int(np.argmin(d))
            if d[j] < 40: Wd[i] = max(Wd[i], wq[j])
    arc = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    n = int(round(arc[-1] / SPACING)) + 1; s = np.linspace(0, arc[-1], n)
    H = np.stack([np.interp(s, arc, P[:, 0]), np.interp(s, arc, P[:, 1])], 1); W = np.interp(s, arc, Wd)
    # r1: where cell 3's final ink mask is on disk, each node is centred on the ink actually lying there and takes its width from it
    # (cell 3 draws its second lap a little wider than line_cross.json's width field says); without the file the json values stand
    cp = CARD + '/sources/cross/final_mask.png'; load_chain.fitted = False
    if os.path.exists(cp):
        import cv2
        m = cv2.imread(cp, 0) > 127
        for i in range(n):
            t = H[min(i + 1, n - 1)] - H[max(i - 1, 0)]; t /= np.hypot(*t); nn = np.array([-t[1], t[0]]); ext = []
            for sg in (1, -1):
                e = 0.0
                while e < 60 and m[int(round(H[i][1] + sg * nn[1] * (e + 0.5))), int(round(H[i][0] + sg * nn[0] * (e + 0.5)))]: e += 0.5
                ext.append(e)
            if 20 < ext[0] + ext[1] < 110: H[i] = H[i] + nn * (ext[0] - ext[1]) / 2; W[i] = ext[0] + ext[1]
        W = np.convolve(np.pad(W, 1, mode='edge'), np.ones(3) / 3, 'valid'); load_chain.fitted = True
    removed = list(range(K_A + 1, K_B))                          # interior samples replaced by the chain (logged break)
    rem2 = []
    for k in range(K_B + 1, len(L)):
        p = np.array([L[k]['x'], L[k]['y']]); d = np.hypot(*(H - p).T)
        if d.min() < 30 and 2 < int(np.argmin(d)) < n - 3: rem2.append(k)
    return H, W, removed + rem2, L

def rod_depth_fn():
    """prescribed depth of the rod tip past the line's outer edge (px, + = into the line), per press; press 3 ramps until the line parts"""
    def depth(t, broke_at):
        d = REST_DEPTH
        for p in PRESSES[:2]:
            a = p['start']; b = a + p['push']; c = b + p['hold']; e = c + p['out']
            if a - 8 <= t < a: d = REST_DEPTH * (1 - smooth((t - (a - 8)) / 8)) * 1.0 + 0 * smooth((t - (a - 8)) / 8)
            elif a <= t < b: d = p['depth'] * smooth((t - a) / p['push'])
            elif b <= t < c: d = p['depth']
            elif c <= t < e: d = p['depth'] + (REST_DEPTH - p['depth']) * smooth((t - c) / p['out'])
        p = PRESSES[2]; a = p['start']
        if a - 8 <= t < a: d = REST_DEPTH * (1 - smooth((t - (a - 8)) / 8))
        elif t >= a:
            if broke_at is None or t < broke_at + 1: d = p['rate'] * (t - a)
            else:
                d0 = p['rate'] * (broke_at + 1 - a); d = d0 - 34.0 * (t - broke_at - 1)
        return d
    return depth

def run_chain(spider=True, links=True, nf=NF, eps_break=EPS_BREAK):
    H, W, removed, L = load_chain(); n = len(H)
    wbar = W.mean(); L0 = np.hypot(*np.diff(H, axis=0).T); KS = KS0 * W[:-1] / wbar
    mid = n // 2
    tang = H[mid + 2] - H[mid - 2]; tang /= np.hypot(*tang); inward = np.array([tang[1], -tang[0]])
    if inward[1] > 0: inward = -inward                              # the loop's inside is up the sheet here
    contact0 = H[mid] - inward * (W[mid] / 2 + ROD_R)               # rod tip centre when it just touches the outer edge
    X = H.copy(); V = np.zeros_like(X); alive = np.ones(n, bool); segok = np.ones(n - 1, bool)
    depth = rod_depth_fn(); broke_at = None; brk = None
    rows = []; dt = 1.0 / SUB
    for f in range(nf):
        peak_strain = 0; fc = 0.0
        for s in range(SUB):
            t = f + s * dt
            dpt = depth(t, broke_at); c = contact0 + inward * dpt
            U = X - H; F = -KG * U * alive[:, None] - CDAMP * V
            F[~alive, 1] += GRAV
            # bending (only across intact segments)
            ok = segok[:-1] & segok[1:]
            cv = (U[:-2] - 2 * U[1:-1] + U[2:]) * ok[:, None]
            F[:-2] -= BEND * cv; F[1:-1] += 2 * BEND * cv; F[2:] -= BEND * cv
            # stretch
            D = X[1:] - X[:-1]; Ln = np.hypot(*D.T); strain = (Ln - L0) / L0
            T = (KS * (Ln - L0) * segok)[:, None] * D / Ln[:, None]
            F[:-1] += T; F[1:] -= T
            # rod (present until it has left the frame)
            if dpt > -400:
                R = X - c; dist = np.hypot(*R.T); pen = (ROD_R + W / 2) - dist; hit = pen > 0
                if hit.any():
                    Fc = KC * pen[hit, None] * R[hit] / dist[hit, None]; F[hit] += Fc; fc = max(fc, float(np.hypot(*Fc.sum(0))))
            V += F * dt; V[0] = 0; V[-1] = 0; X += V * dt
            alive &= ~(np.hypot(*(X - H).T) > D_PEEL)
            st = np.where(segok, strain, -1)
            if broke_at is None and st.max() > eps_break:
                j = int(np.argmax(st)); broke_at = f; segok[j] = False
                brk = dict(frame=f, film_frame=f + F0, sub=s, segment=j, strain=float(st[j]), strains=[round(float(v), 4) for v in strain], pos=((X[j] + X[j + 1]) / 2).tolist(),
                           home=((H[j] + H[j + 1]) / 2).tolist(), rod_depth=float(dpt), width_at=float((W[j] + W[j + 1]) / 2), contact_node=mid, peeled=int((~alive).sum()))
            peak_strain = max(peak_strain, float(st.max()))
        if broke_at is not None and not links and f >= broke_at:
            pass
        rows.append(dict(f=f, X=X.copy(), rod=(contact0 + inward * depth(f + 1 - dt, broke_at)).copy(), depth=float(depth(f + 1 - dt, broke_at)), disp=np.hypot(*(X - H).T), peak_strain=peak_strain,
                         contact_force=fc, alive=alive.copy(), speed=float(np.hypot(*V.T).max()), ke=float((V ** 2).sum())))
    return dict(H=H, W=W, removed=removed, rows=rows, brk=brk, inward=inward, mid=mid, segok=segok, alive=alive, line=L, tang=tang)

# ---------------- B13: spider bob and thread ----------------
def bob_follow(target, wn=0.42, zeta=0.45, sub=8):
    """spring-damper link: the body lags its target and swings on after it stops"""
    p = target[0].copy(); v = np.zeros(2); out = []
    for q in target:
        for _ in range(sub):
            a = wn * wn * (q - p) - 2 * zeta * wn * v; v += a / sub; p = p + v / sub
        out.append(p.copy())
    return np.array(out)

def thread_relax(path, slack=1.0, frames=40, grav=1.2, k=40.0, c=0.5, sub=30, links=True):
    """the paid-out thread: a chain laid where the spider went, both ends fixed; it settles under its own weight"""
    arc = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))]); m = max(8, int(arc[-1] / 10)); s = np.linspace(0, arc[-1], m)
    X = np.stack([np.interp(s, arc, path[:, 0]), np.interp(s, arc, path[:, 1])], 1); V = np.zeros_like(X); l0 = arc[-1] / (m - 1) * slack
    out = [X.copy()]; dt = 1.0 / sub
    for f in range(frames):
        for _ in range(sub):
            D = X[1:] - X[:-1]; Ln = np.hypot(*D.T) + 1e-9; T = (k * np.maximum(Ln - l0, 0))[:, None] * D / Ln[:, None]
            F = -c * V; F[:, 1] += grav; F[:-1] += T; F[1:] -= T
            V += F * dt; V[0] = 0; V[-1] = 0; X += V * dt
        out.append(X.copy())
    return out

# ---------------- S160: cell engine ----------------
def moore(mask, boundary='dead'):
    """number of Moore neighbours in `mask`, computed from the OLD grid only (synchronous)"""
    m = mask.astype(np.int16)
    if boundary == 'torus':
        return sum(np.roll(np.roll(m, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0))
    p = np.pad(m, 1); h, w = m.shape
    return sum(p[1 + dy:1 + dy + h, 1 + dx:1 + dx + w] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0))

def life_step(g, boundary='dead'):
    n = moore(g == 1, boundary); return ((n == 3) | ((g == 1) & (n == 2))).astype(np.uint8)

PAPER, THREAD, INK = 0, 1, 2
def grow_step(g, bridge=True):
    """Constructed rule G (not Life; labelled): states paper 0 / thread 1 / ink 2, Moore neighbourhood, synchronous, dead boundary.
       G1  thread -> ink   if at least one neighbour is ink              (ink travels along silk)
       G2  paper  -> ink   if two OPPOSITE neighbours are ink (N+S, E+W, NE+SW, NW+SE)   (a one-cell hole closes)   [bridge]
       G3  everything else stays.  Ink never dies; ink never enters open paper."""
    ink = (g == INK); n = moore(ink)
    new = g.copy(); new[(g == THREAD) & (n >= 1)] = INK
    if bridge:
        p = np.pad(ink, 1); h, w = g.shape; sh = lambda dy, dx: p[1 + dy:1 + dy + h, 1 + dx:1 + dx + w]
        opp = (sh(-1, 0) & sh(1, 0)) | (sh(0, -1) & sh(0, 1)) | (sh(-1, -1) & sh(1, 1)) | (sh(-1, 1) & sh(1, -1))
        new[(g == PAPER) & opp] = INK
    return new

def bres(a, b):
    (x0, y0), (x1, y1) = a, b; out = []; dx = abs(x1 - x0); dy = -abs(y1 - y0); sx = 1 if x0 < x1 else -1; sy = 1 if y0 < y1 else -1; e = dx + dy
    while True:
        out.append((x0, y0))
        if (x0, y0) == (x1, y1): break
        e2 = 2 * e
        if e2 >= dy: e += dy; x0 += sx
        if e2 <= dx: e += dx; y0 += sy
    return out

def components(mask):
    import cv2
    n, lab = cv2.connectedComponents(mask.astype(np.uint8), connectivity=8); return lab

def carries(g, a, b):
    lab = components(g == INK); return bool(lab[a[1], a[0]] != 0 and lab[a[1], a[0]] == lab[b[1], b[0]])

def run_growth(g, a, b, max_steps=400):
    """run G until nothing changes; report the step at which the span first carries (connectivity, not image match)"""
    hist = [g.copy()]; carried = None
    for s in range(1, max_steps + 1):
        g2 = grow_step(hist[-1])
        if carried is None and carries(g2, a, b): carried = s
        if (g2 == hist[-1]).all(): break
        hist.append(g2)
    return hist, carried
