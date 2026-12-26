#!/usr/bin/env python3
"""The garden: a green face with closed eyes, hair of flowers down to the ground, and water that falls from the hand.
From ONE LEGO Bonsai Tree box (10281).

Run: python3 -B goddess.py   (needs the LDraw library)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, spin, check, tips, FACE  # noqa: E402
from big import elbow, twig, STAND  # noqa: E402
from grow import Grower, Cloud  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, PALE, SKIN, OLIVE, PINK, MAGENTA, STONE, RED = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 72, 4
X = -60      # the middle of the face


def ground(b):
    b.step("ground", "The ground. Lay nine long plates side by side.")
    for i in range(5):
        b.at("3832", BROWN, -120 + 40 * i, -60, 0, 90)
    for i in range(4):
        b.at("2445", BLACK, 80 + 40 * i, -60, 0, 90)
    b.step("lawn", "Two big plates tie the ground together.")
    b.at("3036", TAN, X, 0, 1)
    b.at("3036", TAN, 100, 0, 1)
    for x, z in ((20, -70), (-100, -90), (-80, -110), (0, -150), (140, -90)):
        b.at("6636", BROWN, x, z, 1)
    b.at("63864", BROWN, -70, -70, 1)
    b.at("3023", BROWN, 200, -30, 1)


def row(b, n, front, back, tie):
    for p, c, x in front:
        b.at(p, c, x, -30, n)
    for p, c, x in back:
        b.at(p, c, x, 10, n, 0 if p == "30137" else 180)
    b.at("87609", STONE, 0, -30, n + 3)
    for x in (-20, 20):
        b.at(*tie, x, 10, n + 3)
    for x in (-30, 30):
        b.at("3023", BROWN, x, 0, n + 4, 90)


def body(b):
    b.frame(np.eye(3), (X, 0, 0))
    b.step("chest", "The chest. The side studs look at you.")
    for n in (2, 5):
        for x in (-40, 40):
            b.at("30414", GREY, x, -30, n)
        b.at("3008", BROWN, 0, 10, n)
    for z in (-20, 20):
        b.at("2456", BROWN, 0, z, 8)
    for n in (11, 12):
        b.at("30503", BROWN, 0, 0, n, 0 if n == 11 else 180)
    side, two, log = [("30414", GREY, 0)], [("3700", BROWN, -20), ("3700", BROWN, 20)], [("30137", BROWN, 0)]
    tie = ("35480", LEAF)
    b.step("neck", "The neck.")
    row(b, 13, side, log, tie)
    row(b, 18, side, log, tie)
    b.step("head", "The low half of the head.")
    row(b, 23, side, log, tie)
    row(b, 28, side, log, tie)
    b.step("head 2", "The high half of the head.")
    row(b, 33, side, two, tie)
    row(b, 38, side, two, tie)


def face(b):
    on = lambda p, c, x, y, d, t=0: b.on("front", p, c, x, y, d, t)
    b.step("face", "The face starts here. Seven long plates.")
    for x in (-30, 30):
        on("3623", GREY, x, 318, 40)
        on("3023", DARK, x * 2 / 3, 198, 40)
    for y in (228, 288):
        on("3795", DARK, 0, y, 40)
    on("3666", BROWN, 0, 258, 40)
    b.step("eyelids", "Closed eyes. A brown tile is the line of each eye.")
    for s in (-1, 1):
        on("99563", BROWN, 40 * s, 278, 48)
        on("35480", LEAF, 40 * s, 298, 48)
        for x in (30, 50):
            on("98138", OLIVE, x * s, 298, 56)
    b.step("neck skin", "Green tiles on the neck. Leaves on the two sides.")
    for y in (118, 138, 158, 178):
        for x in (-30, -10, 10, 30):
            if abs(x) < 20:
                on("98138", OLIVE, x, y, 40)
            else:
                on("32607", LEAF, x, y, 40, -45 if x > 0 else 135)
    b.step("nose", "The nose and the mouth. They come out more.")
    for s in (-1, 1):
        on("35480", LEAF, 10 * s, 268, 48, 90)
        on("98138", OLIVE, 10 * s, 278, 56)
        on("24866", LEAF, 10 * s, 258, 56)
        on("98138", OLIVE, 10 * s, 258, 64)
    on("35480", LEAF, 0, 218, 48)
    for s in (-1, 1):
        on("98138", SKIN, 10 * s, 218, 56)
    b.step("skin", "Skin of moss. Put a green tile on each free stud.")
    for y, w in ((198, 30), (218, 50), (238, 50), (258, 50), (278, 50), (298, 50), (318, 50)):
        for x in range(-w, w + 1, 20):
            if y in (258, 278) and abs(x) == 10 or y in (278, 298) and abs(x) in (30, 50) or y == 218 and abs(x) == 10:
                continue
            on("98138", SKIN if y == 238 and abs(x) == 50 else OLIVE, x, y, 48)


def bend(A, B, n1, n2, side=1):       # where two arms of n1 and n2 studs from A and B meet
    A, B = np.array(A, float), np.array(B, float)
    r1, r2, D = 20. * n1, 20. * n2, np.linalg.norm(B - A)
    a = (r1 * r1 - r2 * r2 + D * D) / (2 * D)
    u = (B - A) / D
    return A + a * u + side * np.sqrt(r1 * r1 - a * a) * np.array([u[1], -u[0]])


def bar(b, P, Q, d, whole=None):       # a long plate whose first stud is at P. It points to Q
    P, Q = np.array(P, float), np.array(Q, float)
    n = whole or int(round(np.linalg.norm(Q - P) / 20)) + 1
    v = (Q - P) / np.linalg.norm(Q - P)
    p, w, col = ("3460", 70, DARK) if n <= 8 else ("4477", 90, STONE if d in (40, 56, 72) else BROWN)
    m = P + w * v
    b.on("front", p, col, m[0], m[1], d, -np.degrees(np.arctan2(v[1], v[0])))


def pads(b, P, d, n):       # n small plates on one stud. Three of them can be one small brick
    while n >= 3:
        b.on("front", "3005", GREY, *P, d)
        d, n = d + 24, n - 3
    for i in range(n):
        b.on("front", "24866", LEAF, *P, d + 8 * i)


def hair(b):
    on = lambda p, c, x, y, d, t=0: b.on("front", p, c, x, y, d, t)
    b.step("hairline", "The hairline. Five plates.")
    b.frame(np.eye(3), (X, 0, 0))
    on("4477", STONE, 0, 338, 40)
    for x in (-30, 30):
        on("3623", GREY, x, 358, 40)
        on("3021", BLACK, x, 348, 48)
    b.frame(np.eye(3), np.zeros(3))
    b.step("hair left", "Hair on the left. Each strand hangs from the strand before it.")
    P, d = np.array([X - 70., 338]), 48
    for a, n in ((-2, 10), (-13, 8), (-24, 8)):
        v = np.array([np.sin(np.radians(a)), -np.cos(np.radians(a))])
        if d > 48:
            pads(b, P, d - 8, 1)
        bar(b, P, P + 20 * (n - 1) * v, d)
        P, d = P + 40 * v, d + 16
    b.step("hair right", "Long hair on the right. Each strand goes to the ground.")
    for x in (60, 140, 220):
        b.at("30414", BROWN, x, -30, 2)
    A = [(X + 70., 338.), (X + 90., 338.)]
    for i, (foot, n1, n2, d) in enumerate(HAIR):
        B = (foot, 30.)
        J = bend(A[i], B, n1, n2)
        if i > 1:
            pads(b, A[i], d - 8, 1)
        pads(b, B, 40, (d - 48) // 8)
        bar(b, B, J, d - 8)
        bar(b, A[i], J, d)
        if i:
            A.append(tuple(np.array(A[i]) + 40 * (J - A[i]) / (20 * n1)))
        print("strand", i, J.round())


HAIR = ((50, 9, 7, 48), (130, 8, 9, 48), (190, 7, 9, 64), (230, 6, 9, 80))       # the stud on the ground, studs to the joint, studs from there, height


def hood(b):
    b.frame(np.eye(3), (X, 0, 0))
    b.step("hood", "The top of the head. It is round.")
    for x, z, t in ((10, 30, 0), (10, 10, 90), (-10, 10, 180), (-10, 30, -90)):
        b.at("30357", BROWN, x, z, 43, t)
    b.at("11213", TAN, 0, 20, 44)
    b.at("30503", BROWN, 0, 20, 45)
    b.at("30503", BROWN, 0, 20, 46, 180)
    b.frame(np.eye(3), np.zeros(3))


def arm(b):
    b.step("arm", "The arm is a root. Two elbows. An axle goes through each joint.")
    axle = lambda: b.raw("32062", RED, (0, 0, 0), STAND)
    elbow(b, 40, 8, -120, 0)
    axle()
    b.at("4032a", GREEN, 0, 0, 0)
    elbow(b, 0, 8, 0, 180)
    axle()
    b.at("4032a", GREEN, 0, 0, 0)
    b.frame(np.eye(3), b.O)
    b.step("hand", "The hand. Push two forks into the clips. They are the fingers.")
    b.at("99206", BROWN, 0, -10, 1)
    for z, t in ((10, 180), (-10, 0)):
        b.at("11476", BROWN, 0, z, 3, t)
        R = spin(t)
        b.raw("98397", BROWN, R @ np.array([0, 2, -20.]) + np.array([0, -32, z]), R @ np.array([[1., 0, 0], [0, 0, -1], [0, 1, 0]]))
    O = b.O.copy()
    b.frame(np.eye(3), np.zeros(3))
    return O


def water(b, O):
    b.step("pool", "The pool. One white plate and white foam.")
    px = round(O[0] / 20) * 20
    b.at("61485", WHITE, 100, -160, 1)
    b.step("water", "Water. White leaves fall from the hand into the pool.")
    g = Grower(b)
    start = [s for p in g.ps if p["id"] == "99206" for s, d in p["studs"] if d[2] < -.9]
    x = float(O[0])
    n = g.leaves(start, Cloud([(x, y, 25) for y in range(30, 121, 15)], (-190, 400), .03), 6)
    f = g.blossom("6141", WHITE, 8, lambda s: abs(s[0] - px) + abs(s[2] + 150), lambda p, s, d: d[1] < -.9 and -s[1] < 20)
    print("water", n, f)


def dress(b):
    b.step("dress", "Big leaves on the chest.")
    for x, y in ((-60, 54), (-20, 54), (20, 54), (60, 54)):
        b.on("front", "15573", BROWN, X + x, y, 40)
    g = Grower(b)
    start = [s for p in g.ps if p["id"] == "15573" for s, d in p["studs"] if d[2] < -.9]
    n = g.leaves(start, Cloud([(X - 60, 60, 60), (X - 20, 60, 60), (X + 20, 60, 60), (X + 60, 60, 60)], (-120, 400), .01), 7, GREEN, 15, part="2417")
    print("dress", n)


def flowers(b):
    g = Grower(b)
    n = len(g.ps)
    key, k = {}, 0
    for name, _, ls in b.steps:
        for i, l in enumerate(ls):
            key[id(g.ps[k])] = (name, i)
            k += 1
    def band(name, some):
        return lambda p, s, d: key.get(id(p), (0, 0))[0] == name and key[id(p)][1] in some and d[2] < -.9
    down = lambda s: s[1]
    out = []
    bands, k = {}, 3
    for i, h in enumerate(HAIR):          # which lines of the step are strand i: its pads, then its plates
        n = (h[3] - 48) // 8
        m = 2 + (i > 1) + n // 3 + n % 3
        bands[i] = tuple(range(k, k + m))
        k += m
    left = ((0,), (1, 2), (3, 4))
    LOOK = {"frogs": ("33320", PINK, "Pink frogs"), "leaves": ("32607", LEAF, "Leaves, then flowers in the leaves,"), "orange": ("98138", SKIN, "Orange tiles"), "straw": ("98138", TAN, "Straw tiles"), "pale": ("98138", PALE, "Pale tiles")}
    for side, looks in (("hair right", ("frogs", "leaves", "orange", "straw")), ("hair left", ("frogs", "leaves", "orange"))):
        for i, look in enumerate(looks):
            part, col, say = LOOK[look]
            b.step(f"{side} {i + 1}", f"{say} on this strand.")
            mine = band(side, bands[i] if side == "hair right" else left[i])
            out.append(g.blossom(part, col, 30, down, mine, lambda i: 180 * (i % 2)))
            if look == "leaves":
                out.append(g.blossom("32606", MAGENTA, 20, down, lambda p, s, d: p["id"] == "32607" and d[2] < -.9 and not -95 < s[0] < -25))
    of = lambda *names: lambda p, s, d: key.get(id(p), (0, 0))[0] in names
    front = lambda y: lambda p, s, d: of("hairline")(p, s, d) and d[2] < -.9 and abs(-s[1] - y) < 3
    h = lambda s: (int(s[0] * 7 + s[1] * 3 + s[2] * 5) * 7919) % 101
    b.step("hairline 2", "Straw tiles, then pink frogs, along the hairline.")
    out += [g.blossom("98138", TAN, 10, h, front(338)), g.blossom("33320", PINK, 20, h, front(358), lambda i: 180)]
    b.step("crown", "Leaves and flowers on the top of the head.")
    top = lambda p, s, d: of("hood")(p, s, d) and d[1] < -.9
    out += [g.blossom("32607", LEAF, 8, h, top, lambda i: 77 * i), g.blossom("32606", MAGENTA, 8, h, lambda p, s, d: p["id"] == "32607" and d[1] < -.9), g.blossom("33320", PINK, 14, h, top)]
    b.step("shoulders", "Moss on the shoulders.")
    sh = lambda p, s, d: d[1] < -.9 and 60 < -s[1] < 200 and p["id"] in ("87609", "2456", "30503", "30414", "3008", "35480") and s[2] < 5
    out += [g.blossom("26047", LEAF, 10, h, sh), g.blossom("33320", PINK, 6, h, sh)]
    b.step("lawn flowers", "Flowers in the grass.")
    low = lambda p, s, d: d[1] < -.9 and -s[1] < 70 and p["id"] in ("3832", "2445", "3036", "3008", "30414", "2417")
    out += [g.blossom("32607", LEAF, 8, h, low), g.blossom("32606", MAGENTA, 8, h, lambda p, s, d: p["id"] == "32607" and -s[1] < 90), g.blossom("33320", PINK, 12, h, low)]
    print("hair", out)
    return g


def goddess():
    b = Build()
    ground(b)
    body(b)
    face(b)
    hair(b)
    hood(b)
    O = arm(b)
    water(b, O)
    dress(b)
    flowers(b)
    return "giant-garden", "The garden", "two builders", b.steps


if __name__ == "__main__":
    from onebox import BOX
    name, title, who, build = goddess()
    build = [s for s in build if s[2]]
    ps, bad, need, links = check(build)
    print(name, len(ps), "parts", len(build), "steps", tips(ps))
    print("\n".join(x[:200] for x in bad[:30]) or "check: every part is in the box, every part is held, no two parts share a place", len(bad))
    used = {}
    for p in ps:
        used[p["id"], p["col"]] = used.get((p["id"], p["col"]), 0) + 1
    print("left:", " ".join(f"{p}/{k}:{n - used.get((p, k), 0)}" for (p, k), n in BOX.items() if n > used.get((p, k), 0)))
    if len(sys.argv) > 1:
        open(sys.argv[1], "w").write("\n".join(l for _, _, ls in build for l in ls) + "\n")
