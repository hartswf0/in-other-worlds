#!/usr/bin/env python3
"""The push, re-staged by the editor for repair r1 (replaces the frames of cell twins; the cell's mattes are re-used).

One snapshot, one action list, one hidden switch (ring_in_front). The boy (Let Yourself Go, 1940; GrabCut mattes of cell twins)
stands OUTSIDE the ring at its trailing flank and shoves it toward the disc. The ring is moved only by a pixel collider:
it goes as far left as the boy's matte forces it and no further (a push cannot pull). At registration the ring is stopped;
his next plants are rejected by the same collider (foot slip), then his arms drop. He never enters ring, lens or disc,
so run A ends with nothing changed and run B differs in one thing: the overlap is held out as bare paper.
The simulation never reads ring_in_front; only the compositor and the sound do.
"""
import copy, hashlib, json, os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); BR = os.path.dirname(HERE); CARD = os.path.dirname(BR)   # branch-global: inputs from the card folder
BOYDIR = os.path.join(CARD, 'cells', 'twins', 'layers', 'boy')
W = H = 960; FPS = 24; SR = 48000
G = json.load(open(os.path.join(CARD, 'ref', 'geometry.json')))['stage_px']
DISC = (G['disc']['c'][0], G['disc']['c'][1], G['disc']['r'])
RING_CY = G['ring_registered']['c'][1]; RING_REG = G['ring_registered']['c'][0]; RING_R = G['ring_registered']['r']; LINE = float(G['ring_registered']['stroke'])
RING_START = 866.0                 # apart: 10 px of paper between disc and ring (the order of the two cannot be read)
BOY_SCALE = 0.72                   # of the x2.4 cut-outs: about 310 px tall on a 960 px stage
HAND_Y = 615.0                     # sets his height on the stage: head and hands meet the ring's lower trailing flank
STRIDE = 22.0; N_RUN = 168
OUT_R = RING_R + LINE / 2 + 1.0    # the ring's outer edge plus one pixel of air

BIDX = json.load(open(os.path.join(BOYDIR, 'index.json')))
class Cut:
    def __init__(s, f):
        im = cv2.imread(os.path.join(BOYDIR, 'b%04d.png' % f), -1)
        im = cv2.resize(im, None, fx=BOY_SCALE, fy=BOY_SCALE, interpolation=cv2.INTER_AREA)
        s.f = f; s.bgr = im[..., :3].astype(np.float32); s.a = im[..., 3].astype(np.float32) / 255
        m = s.a > 0.5; s.m = m; ys, xs = np.nonzero(m); s.top, s.bot = int(ys.min()), int(ys.max())
        low = m[s.bot - 5:s.bot + 1]; s.foot = (float(np.nonzero(low)[1].mean()), float(s.bot))
        y0 = int(s.top + 0.15 * (s.bot - s.top)); y1 = int(s.top + 0.60 * (s.bot - s.top))
        sub = m[y0:y1]; cols = np.nonzero(sub.any(0))[0]; hx = cols.min()
        s.hand = (float(hx), float(y0 + np.nonzero(sub[:, hx])[0].mean()))
        s.ys = ys.astype(np.float64); s.xs = xs.astype(np.float64)
CUTS = {int(f): Cut(int(f)) for f in BIDX}
BODY = float(np.median([c.bot - c.top for c in CUTS.values()]))

SET = 223
LEAN = [225, 227, 229]                                     # the recognisable beat: each held 4 frames, in both runs
PUSH = list(range(231, 254, 2)) + list(range(237, 254, 2)) * 8
DROP = [162, 159, 153, 147]                                # arms come down

def ring_limit(src, contact):
    """Largest ring_cx (furthest right is free) that the boy's matte allows: the ring's outer edge may not hold any matte pixel."""
    c = CUTS[src]; px = contact[0] + c.xs - c.foot[0]; py = contact[1] + c.ys - c.foot[1]
    dy = np.abs(py - RING_CY); k = dy < OUT_R
    if not k.any(): return 1e9
    return float((px[k] - np.sqrt(OUT_R ** 2 - dy[k] ** 2)).min())

def snapshot():
    c = CUTS[SET]; fy = HAND_Y + c.foot[1] - c.hand[1]
    x = 0.0; lim = ring_limit(SET, (x, fy)); x += RING_START - lim           # his matte just touches the ring where it stands
    return {'ring_cx': RING_START, 'boy_src': SET, 'contact': [round(x, 2), round(fy, 2)], 'disc_transform': [0, 0, 0, 1]}

def run(snap):
    s = copy.deepcopy(snap); contact = tuple(s['contact']); cx = s['ring_cx']; src = s['boy_src']
    states = []; ev = []; seq = []
    for f in LEAN: seq += [f] * 4
    for f in PUSH: seq += [f] * 2
    phase = 'wait'; t0 = 12; reg = None; plant_i = 0; slips = 0; drop_at = None
    for n in range(N_RUN):
        op = 'HOLD'
        if n < t0: op = 'ATTEND(boy->ring)'
        elif phase in ('wait', 'push', 'strain'):
            if phase == 'wait': phase = 'push'
            k = n - t0; new_src = seq[k]
            newpose = (k == 0) or seq[k] != seq[k - 1]
            if newpose:
                plant_i += 1
                if plant_i % 3 == 0:                        # a new plant: the support wants to move one declared stride
                    want = (contact[0] - STRIDE, contact[1])
                    lim = ring_limit(new_src, want)
                    if lim >= RING_REG - 0.5 or cx > RING_REG:      # the ring can still give way (or will be shoved)
                        contact = want; ev.append((n, 'footfall', {'contact': list(contact)}))
                    else:                                   # the ring is stopped: the plant is refused, the foot slips back
                        slips += 1; ev.append((n, 'slip', {'wanted': list(want), 'ring_limit_would_be': round(lim, 2)})); op = 'SLIP(boy)'
                src = new_src
                lim = ring_limit(src, contact)
                if lim < cx - 0.5:                          # unilateral contact: the matte shoves the ring; nothing pulls it
                    new = max(lim, RING_REG)
                    if new <= RING_REG:
                        op = 'STOP(ring,%.1f)' % (new - cx); phase = 'strain'; reg = n; ev.append((n, 'stop', {}))
                    else:
                        op = 'SHOVE(ring,%.1f)' % (new - cx); ev.append((n, 'scrape', {'dx': round(cx - new, 2)}))
                    cx = round(new, 2)
                if lim < RING_REG - 0.5:                    # this pose would be inside the stopped ring: step the support back until free
                    back = RING_REG - lim; contact = (round(contact[0] + back, 2), contact[1])
            if phase == 'strain' and slips >= 3: phase = 'drop'; drop_at = n + 6
        if phase == 'drop' and n >= drop_at:
            i = (n - drop_at) // 3
            if i < len(DROP):
                if (n - drop_at) % 3 == 0:
                    src = DROP[i]; op = 'DROP(arms)'
                    lim = ring_limit(src, contact)
                    if lim < RING_REG: contact = (round(contact[0] + RING_REG - lim, 2), contact[1])
            else: op = 'HOLD(all)'
        states.append({'ring_cx': cx, 'boy_src': src, 'contact': list(contact), 'op': op, 'phase': phase})
    return states, ev, {'registered_at': reg, 'slips': slips}

def boy_layer(src, contact):
    """BGR premultiplied float layer + alpha, whole pixels only."""
    c = CUTS[src]; x = int(round(contact[0] - c.foot[0])); y = int(round(contact[1] - c.foot[1]))
    rgb = np.zeros((H, W, 3), np.float32); a = np.zeros((H, W), np.float32); h, w = c.a.shape
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 > x0 and y1 > y0:
        a[y0:y1, x0:x1] = c.a[y0 - y:y1 - y, x0 - x:x1 - x]; rgb[y0:y1, x0:x1] = c.bgr[y0 - y:y1 - y, x0 - x:x1 - x] * a[y0:y1, x0:x1, None]
    return rgb, a

# ---------- sound (handmade: noise through resonators; one foraged bed) ----------
def make_sound(runs, first_overlap, bed_wav):
    import wave
    rng = np.random.default_rng(1940)
    def burst(dur, f0, q, amp, kind):
        n = int(dur * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
        if kind == 'thump': y = np.sin(2 * np.pi * f0 * t) * np.exp(-t * q) + 0.25 * np.convolve(x, np.ones(64) / 64, 'same') * np.exp(-t * q * 1.5)
        else:
            y = x - np.convolve(x, np.ones(24) / 24, 'same'); y = np.convolve(y, np.ones(4) / 4, 'same')
            y *= np.minimum(1, t / 0.008) * np.exp(-t * q) * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t) ** 2)
        return amp * y / (np.abs(y).max() + 1e-9)
    total = 2 * N_RUN; buf = np.zeros(total * SR // FPS + SR); events = []
    def add(t, y):
        i = int(t * SR); buf[i:i + len(y)] += y
    # the same handmade samples are used in both runs (one footfall, one slip), so the second take sounds like the first
    FOOT = burst(0.09, 92, 38, 0.30, 'thump'); SLIP = burst(0.14, 0, 30, 0.22, 'scrape'); STOP = burst(0.26, 62, 20, 0.62, 'thump')
    for name, off in (('A', 0), ('B', N_RUN)):
        for n, k, d in runs[name][1]:
            e = {'g': off + n, 't': round((off + n) / FPS, 4), 'run': name, 'kind': k, **d}; t = e['t']
            if k == 'footfall': add(t, FOOT)
            elif k == 'slip': add(t, SLIP)
            elif k == 'scrape': add(t, burst(0.115, 0, 22, 0.20 + 0.012 * d['dx'], 'scrape'))
            elif k == 'stop':
                e['audible'] = name == 'A'
                if name == 'A': add(t, STOP)                 # the dull stop; registration in B is silent
            events.append(e)
    wv = wave.open(bed_wav); raw = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float64) / 32768
    win = SR // 2; rms = [np.sqrt((raw[i:i + win] ** 2).mean()) for i in range(0, len(raw) - win, win // 2)]
    q = int(np.argmin(rms)) * (win // 2); seg = raw[q:q + win]; fade = np.minimum(1, np.minimum(np.arange(win), win - np.arange(win)) / 2000.0)
    # branch-global: the same 0.5 s of hiss, laid as grains of random length and start (0.12-0.30 s, equal-power 15 ms joins) instead of
    # one fixed 0.46 s loop, so that the bed has no period (the r2 loop was measured as periodic by the global critics)
    bed = np.zeros(len(buf) + SR); i = 0; grng = np.random.default_rng(1941); xf = int(0.015 * SR); hop = 'grains'
    while i < len(buf):
        n = int(grng.uniform(0.12, 0.30) * SR); st = int(grng.integers(0, win - n)); g = raw[q + st:q + st + n].copy()
        r = np.sin(np.linspace(0, np.pi / 2, xf)); g[:xf] *= r; g[-xf:] *= r[::-1]; bed[i:i + n] += g; i += n - xf
    bed = bed[:len(buf)]
    bed *= 0.012 / (np.sqrt((bed ** 2).mean()) + 1e-12); buf += bed
    g0 = N_RUN + first_overlap['B']; i0, i1 = g0 * SR // FPS, (g0 + 12) * SR // FPS; buf[i0:i1] = 0.0     # the lens opens: 12 frames of exact silence
    ic = N_RUN * SR // FPS; buf[ic - 96:ic] *= np.linspace(1, 0, 96)                                      # hard cut in sound too
    info = {'bed': {'source': '46874a7c Let Yourself Go (1940), sources/twins/boy.wav', 'start_s': round(q / SR, 3), 'dur_s': 0.5, 'rms': 0.012, 'loop_hop_s': hop},
            'silence': {'g_from': g0, 'g_to': g0 + 12}, 'seed': 1940, 'events': events}
    return buf[:total * SR // FPS], info
