#!/usr/bin/env python3
"""Cell 'cross' simulation: B6 oscillator bank, B41 sprung nib and spring links, S266 stroke score with a switchable
exception (the change of foot), capture rule from state/capture.json, lamp by cell 2's adaptive mapping.
run(switch_first, switch_second, links) -> dict with per-frame state. Deterministic, no randomness.
All lengths sheet px (2880 sheet), angles rad (sheet, y down), time in film frames (cell-local f = film - 600)."""
import json, math, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
STATE = CARD + '/state'
NF = 360; F0 = 600
Xp = np.array(json.load(open(STATE + '/x.json'))['X'], float)
CAP = json.load(open(STATE + '/capture.json')); THETA_C = CAP['theta_c_deg']
HO = json.load(open(STATE + '/handover_stuck.json'))
_LJ = json.load(open(STATE + '/lamp.json')); LAMPMAP = _LJ.get('mapping', {})
LAMP_LO = float(_LJ.get('range', [0.45, 1.0])[0]); LAMP_RATE = float(LAMPMAP.get('rate_per_frame', 0.0055)) if isinstance(LAMPMAP, dict) else 0.0055
def capture_rule(theta_deg): return 'capture' if theta_deg < THETA_C else 'cross'   # same function as cells/stuck/build/render.py

# ---- B6: oscillator bank -------------------------------------------------------------------------------------
# ring (cells 1-2): x = cx + R cos(t), y = cy - R sin(t): two oscillators, ratio 1:1, 90 deg apart.
# after the blow:   x = X + A sin(th_x), y = X - B sin(th_y), th_y = RATIO*th_x + PHI, RATIO = 2, PHI = 0.
# With 1:2 the y oscillator has reversed by the time x is back at X, so the next lobe turns the other way.
# The x oscillator is rectified (|sin|) for as long as the weight stays on the same foot: one edge leans one way only.
GEO = json.load(open(CARD + '/ref/geometry.json')); K3 = GEO['frame_960']['scale'] * 3
# r1: every constant comes from build/params.json. The amplitudes are fitted to the ring cell 1 actually laid
# (ink 840 px wide), not to the ideal ring in x.json. The bank has one apex and one amplitude set per half-cycle of the
# x oscillator: sin >= 0 is the new (right) lobe, sin < 0 is the old ring, whose amplitudes and axis are read off its ink.
PAR = json.load(open(HERE + '/params.json'))
RATIO = PAR['RATIO']; PHI = PAR['PHI']
APEX = np.array(PAR['apex'], float)
A = PAR['right_lobe']['A']; B = PAR['right_lobe']['B']; TILT_R = math.radians(PAR['right_lobe']['tilt_deg'])
A_L = PAR['left_lobe']['A']; B_L = PAR['left_lobe']['B']; TILT_L = math.radians(PAR['left_lobe']['tilt_deg'])
OMEGA0 = PAR['OMEGA0']                                                                 # rad/frame of th_x at rest stroke
GLIDE_FRAMES = PAR['GLIDE_FRAMES']
def _rot(a, v): c, s_ = math.cos(a), math.sin(a); return np.array([c * v[0] - s_ * v[1], s_ * v[0] + c * v[1]])
def target(thx, rectified):
    sx = math.sin(thx)
    if rectified: sx = abs(sx)
    sy = math.sin(RATIO * thx + PHI)
    if sx >= 0: return APEX + _rot(TILT_R, np.array([A * sx, -B * sy]))
    return APEX + _rot(TILT_L, np.array([A_L * sx, -B_L * sy]))
def tspeed(thx): return math.hypot(A * math.cos(thx), RATIO * B * math.cos(RATIO * thx + PHI))

# ---- S266: the stroke score (one list; each push drives phase advance, body pulse, pressure and sound) -------
PUSH_PERIOD = PAR['PUSH_PERIOD']; PUSH0 = PAR['PUSH0']
PUSHES = [PUSH0 + k * PUSH_PERIOD for k in range(40)]          # cell-local onset frames
def env(f):                                                    # event envelope: 3-frame attack, exponential decay tau 8
    e = 0.0
    for p in PUSHES:
        d = f - p
        if d < 0: break
        e += (d / 3.0) if d < 3 else math.exp(-(d - 3) / 8.0)
    return min(e, 1.3)

# ---- B41: nib = mass on spring and damper pulled by the oscillator target ------------------------------------
WN = PAR['WN']; ZETA = PAR['ZETA']
NIB = dict(nib_id='skate', w_min=PAR['w_min'], w_max=PAR['w_max'], v0=PAR['v0'], omega_n=WN, zeta=ZETA, tone_f0=HO['tone_hz'] * RATIO,
           tone_dev_semitones=2.0, note='width = w_min + (w_max-w_min)*press/(1+(v/v0)^2); press = 0.22+0.50*push envelope+turn load; '
           'mass on spring-damper (omega_n, zeta per frame) pulled by the 1:2 oscillator target; tone_f0 = ring f0 x frequency ratio')
FOOT_ANGLE_DEG = PAR['FOOT_ANGLE_DEG']   # angle between the two blades in the 1922 crossed-feet frames, read off gridded frame 290: front blade -3.3 deg, rear -32.5 deg (+-2)

def angdiff(a, b): return (a - b + math.pi) % (2 * math.pi) - math.pi

def old_tracks():
    """ordered polylines of ink laid before this cell: the pencil ring (state/line.json) and the needle's run-out"""
    L = json.load(open(STATE + '/line.json'))
    ring = [(s['x'], s['y'], s['width']) for s in L if s.get('cell') == 'round']
    S = json.load(open(CARD + '/cells/stuck/line_stuck.json'))
    out = [(s['x'], s['y'], s['width']) for s in S if not s.get('on_old_track')]
    return np.array(ring), np.array(out)

def meet_angle(tr, j, hdg):
    th_tr = math.atan2(tr[j + 1, 1] - tr[j - 1, 1], tr[j + 1, 0] - tr[j - 1, 0])
    ang = abs(math.degrees(angdiff(hdg, th_tr))); return min(ang, 180 - ang)

def seg_hit(tr, a, b):
    """index of the first track segment that the step a->b crosses, or None (so a thin old line is never stepped over unseen)"""
    P = tr[:-1, :2]; Q = tr[1:, :2]; r = b - a; s_ = Q - P
    den = r[0] * s_[:, 1] - r[1] * s_[:, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den)
    t = ((P[:, 0] - a[0]) * s_[:, 1] - (P[:, 1] - a[1]) * s_[:, 0]) / den
    w = ((P[:, 0] - a[0]) * r[1] - (P[:, 1] - a[1]) * r[0]) / den
    k = np.nonzero((t >= 0) & (t <= 1) & (w >= 0) & (w <= 1))[0]
    return int(k[0]) if len(k) else None

def run(switch_first=False, switch_second=True, links=True, foot_angle=None):
    if foot_angle is None: foot_angle = FOOT_ANGLE_DEG
    ring, needle = old_tracks()
    ring_a = ring[:220]                                # the pencil's first stroke: up from X and over the top
    ring_b = ring[300:]                                # its last stroke: along the bottom, through X to the kink and back
    cum_a = np.concatenate([[0], np.cumsum(np.hypot(*(ring_a[1:, :2] - ring_a[:-1, :2]).T))])
    p = np.array([HO['nib']['x'], HO['nib']['y']], float)
    hdg = -math.radians(HO['nib']['heading_deg'])                        # cell 2 stores degrees, up-right positive
    ths = np.linspace(0.05, 1.2, 2000); thx = float(ths[np.argmin([np.hypot(*(target(t, False) - p)) for t in ths])])
    th_start = thx
    v = 0.8 * OMEGA0 * tspeed(thx) * np.array([math.cos(hdg), math.sin(hdg)])     # the skate pushes off at the bank's speed along the handover heading
    rect = False; foot = 'first'; mode = 'free'; arrivals = 0; arrived = False
    track = [tuple(r) for r in needle]                 # the outgoing track: needle run-out, then this cell's own new ink
    tth = [th_start * (i + 1) / len(needle) for i in range(len(needle))]
    lr = LAMPMAP.get('range', [0.6, 1.0]) if isinstance(LAMPMAP, dict) else [0.6, 1.0]
    LO = LAMP_LO; hh = 1 - (HO['lamp'] - LO) / (1 - LO)   # adaptive instrument state carried over from cell 2
    rows = []; ink = []; events = []; u = None; contact = True; lifted_at = None; arc = 0.0; stroke = 0
    cuff = [0.0, 0.0]; hem = [0.0, 0.0]; shake = np.zeros(2); shv = np.zeros(2)
    prev_v = v.copy(); cross_info = None; capture_info = None; f_change = None; clear = True; lap_rep = []
    seen = dict(a=False, b=False); ring_cap = None; ur = None; crossings = []
    for f in range(NF):
        e = env(f)
        thx_prev = thx
        if mode == 'free':
            thx += OMEGA0 * (0.55 + 1.0 * e) if contact else 0.0
        elif mode == 'captured':                        # carried along its own old track; the bank is locked to the track
            tr = np.array(track)[:, :2]; cum = np.concatenate([[0], np.cumsum(np.hypot(*(tr[1:] - tr[:-1]).T))])
            u += max(4.0, OMEGA0 * (0.55 + 1.0 * e) * tspeed(thx) * 0.93)
            if u >= cum[u_end]:
                u = cum[u_join] + (u - cum[u_end]); lap_rep.append(f); arrived = False; thx_prev = 0
            q = np.array([np.interp(u, cum, tr[:, 0]), np.interp(u, cum, tr[:, 1])])
            thx = float(np.interp(u, cum, tth))
        elif mode == 'ring':                            # the second blade has dropped into the pencil's line and glides along it
            ur += max(5.0, 0.965 * float(np.hypot(*v)))          # a glide: it only slows
            q = np.array([np.interp(ur, cum_a, ring_a[:, 0]), np.interp(ur, cum_a, ring_a[:, 1])])
            thx += OMEGA0 * 0.55
        # the bank event at the apex (th_x passes pi): change of foot, or not (the switch)
        if not arrived and thx_prev < math.pi <= thx and foot == 'first':
            arrived = True; arrivals += 1
            sw = switch_first if arrivals == 1 else switch_second
            events.append(dict(f=f, film=f + F0, event='score arrival at the apex (th_x = pi)', arrival=arrivals, switch=bool(sw), nib=[round(float(p[0]), 1), round(float(p[1]), 1)]))
            if sw:
                foot = 'second'; f_change = f; rect = False
                rot = math.radians(foot_angle)       # the new blade is set down across the old one: clockwise on the sheet, as the front blade lies to the rear one in the footage
                c, s_ = math.cos(rot), math.sin(rot); v = np.array([c * v[0] - s_ * v[1], s_ * v[0] + c * v[1]])
                out = capture_rule(foot_angle)
                events.append(dict(f=f, film=f + F0, event='change of foot', blade_angle_deg=foot_angle, rule=out, was=mode,
                                   note='the new blade lies at the crossed-feet angle to the track under the old one; at or above theta_c it leaves that track'))
                if out == 'cross':
                    if mode == 'captured': clear = False
                    mode = 'free'
                shv += np.array([30.0, -20.0])
            else:
                rect = True
        if mode == 'free':
            T = target(thx, rect)
            a = (WN * WN * (T - p) - 2 * ZETA * WN * v) if contact else (-0.30 * v)
            v = v + a; p = p + v
        else:
            f0_ = capture_info['f'] if mode == 'captured' else ring_cap['f']
            ease = max(0.35, min(1.0, (f - f0_) / 6.0))
            pn = p + (q - p) * ease; v = pn - p; p = pn
        speed = float(np.hypot(*v))
        if speed > 1e-6: hdg = math.atan2(v[1], v[0])
        acc = v - prev_v; prev_v = v.copy(); p_before = p - v
        # ---- meeting an old track: the capture rule (state/capture.json), applied to every meeting ----
        if mode == 'free' and contact and f > 40:
            tr = np.array(track[:max(2, len(track) - 30)])
            d = np.hypot(tr[:, 0] - p[0], tr[:, 1] - p[1]); j = int(np.argmin(d))
            if not clear and d[j] > 0.75 * tr[j, 2]: clear = True
            hit = seg_hit(tr, p_before, p) if len(tr) > 2 else None
            if clear and hit is not None: j = hit
            if clear and (d[j] < 0.35 * tr[j, 2] or hit is not None):
                clear = False
                j = min(max(j, 1), len(tr) - 2); ang = meet_angle(tr, j, hdg); out = capture_rule(ang)
                events.append(dict(f=f, film=f + F0, event='meets own outgoing track', at=[round(float(p[0]), 1), round(float(p[1]), 1)], meeting_angle_deg=round(ang, 2), rule=out, foot=foot,
                                   part='needle run-out' if j < len(needle) else 'own ink'))
                if out == 'capture' and capture_info is None and foot == 'first':
                    mode = 'captured'; capture_info = dict(f=f, j=j, angle=ang, at=[float(p[0]), float(p[1])])
                    trf = np.array(track)[:, :2]; cum = np.concatenate([[0], np.cumsum(np.hypot(*(trf[1:] - trf[:-1]).T))])
                    u = cum[j]; u_join = j; u_end = len(track) - 1; arrived = False
                elif out == 'cross' and foot == 'second':
                    cross_info = dict(f=f, angle=ang, with_='own outgoing track', at=[float(p[0]), float(p[1])], foot=foot); crossings.append(cross_info)
            for key, rg in (('b', ring_b), ('a', ring_a)):
                if mode != 'free': break
                dr = np.hypot(rg[:, 0] - p[0], rg[:, 1] - p[1]); jr = int(np.argmin(dr))
                if dr[jr] > 0.75 * rg[jr, 2]: seen[key] = False
                hitr = seg_hit(rg, p_before, p)
                if hitr is not None and not seen[key]: jr = hitr
                if (dr[jr] < 0.35 * rg[jr, 2] or hitr is not None) and not seen[key]:
                    seen[key] = True; jr = min(max(jr, 1), len(rg) - 2); ang = meet_angle(rg, jr, hdg); out = capture_rule(ang)
                    events.append(dict(f=f, film=f + F0, event='meets the pencil ring (%s stroke)' % ('first' if key == 'a' else 'closing'), at=[round(float(p[0]), 1), round(float(p[1]), 1)],
                                       meeting_angle_deg=round(ang, 2), rule=out, foot=foot))
                    if foot == 'second' and out == 'cross':
                        ci = dict(f=f, angle=ang, with_='pencil ring, %s stroke' % ('first' if key == 'a' else 'closing'), at=[float(p[0]), float(p[1])], foot=foot); crossings.append(ci)
                        if cross_info is None: cross_info = ci
                    if foot == 'second' and out == 'capture' and key == 'a':
                        mode = 'ring'; ring_cap = dict(f=f, angle=ang, at=[float(p[0]), float(p[1])], j=jr); ur = cum_a[jr]
        if contact and ring_cap is not None and f >= ring_cap['f'] + GLIDE_FRAMES:
            contact = False; lifted_at = f; events.append(dict(f=f, film=f + F0, event='blade lifts off the ring line', at=[round(float(p[0]), 1), round(float(p[1]), 1)]))
        if contact and mode == 'free' and f_change is not None and ring_cap is None and f >= f_change + 45:
            contact = False; lifted_at = f; events.append(dict(f=f, film=f + F0, event='blade lifts off (never met the ring line below theta_c)', at=[round(float(p[0]), 1), round(float(p[1]), 1)]))
        # ---- nib width ----
        an = abs(-acc[0] * math.sin(hdg) + acc[1] * math.cos(hdg))
        press = min(1.0, 0.22 + 0.50 * min(e, 1.0) + 0.10 * an)
        if foot == 'second': press = min(press, 0.30)      # the second foot is set down light: weight is still coming across
        width = NIB['w_min'] + (NIB['w_max'] - NIB['w_min']) * press / (1 + (speed / NIB['v0']) ** 2)
        # ---- lamp: cell 2's adaptive mapping (state/lamp.json): habituation rises while a lap repeats, falls when something new happens.
        # r1: 'something new' is the crossing itself, not the change of foot: the lamp stays down until the new blade is across the old line.
        if mode == 'captured' or (foot == 'second' and cross_info is None): hh = min(1.0, hh + (LAMP_RATE if mode == 'captured' else 0.0))
        else: hh *= 0.72
        lamp = LO + (1 - LO) * (1 - hh); tone_gain = max(0.12, 1 - hh)
        # ---- B41 spring links: angle (rad) of cuff and hem about their pivots, driven by the boot's acceleration ----
        at = acc[0] * math.cos(hdg) + acc[1] * math.sin(hdg)
        drive = max(-0.05, min(0.05, at * 0.012 + an * 0.006)) if contact else 0.0      # primary pose impulse, bounded
        for L_, k_, c_, g_ in ((cuff, 0.10, 0.36, 1.0), (hem, 0.06, 0.34, 1.3)):
            if links: L_[1] += -k_ * L_[0] - c_ * L_[1] + drive * g_; L_[0] += L_[1]
            else: L_[0] = L_[1] = 0.0
        shv += -0.45 * shake - 0.42 * shv; shake = shake + shv
        on_old = mode in ('captured', 'ring')
        rows.append(dict(f=f, film=f + F0, thx=thx, thy=RATIO * thx + PHI, rect=rect, env=e, x=float(p[0]), y=float(p[1]), vx=float(v[0]), vy=float(v[1]),
                         speed=speed, heading=hdg, width=width, press=press, contact=contact, mode=mode, foot=foot, lamp=lamp, tone_gain=tone_gain, h=hh,
                         cuff=cuff[0], hem=hem[0], shake=[float(shake[0]), float(shake[1])], acc_t=at, target=[float(x) for x in target(thx, rect)]))
        if contact:
            arc += speed
            if f in PUSHES: stroke += 1
            ink.append(dict(cell='cross', frame=f + F0, sub=0, nsub=1, x=round(float(p[0]), 2), y=round(float(p[1]), 2), width=round(width if not on_old else min(width, 40.0), 2),
                            heading=round(hdg, 4), nib_id='skate', contact=True, stroke=stroke, speed=round(speed, 3), osc=round((2 * thx) % (2 * math.pi), 5),
                            arc=round(arc, 2), on_old_track=on_old, foot=foot))
            if not on_old and f_change is None:
                track.append((float(p[0]), float(p[1]), width)); tth.append(thx)
    steep = max(crossings, key=lambda c: c['angle']) if crossings else None
    return dict(rows=rows, ink=ink, events=events, capture=capture_info, cross=steep, crossings=crossings, ring_capture=ring_cap, f_change=f_change, lifted_at=lifted_at, th_start=th_start,
                lap_rep=lap_rep, n_needle=len(needle))

if __name__ == '__main__':
    r = run()
    for e in r['events']: print({k: v for k, v in e.items() if k != 'note'})
    xs = np.array([[q['x'], q['y']] for q in r['rows'] if q['contact']]); print(xs.min(0), xs.max(0), 'A,B', A, B, 'th_start', r['th_start'])
    print('lift', r['lifted_at'], 'change', r['f_change'], 'lap_rep', r['lap_rep'])
    r2 = run(switch_first=True)
    for e in r2['events']: print('ON@1', {k: v for k, v in e.items() if k != 'note'})
