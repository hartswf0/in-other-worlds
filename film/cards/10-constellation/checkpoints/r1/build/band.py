#!/usr/bin/env python3
"""band.py (film level, card 10, repair r1). One continuous band simulation for film 11-52 s (sim frame f = film frame - 264).
Uses the band, its springs, its natural shape and its implicit stepper UNCHANGED from cell held-ring's stage.py (copied here as
stage_c.py so the film is frozen against later edits; sha256 logged). What is new is only the operator SCHEDULE: one run in which
each of the four takes its act in turn (S195 operators on one shared state; S269 schedule), so that every act after the first
arrives in the other hands through the band and nothing else. Grips are constraints exactly as in the cell:
  PRESS hard constraint at the palm; HALT stiff stance spring; MARK soft spring after it has laid and joined the end; HAUL stance spring + pull.
A released grip is the constraint removed; a regrip takes the node where it now is and walks it home over REACH frames.
Editor's departures (amendments.md): HAUL's stance spring KH is softened 0.012 -> 0.006 so the largest body is visibly carried."""
import numpy as np, math, os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_c as S
S.KH = 0.006
NS = 984; REACH = 14; SLIDE = 16; KSLIDE = 0.05
# AUTHORED schedule, sim frames. film seconds = 11 + f/24
SCH = dict(take=(40, 70), lay=(110, 190), hold=(190, 205),
           heave=(312, 338), heave_off=(378, 408),              # C: the climber heaves and eases off again; four merely hold before and after
           halt_push=(680, 696, 716, 734),                       # D1: the policeman leans in and comes back (ramp in, hold, ramp out)
           mark_off=(760, 804),                                  # D2: the fist lets go, retakes
           haul_off=(836, 876),                                  # D3: the climber lets go, retakes
           press_tug=(904, 914, 922, 934))                       # D4: the child pulls outward and gives back
HALT_PUSH = 9.0; PRESS_TUG = 7.0
def trap(f, a, b, c, d): return S.ease(S.ramp(f, a, b)) * (1 - S.ease(S.ramp(f, c, d)))

def run(press_cb, order=None, nf=NS):
    """press_cb(f, own node position) -> (gripping, palm target): the child is read from its footage (film.py); it sees only its own node."""
    order = order or S.DEFAULT_ORDER; node = {op: S.SLOTS[s] for s, op in order.items()}; S.set_natural(node); P = S.PDES
    x = S.REST.copy(); v = np.zeros_like(x); n = S.N - S.LAY; joined = False
    re = {}                                                      # op -> (regrip frame, node position at regrip)
    prev = {op: True for op in S.OPS}; prs = {}
    log = dict(x=[], grip=[], react=[], shape=[], rms=[], centre=[], joined=[], n=[], anchor=[])
    for f in range(-80, nf):
        grip = {op: False for op in S.OPS}; fixed = {}; springs = {}; forces = {}; cd = np.full(S.N, S.C); anc = {}
        def walk(op, i, home, g):
            if g and not prev[op] and f >= 0: re[op] = (f, x[i].copy())
            if op in re:
                u = S.ease(S.ramp(f, re[op][0], re[op][0] + REACH)); return (1 - u) * re[op][1] + u * home
            return home
        # HAUL
        i = node['HAUL']; g = f >= SCH['take'][0] and not (SCH['haul_off'][0] <= f < SCH['haul_off'][1])
        if g:
            grip['HAUL'] = True; a = walk('HAUL', i, S.node_home(i), g); springs[i] = (S.KH, a); cd[i] += S.CH; anc['HAUL'] = a
            u = S.ease(S.ramp(f, *SCH['heave'])) * (1 - S.ease(S.ramp(f, *SCH['heave_off'])))
            forces[i] = (S.F0 * (S.TAKEUP * S.ease(S.ramp(f, *SCH['take'])) + (1 - S.TAKEUP) * S.ease(S.ramp(f, *SCH['hold']))) + S.DF * u) * S.pull_dir(i)
        prev['HAUL'] = g
        # HALT
        i = node['HALT']; g = True
        push = trap(f, *SCH['halt_push']) * HALT_PUSH * (-S.radial(i))
        grip['HALT'] = True; a = S.node_home(i) + P['HALT'] / S.KP + push; springs[i] = (S.KP, a); cd[i] += S.CP; anc['HALT'] = a
        prev['HALT'] = g
        # MARK: carries the end round and joins, then holds softly
        g = not (SCH['mark_off'][0] <= f < SCH['mark_off'][1])
        want = S.N - S.LAY + int(S.LAY * S.ramp(f, *SCH['lay']) + 1e-9)
        while n < min(want, S.N) and not joined:
            d = x[n - 1] - x[n - 2]; h0 = math.atan2(d[1], d[0]) + S.NAT_TH[n - 1]; left = S.N - n
            to = x[0] - x[n - 1]; need = (math.atan2(to[1], to[0]) - h0 + math.pi) % (2 * math.pi) - math.pi
            h = h0 + (2.0 * need / (left + 1) if left > 1 else need)
            x[n] = x[n - 1] + np.array([math.cos(h), math.sin(h)]) * S.NAT_L[n - 1]; v[n] = v[n - 1]; n += 1
        if n == S.N and f >= SCH['lay'][1]: joined = True
        if g:
            grip['MARK'] = True
            if joined:
                i = node['MARK']; a = walk('MARK', i, S.node_home(i), g); w = S.ease(S.ramp(f, *SCH['hold']))
                springs[i] = (S.KM, a); forces[i] = w * P['MARK']; cd[i] += S.CM; anc['MARK'] = a
        prev['MARK'] = g
        # PRESS: from the footage
        i = node['PRESS']; g, tgt = press_cb(f, x[i].copy())
        tug = trap(f, *SCH['press_tug']) * PRESS_TUG * S.radial(i)
        if g: grip['PRESS'] = True; fixed[i] = np.asarray(tgt, float) + tug; anc['PRESS'] = fixed[i]; prs['last'] = fixed[i].copy(); prs['off'] = None
        elif f >= 0 and prs.get('last') is not None:                 # the palm slides off over SLIDE frames: its hold fades (a spring going slack), then nothing
            if prs['off'] is None: prs['off'] = f
            u = S.ramp(f, prs['off'], prs['off'] + SLIDE)
            if u < 1: springs[i] = (KSLIDE * (1 - u) ** 2, prs['last'])
        act = slice(0, n); keep = lambda d: {k: val for k, val in d.items() if k < n}
        xs, Fb = S.step(x[act], v[act], joined, keep(fixed), keep(springs), keep(forces), cd[act])
        v[act] = xs - x[act]; x[act] = xs
        if f < 0: continue
        s, rm, c = S.shape(x[:n]); xl = x.copy()
        if n < S.N: xl[n:] = x[n - 1]
        log['x'].append(xl); log['grip'].append(dict(grip)); log['n'].append(n); log['joined'].append(joined)
        log['react'].append({op: ([float(Fb[node[op]][0]), float(Fb[node[op]][1])] if (grip[op] and node[op] < n) else [0.0, 0.0]) for op in S.OPS})
        log['shape'].append(s); log['rms'].append(rm); log['centre'].append([float(c[0]), float(c[1])])
        log['anchor'].append({k: [float(a[0]), float(a[1])] for k, a in anc.items()})
    log['x'] = np.array(log['x']); log['node'] = node
    log['stage_sha256'] = hashlib.sha256(open(os.path.join(HERE, 'stage_c.py'), 'rb').read()).hexdigest()
    return log
