#!/usr/bin/env python3
"""The performance: the rig draws the ring open-loop. Deterministic, frame-stepped, checkpointable.
State is a plain dict so a checkpoint is a JSON file with a hash (S216)."""
import math, json, copy, hashlib
import rig
from rig import ik, fk, inside, tip_offset, smoother, wrist

# stage contract: sheet 2880; card view = frame_960 x3. Left loop of the card's figure:
X = (1437.0, 1140.0)                     # meeting point = crossing (479,380) frame px x3 = where the stroke starts
RX, RY = 490.5, 486.0                    # left loop half-extents: x 152..479 frame px -> 456..1437 sheet; y 221..545 -> 663..1635
C = (X[0] - RX, X[1])
PENCIL = dict(nib_id='pencil', w_min=30.0, w_max=100.0, v0=22.0, omega_n=16.0 / 24, zeta=1.0,
              tone_f0=220.0, tone_dev_semitones=2.0, strain_limit=90.0,
              note='width = w_min + (w_max-w_min)*press/(1+(v/v0)^2), v in sheet px/frame; critically damped spring between target and nib, omega_n per frame; pencil parameters, set before the first run and not changed after the miss was seen')
NSUB = 4; LIFT_H = 120.0; LIFT_FRAMES = 12; S_LIM = PENCIL['strain_limit']

def ring(th):
    return (C[0] + RX * math.cos(th), C[1] - RY * math.sin(th))

PSIS = [math.radians(d) for d in (-50, -37.5, -25, -12.5, 0, 12.5, 25, 37.5, 50)]

def plan_plant(N0, th, cover=None, psi_now=0.0):
    """choose the next plant (heel position and root turn) that lets the point run furthest along the coming arc."""
    best = None
    n = 7
    for psi in PSIS:
        for i in range(n):
            a1 = rig.A1_LO + (rig.A1_HI - rig.A1_LO) * (0.08 + 0.84 * i / (n - 1))
            for j in range(n):
                rel = rig.REL_LO + (rig.REL_HI - rig.REL_LO) * (0.08 + 0.84 * j / (n - 1))
                off = tip_offset(a1, rel, psi); P1 = (N0[0] - off[0], N0[1] - off[1])
                if cover is not None:
                    if not (inside(P1, cover, 1.0, psi) and inside(P1, N0, 1.0, psi)): continue
                    sc = -(abs(a1 - math.pi) + abs(rel - rig.REL_REST) + abs(psi - psi_now))
                else:
                    sc = 0; r0 = ring(th); ph = 0.0
                    while ph < 2.2 and th + ph < 2 * math.pi + 0.25:
                        ph += 0.03; r = ring(th + ph)
                        if not inside(P1, (N0[0] + r[0] - r0[0], N0[1] + r[1] - r0[1]), 1.0, psi): break
                        sc += 1
                    sc -= 0.01 * abs(psi - psi_now)
                if best is None or sc > best[0]: best = (sc, P1, psi)
    return (best[1], best[2]) if best else (None, psi_now)

def new_state(omega):
    P, psi = plan_plant(X, 0.0)
    return dict(f=0, clip='dot', ct=0, P=list(P), P0=list(P), P1=list(P), T=list(X), N=list(X), V=[0.0, 0.0], theta=0.0,
                z=LIFT_H, w=PENCIL['w_max'], stroke=0, arc=0.0, i=0, settle=0, finishing=False, N0=list(X),
                omega=omega, branch='artifact', after_lift='draw', miss=None, events=[], head=-math.pi / 2,
                mix_from=None, mix_n=0, mix_k=0, out_tip=[X[0], X[1] - LIFT_H], out_v=[0.0, 0.0], out_P=list(P), prev_tip=[X[0], X[1] - LIFT_H],
                fx=None, start_P=None, gone=False, lj=None, psi=psi, psi0=psi, psi1=psi)

def width(v, press):
    return min(PENCIL['w_max'] * 1.1, PENCIL['w_min'] + (PENCIL['w_max'] - PENCIL['w_min']) * press / (1 + (v / PENCIL['v0']) ** 2))

def goto(s, clip):
    key = s['clip'] + '>' + clip
    s['events'].append(dict(frame=s['f'] + 1, transition=key, mix=rig.SKELETON['transitions'].get(key, 0)))
    s['mix_from'] = s['clip']; s['mix_n'] = rig.SKELETON['transitions'].get(key, 0); s['mix_k'] = 0
    s['clip'] = clip; s['ct'] = -1

def step(s, samples):
    """advance one film frame; append ink samples; return the pose record for this frame."""
    f = s['f']; clip = s['clip']; ct = s['ct']; contact = False; press = 1.0
    tipimg = None; ground = list(s['N'])
    om = PENCIL['omega_n']
    def emit(k, v, press):
        w = width(v, press); s['w'] = 0.5 * s['w'] + 0.5 * w
        samples.append(dict(i=s['i'], cell='round', frame=f, sub=k, nsub=NSUB, x=round(s['N'][0], 2), y=round(s['N'][1], 2),
                            width=round(s['w'], 2), heading=round(s['head'], 4), nib_id='pencil', contact=True,
                            stroke=s['stroke'], speed=round(v, 3), osc=round(s['theta'], 5), arc=round(s['arc'], 2), branch=s['branch']))
        s['i'] += 1; s['arc'] += v / NSUB
    if clip == 'dot':
        if ct < 8:
            s['z'] = LIFT_H * (1 - smoother((ct + 1) / 8.0))
        else:
            s['z'] = 0.0; contact = True
            for k in range(NSUB): emit(k, 0.0, 1.25)
        if ct == 17: s['T'] = list(X); s['N'] = list(X); s['V'] = [0.0, 0.0]; goto(s, 'draw')
    elif clip == 'draw':
        contact = True; s['z'] = 0.0
        for k in range(NSUB):
            if not s['settle'] and not s['finishing']:
                ramp = smoother(min(1.0, (ct + (k + 1.0) / NSUB) / 5.0))      # ease-in after each pen-down (authored in the draw clip)
                th0 = s['theta']; th1 = min(2 * math.pi, th0 + ramp * s['omega'] / NSUB)
                r0, r1 = ring(th0), ring(th1)
                s['T'][0] += r1[0] - r0[0]; s['T'][1] += r1[1] - r0[1]; s['theta'] = th1
                if th1 >= 2 * math.pi: s['finishing'] = True
            _, _, Tc, _ = ik(s['P'], s['T'], s['psi'])
            if not s['settle'] and math.hypot(s['T'][0] - Tc[0], s['T'][1] - Tc[1]) > S_LIM: s['settle'] = 1
            dt = 1.0 / NSUB
            ax = om * om * (Tc[0] - s['N'][0]) - 2 * om * s['V'][0]; ay = om * om * (Tc[1] - s['N'][1]) - 2 * om * s['V'][1]
            s['V'][0] += ax * dt; s['V'][1] += ay * dt
            nx, ny = s['N'][0] + s['V'][0] * dt, s['N'][1] + s['V'][1] * dt
            _, _, Np, cl = ik(s['P'], (nx, ny), s['psi'])
            if cl: s['V'] = [(Np[0] - s['N'][0]) / dt, (Np[1] - s['N'][1]) / dt]
            s['N'] = [Np[0], Np[1]]
            v = math.hypot(*s['V'])
            if v > 0.3: s['head'] = math.atan2(s['V'][1], s['V'][0])
            emit(k, v, 1.0)
        v = math.hypot(*s['V'])
        if s['settle']: s['settle'] += 1
        if (s['settle'] or s['finishing']) and (v < 2.5 or s['settle'] > 5):
            if s['settle'] and not s['finishing'] or (s['finishing'] and s['settle'] and False):
                s['N0'] = list(s['N']); s['P0'] = list(s['P']); P1, psi1 = plan_plant(s['N'], s['theta'], None, s['psi']); s['P1'] = list(P1); s['psi0'] = s['psi']; s['psi1'] = psi1
                s['after_lift'] = 'draw'; s['settle'] = 0; goto(s, 'lift_replant')
            else:
                s['settle'] = 0
                s['miss'] = [s['N'][0] - X[0], s['N'][1] - X[1]]; s['N0'] = list(s['N']); goto(s, 'hesitate')
    elif clip == 'lift_replant':
        # re-pose in joint space (root turn, hand, pencil) and let the heel glide, so the point stays over the end of the line
        if ct == 0 or 'lj' not in s or s['lj'] is None:
            a0, r0, _, _ = ik(s['P0'], s['N0'], s['psi0']); a1_, r1, _, _ = ik(s['P1'], s['N0'], s['psi1'])
            s['lj'] = [a0 - s['psi0'], r0, a1_ - s['psi1'], r1]
        u = (ct + 1) / float(LIFT_FRAMES); k = smoother(u)
        s['psi'] = s['psi0'] + (s['psi1'] - s['psi0']) * k
        loc = s['lj'][0] + (s['lj'][2] - s['lj'][0]) * k; rl = s['lj'][1] + (s['lj'][3] - s['lj'][1]) * k
        s['z'] = LIFT_H * math.sin(math.pi * u) ** 4; ground = list(s['N0'])
        off = tip_offset(loc, rl, s['psi'])
        s['P'] = [ground[0] - off[0], ground[1] - s['z'] - off[1]]
        if ct == LIFT_FRAMES - 1:
            s['P'] = list(s['P1']); s['psi'] = s['psi1']; s['T'] = list(s['N0']); s['N'] = list(s['N0']); s['V'] = [0.0, 0.0]; s['stroke'] += 1; s['z'] = 0.0
            s['lj'] = None; goto(s, s['after_lift'])
    elif clip == 'hesitate':
        u = (ct + 1) / 16.0; q = math.sin(math.pi * u) ** 2
        lean = [0.3 * (X[0] - s['N0'][0]), 0.3 * (X[1] - s['N0'][1])]
        s['z'] = 45.0 * q; ground = [s['N0'][0] + lean[0] * q, s['N0'][1] + lean[1] * q]
        if ct == 15:
            s['N'] = list(s['N0']); s['T'] = list(s['N0']); s['V'] = [0.0, 0.0]; s['stroke'] += 1; s['z'] = 0.0; ground = list(s['N0'])
            if inside(s['P'], X, 1.0, s['psi']): goto(s, 'drag')
            else:
                P1, psi1 = plan_plant(s['N0'], s['theta'], X, s['psi']); s['psi0'] = s['psi']; s['psi1'] = psi1
                s['events'].append(dict(frame=f, note='X outside the planted reach at the end: one more re-plant before the drag', found=P1 is not None))
                s['P0'] = list(s['P']); s['P1'] = list(P1 if P1 else s['P']); s['after_lift'] = 'drag'; goto(s, 'lift_replant')
    elif clip == 'drag':
        contact = True; press = 1.25; s['z'] = 0.0
        for k in range(NSUB):
            u = smoother(min(1.0, (ct + (k + 1) / NSUB) / 12.0))
            s['T'] = [s['N0'][0] + (X[0] - s['N0'][0]) * u, s['N0'][1] + (X[1] - s['N0'][1]) * u]
            _, _, Tc, _ = ik(s['P'], s['T'], s['psi']); dt = 1.0 / NSUB
            ax = om * om * (Tc[0] - s['N'][0]) - 2 * om * s['V'][0]; ay = om * om * (Tc[1] - s['N'][1]) - 2 * om * s['V'][1]
            s['V'][0] += ax * dt; s['V'][1] += ay * dt
            _, _, Np, cl = ik(s['P'], (s['N'][0] + s['V'][0] * dt, s['N'][1] + s['V'][1] * dt), s['psi'])
            if cl: s['V'] = [(Np[0] - s['N'][0]) / dt, (Np[1] - s['N'][1]) / dt]
            s['N'] = [Np[0], Np[1]]; v = math.hypot(*s['V'])
            if v > 0.3: s['head'] = math.atan2(s['V'][1], s['V'][0])
            emit(k, v, press)
        if (ct >= 11 and math.hypot(s['N'][0] - X[0], s['N'][1] - X[1]) < 1.0 and math.hypot(*s['V']) < 0.5) or ct >= 26:
            s['closed_frame'] = f; s['residual'] = math.hypot(s['N'][0] - X[0], s['N'][1] - X[1]); goto(s, 'hold')
    elif clip == 'draw_fixed':          # S216 control branch: forced through X, no lag, no reach limit
        contact = True; s['z'] = 0.0; fx = s['fx']
        for k in range(NSUB):
            th = min(2 * math.pi, s['theta'] + s['omega'] / NSUB); s['theta'] = th
            r = ring(th); r0 = ring(fx['th0']); e = ring(2 * math.pi)
            corr = [X[0] - (fx['N0'][0] + e[0] - r0[0]), X[1] - (fx['N0'][1] + e[1] - r0[1])]
            g = (th - fx['th0']) / (2 * math.pi - fx['th0'])
            new = [fx['N0'][0] + r[0] - r0[0] + corr[0] * g, fx['N0'][1] + r[1] - r0[1] + corr[1] * g]
            s['V'] = [(new[0] - s['N'][0]) * NSUB, (new[1] - s['N'][1]) * NSUB]; s['N'] = new
            s['P'] = [new[0] - fx['off'][0], new[1] - fx['off'][1]]
            v = math.hypot(*s['V'])
            if v > 0.3: s['head'] = math.atan2(s['V'][1], s['V'][0])
            emit(k, v, 1.0)
            if th >= 2 * math.pi: break
        if s['theta'] >= 2 * math.pi:
            s['closed_frame'] = f; s['residual'] = math.hypot(s['N'][0] - X[0], s['N'][1] - X[1]); s['miss'] = [0.0, 0.0]; goto(s, 'hold')
    elif clip == 'hold':
        s['z'] = 0.0
        if ct == 4: s['start_P'] = list(s['P']); s['cut_frame'] = f + 1; goto(s, 'withdraw')
    elif clip == 'withdraw':
        u = (ct + 1) / 18.0; k = smoother(u); up = LIFT_H * smoother(min(1.0, u * 2))
        s['P'] = [s['start_P'][0] + 900.0 * k, s['start_P'][1] - 160.0 * k - up]
        ground = [s['N'][0] + 900.0 * k, s['N'][1] - 160.0 * k - up]; s['z'] = 0.0
        if ct == 17: s['gone'] = True; s['gone_frame'] = f + 1; goto(s, 'gone')
    elif clip == 'gone':
        pass
    if clip in ('dot', 'draw', 'drag', 'hold', 'draw_fixed'): ground = list(s['N'])
    tip_t = [ground[0], ground[1] - s['z']]
    # ---- animation mixing: blend the outgoing clip's extrapolated pose into the incoming one
    Pm = list(s['P'])
    if s['mix_n'] > 0 and s['mix_k'] < s['mix_n'] and clip == s['clip'] and clip != 'gone':
        # incoming contact clips are gated (weight 1 at once): the ink must lie exactly under the point
        if clip not in ('draw', 'drag', 'draw_fixed'):
            s['mix_k'] += 1; j = s['mix_k']; w = smoother(j / (s['mix_n'] + 1.0))
            s['out_tip'] = [s['out_tip'][0] + s['out_v'][0] * 0.5 ** j, s['out_tip'][1] + s['out_v'][1] * 0.5 ** j]
            tip_t = [(1 - w) * s['out_tip'][0] + w * tip_t[0], (1 - w) * s['out_tip'][1] + w * tip_t[1]]
            Pm = [(1 - w) * s['out_P'][0] + w * Pm[0], (1 - w) * s['out_P'][1] + w * Pm[1]]
        else: s['mix_k'] = s['mix_n']
    a1, rel, tip, cl = ik(Pm, tip_t, s['psi'])
    if cl and not contact and clip != 'hold':     # hand in the air: the heel is free, so the whole hand gives way and the point stays on its target
        Pm = [Pm[0] + tip_t[0] - tip[0], Pm[1] + tip_t[1] - tip[1]]
        a1, rel, tip, cl = ik(Pm, tip_t, s['psi'])
    W, G, T2, a2 = fk(Pm, a1, rel, s['psi'])
    rec = dict(f=f, clip=clip, P=[round(Pm[0], 3), round(Pm[1], 3)], W=[W[0], W[1]], G=[G[0], G[1]], tip=[tip[0], tip[1]],
               target=tip_t, a1=a1, a2=a2, rel=rel, z=s['z'], contact=contact, ground=ground, theta=s['theta'], clamped=bool(cl), gone=clip == 'gone', psi=s['psi'])
    if s['clip'] != clip:      # a transition was requested this frame: freeze the outgoing pose for the mix
        s['out_v'] = [tip[0] - s['prev_tip'][0], tip[1] - s['prev_tip'][1]]; s['out_tip'] = [tip[0], tip[1]]; s['out_P'] = list(Pm)
    s['prev_tip'] = [tip[0], tip[1]]
    s['f'] += 1; s['ct'] += 1
    return rec

def checkpoint_hash(s, samples):
    blob = json.dumps(dict(state=s, samples=samples), sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()

def run(omega, frames=264):
    s = new_state(omega); samples = []; poses = []
    for _ in range(frames): poses.append(step(s, samples))
    return s, samples, poses
