"""S064 Sonnet Possibility Engine + S065 Reasoned Recombination Lab + Bolas 14 Pose2Pose, run on the measured cut-outs.
Writes ../engine.json (everything the renderer uses) and ../proof.json (counts, tables, rejected candidates, decoded path)."""
from common import *
import itertools, random, hashlib
import stage
CUT = json.load(open(os.path.join(SRC, 'cut.json')))['frames']
S = 2.3                                    # stage px per source px (same as the run-1 kit)
# ---------------------------------------------------------------- lines (S064 atomic state: line ID, slot)
SLOTS = ['approach', 'takeoff', 'flight', 'entry']
LINES = {'A': [(12, 20), (21, 29), (30, 39), (41, 45)], 'B': [(79, 86), (87, 98), (99, 104), (105, 107)], 'C': [(147, 153), (154, 160), (161, 165), (166, 169)]}
SLOT_BASIS = "hand-labelled from the contact strips: approach = feet travelling to the plank end / standing; takeoff = from the plant to the last frame with feet near the plank; flight = clear of the plank until the axis passes 45 deg head-down; entry = from there to the last frame before the hands touch water. Frames A40, A46, B78, B108, C146, C170-171 are left out because the matte caught fence, post or water."
F = {}
for b in 'ABC':
    ks = [k for k in range(BOYS[b][0], BOYS[b][1] + 1) if '%s_%03d' % (b, k) in CUT]
    P = np.array([CUT['%s_%03d' % (b, k)]['centroid_scene'] for k in ks])
    Ls = np.array([CUT['%s_%03d' % (b, k)]['length'] for k in ks])
    for i, k in enumerate(ks):
        i0, i1 = max(0, i - 3), min(len(ks), i + 4)
        v = [np.polyfit(ks[i0:i1], P[i0:i1, d], 1)[0] for d in (0, 1)]   # centroid velocity: line fit over +-3 frames, source px per source frame, pan-compensated
        c = CUT['%s_%03d' % (b, k)]; F[(b, k)] = dict(c, length_raw=c['length'], length=round(float(np.median(Ls[max(0, i - 2):i + 3])), 2), vel=[round(float(v[0]), 3), round(float(v[1]), 3)])
def line_id(b, s): return 'L-%s%d' % (b, s + 1)
def frames(b, s): return [(b, k) for k in range(LINES[b][s][0], LINES[b][s][1] + 1) if (b, k) in F]
LINE = {line_id(b, s): dict(id=line_id(b, s), boy=b, slot=SLOTS[s], src_frames=[k for _, k in frames(b, s)]) for b in 'ABC' for s in range(4)}
# ---------------------------------------------------------------- slot compatibility = pose distance at the join
LBAR = float(np.mean([f['length'] for f in F.values()]))
NORM = dict(angle_deg=30.0, length_frac=0.30, vel_px=3.0); THRESH = 1.0
def adiff(a, b): d = abs(a - b) % 180.0; return min(d, 180.0 - d)
def join_dist(fa, fb):
    da = adiff(fa['angle'], fb['angle']) / NORM['angle_deg']; dl = abs(fa['length'] - fb['length']) / (NORM['length_frac'] * LBAR)
    dv = math.hypot(fa['vel'][0] - fb['vel'][0], fa['vel'][1] - fb['vel'][1]) / NORM['vel_px']
    return math.sqrt(da * da + dl * dl + dv * dv), dict(angle_deg=round(adiff(fa['angle'], fb['angle']), 2), length_px=round(abs(fa['length'] - fb['length']), 2), vel_px=round(dv * NORM['vel_px'], 2))
JOIN = {}
for s in range(3):
    for p in 'ABC':
        for q in 'ABC':
            d, parts = join_dist(F[frames(p, s)[-1]], F[frames(q, s + 1)[0]])
            JOIN[(line_id(p, s), line_id(q, s + 1))] = dict(a=line_id(p, s), b=line_id(q, s + 1), a_frame=frames(p, s)[-1][1], b_frame=frames(q, s + 1)[0][1], dist=round(d, 4), parts=parts, valid=bool(d < THRESH), native=p == q)
# ---------------------------------------------------------------- the composed arc of a combination (integrated measured velocities)
def seq(combo): return [fr for s, b in enumerate(combo) for fr in frames(b, s)]
GRAV = float(np.median([np.polyfit(range(len(frames(b, 2) + frames(b, 3))), [F[fr]['centroid_scene'][1] for fr in frames(b, 2) + frames(b, 3)], 2)[0] * 2 for b in 'ABC']))
def arc(combo):
    """centroid path in source px, origin = centroid at the last takeoff frame. Returns (sequence, positions, entry_dx, entry_frames_after)."""
    sq = seq(combo); v = np.array([F[fr]['vel'] for fr in sq]); pos = np.zeros((len(sq), 2))
    for i in range(1, len(sq)): pos[i] = pos[i - 1] + 0.5 * (v[i - 1] + v[i])
    i0 = len(frames(combo[0], 0)) + len(frames(combo[1], 1)) - 1; pos -= pos[i0]
    return sq, pos, v, i0
def entry_of(combo, drop):
    """ballistic continuation after the last entry frame down to the water level (drop px below the take-off centroid): where does it come down?"""
    sq, pos, v, i0 = arc(combo); p = pos[-1].copy(); vel = v[-1].copy(); n = 0
    while p[1] < drop and n < 200: vel[1] += GRAV; p += vel; n += 1
    if n and vel[1] > 0: p[0] -= vel[0] * (p[1] - drop) / vel[1]
    return float(p[0]), n
ALL = list(itertools.product('ABC', repeat=4)); assert len(ALL) == 81
PURE = [(b,) * 4 for b in 'ABC']
# the plank is placed from the three dives AS FILMED (unmixed), before any recombination: drop = median fall to their last entry frame + half a body
DROP = float(np.median([arc(c)[1][-1][1] for c in PURE])) + 0.5 * LBAR
REACH = float(np.median([entry_of(c, DROP)[0] for c in PURE]))
TIP = [round(stage.DISC_C[0] - S * REACH, 1), round(stage.DISC_C[1] - S * DROP, 1)]     # world position of the centroid at the last take-off frame
DISC_TOL = 0.8 * stage.DISC_R
# ---------------------------------------------------------------- run-1 trace = the recorded action
sys.path.insert(0, os.path.join(CARD, 'cells', 'as-it-was', 'build'))
TR = json.load(open(os.path.join(CARD, 'cells', 'as-it-was', 'trace.json')))['entries']
TRH = hashlib.sha256(open(os.path.join(CARD, 'cells', 'as-it-was', 'trace.json'), 'rb').read()).hexdigest()
REC = [t for t in TR if t['event'] in ('stands', 'leaves', 'turns', 'enters')]
RLMAX = max(t['length_src'] for t in REC)
def feat(angle, ln, lmax): a = math.radians(2 * angle); return np.array([math.cos(a), math.sin(a), 1.5 * ln / lmax])
BL = {b: max(F[(bb, k)]['length'] for (bb, k) in F if bb == b) for b in 'ABC'}
def bfeat(fr): return feat(F[fr]['angle'], F[fr]['length'], BL[fr[0]])
RFEAT = np.array([feat(t.get('angle_stage', t['angle_src']), t['length_src'], RLMAX) for t in REC])
RFLIGHT = np.array([feat(t.get('angle_stage', t['angle_src']), t['length_src'], RLMAX) for t in REC if t['event'] == 'turns'])
def unlike_run1(b):       # C3: mean over the flight line's frames of the distance to the NEAREST run-1 flight pose (0 = this flight is in run 1 already)
    return float(np.mean([np.min(np.linalg.norm(RFLIGHT - bfeat(fr), axis=1)) for fr in frames(b, 2)]))
# ---------------------------------------------------------------- S064: count
def joins_of(c): return [JOIN[(line_id(c[s], s), line_id(c[s + 1], s + 1))] for s in range(3)]
COMBO = {}
for c in ALL:
    js = joins_of(c); ex, n = entry_of(c, DROP)
    COMBO[''.join(c)] = dict(id=''.join(c), lines=[line_id(c[s], s) for s in range(4)], joins=[j['dist'] for j in js], valid=all(j['valid'] for j in js), max_join=max(j['dist'] for j in js),
        boys=len(set(c)), unlike_run1=round(unlike_run1(c[2]), 4), entry_x_world=round(TIP[0] + S * ex, 1), miss_px=round(abs(TIP[0] + S * ex - stage.DISC_C[0]), 1), in_disc=bool(abs(TIP[0] + S * ex - stage.DISC_C[0]) <= DISC_TOL))
VALID = sorted(k for k, c in COMBO.items() if c['valid'])
# distinguishable arcs: two valid combinations are told apart if, resampled to 32 points over take-off end -> last frame, their centroid paths differ by
# more than JND_PX mean (stage px) or their body axes by more than JND_DEG mean. Complete-linkage grouping.
JND_PX, JND_DEG = 12.0, 15.0
def arc_sig(k):
    sq, pos, v, i0 = arc(tuple(k)); u = np.linspace(i0, len(sq) - 1, 32); idx = np.arange(len(sq))
    return np.stack([np.interp(u, idx, pos[:, 0]) * S, np.interp(u, idx, pos[:, 1]) * S], 1), [F[sq[int(round(x))]]['angle'] for x in u]
SIG = {k: arc_sig(k) for k in VALID}
def same(a, b):
    (pa, aa), (pb, ab) = SIG[a], SIG[b]
    return float(np.mean(np.linalg.norm(pa - pb, axis=1))) <= JND_PX and float(np.mean([adiff(x, y) for x, y in zip(aa, ab)])) <= JND_DEG
groups = []
for k in VALID:
    for g in groups:
        if all(same(k, m) for m in g): g.append(k); break
    else: groups.append([k])
# ---------------------------------------------------------------- S065: reasoned policy vs seeded random valid draws
CRITERIA = ["C1 every join under the threshold %.2f (hard)" % THRESH, "C2 ends in the disc: entry x within %.1f px of the disc centre (hard)" % DISC_TOL,
            "C3 three different boys (more boys is better)", "C4 flight most unlike run 1 (larger mean distance to the nearest run-1 flight pose is better)", "C5 tie-break: smaller worst join distance"]
def score(k): c = COMBO[k]; return (int(c['valid']), int(c['in_disc']), c['boys'], c['unlike_run1'], -c['max_join'])
RANK = sorted(COMBO, key=score, reverse=True); PICK = RANK[0]
def reason(k):
    c = COMBO[k]
    if not c['valid']:
        bad = [j for j in joins_of(tuple(k)) if not j['valid']]; return 'fails C1: join %s>%s distance %.2f >= %.2f' % (bad[0]['a'], bad[0]['b'], bad[0]['dist'], THRESH)
    if not c['in_disc']: return 'fails C2: comes down %.0f px from the disc centre (limit %.0f)' % (c['miss_px'], DISC_TOL)
    p = COMBO[PICK]
    if c['boys'] < p['boys']: return 'loses on C3: %d boys against %d' % (c['boys'], p['boys'])
    if c['unlike_run1'] < p['unlike_run1']: return 'loses on C4: flight unlikeness %.3f against %.3f' % (c['unlike_run1'], p['unlike_run1'])
    return 'loses on C5: worst join %.2f against %.2f' % (c['max_join'], p['max_join'])
SEEDS = [11, 23, 37, 41, 59, 73, 97, 101]
DRAWS = []
for sd in SEEDS:
    k = random.Random(sd).choice(VALID); c = COMBO[k]
    DRAWS.append(dict(seed=sd, combo=k, lines=c['lines'], C1_valid=c['valid'], C2_in_disc=c['in_disc'], miss_px=c['miss_px'], C3_boys=c['boys'], C4_unlike_run1=c['unlike_run1'], C5_worst_join=c['max_join'], rank_of_81=RANK.index(k) + 1))
pc = COMBO[PICK]
# ---------------------------------------------------------------- B14 Pose2Pose: bank <= 12, Viterbi
USED = [fr for b in 'ABC' for s in range(4) for fr in frames(b, s)]
X = np.array([bfeat(fr) for fr in USED]); KB = 12
rng = np.random.RandomState(5); med = [int(rng.randint(len(USED)))]
while len(med) < KB: med.append(int(np.argmax(np.min(np.linalg.norm(X[:, None] - X[med][None], axis=2), axis=1))))      # farthest-point start (keeps rare poses)
for it in range(20):                                                                                                     # k-medoids
    lab = np.argmin(np.linalg.norm(X[:, None] - X[med][None], axis=2), axis=1); new = []
    for j in range(KB):
        mem = np.nonzero(lab == j)[0]
        new.append(int(mem[np.argmin(np.linalg.norm(X[mem][:, None] - X[mem][None], axis=2).sum(1))]) if len(mem) else med[j])
    if new == med: break
    med = new
def slot_of(fr): return next(s for s in range(4) if fr in frames(fr[0], s))
BANK = sorted([dict(frame=USED[m], boy=USED[m][0], src_frame=USED[m][1], slot=slot_of(USED[m]), members=int((lab == j).sum())) for j, m in enumerate(med)], key=lambda d: (d['slot'], d['boy'], d['src_frame']))
BX = np.array([bfeat(d['frame']) for d in BANK])
# recorded action at the screen rate cell 1 used (1.2754 source frames per screen frame from frame 300), plus the 14 'stands' entries
tk = REC; E = np.linalg.norm(RFEAT[:, None] - BX[None], axis=2)                    # emission: pose distance (T x K)
LAM = 0.6; BACK = 5.0                                                              # transition penalty: LAM per change of drawing, BACK extra for going back a slot
def tcost(i, j): return 0.0 if i == j else LAM + (BACK if BANK[j]['slot'] < BANK[i]['slot'] else 0.0)
T = len(tk); D = np.full((T, KB), 1e9); bp = np.zeros((T, KB), int); D[0] = E[0]
for t in range(1, T):
    for j in range(KB):
        cs = [D[t - 1, i] + tcost(i, j) for i in range(KB)]; bp[t, j] = int(np.argmin(cs)); D[t, j] = min(cs) + E[t, j]
path = [int(np.argmin(D[-1]))]
for t in range(T - 1, 0, -1): path.append(int(bp[t, path[-1]]))
path = path[::-1]; base = [int(np.argmin(E[t])) for t in range(T)]
def flick(p): return int(sum(1 for a, b in zip(p, p[1:]) if a != b))
def backs(p): return int(sum(1 for a, b in zip(p, p[1:]) if BANK[b]['slot'] < BANK[a]['slot']))
def pose_cost(p): return float(sum(E[t, s] for t, s in enumerate(p)))
dwell = [sum(1 for s in path if BANK[s]['slot'] == q) for q in range(4)]
runs = []
for t, s in enumerate(path):
    if runs and runs[-1]['bank'] == s: runs[-1]['to'] = tk[t]['id']; runs[-1]['n'] += 1
    else: runs.append(dict(bank=s, boy=BANK[s]['boy'], src_frame=BANK[s]['src_frame'], slot=SLOTS[BANK[s]['slot']], run1_event=tk[t]['event'], run1_orientation=tk[t].get('orientation'), **{'from': tk[t]['id']}, to=tk[t]['id'], n=1))
# timing of the composed dive: take-off, flight and entry get screen time in proportion to the Viterbi dwell in bank poses of that slot;
# total air+take-off time = the pick's own source duration re-timed to 24 fps and stretched 1.6x so that it can be read (stated, handmade choice)
psq = seq(tuple(PICK)); nsl = [len(frames(PICK[s], s)) for s in range(4)]
tot = int(round(sum(nsl[1:]) * 24 / 29.97 * 1.6)); dw = np.array(dwell[1:], float)
if dw.sum() == 0: dw = np.array(nsl[1:], float)
dw = np.maximum(dw, 0.12 * dw.sum()); alloc = [max(len_ // 2, int(round(tot * x / dw.sum()))) for x, len_ in zip(dw, nsl[1:])]
TIMING = dict(approach_frames=nsl[0] * 2, takeoff_frames=alloc[0], flight_frames=alloc[1], entry_frames=alloc[2], viterbi_dwell_by_slot=dict(zip(SLOTS, dwell)),
              rule="approach on twos at its own length (the high dive has no run-up: Viterbi dwell there is not used); take-off/flight/entry screen frames proportional to the Viterbi dwell in bank poses of that slot, floor 12 per cent")
# ---------------------------------------------------------------- the balk: an invalid join that shares the pick's beginning
cands = [k for k in COMBO if k[0] == PICK[0] and k[1] == PICK[0] and not JOIN[(line_id(k[1], 1), line_id(k[2], 2))]['valid']]
if not cands: cands = [k for k in COMBO if k[0] == PICK[0] and not JOIN[(line_id(k[1], 1), line_id(k[2], 2))]['valid']]
BALK = None
if cands:
    k = max(cands, key=lambda k: JOIN[(line_id(k[1], 1), line_id(k[2], 2))]['dist']); j = JOIN[(line_id(k[1], 1), line_id(k[2], 2))]
    BALK = dict(approach=line_id(k[0], 0), takeoff=line_id(k[1], 1), refused_flight=line_id(k[2], 2), join=j)
out = dict(S=S, tip=TIP, drop_src=round(DROP, 2), reach_src=round(REACH, 2), grav=round(GRAV, 4), lines=LINE, pick=PICK, pick_lines=pc['lines'], balk=BALK, timing=TIMING,
           frames={'%s_%03d' % fr: F[fr] for fr in F}, arcs={k: dict(seq=['%s_%03d' % fr for fr in arc(tuple(k))[0]], pos=arc(tuple(k))[1].round(3).tolist(), i0=arc(tuple(k))[3]) for k in set([PICK] + ([BALK['approach'][2] + BALK['takeoff'][2] + BALK['refused_flight'][2] + BALK['refused_flight'][2]] if BALK else []) + [''.join(c) for c in PURE])},
           entry={k: COMBO[k]['entry_x_world'] for k in COMBO}, run1_trace_sha256=TRH)
json.dump(out, open(os.path.join(CELL, 'engine.json'), 'w'), indent=0)
proof = dict(
  S064=dict(slots=SLOTS, slot_basis=SLOT_BASIS, lines=list(LINE.values()), join_metric="sqrt((d_axis_angle/%g deg)^2 + (d_length/(%g x mean length %.1f px))^2 + (|d_centroid_velocity|/%g px per frame)^2), between the last frame of one line and the first of the next; axis angle is modulo 180 (head and feet are not told apart)" % (NORM['angle_deg'], NORM['length_frac'], LBAR, NORM['vel_px']),
            threshold=THRESH, joins=list(JOIN.values()), total_combinations=len(ALL), valid_count=len(VALID), valid=VALID, shown=PICK, shown_lines=pc['lines'], shown_in_valid_set=PICK in VALID,
            shown_join_distances=pc['joins'], distinguishable=dict(rule="mean centroid-path difference <= %g stage px AND mean axis difference <= %g deg over 32 samples from take-off end to last frame => not told apart; complete linkage" % (JND_PX, JND_DEG), groups=groups, count=len(groups)),
            combos=list(COMBO.values())),
  S065=dict(criteria=CRITERIA, order="lexicographic C1, C2, C3, C4, C5", plank_rule="tip placed from the three unmixed dives only: reach %.1f src px, drop %.1f src px; tip world %s" % (REACH, DROP, TIP),
            pick=dict(combo=PICK, lines=pc['lines'], C1_valid=pc['valid'], C2_in_disc=pc['in_disc'], miss_px=pc['miss_px'], C3_boys=pc['boys'], C4_unlike_run1=pc['unlike_run1'], C5_worst_join=pc['max_join'], rank_of_81=1),
            random_valid_draws=DRAWS, sampler="random.Random(seed).choice(sorted valid set): uniform over the %d valid combinations" % len(VALID),
            pick_beats_draw_on=[dict(seed=d['seed'], combo=d['combo'], C2=('equal' if d['C2_in_disc'] == pc['in_disc'] else 'pick'), C3=('equal' if d['C3_boys'] == pc['boys'] else 'pick' if d['C3_boys'] < pc['boys'] else 'draw'),
                                    C4=('equal' if d['C4_unlike_run1'] == pc['unlike_run1'] else 'pick' if d['C4_unlike_run1'] < pc['unlike_run1'] else 'draw'), C5=('equal' if d['C5_worst_join'] == pc['max_join'] else 'pick' if d['C5_worst_join'] > pc['max_join'] else 'draw')) for d in DRAWS],
            rejected=[dict(combo=k, lines=COMBO[k]['lines'], reason=reason(k)) for k in RANK[1:]]),
  B14=dict(recorded_action="cells/as-it-was/trace.json, %d entries (stands, leaves, turns, enters), sha256 %s" % (T, TRH), pose_feature="(cos 2a, sin 2a, 1.5 x length / performer's longest length), a = body axis angle on the stage",
           pose_distance="Euclidean distance between pose features", transition_penalty=dict(per_change=LAM, extra_for_going_back_a_slot=BACK), bank_size=len(BANK),
           bank=[dict(i=i, id='%s_%03d' % d['frame'], boy=d['boy'], src_frame=d['src_frame'], slot=SLOTS[d['slot']], members=d['members']) for i, d in enumerate(BANK)],
           clustering="k-medoids on the %d used boy frames, farthest-point start (numpy RandomState 5), medoids are real frames" % len(USED),
           viterbi=dict(path=path, flickers=flick(path), backward_slot_steps=backs(path), pose_cost=round(pose_cost(path), 3), total_cost=round(float(D[-1].min()), 3)),
           nearest_baseline=dict(path=base, flickers=flick(base), backward_slot_steps=backs(base), pose_cost=round(pose_cost(base), 3)), path_runs=runs, timing=TIMING,
           agreement_with_pick=[dict(slot=SLOTS[q], pick_boy=PICK[q], viterbi_boys=sorted(set(BANK[s]['boy'] for s in path if BANK[s]['slot'] == q))) for q in range(4)]))
json.dump(proof, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
print('joins'); [print(' ', j['a'], j['b'], j['dist'], j['parts'], j['valid']) for j in JOIN.values()]
print('valid', len(VALID), VALID); print('groups', len(groups), groups); print('tip', TIP, 'drop', DROP, 'reach', REACH, 'g', GRAV)
print('pick', PICK, pc); print('pure', [(k, COMBO[k]['entry_x_world'], COMBO[k]['in_disc']) for k in ('AAAA', 'BBBB', 'CCCC')])
print('in disc valid', [k for k in VALID if COMBO[k]['in_disc']]); print('draws', [(d['seed'], d['combo'], d['rank_of_81']) for d in DRAWS])
print('unlike', {b: round(unlike_run1(b), 3) for b in 'ABC'}); print('bank', [(d['boy'], d['src_frame'], SLOTS[d['slot']]) for d in BANK])
print('viterbi', path, flick(path), 'base', base, flick(base), backs(base)); print('dwell', dwell, TIMING); print('balk', BALK)
