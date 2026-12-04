#!/usr/bin/env python3
"""Cell TWINS, card 01: THE SAME PUSH, TWICE.
One world, one snapshot, one action list, one hidden switch (ring_in_front). Everything on screen is rendered from
the executed state written to trace.json.

B114  typed scene ops SLIDE / SNAP / HOLD / STARE; disc = gate with zero transform; ring = fence that moves;
      ring ticks at 8 poses/s, figure ticks at 12 poses/s, no easing, locked camera.
B45   RGBA layers, occlusion DAG with one switch, holdout masks; order asserted every frame.
S054  twin pair: shared first frame, hidden value, action list, expected ending.
S091  both branches run from one snapshot (see 05_fork_history.py).
Run:  python3 build/03_render.py   (needs layers/boy, layers/man from 01/02)
"""
import cv2, numpy as np, json, os, hashlib, copy, subprocess, wave

HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
FR = os.path.join(CELL, '..', '..', 'sources', 'twins', 'frames-render'); os.makedirs(FR, exist_ok=True)
W = H = 960; FPS = 24
PAPER = np.array([251, 243, 234], np.float32); BLACK = np.array([28, 28, 26], np.float32)
DISC = (407.6, 404.1, 228.9)
RING_R = 216.7; RING_CY = 397.1; RING_APART = 900.0; RING_REG = 621.3; LINE = 4.0
BOY_SCALE = 0.5            # applied to the x2.4 cut-outs: the boy is 1.2x his source size
FOOT_Y = 520.0
STRIDE_PUSH = 22.0         # declared stride (stage px) at each new plant during the push
SNAP_DIST = 16.0
N_PRE, N_RUN = 72, 132     # prelude (walk-in) and each run, in frames

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def dist(cx, cy): return np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
def fill(cx, cy, r): return np.clip(r - dist(cx, cy) + 0.5, 0, 1)
def line(cx, cy, r, w=LINE): return np.clip(w / 2 - np.abs(dist(cx, cy) - r) + 0.5, 0, 1)

DISC_A = fill(*DISC)                                   # computed once: the gate has no transform at all
DISC_HASH = hashlib.sha256(DISC_A.tobytes()).hexdigest()

# ---------- cut-outs ----------
BIDX = json.load(open(os.path.join(CELL, 'layers', 'boy', 'index.json')))
class Cut:
    def __init__(s, f):
        im = cv2.imread(os.path.join(CELL, 'layers', 'boy', 'b%04d.png' % f), -1)
        im = cv2.resize(im, None, fx=BOY_SCALE, fy=BOY_SCALE, interpolation=cv2.INTER_AREA)
        s.f = f; s.rgb = im[..., 2::-1].astype(np.float32); s.a = im[..., 3].astype(np.float32) / 255
        m = s.a > 0.5; s.h, s.w = m.shape
        ys, xs = np.nonzero(m); s.top, s.bot = ys.min(), ys.max()
        low = m[s.bot - 5:s.bot + 1]; s.foot = (float(np.nonzero(low)[1].mean()), float(s.bot))   # support point
        y0 = int(s.top + 0.15 * (s.bot - s.top)); y1 = int(s.top + 0.60 * (s.bot - s.top))
        sub = m[y0:y1]; cols = np.nonzero(sub.any(0))[0]; hx = cols.min()
        s.hand = (float(hx), float(y0 + np.nonzero(sub[:, hx])[0].mean()))                        # leading hand
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)); mu = m.astype(np.uint8)
        s.contour = (cv2.dilate(mu, k) - cv2.erode(mu, k)).astype(np.float32)                     # ~4 px outline of the matte
CUTS = {int(f): Cut(int(f)) for f in BIDX}
BODY = float(np.median([c.bot - c.top for c in CUTS.values()]))
man = cv2.imread(os.path.join(CELL, 'layers', 'man', 'man_held.png'), -1)
MAN_RGB = man[..., 2::-1].astype(np.float32); MAN_A = man[..., 3].astype(np.float32) / 255
MAN_POS = (-70, 960 - 430)     # far left, cut by the frame, hat at the disc's edge; never moves

def place(layer_rgb, layer_a, x, y):
    """Translate only (integer px). Returns full-frame rgb, alpha."""
    rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32)
    h, w = layer_a.shape; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 > x0 and y1 > y0:
        rgb[y0:y1, x0:x1] = layer_rgb[y0 - y:y1 - y, x0 - x:x1 - x]; a[y0:y1, x0:x1] = layer_a[y0 - y:y1 - y, x0 - x:x1 - x]
    return rgb, a
MAN_FULL = place(MAN_RGB, MAN_A, *MAN_POS)

# ---------- B45: occlusion DAG with one switch ----------
LAYERS = ['paper', 'ring', 'boy_contour', 'disc', 'lost_edge', 'boy_photo', 'man']
def dag(ring_in_front):
    e = [('paper', 'ring'), ('paper', 'disc'), ('paper', 'boy_contour'), ('paper', 'man'),
         ('disc', 'boy_photo'), ('disc', 'man'), ('ring', 'boy_photo'), ('boy_photo', 'man'), ('boy_contour', 'boy_photo')]
    if ring_in_front: e += [('disc', 'ring'), ('disc', 'lost_edge'), ('disc', 'boy_contour'), ('ring', 'lost_edge')]
    else:             e += [('ring', 'disc'), ('boy_contour', 'disc')]
    return e
def topo(edges, nodes):
    indeg = {n: 0 for n in nodes}
    for a, b in edges: indeg[b] += 1
    out = []; ready = [n for n in nodes if indeg[n] == 0]
    while ready:
        n = ready.pop(0); out.append(n)
        for a, b in edges:
            if a == n:
                indeg[b] -= 1
                if indeg[b] == 0: ready.append(b); ready.sort(key=nodes.index)
    assert len(out) == len(nodes), 'occlusion DAG has a cycle'
    return out

def composite(state, ring_in_front):
    """state -> frame. Returns uint8 RGB, per-frame record."""
    cx = state['ring_cx']
    ring_int = fill(cx, RING_CY, RING_R - LINE / 2)
    overlap = DISC_A * ring_int
    lens = overlap if ring_in_front else np.zeros_like(overlap)              # the declared holdout; drawn by nobody
    nodes = [n for n in LAYERS if not (n == 'lost_edge' and not ring_in_front)]
    edges = [e for e in dag(ring_in_front) if e[0] in nodes and e[1] in nodes]
    order = topo(edges, nodes)
    for a, b in edges: assert order.index(a) < order.index(b), ('layer order violated', a, b)
    c = CUTS[state['boy_src']]
    bx = state['contact'][0] - c.foot[0]; by = state['contact'][1] - c.foot[1]
    b_rgb, b_a = place(c.rgb, c.a, bx, by); _, b_c = place(c.rgb, c.contour, bx, by)
    in_ring_only = ring_int * (1 - DISC_A)
    L = {
        'paper': (PAPER, np.ones((H, W), np.float32)),
        'disc': (BLACK, DISC_A * (1 - lens)),                                                 # holdout: lens
        'ring': (BLACK, line(cx, RING_CY, RING_R)),
        'lost_edge': (BLACK, line(DISC[0], DISC[1], DISC[2] - LINE / 2) * ring_int),         # the disc's edge kept as a line
        'boy_contour': (BLACK, b_c * in_ring_only),                                           # line only, inside the ring
        'boy_photo': (b_rgb, b_a * (1 - in_ring_only) * (1 - lens)),                          # holdouts: ring interior, lens
        'man': (MAN_FULL[0], MAN_FULL[1] * (1 - lens)),
    }
    img = np.zeros((H, W, 3), np.float32); cover = {}
    for n in order:
        rgb, a = L[n]; assert a.min() >= 0 and a.max() <= 1 and np.isfinite(a).all(), 'alpha invalid'
        img = img * (1 - a[..., None]) + (rgb if rgb.ndim == 3 else rgb[None, None, :]) * a[..., None]
        cover[n] = float(a.sum())
    # every boy pixel is exactly one of: photograph, contour domain, held out
    part = (1 - in_ring_only) * (1 - lens) + in_ring_only * (1 - lens) + lens
    assert abs(float(part.min()) - 1) < 1e-4 and abs(float(part.max()) - 1) < 1e-4
    rec = {'order': order, 'lens_area': round(float(lens.sum()), 2), 'overlap_area': round(float(overlap.sum()), 2),
           'cover': {k: round(v, 1) for k, v in cover.items()}, 'disc_layer_sha': DISC_HASH,
           'boy_xy': [int(round(bx)), int(round(by))],
           'boy_in_lens_frac': round(float((b_a * lens).sum() / max(b_a.sum(), 1)), 3),
           'boy_photo_px': round(float((b_a * (1 - in_ring_only) * (1 - lens)).sum()), 1),
           'boy_contour_px': round(float((b_c * in_ring_only).sum()), 1)}
    return np.clip(img + 0.5, 0, 255).astype(np.uint8), rec

def rim_inner_x(cx, y):  # x of the inside of the ring's left rim at height y
    return cx - np.sqrt(max((RING_R - LINE / 2) ** 2 - (y - RING_CY) ** 2, 0.0))
def hand_stage(state):
    c = CUTS[state['boy_src']]
    return (state['contact'][0] + c.hand[0] - c.foot[0], state['contact'][1] + c.hand[1] - c.foot[1])

# ---------- the action lists (the same for both runs) ----------
WALK = list(range(165, 216, 2))                       # 26 mattes: walks in, left arm reaching
SET = [217, 219, 221, 223]                            # sets both hands
PUSH = list(range(225, 254, 2)) + list(range(237, 254, 2)) * 4
DROP = [162, 159, 153, 147]                           # arms come down

def prelude():
    """Walk-in up to the snapshot. Returns frames' states and the snapshot."""
    # contact at the snapshot: the hand that reaches furthest among the SET poses just touches the inside of the rim
    best = None
    for f in SET:
        c = CUTS[f]; hy = FOOT_Y + c.hand[1] - c.foot[1]
        x = rim_inner_x(RING_APART, hy) + 1 + (c.foot[0] - c.hand[0])
        best = x if best is None else max(best, x)
    CS = (round(best), FOOT_Y)
    start = (CS[0] + 205.0, 905.0); nstr = len(WALK) // 2
    states = []; ev = []
    contact = start
    for i, f in enumerate(WALK):
        if i % 2 == 0 and i > 0:
            k = i // 2
            contact = (round(start[0] + (CS[0] + 24 - start[0]) * k / (nstr - 1)), round(start[1] + (CS[1] - start[1]) * k / (nstr - 1)))
            ev.append((len(states), 'footfall', {'contact': contact}))
        for _ in range(2): states.append({'ring_cx': RING_APART, 'boy_src': f, 'contact': contact, 'op': 'HOLD(ring)', 'phase': 'walk-in'})
    contact = CS; ev.append((len(states), 'footfall', {'contact': contact}))
    for f in SET:
        for _ in range(2): states.append({'ring_cx': RING_APART, 'boy_src': f, 'contact': contact, 'op': 'HOLD(ring)', 'phase': 'hands-on'})
    while len(states) < N_PRE:
        states.append({'ring_cx': RING_APART, 'boy_src': SET[-1], 'contact': contact, 'op': 'STARE(boy->disc)', 'phase': 'stare'})
    snap = {'ring_cx': RING_APART, 'boy_src': SET[-1], 'contact': list(contact), 'disc_transform': [0, 0, 0, 1]}
    return states, snap, ev

def run(snapshot, ring_in_front):
    """One branch from the snapshot. The simulation never reads ring_in_front: only the compositor and the sound do."""
    s = copy.deepcopy(snapshot); contact = tuple(s['contact']); cx = s['ring_cx']; src = s['boy_src']
    states = []; ev = []; phase = 'stare'; fi = 0; reg_frame = None; drop_i = 0
    for n in range(N_RUN):
        op = 'HOLD'
        if n < 15: op = 'STARE(boy->disc)'
        else:
            m = n - 15
            if phase in ('stare', 'push'):
                phase = 'push'
                if m % 2 == 0:                                     # figure tick, 12 poses/s
                    src = PUSH[fi]
                    if fi % 3 == 0 and fi > 0:                     # new plant: the support moves one declared stride
                        contact = (contact[0] - STRIDE_PUSH, contact[1]); ev.append((n, 'footfall', {'contact': contact}))
                    fi += 1
                if m % 3 == 0:                                     # ring tick, 8 poses/s; unilateral contact: a push cannot pull
                    hx, hy = hand_stage({'boy_src': src, 'contact': contact})
                    want = hx - 1 + (cx - rim_inner_x(cx, hy))
                    if want < cx - 0.5:
                        new = max(want, RING_REG)
                        if new - RING_REG < SNAP_DIST:
                            op = 'SNAP(ring,%.1f)' % (RING_REG - cx); new = RING_REG; phase = 'stopped'; reg_frame = n
                            ev.append((n, 'stop', {}))
                        else:
                            op = 'SLIDE(ring,%.1f)' % (new - cx); ev.append((n, 'scrape', {'dx': round(cx - new, 2)}))
                        cx = round(new, 2)
            elif phase == 'stopped':
                if n - reg_frame >= 10: phase = 'drop'
            if phase == 'drop' and (n - reg_frame - 10) % 2 == 0 and drop_i < len(DROP):
                src = DROP[drop_i]; drop_i += 1; op = 'HOLD(ring)'
            if phase == 'drop' and drop_i == len(DROP) and op == 'HOLD': op = 'HOLD(all)'
        states.append({'ring_cx': cx, 'boy_src': src, 'contact': contact, 'op': op, 'phase': phase})
    return states, ev

# ---------- sound (handmade: noise through resonators; one foraged bed) ----------
SR = 48000
rng = np.random.default_rng(1940)
def burst(dur, f0, q, amp, kind):
    n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    if kind == 'thump':   y = np.sin(2 * np.pi * f0 * t) * np.exp(-t * q) + 0.25 * np.convolve(x, np.ones(64) / 64, 'same') * np.exp(-t * q * 1.5)
    elif kind == 'scrape':
        y = x - np.convolve(x, np.ones(24) / 24, 'same'); y = np.convolve(y, np.ones(4) / 4, 'same')
        y *= np.minimum(1, t / 0.008) * np.exp(-t * q) * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t) ** 2)
    return amp * y / (np.abs(y).max() + 1e-9)
def add(buf, t, y):
    i = int(t * SR); j = min(len(buf), i + len(y)); buf[i:j] += y[:j - i]

def main():
    pre, snap, ev_pre = prelude()
    runs = {}
    for name, val in (('A', False), ('B', True)):
        st, ev = run(snap, val); runs[name] = (st, ev, val)
    frames = []      # (section, local n, state, switch)
    for i, s in enumerate(pre): frames.append(('prelude', i, s, False))
    for name in ('A', 'B'):
        for i, s in enumerate(runs[name][0]): frames.append((name, i, s, runs[name][2]))
    trace = {'cell': 'twins', 'fps': FPS, 'size': [W, H], 'geometry': {'disc': DISC, 'ring_r': RING_R, 'ring_cy': RING_CY, 'apart': RING_APART,
             'registered': RING_REG, 'line': LINE}, 'body_length_px': BODY, 'snapshot': snap,
             'timebase': 'frame index at 24 fps; ring ticks every 3 frames (8 poses/s); figure ticks every 2 frames (12 poses/s)',
             'sections': {'prelude': [0, N_PRE], 'A': [N_PRE, N_PRE + N_RUN], 'B': [N_PRE + N_RUN, N_PRE + 2 * N_RUN]}, 'frames': []}
    cache = {}
    first_overlap = {}
    for g, (sec, n, s, val) in enumerate(frames):
        key = (s['ring_cx'], s['boy_src'], tuple(s['contact']), val if s['ring_cx'] < RING_APART - 1 else False)
        if key not in cache:
            cache.clear(); cache[key] = composite(s, val)
        img, rec = cache[key]
        cv2.imwrite(os.path.join(FR, 'f%04d.png' % g), img[..., ::-1])
        if sec in 'AB' and rec['overlap_area'] > 0 and sec not in first_overlap: first_overlap[sec] = n
        trace['frames'].append({'g': g, 'section': sec, 'n': n, 'op': s['op'], 'phase': s['phase'], 'ring_cx': s['ring_cx'],
                                'disc_transform': [0, 0, 0, 1], 'boy_src': s['boy_src'], 'contact': list(s['contact']),
                                'hand': [round(v, 1) for v in hand_stage(s)], 'sha256': hashlib.sha256(img.tobytes()).hexdigest(), **rec})
    trace['first_overlap_frame'] = first_overlap
    # ---- sound
    total = len(frames) / FPS; buf = np.zeros(int(total * SR) + SR // 10)
    events = []
    def emit(g, kind, d, sec):
        events.append({'g': g, 't': round(g / FPS, 4), 'section': sec, 'kind': kind, **d})
    for g, k, d in ev_pre: emit(g, k, d, 'prelude')
    for name, off in (('A', N_PRE), ('B', N_PRE + N_RUN)):
        for n, k, d in runs[name][1]: emit(off + n, k, d, name)
    lens_reg = (DISC_A * fill(RING_REG, RING_CY, RING_R - 2)) > 0.5
    for e in events:
        t = e['t']; fr = trace['frames'][e['g']]
        if e['kind'] == 'footfall':
            cxx, cyy = e['contact']; inlens = False
            if e['section'] == 'B':   # a body inside the lens makes no sound
                ri = fill(fr['ring_cx'], RING_CY, RING_R - 2); x_, y_ = int(min(max(cxx, 0), W - 1)), int(min(max(cyy, 0), H - 1))
                inlens = bool(DISC_A[y_, x_] * ri[y_, x_] > 0.5)
            e['audible'] = not inlens
            if not inlens: add(buf, t, burst(0.09, 92, 38, 0.30, 'thump'))
        elif e['kind'] == 'scrape': add(buf, t, burst(0.115, 0, 22, 0.20 + 0.012 * e['dx'], 'scrape'))
        elif e['kind'] == 'stop':
            if e['section'] == 'A': add(buf, t, burst(0.26, 62, 20, 0.62, 'thump')); e['audible'] = True     # the dull stop
            else: e['audible'] = False                                                                       # registration is silent
    # foraged bed: optical-track hiss of the same film, very low
    wv = wave.open(os.path.join(CELL, '..', '..', 'sources', 'twins', 'boy.wav')); raw = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float64) / 32768
    win = SR // 2; rms = [np.sqrt((raw[i:i + win] ** 2).mean()) for i in range(0, len(raw) - win, win // 2)]
    q = int(np.argmin(rms)) * (win // 2); seg = raw[q:q + win]; fade = np.minimum(1, np.minimum(np.arange(win), win - np.arange(win)) / 2000.0)
    seg = seg * fade; bed = np.zeros(len(buf)); hop = win - 2000
    for i in range(0, len(bed) - win, hop): bed[i:i + win] += seg
    bed *= 0.012 / (np.sqrt((bed ** 2).mean()) + 1e-12)
    trace['sound_bed'] = {'source': '46874a7c boy.wav', 'start_s': round(q / SR, 3), 'dur_s': 0.5, 'rms': 0.012}
    buf += bed
    # run B: at the first frame of overlap everything is cut to silence for 12 frames
    g0 = N_PRE + N_RUN + first_overlap['B']; i0, i1 = int(g0 / FPS * SR), int((g0 + 12) / FPS * SR); buf[i0:i1] = 0.0
    trace['silence'] = {'g_from': g0, 'g_to': g0 + 12, 'sample_from': i0, 'sample_to': i1}
    # hard cut in sound too: nothing rings across the cut from A to B
    ic = int((N_PRE + N_RUN) / FPS * SR); buf[ic - 96:ic] *= np.linspace(1, 0, 96)
    buf = buf[:int(total * SR)]; pcm = (np.clip(buf, -1, 1) * 32767).astype(np.int16)
    wpath = os.path.join(CELL, 'build', 'sound.wav'); w = wave.open(wpath, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
    trace['sound_events'] = events
    trace['actions'] = {name: [f['op'] for f in trace['frames'] if f['section'] == name] for name in 'AB'}
    json.dump(trace, open(os.path.join(CELL, 'trace.json'), 'w'), indent=0)
    out = os.path.join(CELL, 'clip.mp4')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(FR, 'f%04d.png'), '-i', wpath,
                           '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p', '-g', '24', '-c:a', 'aac', '-b:a', '128k', '-ac', '2',
                           '-shortest', '-movflags', '+faststart', out])
    subprocess.check_call(['cp', out, os.path.join(CELL, 'scene.mp4')])
    print('frames', len(frames), 'first overlap', first_overlap, 'body', BODY, 'snapshot', snap)
    for name in 'AB':
        ops = [f['op'] for f in trace['frames'] if f['section'] == name and (f['op'].startswith('S'))]
        print(name, len(ops), ops[:40])
        print(name, 'final ring', [f['ring_cx'] for f in trace['frames'] if f['section'] == name][-1])

if __name__ == '__main__':
    main()
