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
LAMPMAP = json.load(open(STATE + '/lamp.json'))['mapping']
def capture_rule(theta_deg): return 'capture' if theta_deg < THETA_C else 'cross'   # same function as cells/stuck/build/render.py

# ---- B6: oscillator bank -------------------------------------------------------------------------------------
# ring (cells 1-2): x = cx + R cos(t), y = cy - R sin(t): two oscillators, ratio 1:1, 90 deg apart.
# after the blow:   x = X + A sin(th_x), y = X - B sin(th_y), th_y = RATIO*th_x + PHI, RATIO = 2, PHI = 0.
# With 1:2 the y oscillator has reversed by the time x is back at X, so the next lobe turns the other way.
# The x oscillator is rectified (|sin|) for as long as the weight stays on the same foot: one edge leans one way only.
GEO = json.load(open(CARD + '/ref/geometry.json')); K3 = GEO['frame_960']['scale'] * 3
RATIO = 2.0; PHI = 0.0
A = (GEO['mark_bbox_card_px']['x1'] + 1 - GEO['crossing_card_px'][0]) * K3            # 127 card px -> 1013 sheet px
B = GEO['mark_bbox_card_px']['h'] * K3 / 2                                             # 490.6
OMEGA0 = 0.0235                                                                        # rad/frame of th_x at rest stroke
def target(thx, rectified):
    sx = math.sin(thx)
    if rectified: sx = abs(sx)
    return Xp + np.array([A * sx, -B * math.sin(RATIO * thx + PHI)])
def tspeed(thx): return math.hypot(A * math.cos(thx), RATIO * B * math.cos(RATIO * thx + PHI))

# ---- S266: the stroke score (one list; each push drives phase advance, body pulse, pressure and sound) -------
PUSH_PERIOD = 22; PUSH0 = 4
PUSHES = [PUSH0 + k * PUSH_PERIOD for k in range(40)]          # cell-local onset frames
def env(f):                                                    # event envelope: 3-frame attack, exponential decay tau 8
    e = 0.0
    for p in PUSHES:
        d = f - p
        if d < 0: break
        e += (d / 3.0) if d < 3 else math.exp(-(d - 3) / 8.0)
    return min(e, 1.3)

# ---- B41: nib = mass on spring and damper pulled by the oscillator target ------------------------------------
WN = 0.20; ZETA = 0.70
NIB = dict(nib_id='skate', w_min=30.0, w_max=112.0, v0=20.0, omega_n=WN, zeta=ZETA, tone_f0=HO['tone_hz'] * RATIO,
           tone_dev_semitones=2.0, note='width = w_min + (w_max-w_min)*press/(1+(v/v0)^2); press = 0.22+0.50*push envelope+turn load; '
           'mass on spring-damper (omega_n, zeta per frame) pulled by the 1:2 oscillator target; tone_f0 = ring f0 x frequency ratio')
FOOT_ANGLE_DEG = 33.0       # angle between the two blades in the 1922 crossed-feet frames (measured in build/render.py, feet_angle())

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

def run(switch_first=False, switch_second=True, links=True, foot_angle=None):
    if foot_angle is None: foot_angle = FOOT_ANGLE_DEG
    ring, needle = old_tracks()
    p = np.array([HO['nib']['x'], HO['nib']['y']], float)
    hdg = -math.radians(HO['nib']['heading_deg'])                        # cell 2 stores degrees, up-right positive
    ths = np.linspace(0.05, 1.2, 2000); thx = float(ths[np.argmin([np.hypot(*(target(t, False) - p)) for t in ths])])
    th_start = thx
    v = 0.8 * OMEGA0 * tspeed(thx) * np.array([math.cos(hdg), math.sin(hdg)])     # the skate pushes off at the bank's speed along the handover heading
    rect = False; foot = 'first'; mode = 'free'; arrivals = 0; arrived = False
    track = [tuple(r) for r in needle]                 # the outgoing track: needle run-out, then this cell's own new ink
    tth = [th_start * (i + 1) / len(needle) for i in range(len(needle))]
    hh = 1 - (HO['lamp'] - 0.45) / 0.55                # adaptive instrument state carried over from cell 2
    rows = []; ink = []; events = []; u = None; contact = True; lifted_at = None; arc = 0.0; stroke = 0
    cuff = [0.0, 0.0]; hem = [0.0, 0.0]; shake = np.zeros(2); shv = np.zeros(2)
    prev_v = v.copy(); cross_info = None; capture_info = None; f_change = None; clear = True; lap_rep = []; seen_ring = False
    for f in range(NF):
        e = env(f)
        thx_prev = thx
        if mode == 'free':
            thx += OMEGA0 * (0.55 + 1.0 * e) if contact else 0.0
        else:                                           # captured: carried along the old track; the bank is locked to the track
            tr = np.array(track)[:, :2]; cum = np.concatenate([[0], np.cumsum(np.hypot(*(tr[1:] - tr[:-1]).T))])
            u += max(4.0, OMEGA0 * (0.55 + 1.0 * e) * tspeed(thx) * 0.93)
            if u >= cum[u_end]:
                u = cum[u_join] + (u - cum[u_end]); lap_rep.append(f); arrived = False; thx_prev = 0
            q = np.array([np.interp(u, cum, tr[:, 0]), np.interp(u, cum, tr[:, 1])])
            thx = float(np.interp(u, cum, tth))
        # the bank event at X (th_x passes pi): change of foot, or not (the switch)
        if not arrived and thx_prev < math.pi <= thx:
            arrived = True; arrivals += 1
            sw = switch_first if arrivals == 1 else switch_second
            events.append(dict(f=f, film=f + F0, event='score arrival at X (th_x = pi)', arrival=arrivals, switch=bool(sw), nib=[round(float(p[0]), 1), round(float(p[1]), 1)]))
            if sw:
                foot = 'second'; f_change = f; rect = False
                rot = -math.radians(foot_angle)                          # the new blade is set down across the old one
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
            ease = max(0.35, min(1.0, (f - capture_info['f']) / 6.0))
            pn = p + (q - p) * ease; v = pn - p; p = pn
        speed = float(np.hypot(*v))
        if speed > 1e-6: hdg = math.atan2(v[1], v[0])
        acc = v - prev_v; prev_v = v.copy()
        # ---- meeting an old track: the capture rule ----
        if mode == 'free' and contact and f > 40:
            tr = np.array(track[:max(2, len(track) - 30)])
            d = np.hypot(tr[:, 0] - p[0], tr[:, 1] - p[1]); j = int(np.argmin(d))
            if not clear and d[j] > 0.75 * tr[j, 2]: clear = True
            if clear and d[j] < 0.35 * tr[j, 2] and capture_info is None or (clear and capture_info is not None and f_change is not None and d[j] < 0.35 * tr[j, 2] and cross_info is None):
                j = min(max(j, 1), len(tr) - 2); ang = meet_angle(tr, j, hdg); out = capture_rule(ang)
                events.append(dict(f=f, film=f + F0, event='meets own outgoing track', at=[round(float(p[0]), 1), round(float(p[1]), 1)], meeting_angle_deg=round(ang, 2), rule=out, foot=foot))
                if out == 'capture' and capture_info is None:
                    mode = 'captured'; capture_info = dict(f=f, j=j, angle=ang, at=[float(p[0]), float(p[1])])
                    trf = np.array(track)[:, :2]; cum = np.concatenate([[0], np.cumsum(np.hypot(*(trf[1:] - trf[:-1]).T))])
                    u = cum[j]; u_join = j; u_end = len(track) - 1; arrived = False
                elif out == 'cross':
                    cross_info = dict(f=f, angle=ang, with_='own outgoing track', at=[float(p[0]), float(p[1])], foot=foot); clear = False
            dr = np.hypot(ring[:, 0] - p[0], ring[:, 1] - p[1]); jr = int(np.argmin(dr))
            if dr[jr] > 0.75 * ring[jr, 2]: seen_ring = False
            if dr[jr] < 0.35 * ring[jr, 2] and not seen_ring:
                seen_ring = True; jr = min(max(jr, 1), len(ring) - 2); ang = meet_angle(ring, jr, hdg)
                events.append(dict(f=f, film=f + F0, event='meets the pencil ring', at=[round(float(p[0]), 1), round(float(p[1]), 1)], meeting_angle_deg=round(ang, 2), rule=capture_rule(ang), foot=foot))
                if capture_rule(ang) == 'cross' and foot == 'second' and cross_info is None:
                    cross_info = dict(f=f, angle=ang, with_='pencil ring', at=[float(p[0]), float(p[1])], foot=foot)
        if cross_info and contact and foot == 'second' and f >= cross_info['f'] + 7:
            contact = False; lifted_at = f; events.append(dict(f=f, film=f + F0, event='blade lifts off', at=[round(float(p[0]), 1), round(float(p[1]), 1)]))
        # ---- nib width ----
        an = abs(-acc[0] * math.sin(hdg) + acc[1] * math.cos(hdg))
        press = min(1.0, 0.22 + 0.50 * min(e, 1.0) + 0.10 * an)
        width = NIB['w_min'] + (NIB['w_max'] - NIB['w_min']) * press / (1 + (speed / NIB['v0']) ** 2)
        # ---- lamp: cell 2's adaptive mapping, constants unchanged (state/lamp.json mapping) ----
        if mode == 'captured': hh = min(1.0, hh + LAMPMAP['rate_per_frame'])
        else: hh *= 0.72
        lamp = 0.45 + 0.55 * (1 - hh); tone_gain = max(0.12, 1 - hh)
        # ---- B41 spring links: angle (rad) of cuff and hem about their pivots, driven by the boot's acceleration ----
        at = acc[0] * math.cos(hdg) + acc[1] * math.sin(hdg)
        drive = max(-0.05, min(0.05, at * 0.012 + an * 0.006)) if contact else 0.0      # primary pose impulse, bounded
        for L_, k_, c_, g_ in ((cuff, 0.10, 0.36, 1.0), (hem, 0.06, 0.34, 1.3)):
            if links: L_[1] += -k_ * L_[0] - c_ * L_[1] + drive * g_; L_[0] += L_[1]
            else: L_[0] = L_[1] = 0.0
        shv += -0.45 * shake - 0.42 * shv; shake = shake + shv
        on_old = mode == 'captured'
        rows.append(dict(f=f, film=f + F0, thx=thx, thy=RATIO * thx + PHI, rect=rect, env=e, x=float(p[0]), y=float(p[1]), vx=float(v[0]), vy=float(v[1]),
                         speed=speed, heading=hdg, width=width, press=press, contact=contact, mode=mode, foot=foot, lamp=lamp, tone_gain=tone_gain, h=hh,
                         cuff=cuff[0], hem=hem[0], shake=[float(shake[0]), float(shake[1])], acc_t=at, target=[float(x) for x in target(thx, rect)]))
        if contact:
            arc += speed
            if f in PUSHES: stroke += 1
            ink.append(dict(cell='cross', frame=f + F0, sub=0, nsub=1, x=round(float(p[0]), 2), y=round(float(p[1]), 2), width=round(width if not on_old else min(width, 56.0), 2),
                            heading=round(hdg, 4), nib_id='skate', contact=True, stroke=stroke, speed=round(speed, 3), osc=round((2 * thx) % (2 * math.pi), 5),
                            arc=round(arc, 2), on_old_track=on_old, foot=foot))
            if not on_old and f_change is None:
                track.append((float(p[0]), float(p[1]), width)); tth.append(thx)
    return dict(rows=rows, ink=ink, events=events, capture=capture_info, cross=cross_info, f_change=f_change, lifted_at=lifted_at, th_start=th_start,
                lap_rep=lap_rep, n_needle=len(needle))

if __name__ == '__main__':
    r = run()
    for e in r['events']: print({k: v for k, v in e.items() if k != 'note'})
    xs = np.array([[q['x'], q['y']] for q in r['rows'] if q['contact']]); print(xs.min(0), xs.max(0), 'A,B', A, B, 'th_start', r['th_start'])
    print('lift', r['lifted_at'], 'change', r['f_change'], 'lap_rep', r['lap_rep'])
    r2 = run(switch_first=True)
    for e in r2['events']: print('ON@1', {k: v for k, v in e.items() if k != 'note'})
