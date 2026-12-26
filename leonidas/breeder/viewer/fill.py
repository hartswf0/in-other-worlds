"""Fill a solid shape with exactly the parts that one LEGO Bonsai Tree box (10281) has.

The shape is a set of small blocks: (x, z, n), one stud wide and one plate high. A solver (OR-Tools CP-SAT) finds which plate or brick
goes where. It never uses more parts than the box has, and it looks again until everything is one piece.
"""
import collections
import numpy as np
from ortools.sat.python import cp_model
from onebox import BOX, own, spin

RECT = {"2445": (12, 2, 1), "3832": (10, 2, 1), "3036": (8, 6, 1), "3795": (6, 2, 1), "4477": (10, 1, 1), "3460": (8, 1, 1), "3666": (6, 1, 1), "3021": (3, 2, 1), "3623": (3, 1, 1), "3023": (2, 1, 1), "15573": (2, 1, 1), "35480": (2, 1, 1), "4032a": (2, 2, 1),
        "3008": (8, 1, 3), "2456": (6, 2, 3), "30137": (4, 1, 3), "3700": (2, 1, 3), "3004": (2, 1, 3), "32064a": (2, 1, 3), "3005": (1, 1, 3), "30414": (4, 1, 3)}
ODD = ("30503", "30357", "2450", "2420", "35044", "11213")
SIDE = {"88072": [(0, -1, 0), (0, -1, 1), (0, -1, 2)], "11476": [(0, -1, -1), (0, -1, 0), (0, -1, 1)], "63868": [(1, 0, -1), (1, 0, 0), (1, 0, 1)], "60478": [(1, 0, 0)],
        "44728": [(0, -1, k) for k in range(-4, 1)]}       # small plates with something on one side. That side needs open blocks: right, back, up
TOP = ("15573", "35480")            # one stud, or open studs: only where nothing goes on top
YES = {c: 1 for c in (70, 308, 0, 71, 72, 28)}


def shapes(part):        # (turn, cells) for each way to put the part down. The part's origin is at 0, 0. In LDU
    if part in RECT:
        L, W, H = RECT[part]
        P = [(20 * i - 10 * (L - 1), 20 * j - 10 * (W - 1)) for i in range(L) for j in range(W)]
        turns = (0,) if L == W else (0, 90)
    elif part in SIDE:
        P, H, turns = [(-10, 0), (10, 0)], 1, (0, 90, 180, 270)
    else:
        P, H, turns = [(p[0], p[2]) for p, d in own(part)["studs"] if d[1] < -.9], 1, (0,) if part == "11213" else (0, 90, 180, 270)
    out = []
    for t in turns:
        R = spin(t)
        out.append((t, [tuple(np.round((R @ np.array([x, 0, z]))[[0, 2]]).astype(int)) for x, z in P], H))
    return out


def fill(want, box=None, fixed=(), seconds=50, seed=1, only=None, say=print, rounds=6, top=(), clear=(), touch=True):
    """want: {(x, z, n): weight}. fixed: {block: part number} of the parts that are there already. top: blocks where the parts with one stud may not go.
    Gives [(part, colour, x, z, n, turn)] in LDU for Build.at, and the blocks that stay empty."""
    box = collections.Counter(box if box is not None else BOX)
    want, fixed = dict(want), dict(fixed)
    m = cp_model.CpModel()
    at, sides, air = collections.defaultdict(list), [], collections.defaultdict(list)
    use, by, kinds = collections.defaultdict(list), [], collections.defaultdict(list)
    for (part, col), k in box.items():
        if k <= 0 or part not in RECT and part not in ODD and part not in SIDE or only and not only(part, col) or col not in YES and part not in TOP and part != "4032a":
            continue
        for t, P, H in shapes(part):
            a = np.array(P)
            for x, z, n in want:
                org = np.array([20 * x + 10, 20 * z + 10]) - a[0]
                C = [((p + org)[0] // 20, (p + org)[1] // 20) for p in a]
                B = [(int(i), int(j), n + h) for i, j in C for h in range(H)]
                if not all(q in want for q in B):
                    continue
                if part in SIDE:
                    R = spin(t)
                    near = [(int((org[0] + e[0]) // 20), int((org[1] + e[1]) // 20), n + dn) for a1, b1, dn in SIDE[part] for w in ((-10, 10) if b1 else (10,)) for e in [(R @ np.array([w + 20 * a1, 0, 20 * b1]))[[0, 2]].round()]]
                    if any(q in want or q in fixed or q in clear for q in near):
                        continue
                    sides.append((len(by), near))
                if part in TOP and ((x, z, n) in top or any((i, j, n + 1) in want or (i, j, n + 1) in fixed for i, j in C)):
                    continue
                v = m.NewBoolVar("")
                by.append((v, part, col, int(org[0]), int(org[1]), n, t, B, H))
                kinds[part, col].append(v)
                for q in B:
                    use[q].append(v)
                    at[q].append(len(by) - 1)
    for i, near in sides:            # two side pieces do not use the same open block
        for q in set(near):
            air[q].append(by[i][0])
    for q in air:
        m.AddAtMostOne(air[q])
    full = {}
    for q in want:
        if use[q]:
            full[q] = m.NewBoolVar("")
            m.AddExactlyOne(use[q] + [full[q].Not()])
    for key, vs in kinds.items():
        m.Add(sum(vs) <= box[key])
    for j, (v, part, col, x, z, n, t, B, H) in enumerate(by if touch else ()):         # each part holds on to something above or below
        ends = [(q[0], q[1], n - 1) for q in B[::H]] + [(q[0], q[1], n + H) for q in B[::H]]
        if not any(q in fixed for q in ends):
            m.AddBoolOr([v.Not()] + [full[q2] for q2 in ends if q2 in full])
    m.Maximize(sum(v * int(sum(10 * want[q] for q in B) - 4 + (3 if (t % 180 == 0) == (n % 2 == 0) else 0) - (4 if part == "4032a" else 0)) for v, part, col, x, z, n, t, B, H in by))
    s = cp_model.CpSolver()
    s.parameters.num_workers, s.parameters.random_seed = 4, seed
    best = None
    for r in range(rounds):
        s.parameters.max_time_in_seconds = seconds if r == 0 else max(8, seconds / 3)
        st = s.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            say("no answer", s.StatusName(st))
            break
        on = [i for i, e in enumerate(by) if s.Value(e[0])]
        who = {q: i for i in on for q in by[i][7]}
        # which parts hold each other: a stud of the one below goes into the one above
        up = {i: i for i in on + [("f", k) for k in set(fixed.values())]}
        def root(i):
            while up[i] != i:
                up[i] = up[up[i]]
                i = up[i]
            return i
        for (x, z, n), i in who.items():
            for q, low in (((x, z, n + 1), i), ((x, z, n - 1), None)):
                j = who.get(q) if low is not None else None
                if q in fixed:
                    j = ("f", fixed[q])
                if j is not None and j != i:
                    up[root(i)] = root(j)
        parts = collections.defaultdict(list)
        for i in on:
            parts[root(i)].append(i)
        for k in set(fixed.values()):
            parts[root(("f", k))].append(("f", k))
        big = max(parts, key=lambda k: len(parts[k]))
        loose = [g for k, g in parts.items() if k != big]
        gone = [q for q in want if q not in who]
        say(f"round {r}: {s.StatusName(st)} {len(on)} parts, {len(gone)} of {len(want)} blocks empty, {len(loose)} loose groups, value {s.ObjectiveValue():.0f} of {s.BestObjectiveBound():.0f}")
        if best is None or (sum(map(len, loose)), len(gone)) < best[0]:
            best = ((sum(map(len, loose)), len(gone)), on, gone)
        if not loose:
            break
        for g in loose:           # each loose group must change, or a part must come above or below it
            fs, vs = {i[1] for i in g if isinstance(i, tuple)}, [i for i in g if not isinstance(i, tuple)]
            B = {q for i in vs for q in by[i][7]} | {q for q, k in fixed.items() if k in fs}
            rim = {(x, z, n + d) for x, z, n in B for d in (-1, 1)} - B
            ways = [by[i][0].Not() for i in vs] + [by[j][0] for q in rim for j in at[q]]
            if ways:
                m.AddBoolOr(ways)
        m.ClearHints()
        for i, e in enumerate(by):
            m.AddHint(e[0], i in set(on)) 
    _, on, gone = best
    return [(by[i][1], by[i][2], by[i][3], by[i][4], by[i][5], by[i][6]) for i in on], gone
