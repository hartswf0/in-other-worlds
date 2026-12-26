#!/usr/bin/env python3
"""What is in one LEGO Bonsai Tree box (set 10281), how to place a part, and how to check a build made from it.

The check works for a part at any angle. It uses the real LDraw geometry and answers four questions:
  held      does a stud, or an axle in an axle hole, hold every part to the rest?
  order     does the part go on something that is there already, or on another part of the same step?
  room      do two parts want the same place? Does a stud push against a closed wall?
  box       is the part in the box, in that colour and number?
It does not know how strong a joint is, or whether a model stands. `tips` tells if the weight is over the feet.

Part counts: the parts table for 10281 that the user of this page supplied, 92 lots, 878 pieces. LEGO changed 12 parts
in the feet of the pot during the run of the set. Those 12 are left out here, so a build works with either box.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import steps as st  # noqa: E402
from build_data import Library, DEFAULT_LIB  # noqa: E402

BOX_TEXT = {
    0: "32828:2 99207:1 3021:2 2445:4 60478:4 15068:24 87079:12",
    2: "32607:33 26047:10 24866:10 35480:20",
    3: "99781:1",
    4: "32062:4",
    5: "32606:40",
    10: "2417:10 4032a:3",
    15: "2423:40 3023:1 6141:8 27263:4 61485:1",
    28: "3036:2 11213:1 98138:50",
    29: "33320:100",
    70: "88292:2 30099:2 98313:9 44728:7 41682:2 3004:2 3008:6 2456:2 87087:1 30137:4 30414:4 65473:4 13564:1 33320:1 2429:5 2430:5 27965:2 98397:10 99563:7 30413:6 3023:16 3666:1 4477:4 2420:2 3832:6 15573:28 88072:9 11476:7 99206:1 30166:2 35044:2 30357:4 15068:6 3660a:4 3700:12 63864:4 6636:30 2450:2 41770:1 41769:1 30503:4",
    71: "3005:4 30414:10 3623:4 99206:2",
    72: "4477:4 87609:6 37352:1 11214:6",
    78: "98138:50",
    84: "92280:4 98138:50",
    308: "43892:2 3023:7 3460:14 3795:2 63868:6 4032a:15 60477:4 11477:8 93606:1 32064a:3 66956:2",
    330: "98138:50",
}
BOX = {(p.split(":")[0], c): int(p.split(":")[1]) for c, t in BOX_TEXT.items() for p in t.split()}
LIB = Library(DEFAULT_LIB)
_own = {}


def own(part):       # the part in its own frame: size, studs, and what the box around it is without studs
    if part not in _own:
        q = st.prepare(LIB, [st.parse_line(f"1 0 0 0 0 1 0 0 0 1 0 0 0 1 {part}.dat", 0)], {})[0]
        _own[part] = {"lo": q["lo"], "hi": q["hi"], "desc": q["desc"], "studs": [(np.array(p), -np.array(a)) for p, a in q["studs"]]}
    return _own[part]


# ---- shapes that a plain box does not describe. All in the part's own frame, y down, in LDU
R45 = np.array([[.70711, .70711, 0], [.70711, -.70711, 0], [0, 0, 1]])     # from the file of 65473: its second end
E2 = np.array([21.0883, -50.9117, 0])
def _ROUND(y):       # a round 1 x 1 part, as four thin boxes. The seventh number is a turn about the middle
    return [(-9.3, y, -3.9, 9.3, 8, 3.9, a) for a in (0, 45, 90, 135)]


SOLID = {
    "98397": [(-10, -19, -4, 10, -8, 4), (-30, -20, -4, -10, -11, 24), (10, -20, -4, 30, -11, 24)],
    "30099": [(-10, 0, -10, 10, 48, 10), (10, 24, -10, 20, 72, 10), (20, 42, -10, 30, 72, 10), (30, 57, -10, 50, 96, 10), (50, 72, -10, 70, 96, 10), (70, 88, -10, 90, 96, 10)],
    "30414": [(-40, 0, -10, 40, 24, 10)], "87087": [(-10, 0, -10, 10, 24, 10)],
    "87609": [(-60, 0, -10, 60, 8, 10), (-60, 8, -10, 60, 16, 30)], "99206": [(-20, 0, -10, 20, 8, 10), (-20, 8, -10, 20, 16, 30)],
    "44728": [(-20, 0, -14, 20, 8, 10), (-20, 8, -14, 20, 40, -10)], "99207": [(-20, 0, -14, 20, 8, 10), (-20, -32, -14, 20, 0, -10)],
    "2423": [(-5, 3, -66, 5, 8, 8), (-25, 3, -46, 25, 8, -14)], "2417": [(-46, 3, -28, 46, 8, 46), (-26, 3, -66, 26, 8, -28)],
    "32607": _ROUND(3) + [(9, -3, -4, 26, 3, 4), (9, -3, -4, 26, 3, 4, 45), (9, -3, -4, 26, 3, 4, 90)], "24866": _ROUND(0), "98138": _ROUND(0), "6141": _ROUND(0), "26047": [(-10, 0, -10, 10, 8, 10), (-8, 0, -26, 8, 8, -10)],
    "60477": [(-10, 0, -10, 10, 24, 10), (-10, 7, -30, 10, 24, -10), (-10, 13, -50, 10, 24, -30), (-10, 20, -70, 10, 24, -50)],
    "93606": [(-20, 2, 20, 20, 8, 40), (-20, 2, 10, 20, 16, 20), (-20, 7, 0, 20, 16, 10), (-20, 7, -15, 20, 24, 0), (-20, 18, -40, 20, 24, -15)],
    "11477": [(-10, -10, -20, 10, 0, -10), (-10, -13, -10, 10, 0, 0), (-10, -16, 0, 10, -8, 20)], "15068": [(-20, -10, -20, 20, 0, -10), (-20, -13, -10, 20, 0, 0), (-20, -16, 0, 20, -8, 20)],
    "66956": [(-10, -10, -20, 10, 0, -10), (-10, -13, -10, 10, 0, 0), (-20, -16, 0, 20, -8, 20)],
    "3660a": [(-20, 0, -30, 20, 8, 10), (-20, 8, -10, 20, 24, 10), (-20, 8, -20, 20, 14, -10)],
    "88292": [(-10, 0, -10, 10, 48, 10), (-10, 0, 10, 10, 8, 50)], "33320": [(-9.7, -14, -9.7, 9.7, 0, 9.7), (-6, -21, -17, 6, -12, -4)], "32606": [(-11, -16, -11, 11, -8, 11)],
    "2450": [(-30, 0, -30, -10, 8, 30), (-10, 0, -10, 10, 8, 30), (10, 0, 10, 30, 8, 30)],
    "88072": [(-20, 0, -10, 20, 8, 10), (-4, -16, -24, 4, 8, -10)], "11476": [(-20, 0, -10, 20, 8, 10), (-6, -5, -24, 6, 9, -10)],
    "63868": [(-20, 0, -10, 20, 8, 10), (20, -5, -6, 34, 9, 6)], "60478": [(-20, 0, -10, 20, 8, 10), (20, 0, -10, 36, 8, 10)],
    "65473": [(-19, -24, -19, 19, 0, 19)], "43892": [(-6, -6, 0, 6, 60, 8)], "27263": [(-10, 0, -4, 30, 8, 10), (-4, 0, -10, 30, 8, 10), (-10, 0, 10, 10, 8, 30)], "11213": [(-60, 0, -20, 60, 8, 20), (-40, 0, -40, 40, 8, 40), (-20, 0, -60, 20, 8, 60)], "32062": [], "98397": [], "13564": [], "30413": [(-40, 0, 6, 40, 24, 10), (-40, 20, -10, 40, 24, 10)],
}
POINTS = {"30099": [(40, 0), (60, 0), (80, 0)], "27263": [(0, 0), (20, 0), (0, 20)], "11213": [(x, z) for x in range(-50, 51, 20) for z in range(-50, 51, 20) if abs(x) + abs(z) < 90], "2423": [(0, 0), (0, -60)], "2417": [(0, 0), (40, 0), (-40, 0), (40, 40), (-40, 40), (0, -60)], "33320": [(0, 0)], "32606": [(0, 0)]}      # where a leaf or a frog can take a stud
FLAT = {"44728": (8, -20, 20, -10, 10), "99207": (8, -20, 20, -10, 10), "3660a": (24, -20, 20, -10, 10), "88072": (8, -20, 20, -10, 10), "11476": (8, -20, 20, -10, 10),
        "63868": (8, -20, 20, -10, 10), "60478": (8, -20, 20, -10, 10), "87609": (16, -60, 60, -10, 30), "99206": (16, -20, 20, -10, 30), "26047": (8, -10, 10, -10, 10),
        "30414": (24, -40, 40, -10, 10), "87087": (24, -10, 10, -10, 10), "24866": (8, -10, 10, -10, 10), "32607": (8, -10, 10, -10, 10)}
# a clip takes a bar: where the clip is, along what the bar lies, and to which side the clip is open
CLIP = {"11476": ((0, 2, -20), (1, 0, 0), (0, 0, -1)), "63868": ((30, 2, 0), (0, 0, 1), (1, 0, 0))}
BAR = {"98397": ((0, 0, 0), (1, 0, 0), (0, -1, 0))}      # the middle of the forked twig. Its neck must come out of the open side
# These are hollow below: a part of the underside starts one plate (or two) higher. Where a stud may stand: x, foot, z
LEVELS = {"11477": [(0, 0, -10), (0, -8, 10)], "15068": [(-10, 0, -10), (10, 0, -10), (-10, -8, 10), (10, -8, 10)], "66956": [(-10, 0, -10), (10, 0, -10), (-10, -8, 10), (10, -8, 10)],
          "93606": [(x, y, z) for x in (-10, 10) for y, z in ((24, -30), (24, -10), (16, 10), (8, 30))], "88292": [(0, 48, 0)]}
AS_STUDS = {"30357", "30503", "2450", "2420", "35044", "41769", "41770"}      # these take a stud only under their own studs
HOLE = {"4032a": [((0, 4, 0), (0, 1, 0), 4)], "11213": [((0, 4, 0), (0, 1, 0), 4)], "65473": [((0, -12, 0), (0, 1, 0), 12), (tuple(E2 + R45 @ np.array([0, -12, 0])), tuple(R45 @ np.array([0, 1., 0])), 12)]}
NONE = {"43892", "13564", "98397", "32062", "98313", "27965"}
OPEN = {"2423", "2417", "24866", "32607", "35480", "32828"}      # an open stud. The pin of a flower (32606) goes in
CENTRE = {"15573", "4032a"}       # these also take one stud in the middle


def sockets(part):
    o = own(part)
    if part in NONE:
        return None
    if part in POINTS:
        return (0.0 if part in ("33320", "32606") else 96.0 if part == "30099" else 8.0), "pts", POINTS[part]
    if part in AS_STUDS:
        return 8.0, "pts", [(p[0], p[2]) for p, _ in o["studs"]]
    if part in FLAT:
        f = FLAT[part]
        return float(f[0]), "rect", f[1:]
    if part == "60477":
        return 24.0, "rect", (-10, 10, -70, 10)
    return float(o["hi"][1]), "rect", (o["lo"][0], o["hi"][0], o["lo"][2], o["hi"][2])


def takes(part, p):     # does this part hold a stud whose foot is at p, pointing up, in the part's own frame?
    if part in LEVELS:
        return any(abs(p[0] - x) < 1 and abs(p[1] - y) < .6 and abs(p[2] - z) < 1 for x, y, z in LEVELS[part])
    s = sockets(part)
    if s is None or abs(p[1] - s[0]) > .6:
        return part == "65473" and False
    if s[1] == "pts":
        return any(abs(p[0] - x) < 1 and abs(p[2] - z) < 1 for x, z in s[2])
    x0, x1, z0, z1 = [round(v / 10) * 10 for v in s[2]]
    if not (x0 + 5 < p[0] < x1 - 5 and z0 + 5 < p[2] < z1 - 5):
        return False
    a, b = (p[0] - x0) % 20, (p[2] - z0) % 20
    on = lambda v, w: min(abs(v - w), 20 - abs(v - w)) < 1
    if on(a, 10) and on(b, 10):
        return True
    return (part in CENTRE and abs(p[0]) < 1 and abs(p[2]) < 1) or (on(a, 0) and on(b, 0) and x1 - x0 >= 40 and z1 - z0 >= 40)


def boxes(q):     # the solid of one placed part, as boxes at any angle: centre, axes, half sizes
    part = q["id"]
    if part in AS_STUDS:
        bs = [((p[0] - 10, 0, p[2] - 10, p[0] + 10, 8, p[2] + 10), np.eye(3), np.zeros(3)) for p, _ in own(part)["studs"]]
    elif part in SOLID:
        bs = [(b[:6], spin(b[6]) if len(b) > 6 else np.eye(3), np.zeros(3)) for b in SOLID[part]]
        if part == "65473":
            bs.append(((-19, -24, -19, 19, 0, 19), R45, E2))
    else:
        o = own(part)
        lo = np.array(o["lo"])
        if any(d[1] < -.9 and abs(p[1]) < .1 for p, d in o["studs"]):
            lo[1] = max(lo[1], 0)
        bs = [((*lo, *o["hi"]), np.eye(3), np.zeros(3))]
    out = []
    for b, R, T in bs:
        lo, hi = np.array(b[:3], float), np.array(b[3:], float)
        W = q["R"] @ R
        out.append((q["R"] @ (R @ ((lo + hi) / 2) + T) + q["T"], W, (hi - lo) / 2))
    return out


def apart(A, B, slack):      # how deep two boxes go into each other, 0 if they do not (separating axes)
    (ca, Ra, ha), (cb, Rb, hb) = A, B
    d, C = Ra.T @ (cb - ca), Ra.T @ Rb
    aC, best = np.abs(C) + 1e-9, 1e9
    for i in range(3):
        best = min(best, ha[i] + aC[i] @ hb - abs(d[i]))
    for j in range(3):
        best = min(best, hb[j] + aC[:, j] @ ha - abs(d @ C[:, j]))
    if best <= slack:
        return 0
    for i in range(3):
        for j in range(3):
            i1, i2, j1, j2 = (i + 1) % 3, (i + 2) % 3, (j + 1) % 3, (j + 2) % 3
            n = np.sqrt(max(0, 1 - C[i, j] ** 2))
            if n < .03:                  # nearly parallel edges: rounded numbers would make a false gap here
                continue
            r = ha[i1] * aC[i2, j] + ha[i2] * aC[i1, j] + hb[j1] * aC[i, j2] + hb[j2] * aC[i, j1]
            best = min(best, (r - abs(d[i2] * C[i1, j] - d[i1] * C[i2, j])) / n)
    return best if best > slack else 0


def check(build, box=True):
    """build = [(key, say, [part lines])]. Gives (parts, what is wrong, need per step)."""
    ps, at, bad = [], [], []
    for s, (key, _, ls) in enumerate(build):
        for l in ls:
            t = l.split()
            ps.append({"id": t[14][:-4], "col": int(t[1]), "T": np.array([float(v) for v in t[2:5]]), "R": np.array([float(v) for v in t[5:14]]).reshape(3, 3), "key": key})
            at.append(s)
    n = len(ps)
    adj = {i: set() for i in range(n)}
    who = lambda i: f"{i}:{ps[i]['key']}:{ps[i]['id']}@{[round(float(v)) for v in ps[i]['T']]}"
    for p in ps:
        p["studs"] = [(p["R"] @ a + p["T"], p["R"] @ d) for a, d in own(p["id"])["studs"]]
        p["solid"] = boxes(p)
        r = [np.abs(R) @ h for _, R, h in p["solid"]] or [np.array([4, 4, 4])]
        c = [c for c, _, _ in p["solid"]] or [p["T"]]
        p["lo"], p["hi"] = np.min([a - b for a, b in zip(c, r)], 0), np.max([a + b for a, b in zip(c, r)], 0)
    near = lambda a, b, s: np.all(a["lo"] - s <= b["hi"]) and np.all(b["lo"] - s <= a["hi"])
    links, clicks, clash = 0, set(), []
    for i in range(n):
        for j in range(n):
            if i == j or not near(ps[i], ps[j], 24 if "65473" in (ps[i]["id"], ps[j]["id"]) else 12):
                continue
            A, B = ps[i], ps[j]
            for s, d in A["studs"]:
                p, u = B["R"].T @ (s - B["T"]), B["R"].T @ d
                ok = u[1] < -.99 and takes(B["id"], p) and (B["id"] != "32606" or A["id"] in OPEN)
                if B["id"] == "65473" and not ok:                    # the elbow takes four studs at each end
                    for R, T in ((np.eye(3), np.zeros(3)), (R45, E2)):
                        q, v = R.T @ (p - T), R.T @ u
                        ok |= bool(v[1] < -.99 and abs(q[1]) < .8 and abs(abs(q[0]) - 10) < 1 and abs(abs(q[2]) - 10) < 1)
                if ok:
                    adj[i].add(j)
                    adj[j].add(i)
                    links += 1
                    continue
                tip = s + d * 2.5                                       # a stud that nothing takes must have room
                for c, R, h in B["solid"]:
                    if np.all(np.abs(R.T @ (tip - c)) < h - 1.2):
                        bad.append(f"stud pushes: {who(i)} into {who(j)}")
                        break
            if A["id"] in BAR and B["id"] in CLIP:
                (p0, pa, pn), (c0, ca, co) = BAR[A["id"]], CLIP[B["id"]]
                w = lambda P, v: P["R"] @ np.array(v, float)
                if np.linalg.norm(w(A, p0) + A["T"] - w(B, c0) - B["T"]) < .6 and abs(w(A, pa) @ w(B, ca)) > .99 and w(A, pn) @ w(B, co) > .85:
                    adj[i].add(j)
                    adj[j].add(i)
            if A["id"] == "32062":
                ax, c = A["R"] @ np.array([1., 0, 0]), A["T"]
                for hp, hd, hh in HOLE.get(B["id"], []):
                    e = B["R"] @ np.array(hp, float) + B["T"] - c
                    al = float(e @ ax)
                    if abs(abs(float((B["R"] @ np.array(hd, float)) @ ax)) - 1) < .01 and np.linalg.norm(e - al * ax) < 1 and abs(al) < 20 + hh - 3:
                        adj[i].add(j)
                        adj[j].add(i)
            if A["id"] == "11213" and B["id"] == "61485" and A["R"][:, 1] @ B["R"][:, 1] > .999 and np.linalg.norm(A["T"] + A["R"] @ np.array([0, 8., 0]) - B["T"]) < .6:
                adj[i].add(j)                                               # the box's turntable: the round plate clicks into the base and turns
                adj[j].add(i)
                clicks.add((min(i, j), max(i, j)))
            if i < j:
                deep = max((apart(a, b, .8) for a in A["solid"] for b in B["solid"]), default=0)
                if deep:
                    clash.append((i, j, deep))
    bad += [f"same place: {who(i)} {who(j)} {deep:.1f}" for i, j, deep in clash if (i, j) not in clicks]   # the collar sits in the hollow base
    for i, p in enumerate(ps):
        p["on"] = adj[i]                                                    # the parts that hold it, or that it holds
    k = 0
    for s, (_, _, ls) in enumerate(build):
        todo, on = set(range(k, k + len(ls))), set(range(k)) or {k}
        while True:
            new = {i for i in todo if adj[i] & on}
            if not new:
                break
            on |= new
            todo -= new
        bad += [f"not held: {who(i)}" for i in todo if not (s == 0 and i == 0)] if s else []
        k += len(ls)
    seen, go = {0}, [0]
    while go:
        for j in adj[go.pop()] - seen:
            seen.add(j)
            go.append(j)
    bad += [f"loose: {who(i)}" for i in range(n) if i not in seen]
    if box:
        bad += over(ps)
    need = [sorted({at[j] for i in range(n) if at[i] == s for j in adj[i] if at[j] < s}) for s in range(len(build))]
    return ps, bad, need, links


def over(ps):
    used = {}
    for p in ps:
        used[(p["id"], p["col"])] = used.get((p["id"], p["col"]), 0) + 1
    return [f"box: {k} used {n}, the set has {BOX.get(k, 0)}" for k, n in sorted(used.items()) if n > BOX.get(k, 0)]


def tips(ps):       # where the weight is, against the rectangle around what touches the floor. A box volume stands in for weight
    m = [(c, 8 * float(np.prod(h)) * .35) for p in ps for c, _, h in p["solid"]]
    w = sum(v for _, v in m)
    c = sum(c * v for c, v in m) / w
    floor = max(p["hi"][1] for p in ps)
    on = [p for p in ps if p["hi"][1] > floor - 1]
    lo, hi = np.min([p["lo"] for p in on], 0), np.max([p["hi"] for p in on], 0)
    return {"weight at": [round(float(c[0])), round(float(c[2]))], "feet x": [round(float(lo[0])), round(float(hi[0]))], "feet z": [round(float(lo[2])), round(float(hi[2]))],
            "room": round(float(min(c[0] - lo[0], hi[0] - c[0], c[2] - lo[2], hi[2] - c[2])))}


# ---- placing. n counts plates from the floor to the UNDERSIDE of the part. x and z in LDU, the middle of the part
BRICKS = {"3008", "3004", "2456", "3005", "3700", "32064a", "30137", "30414", "87087", "93606", "60477", "3660a", "37352", "30413"}
def spin(deg):
    a = np.radians(deg)
    return np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])


def tall(part):      # from the part's origin down to its underside
    return 24 if part in BRICKS else 48 if part == "88292" else 96 if part == "30099" else 16 if part in ("87609", "99206") else 0 if part in ("15068", "11477", "66956", "33320", "32606", "65473") else 8


FACE = {"front": np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)}       # a part's top looks at -z, its -z hangs down
for _k, _a in (("back", 180), ("right", -90), ("left", 90)):
    FACE[_k] = spin(_a) @ FACE["front"]


class Build:
    def __init__(self):
        self.steps, self.M, self.O = [], np.eye(3), np.zeros(3)

    def step(self, key, say):
        self.steps.append((key, say, []))

    def raw(self, part, col, T, R=np.eye(3)):
        T, R = self.M @ np.asarray(T, float) + self.O, self.M @ R
        self.steps[-1][2].append(f"1 {col} " + " ".join(f"{round(float(v), 4) + 0:g}" for v in T) + " " + " ".join(f"{round(float(v), 5) + 0:g}" for v in np.asarray(R).ravel()) + f" {part}.dat")

    def at(self, part, col, x, z, n, turn=0, flip=False):
        R = spin(turn)
        y = -8 * n - tall(part)
        if flip:                                                       # upside down: n still counts to its lowest side
            R, y = R @ np.diag([1., -1, -1]), -8 * n
        self.raw(part, col, (x, y, z), R)

    def on(self, face, part, col, u, y, d, turn=0):
        """On a side wall. u runs along the wall (x for front and back, z for left and right), y is the height
        in LDU above the floor, d is how far the part's underside is from the middle."""
        out = {"front": (0, 0, -1), "back": (0, 0, 1), "left": (-1, 0, 0), "right": (1, 0, 0)}[face]
        along = (1, 0, 0) if face in ("front", "back") else (0, 0, 1)
        self.raw(part, col, np.array(along) * float(u) + np.array(out) * float(d + tall(part)) + np.array([0, -float(y), 0]), FACE[face] @ spin(turn))

    def frame(self, M, O):
        self.M, self.O = M, np.asarray(O, float)
