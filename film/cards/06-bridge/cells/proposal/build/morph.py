"""B7 in-between field and pacing; S022 rival rules. Importable; `python3 morph.py` writes build/morph.json (every drawn frame). REPAIR r1."""
import numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geom; from geom import N, stage, key, band, T
M = 132
KEY_AT = [0, 43, 111, 131]                             # drawn frame at which each of the four B7 key contours is reached
# pacing: the outline moves only while the pencil moves it. (start, end, u from, u to, landmark the pencil tip rides, what the stroke does)
STROKES = [(4, 20, 0.0, 0.5, 'peak_left', 'drag the gable end left: the roof line lengthens'),
           (26, 43, 0.5, 1.0, 'peak_left', 'drag it on, over the rim of the ochre disc onto the paper'),
           (46, 64, 1.0, 1.34, 'peak_left', 'drag the gable end out across the gap'),
           (70, 88, 1.34, 1.68, 'eave_right', 'push the far wall, with chimney and door, off the ochre disc to its rim'),
           (93, 111, 1.68, 2.0, 'eave_left', 'drag the leading corner to within 9.5 px of the green flat; gable, chimney and door sink'),
           (112, 123, 2.0, 2.7, 'eave_left', 'set the leading end on the two corners of the green flat'),
           (124, 131, 2.7, 3.0, None, 'pencil lifted: the two edges belly down (accelerating)')]
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def pace(m):
    u = 0.0
    for a, b, u0, u1, lm, what in STROKES:
        if m >= b: u = u1
        elif m > a:
            x = (m - a) / (b - a); u = u0 + (u1 - u0) * (x * x if lm is None else sm(x)); break
        else: break
    return u
def tip_landmark(m):
    """which named vertex the pencil tip rides at drawn frame m (it changes only on a cut); None once the pencil has lifted."""
    return 'peak_left' if m < 70 else 'eave_right' if m < 92 else 'eave_left' if m < 124 else None
x0, xr = geom.XL0, geom.XR0; t0, b0 = geom.TOP0, geom.BOT0
# the four B7 key contours
K0 = geom.from_landmarks(T)                                                     # house: the trace itself
K1 = key(x0 - 35.0, xr, t0 - 0.8, t0 - 0.8, b0 + 0.5, b0 + 0.5)                 # opened house: gable end dragged out over the rim
K2 = key(165.0, 226.0, 123.5, 119.5, 167.5, 168.0, g=0.2, c=0.5, d=0.5)         # long closed outline, far end 9.5 px short of the flat
K3 = geom.on_curves(stage.SLACK_TOP, stage.SLACK_BOT)                           # slack span, closed by the two banks
KEYS = [K0, K1, K2, K3]
# hand-authored intervention contours (B7 "intervention frame"): each replaces what the plain four-key field gives at that position
INTERVENTIONS = {0.5: key(x0 - 14.0, xr, t0 - 0.3, t0 - 0.3, b0 + 0.2, b0 + 0.2),
                 1.34: key(178.0, xr, 135.0, 135.0, 160.0, 160.0),                          # long house across the gap, every part whole
                 1.68: key(178.0, 226.0, 129.0, 127.0, 163.5, 164.0, g=0.7),                 # far wall brought to the rim; chimney and door whole
                 2.45: key(158.5, 226.0, 122.47, 119.5, 168.53, 168.0, g=0.0, c=0.0, d=0.0), 2.7: band(0.0)}                                            # straight band; docked and taut before it is let go
INTERVENTION_FRAMES = {u: [m for m in range(M) if abs(pace(m) - u) < 1e-9] for u in INTERVENTIONS}
def field(u, use_interventions=True):
    ks = {0.0: K0, 1.0: K1, 2.0: K2, 3.0: K3}
    if use_interventions: ks.update(INTERVENTIONS)
    us = sorted(ks); u = min(max(u, 0.0), 3.0)
    for a, b in zip(us[:-1], us[1:]):
        if u <= b: t = (u - a) / (b - a); return ks[a] + (ks[b] - ks[a]) * t
def frame(m, use_interventions=True): return field(pace(m), use_interventions)
def settle(j):
    t = j / 24.0; sag = 9.0 + (1.9 * np.exp(-t / 0.32) * np.sin(2 * np.pi * t / 0.62) if j < 30 else 0.0)
    return geom.on_curves(stage._sag(stage.A_TOP, stage.B_TOP, sag), stage._sag(stage.A_BOT, stage.B_BOT, sag)), sag
def cap_ink(m): return float(1 - sm((m - 116) / 14.0))
def resample_arclen(P, n=N):
    Q = np.vstack([P, P[:1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; u = np.linspace(0, s[-1], n, endpoint=False)
    return np.c_[np.interp(u, s, Q[:, 0]), np.interp(u, s, Q[:, 1])]
def rule_arclen(t):  return resample_arclen(K0) * (1 - t) + resample_arclen(K3) * t
def rule_landmark(t): return K0 * (1 - t) + K3 * t
def rule_intrinsic(t, anchor=geom.IDX['base_right']):
    def lt(P):
        e = np.roll(P, -1, axis=0) - P; l = np.hypot(e[:, 0], e[:, 1]); th = np.arctan2(e[:, 1], e[:, 0])
        d = np.diff(th); d = (d + np.pi) % (2 * np.pi) - np.pi; return l, th[0], d
    l0, a0, d0 = lt(K0); l1, a1, d1 = lt(K3); da = (a1 - a0 + np.pi) % (2 * np.pi) - np.pi
    l = l0 * (1 - t) + l1 * t; th = np.r_[a0 + da * t, a0 + da * t + np.cumsum(d0 * (1 - t) + d1 * t)]
    e = np.c_[l * np.cos(th), l * np.sin(th)]; err = e.sum(0); e -= err[None, :] * (l / l.sum())[:, None]
    P = np.r_[[[0, 0]], np.cumsum(e, axis=0)[:-1]]
    return P - P[anchor] + (K0[anchor] * (1 - t) + K3[anchor] * t)
def rule_film(t): return field(3 * t)
def rule_fourkey(t): return field(3 * t, False)
RULES = [('R1 arc-length map, linear', rule_arclen), ('R2 landmark map, linear', rule_landmark), ('R3 landmark map, intrinsic (lengths+angles)', rule_intrinsic),
         ('R4a landmark map, four keys, no hand-set contours', rule_fourkey), ('R4 landmark map, four keys + five hand-set contours (film)', rule_film)]
def _dist_to_poly(P, K):
    A = K; B = np.roll(K, -1, axis=0); d = B - A; L2 = (d ** 2).sum(1) + 1e-12; out = []
    for p in P:
        t = np.clip(((p - A) * d).sum(1) / L2, 0, 1); c = A + d * t[:, None]; out.append(np.hypot(*(c - p).T).min())
    return np.array(out)
def report(fn, n=101):
    ts = np.linspace(0, 1, n); P = [fn(t) for t in ts]
    return dict(samples=n, self_intersecting_samples=int(sum(geom.seg_intersections(p) > 0 for p in P)), max_crossings=int(max(geom.seg_intersections(p) for p in P)),
                min_clearance_world_px=round(min(geom.min_clearance(p) for p in P), 3),
                end0_max_dev=round(float(np.abs(_dist_to_poly(P[0], K0)).max()), 4), end1_max_dev=round(float(np.abs(_dist_to_poly(P[-1], K3)).max()), 4),
                x_extent=[round(float(min(p[:, 0].min() for p in P)), 1), round(float(max(p[:, 0].max() for p in P)), 1)],
                y_extent=[round(float(min(p[:, 1].min() for p in P)), 1), round(float(max(p[:, 1].max() for p in P)), 1)])
if __name__ == '__main__':
    fr = []
    for m in range(M):
        P = frame(m); Q = frame(m, False)
        fr.append(dict(m=m, u=round(pace(m), 4), tip_on=tip_landmark(m), crossings=geom.seg_intersections(P), clearance=round(geom.min_clearance(P), 3), cap_ink=round(cap_ink(m), 3),
                       plain_field_crossings=geom.seg_intersections(Q), plain_field_clearance=round(geom.min_clearance(Q), 3), pts=np.round(P, 2).tolist()))
    out = dict(N=N, M=M, key_at=KEY_AT, strokes=STROKES, landmarks=geom.IDX, house_trace_levelled_src_px=geom.HOUSE_SRC, world_per_src=geom.KS,
               intervention_frames={str(k): v for k, v in INTERVENTION_FRAMES.items()},
               summary=dict(frames_with_crossings=[f['m'] for f in fr if f['crossings']], min_clearance=min(f['clearance'] for f in fr),
                            plain_field_frames_with_crossings=[f['m'] for f in fr if f['plain_field_crossings']], plain_field_min_clearance=min(f['plain_field_clearance'] for f in fr)),
               frames=fr)
    json.dump(out, open(os.path.join(HERE, 'morph.json'), 'w'))
    print(out['summary'], out['intervention_frames'])
