"""Card 05, cell chorus (global frames 888-1175). The parametric score: everything on screen and in the sound is computed here.
B6  Whitney Harmonic Motion : oscillator bank (rates 3 : 2 : 1), phases, event envelope, reunion frame.
S102 Order Disorder Grammar : grid cell = instance index; seeded rotation/displacement field whose amplitude rises with index;
                              the changed instance (short arc) and the pull on every instance after it.
S129 Database Cinema Runtime: versioned corpus of pose assets (cells 1-3), selection rule, seed, named screen regions, playback trace.
Pure functions of (params) -> trace. No drawing here."""
import os, sys, json, math, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'chorus'); sys.path.insert(0, CARD); sys.path.insert(0, os.path.join(CARD, 'cells', 'as-it-was', 'build'))
import stage, kit

G0 = 888; NF = 288
PARAMS = dict(
    # ---- B6: oscillator bank
    n_instances=16, rate_A=3.0, rate_B=2.0, rate_body=1.0,   # cycles of the dive per period T (group A = even index, group B = odd index)
    t0=26, T=160,                                            # frames: launch frame and period; reunion frame = t0 + T
    k0=300.0, kR=440.0, k_end=503.0,                         # source frames: let-go pose, reunion pose (cycle end), last pose (behind the disc)
    spread=0.52,                                             # cycles: intra-group phase fan, opened and closed by the envelope
    env_peak=0.60,                                           # tau at which the fan is fully open (release starts here)
    wrap_fade=0.07,                                          # cycle fraction over which an outline thins in/out at a wrap
    f0_hz=110.0,                                             # sound: partial frequency = f0 * d(phase)/d(tau)
    # ---- S102: field
    field_seed=None,                                         # set by seed search (build/02_seed_search.py), stored in score.json
    amp_power=1.0, D_max=34.0, R_max=42.0, mag_lo=0.85,      # displacement px, rotation deg at amplitude 1; draw magnitude in [mag_lo,1]
    changed=5, short_scale=0.5, pull_gain=1.5,               # instance 5 carries cell 2's arc (push scale 0.5); later: pull=min(1,gain*amp)
    field_amp=1.0,                                           # 0.0 = matched-seed zero-amplitude control
    # ---- S129: selection
    select_seed=11, bins=12,
    shots=[[0, 56, 'wide'], [56, 90, 'field'], [90, 122, 'close-crossing'], [122, 172, 'field'], [172, 252, 'close-entry'], [252, 288, 'wide']],
    splash_from=212, ring=240)
P = kit.KIT['path']; P0 = np.array(P['P0']); E = np.array(P['E'])

def sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def dsm(x): return 6 * x * (1 - x) if 0 < x < 1 else 0.0
def env(tau, p):
    if tau <= 0 or tau >= 1: return 0.0
    q = p['env_peak']; return sm(tau / q) if tau < q else 1 - sm((tau - q) / (1 - q))
def denv(tau, p):
    if tau <= 0 or tau >= 1: return 0.0
    q = p['env_peak']; return dsm(tau / q) / q if tau < q else -dsm((tau - q) / (1 - q)) / (1 - q)
def arc(k, s=1.0):
    """world position of the body centre at source frame k on the run-1 path (s=1) or with horizontal push scaled by s."""
    u = (k - 300.0) / 176.0
    return np.array([P0[0] + s * (E[0] - P0[0]) * u / P['UEND'], P0[1] + P['VY0'] * u + P['BQ'] * u * u])
def group(i): return 'A' if i % 2 == 0 else 'B'
def delta(i, p): m = i // 2; return (m - (p['n_instances'] // 2 - 1) / 2.0) / (p['n_instances'] // 2) * p['spread']
def amp(i, p): return p['field_amp'] * (i / (p['n_instances'] - 1.0)) ** p['amp_power']
def unwrapped(i, tau, p):
    n = p['rate_A'] if group(i) == 'A' else p['rate_B']
    return n * tau + delta(i, p) * env(tau, p)
def wrap(C):
    """left-continuous wrap: the cycle ends ON the reunion pose (c=1) and restarts just after it."""
    if C <= 0: return 0.0, 0
    cyc = int(math.ceil(C - 1e-9)) - 1; return C - cyc, cyc
def draws(i, cyc, p):
    """S102: the seeded draw of grid cell (instance i, launch cyc): rotation sign/size, displacement direction/size."""
    r = np.random.default_rng([int(p['field_seed']), i, cyc]); lo = p['mag_lo']
    return dict(rot=float(r.choice([-1, 1]) * r.uniform(lo, 1)), ang=float(r.uniform(0, 2 * math.pi)), mag=float(r.uniform(lo, 1)))
REGIONS = [('mast-head', 0, 2), ('upper-arc', 2, 6), ('lower-arc', 6, 10), ('rim', 10, 12)]     # by phase bin; screen boxes in corpus.json
WEIGHTS = {'mast-head': [('c1', 1.0)], 'rim': [('c1', 1.0)],
           'upper-arc': [('c1', 0.45), ('c2', 0.30), ('c3', 0.25)], 'lower-arc': [('c1', 0.50), ('c2', 0.35), ('c3', 0.15)]}
def region_of(b):
    for n, a, z in REGIONS:
        if a <= b < z: return n
def select(i, cyc, c, corpus, p):
    """S129 rule: phase bin -> named region -> source by seeded hash of (seed, instance, launch, bin) against the region's weights
    -> within the source, the asset nearest in phase. Returns (asset record, region, bin, source, hash value)."""
    b = min(p['bins'] - 1, int(c * p['bins'])); reg = region_of(b)
    h = int(hashlib.sha1(('%d|%d|%d|%d' % (p['select_seed'], i, cyc, b)).encode()).hexdigest()[:8], 16) / float(16 ** 8)
    acc = 0.0; src = 'c1'
    for s, w in WEIGHTS[reg]:
        acc += w
        if h < acc: src = s; break
    cand = [a for a in corpus['assets'] if a['source'] == src and (src == 'c1' or min(p['bins'] - 1, int(a['phase'] * p['bins'])) == b)]
    if not cand: src = 'c1'; cand = [a for a in corpus['assets'] if a['source'] == 'c1']
    a = min(cand, key=lambda a: (abs(a['phase'] - c), a['id']))
    return a, reg, b, src, round(h, 6)
def shot_of(f, p):
    for a, z, n in p['shots']:
        if a <= f < z: return n
def cam_of(name, p):
    if name == 'wide': return (1.0, 0.0, 0.0)
    if name == 'field': return (1.45, -232.0, 0.0)            # mast head, whole arc and the whole disc
    if name == 'close-entry': return (2.2, -880.0, -220.0)
    k = p['k0'] + 0.5 * (p['kR'] - p['k0']); w = arc(k); s = 2.5; return (s, round(480 - s * w[0], 2), round(430 - s * w[1], 2))
def reunion_frame(p): return p['t0'] + p['T']
def compute(p, corpus, collapse=True):
    """-> list of per-frame states (the playback trace). collapse=False keeps instances after the reunion frame (for the detuned control)."""
    Fr = reunion_frame(p); out = []
    for f in range(NF):
        tau = (f - p['t0']) / float(p['T']); e = env(tau, p); sh = shot_of(f, p)
        if f < p['t0']:
            kb = 286 + int(round(f * 13.0 / (p['t0'] - 1)))
            while kb not in kit.BY_K: kb -= 1
            bw = kit.BY_K[kb]['world']
        else: kb = min(p['k_end'], p['k0'] + p['rate_body'] * tau * (p['kR'] - p['k0'])); bw = arc(kb).tolist()
        st = dict(frame=f, global_frame=G0 + f, shot=sh, cam=list(cam_of(sh, p)), tau=round(tau, 6), env=round(e, 6),
                  body=dict(k=round(float(kb), 3), world=[round(bw[0], 3), round(bw[1], 3)], phase_unwrapped=round(max(0.0, p['rate_body'] * tau), 6)), instances=[])
        if p['t0'] <= f and (f <= Fr or not collapse):
            for i in range(p['n_instances']):
                C = unwrapped(i, tau, p); c, cyc = wrap(C); n = p['rate_A'] if group(i) == 'A' else p['rate_B']
                k = p['k0'] + c * (p['kR'] - p['k0']); a = amp(i, p); d = draws(i, cyc, p)
                pull = 0.0 if p['field_amp'] == 0 else (1.0 if i == p['changed'] else (min(1.0, p['pull_gain'] * a) if i > p['changed'] else 0.0))
                true = arc(k); short = arc(k, p['short_scale']); disp = np.array([math.cos(d['ang']), math.sin(d['ang'])]) * d['mag'] * a * p['D_max'] * e
                w = true + pull * e * (short - true) + disp; rot = d['rot'] * a * p['R_max'] * e
                k2 = k + 1.0; tan = (arc(k2) + pull * e * (arc(k2, p['short_scale']) - arc(k2))) - (true + pull * e * (short - true))
                final = C > n - 1 + 1e-9 or abs(C - n) < 1e-9; wf = p['wrap_fade']
                g = 1.0 if (cyc == 0) else sm(c / wf)
                if not (final and collapse) and c > 1 - wf: g *= sm((1 - c) / wf)
                asset, reg, b, src, h = select(i, cyc, c, corpus, p)
                rate = n + delta(i, p) * denv(tau, p)
                st['instances'].append(dict(i=i, group=group(i), C=round(C, 6), c=round(c, 6), cycle=cyc, k=round(k, 3), rate=round(rate, 6),
                    world=[round(w[0], 3), round(w[1], 3)], true=[round(true[0], 3), round(true[1], 3)], short=[round(short[0], 3), round(short[1], 3)],
                    rot=round(rot, 4), disp=[round(disp[0], 4), round(disp[1], 4)], pull=round(pull * e, 5), vel=[round(tan[0], 4), round(tan[1], 4)],
                    width=round(g, 4), asset=asset['id'], source=src, region=reg, bin=b, hash=h))
        st['rings'] = len(stage.ring_state(G0 + f)); out.append(st)
    return out
def trace_sha(tr): return hashlib.sha256(json.dumps(tr, sort_keys=True).encode()).hexdigest()
def load_corpus(): return json.load(open(os.path.join(CELL, 'corpus.json')))
def load_params():
    p = dict(PARAMS); f = os.path.join(CELL, 'score.json')
    if os.path.exists(f): p.update(json.load(open(f))['params'])
    return p
