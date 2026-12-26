#!/usr/bin/env python3
"""One box, one fan. Long plates turn on the studs of one round plate, from ONE LEGO Bonsai Tree box (10281).

The fan was found by playing with the parts, not by drawing a picture first. Then it became a peacock, a garden and a beard.
Run: python3 -B fan.py peacock|garden|chip [out.ldr]   or: fan.py books   (needs the LDraw library)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, BOX, FACE, own, spin, check, tips  # noqa: E402
from big import elbow, STAND  # noqa: E402
from grow import Grower, Cloud, solid  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, PALE, SKIN, OLIVE, PINK, MAGENTA, STONE, RED = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 72, 4
CY = 11 * 8 + 14 + 30       # the middle of the fan
deg = lambda v: np.degrees(np.arctan2(v[1], v[0]))
UP = lambda p, s, d: d[1] < -.9
OUT = lambda p, s, d: d[2] < -.9
mix = lambda s: (int(s[0] * 7 + s[1] * 3 + s[2] * 5) * 7919) % 101


class Pads:       # small plates that lift a long plate
    def __init__(self, more=()):
        self.p = [("24866", LEAF)] * 10 + [("6141", WHITE)] * 8 + list(more)

    def put(self, b, x, y, d, n):
        for i in range(n):
            b.on("front", *self.p.pop(0), x, y, d + 8 * i)


def raft(b):
    b.step("raft", "Weave a raft.")
    for z in (-120, -80, -20, 20, 60):
        b.at("3832", BROWN, 0, z, 0)
    b.at("3036", TAN, 0, -80, 1)
    b.at("3036", TAN, 0, 40, 1)


def hub(b, n):       # three bricks with side studs, then the round plate
    cy = n * 8 + 44
    for gap in (("3795", DARK), ("2445", BLACK), None):
        for s in (-1, 1):
            b.at("30414", GREY, 0, 10 * s, n, 0 if s < 0 else 180)
        if gap:
            for k in (0, 1):
                b.at(*gap, 0, 0, n + 3 + k)
        n += 5
    b.step("sun", "A round plate on the studs.")
    b.on("front", "11213", TAN, 0, cy, 20)
    return cy, n - 2


def post(b):
    b.step("post", "A post. The studs look at you.")
    for n in (2, 5):
        for z in (-10, 10):
            b.at("3008", BROWN, 0, z, n)
    b.at("2456", BROWN, 0, 0, 8)
    return hub(b, 11)[0]


def ray(b, s, a, d, part, n=None, hold=0):       # a long plate turns on the stud s. It points to the angle a
    n = n or {"4477": 10, "3460": 8, "3666": 6}[part[0]]
    w = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
    m = np.array(s, float) + w * (10 * (n - 1) - 20 * hold)
    b.on("front", *part, m[0], m[1], d, -a)
    return np.array(s, float) + w * 20 * (n - 1 - hold), w


def leaf(b, g, tip, w, d, part="2423", col=WHITE):
    for more in (0, 8, -8, 16, -16, 24, -24, 32, -32):          # turn it until it has room
        q = Build()
        q.step("", "")
        q.on("front", part, col, tip[0], tip[1], d, -deg(w) - 90 + more)
        ln = q.steps[0][2][0]
        if g.fits(solid(ln), {g.key((tip[0], -tip[1], -d))}):
            g.add(ln)
            return True
    return False


def neck(b, x, z, n, turns):       # a trunk that turns
    b.at("4032a", DARK, x, z, n)
    elbow(b, x, 8 * (n + 1), z, turns[0])
    for t in turns[1:]:
        b.raw("32062", RED, (0, 0, 0), STAND)
        b.at("4032a", DARK, 0, 0, 0)
        elbow(b, 0, 8, 0, t)
    b.raw("32062", RED, (0, 0, 0), STAND)
    O = b.O.copy()
    b.frame(np.eye(3), np.zeros(3))
    return O


# ---------------------------------------------------------------- the peacock
# stud on the round plate, first ray, second ray on the same stud, 1 = one small plate higher
RAYS = [((10, 50), 76, 90, 0), ((-10, 50), 104, None, 1), ((30, 30), 48, 62, 1), ((-30, 30), 132, 118, 0), ((50, 10), 12, 34, 0), ((-50, 10), 166, 146, 1),
        ((50, -10), 2, None, 1), ((-50, -10), 178, None, 0), ((30, -30), -22, -8, 0), ((-30, -30), 202, 188, 1)]


def fan(b, cy=CY):
    pads, tip = Pads(), []
    pool = {0: [("3460", DARK)] * 14, 1: [("4477", STONE)] * 4 + [("4477", BROWN)] * 4}
    for hi in (0, 1):
        b.step(f"ray {hi + 1}", ("Turn each long plate to the outside.", "A second long plate on the same stud. A small plate is between them.")[hi])
        for s, a1, a2, lift in RAYS:
            a = (a1, a2)[hi]
            if a is None:
                continue
            s = np.array(s) + (0, cy)
            t = 250 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) + (0, cy) - s
            d = 28 + 8 * (lift + 2 * hi)
            if hi or lift:
                pads.put(b, *s, d - 8, 1)
            e, w = ray(b, s, deg(t), d, pool[hi].pop())
            tip.append((e, w, d + 8))
    return tip


def beard(b, cy, angles=(-90, -76, -104, -62, -118, -50, -130, -83, -97, -69, -111, -56, -124, -79, -101, -65, -115, -87, -93, -73, -107)):
    """The fan hangs down. Every plate looks for a stud and a height where it has room: on the round plate, or on a plate that hangs there."""
    pads = [("24866", LEAF)] * 10 + [("26047", LEAF)] * 10 + [("6141", WHITE)] * 6
    pool = [("4477", BROWN)] * 4 + [("3460", DARK)] * 14 + [("4477", STONE)] * 4
    b.step("beard", "The fan hangs down. It is a beard.")
    g, top, bottom, no, used = Grower(b), np.array([0, 60.]), 26, [], set()
    for i, a in enumerate(angles):
        if i in (7, 14):
            b.step(f"beard {i // 7 + 1}", "More long plates. They turn on the plates that hang there.")
        w = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        part = pool[0]
        n = 10 if part[0] == "4477" else 8
        best = None
        for s3 in [s for p in g.ps if p["id"] in LONG + ("11213",) for s, d in p["studs"] if OUT(p, s, d) and g.key(s) not in used and cy - 60 < -s[1] < cy + 38]:
            s, base = np.array((s3[0], -s3[1] - cy)), -s3[2]
            v = s - top
            off, along = abs(v[0] * w[1] - v[1] * w[0]), v @ w
            if along < 5 or cy + s[1] + 20 * (n - 1) * w[1] < bottom:
                continue
            for lay in range(0, 5):
                cost = off + .25 * along + 5 * lay + .5 * (base - 28)
                if lay > len(pads) or best and cost >= best[0]:
                    continue
                q = Build()
                q.step("", "")
                for k in range(lay):
                    q.on("front", *pads[k], s[0], cy + s[1], base + 8 * k, a - 90 if pads[k][0] == "26047" else 0)
                ray(q, (s[0], cy + s[1]), a, base + 8 * lay, part)
                qs = [solid(l) for l in q.steps[0][2]]
                J = {g.key(s3)}
                for x in qs[:-1]:
                    J |= {g.key(t) for t, _ in x["studs"]}
                if all(g.fits(x, J) for x in qs):
                    best = (cost, lay, q.steps[0][2], g.key(s3))
        if not best:
            no.append(a)
            continue
        for l in best[2]:
            g.add(l)
        used.add(best[3])
        pads, pool = pads[best[1]:], pool[1:]
    print("no room", no, "pads left", len(pads))


rad = lambda s, cy=CY: np.hypot(s[0], -s[1] - cy)
LONG = ("3460", "4477")


def tail(b):
    tip = fan(b)
    b.step("tips", "A white leaf on each end.")
    g = Grower(b)
    print("tips", sum(leaf(b, g, *t) for t in tip), "of", len(tip))
    on = lambda lo, hi: lambda p, s, d: p["id"] in LONG and OUT(p, s, d) and lo <= rad(s) < hi
    b.step("hub", "Frogs in the middle.")
    out = [g.blossom("33320", PINK, 22, rad, lambda p, s, d: OUT(p, s, d) and rad(s) < 58 and p["id"] in ("11213",) + LONG, lambda i: 180)]
    for i, (part, col, n, lo, hi, t, say) in enumerate((("98138", SKIN, 50, 40, 88, 0, "Orange tiles."), ("98138", TAN, 50, 88, 122, 0, "Straw tiles."), ("98138", OLIVE, 50, 122, 143, 0, "Green tiles."),
                                                        ("32607", LEAF, 33, 143, 163, 0, "Leaves."), ("33320", PINK, 40, 163, 400, 180, "Frogs."))):
        b.step(f"ring {i + 1}", say + " One more ring.")
        out.append(g.blossom(part, col, n, rad, on(lo, hi), lambda i: t))
    b.step("flowers", "Flowers go in the white leaves.")
    out.append(g.blossom("32606", MAGENTA, 34, lambda s: -rad(s), lambda p, s, d: p["id"] == "2423" and OUT(p, s, d)))
    print("tail", out)


def bird(b):
    b.step("neck", "A trunk that turns. Push an axle into each joint.")
    O = neck(b, 0, -100, 2, (0, 180, 0, 180))
    b.step("head", "A head. It looks at you.")
    b.frame(np.eye(3), O)
    b.at("4032a", DARK, 0, 0, 0)
    b.at("99206", BROWN, 0, -10, 1)
    b.at("3023", BROWN, 0, 10, 2)
    for z in (-10, 10):
        b.at("60477", DARK, -10, z, 3, -90)
    b.on("front", "6141", WHITE, 10, 18, 20)
    b.on("front", "98138", TAN, -10, 18, 20)
    b.at("99206", GREY, 0, -10, 6)
    b.step("crest", "A crest on the head.")
    b.on("front", "2423", WHITE, -10, 58, 20, 150)
    b.on("front", "6141", WHITE, 10, 58, 20)
    b.on("front", "2423", WHITE, 10, 58, 28, 215)
    b.frame(np.eye(3), np.zeros(3))
    g = Grower(b)
    top = -O[1] + 40
    print("crest", g.blossom("32606", MAGENTA, 4, lambda s: s[1], lambda p, s, d: p["id"] == "2423" and OUT(p, s, d) and s[2] < -105),
          g.blossom("33320", PINK, 4, lambda s: s[1], lambda p, s, d: UP(p, s, d) and -s[1] > top and p["id"] == "99206"))


def lawn(b, box=((-95, 95), (-135, -55)), frogs=20, leaves=16, big=4, tiles=40, flowers=2):
    b.step("lawn", "Leaves and frogs on the raft.")
    g = Grower(b)
    (x0, x1), (z0, z1) = box
    low = lambda p, s, d: UP(p, s, d) and -s[1] < 22 and x0 <= s[0] <= x1 and z0 <= s[2] <= z1
    out = [g.blossom("2417", GREEN, big, mix, low), g.blossom("32607", LEAF, leaves, mix, low), g.blossom("33320", PINK, frogs, mix, low), g.blossom("98138", PALE, tiles, mix, low)]
    out.append(g.blossom("32606", MAGENTA, flowers, mix, lambda p, s, d: p["id"] in ("32607", "2417") and UP(p, s, d) and -s[1] < 40))
    print("lawn", out)


def peacock():
    b = Build()
    raft(b)
    post(b)
    tail(b)
    bird(b)
    lawn(b)
    return "giant-peacock", "The peacock", "two builders", b.steps


# ---------------------------------------------------------------- the garden
def moon(b, cy, d):       # a round plate made of four corner plates. Three small round plates hold it off the fan
    for k in range(5):
        b.on("front", "4032a", DARK, 0, cy, d + 8 * k)
    for x in (-20, 20):
        b.on("front", "3021", BLACK, x, cy + 10, d + 40, 90)
    for x, y, t in ((10, 10, 0), (10, -10, 90), (-10, -10, 180), (-10, 10, -90)):
        b.on("front", "30357", BROWN, x, cy + y, d + 48, t)
    return d + 56


def arm(b):
    b.step("pool", "A pool. White foam.")
    b.at("3832", BROWN, 40, -160, 0)
    b.at("61485", WHITE, 120, -160, 1)
    b.step("arm", "The arm is a trunk. Push an axle into each joint.")
    O = neck(b, 60, -100, 2, (0, 180))
    b.step("hand", "The hand. Push two forks into the clips. They are the fingers.")
    b.frame(np.eye(3), O)
    b.at("4032a", DARK, 0, 0, 0)
    b.at("99206", BROWN, 0, -10, 1)
    for z, t, n in ((-10, 0, 3), (10, 180, 2)):
        b.at("11476", BROWN, 0, z, n, t)
        R = spin(t)
        b.raw("98397", BROWN, R @ np.array([0, 2, -20.]) + np.array([0, -8 * n - 8, z]), R @ np.array([[1., 0, 0], [0, 0, -1], [0, 1, 0]]))
    b.frame(np.eye(3), np.zeros(3))
    b.step("water", "Water. White leaves fall from the hand into the pool.")
    g = Grower(b)
    start = [s for p in g.ps if p["id"] == "99206" for s, d in p["studs"] if d[2] < -.9]
    x, y = O[0], -O[1]
    print("hand", O.round(), "water", g.leaves(start, Cloud([(x + (y - v) * .25, v, 28) for v in np.arange(30, y + 10, 15)], (-190, 400), .03), 6))


def garden():
    b = Build()
    raft(b)
    b.step("post", "The body. The studs look at you.")
    for n in (2, 7):
        for x in (-40, 40):
            b.at("30414", BROWN if n == 2 else GREY if x < 0 else BROWN, x, -10, n)
        b.at("3008", BROWN, 0, 10, n)
        if n == 2:
            for k in (5, 6):
                for x in range(-70, 71, 20):
                    b.at("35480", LEAF, x, 0, k, 90)
    b.at("2456", BROWN, 0, 0, 10)
    for z in (-10, 10):
        b.at("3008", BROWN, 0, z, 13)
    CY = hub(b, 16)[0]
    rad = lambda s: np.hypot(s[0], -s[1] - CY)
    tip = fan(b, CY)
    b.step("tips", "A white leaf on each end.")
    g = Grower(b)
    print("tips", sum(leaf(b, g, *t) for t in tip), "of", len(tip))
    out = []
    ang = lambda s: deg((s[0], -s[1] - CY)) % 360
    bands = (("33320", PINK, 180, "Pink frogs"), ("32607", LEAF, 0, "Leaves"), ("98138", SKIN, 0, "Orange tiles"), ("98138", TAN, 0, "Straw tiles"), ("98138", PALE, 0, "Pale tiles"))
    k = len(g.ps) - len(tip)
    plates = [p for p in g.ps if p["id"] in LONG][-len(tip):]
    order = sorted(plates, key=lambda p: deg((p["T"][0], -p["T"][1] - CY)) + (360 if p["T"][0] < 0 and -p["T"][1] < CY else 0))
    for j, (part, col, t, say) in enumerate(bands):
        mine = {id(p) for i, p in enumerate(order) if i % 5 == j}
        b.step(f"band {j + 1}", say + " on these long plates. This is the hair.")
        out.append(g.blossom(part, col, 50, rad, lambda p, s, d: id(p) in mine and OUT(p, s, d) and rad(s) > 74, lambda i: t))
    b.step("flowers", "Flowers go in the leaves.")
    out.append(g.blossom("32606", MAGENTA, 36, lambda s: -rad(s), lambda p, s, d: p["id"] in ("2423", "32607") and OUT(p, s, d)))
    b.step("face", "A round face. Four corner plates make it.")
    d = moon(b, CY, 28)
    b.step("skin", "Green skin. Closed eyes.")
    for s in (-1, 1):
        b.on("front", "11477", DARK, 40 * s, CY + 10, d, 90)
    for x in range(-50, 51, 20):
        for y in range(-50, 51, 20):
            if abs(x) + abs(y) > 95 or y == 10 and abs(x) > 15:
                continue
            b.on("front", "98138", SKIN if (abs(x), y) == (10, -30) else OLIVE, x, CY + y, d)
    arm(b)
    b.step("dress", "Leaves and frogs on the body.")
    g = Grower(b)
    chest = lambda p, s, d: OUT(p, s, d) and p["id"] == "30414" and -s[1] < 80
    out.append(g.blossom("32607", LEAF, 6, mix, chest, lambda i: 90 * i))
    out.append(g.blossom("33320", PINK, 10, mix, chest))
    out.append(g.blossom("6141", WHITE, 4, lambda s: -s[0], lambda p, s, d: UP(p, s, d) and p["id"] == "3832" and s[0] > 90))
    print("bands", out)
    lawn(b, frogs=20, leaves=5, big=2, tiles=30, flowers=4)
    return "giant-garden", "The garden", "two builders", b.steps


# ---------------------------------------------------------------- Uncle Chip
def chip():
    b = Build()
    b.step("raft", "Weave a raft.")
    for z in (-120, -80, -20, 20, 60):
        b.at("3832", BROWN, 0, z, 0)
    for x in (-60, 60):
        b.at("2445", BLACK, x, -40, 1, 90)
    b.step("post", "A tall post. The studs look at you.")
    for n in (2, 5, 8):
        for z in (-10, 10):
            b.at("3008", BROWN, 0, z, n)
    for n in (11, 17):
        for z in (-10, 10):
            b.at("30137", BROWN, 0, z, n)
    for n in (14, 20, 23):
        for z in (-10, 10):
            for x in (-20, 20):
                b.at("3700", BROWN, x, z, n)
    b.at("2456", BROWN, 0, 0, 26)
    cy, n = hub(b, 29)
    tie = lambda n: [b.at("35480", LEAF, x, 0, n, 90) for x in (-30, -10, 10, 30)]
    b.step("head", "The head. More studs that look at you.")
    for k in range(2):
        tie(n), tie(n + 1)
        b.at("30414", GREY, 0, -10, n + 2)
        b.at("30414", GREY, 0, 10, n + 2, 180)
        n += 5
    b.at("2456", BROWN, 0, 0, n)
    n += 3
    for k in (n, n + 1):
        for x in (-30, -10, 10, 30):
            b.at("3023", BROWN, x, 0, k, 90)
    n += 2
    print("hub", cy, "brim", n * 8)
    beard(b, cy)
    b.step("beard 4", "Long tiles on the plates.")
    g = Grower(b)
    k = 0
    for p in [p for p in g.ps if p["id"] in LONG]:
        L = 10 if p["id"] == "4477" else 8
        for off in ((L - 6) * 10, (L - 6) * 10 - 20, -(L - 6) * 10):
            ax = p["R"][:, 0]
            l = g.line("6636", BROWN, p["T"] + ax * off + p["R"] @ np.array([0, -8., 0]), p["R"])
            if g.fits(solid(l), {g.key(s) for s, _ in p["studs"]}):
                g.add(l)
                k += 1
                break
    b.step("beard 5", "More tiles. Each one turns on one stud.")
    free = sorted([(cy + s[1], s[0], s[2]) for p in g.ps if p["id"] in LONG + ("11213",) for s, d in p["studs"] if OUT(p, s, d) and cy - 70 < -s[1] < cy + 45])
    for y, x, z in free:
        if k == 30:
            break
        w0 = deg((x, -y - 90.))
        for m in (0, 6, -6, 12, -12, 18, -18):
            for hold in (0, 1):
                q = Build()
                q.step("", "")
                ray(q, (x, cy - y), w0 + m, -z, ("6636", BROWN), 6, hold)
                l = q.steps[0][2][0]
                if g.fits(solid(l), {g.key((x, y - cy, z))}):
                    g.add(l)
                    k += 1
                    break
            else:
                continue
            break
    print("beard tiles", k)
    cf = cy + 120
    on = lambda p, c, x, y, d, t=0: b.on("front", p, c, x, cf + y, d, t)
    b.step("face", "A round face. Four corner plates make it.")
    for x, y, t in ((10, 10, 0), (10, -10, 90), (-10, -10, 180), (-10, 10, -90)):
        on("30357", BROWN, x, y, 20, t)
    b.step("glasses", "Round white glasses.")
    for s in (-1, 1):
        on("27263", WHITE, 50 * s, 30, 28, 180 if s > 0 else 90)
        on("27263", WHITE, 50 * s, -30, 28, 270 if s > 0 else 0)
        on("6141", WHITE, 10 * s, 10, 28)
        on("98138", SKIN, 10 * s, -10, 28)
        on("11477", DARK, 30 * s, 0, 28)
        on("98138", SKIN, 10 * s, 30, 28)
        on("98138", SKIN, 10 * s, 50, 28)
        on("98138", SKIN, 30 * s, 50, 28)
    on("92280", SKIN, 0, -30, 28)
    b.step("moustache", "A moustache. It holds the face and the beard.")
    for x, t in ((40, -90), (-40, 90), (0, 0)):
        on("15068", BROWN, x, -60, 28, t)
    b.step("brim", "The hat. Two wide plates.")
    for x in (-60, 60):
        b.at("3036", TAN, x, 0, n, 90)
    b.step("crown", "The high part of the hat.")
    for i in range(4):
        b.at("30503", BROWN, 0, 0, n + 1 + i, 90 * i)
    for x, z, t in ((0, -50, 0), (0, 50, 180), (50, 0, -90), (-50, 0, 90)):
        b.at("30414", BROWN, x, z, n + 1, t)
    b.step("straw", "Straw. Round tiles go on the hat.")
    g = Grower(b)
    hat = lambda p, s, d: -s[1] > n * 8 + 4 and p["id"] in ("3036", "30414", "30503")
    print("straw", g.blossom("98138", TAN, 50, lambda s: (-s[1] > n * 8 + 24) * -500 - np.hypot(s[0], s[2]), hat), g.blossom("98138", SKIN, 20, mix, hat))
    b.step("trunk", "A trunk behind the beard. Push an axle into each joint.")
    O = neck(b, 60, 60, 2, (0, 180, 180, 180))
    b.frame(np.eye(3), O)
    b.at("4032a", DARK, 0, 0, 0)
    b.at("99206", BROWN, 0, -10, 1)
    b.frame(np.eye(3), np.zeros(3))
    b.step("smoke", "Smoke. White leaves grow on the trunk.")
    g = Grower(b)
    x, y = O[0], -O[1]
    start = [s for p in g.ps[-1:] for s, d in p["studs"] if d[2] < -.9]
    cl = Cloud([(x, y + 30, 40), (x + 35, y + 80, 50), (x + 60, y + 145, 60), (x + 50, y + 215, 65), (x + 5, y + 270, 55), (x - 60, y + 295, 35)], (-150, 400), .03)
    k = g.leaves(start, cl, 40, per=14, name=lambda i: (f"smoke {i + 1}", "More smoke. Put leaves on the free studs."))
    b.step("arms", "Frogs sit on the arms.")
    print("arms", g.blossom("33320", PINK, 6, lambda s: -abs(s[0]), lambda p, s, d: UP(p, s, d) and p["id"] == "2445" and -s[1] > 60 and abs(s[0]) > 60))
    b.step("blossom", "The smoke blossoms.")
    hi = lambda p, s, d: p["id"] == "2423" and OUT(p, s, d)
    print("trunk", O.round(), "smoke", k, g.blossom("32606", MAGENTA, 22, lambda s: mix(s) + s[1] * .4, hi), g.blossom("33320", PINK, 26, lambda s: mix(s) + s[1] * .6, hi))
    lawn(b, ((-95, 95), (-135, -55)), 16, 14, 4, 40, 8)
    return "giant-chip", "Uncle Chip", "two builders", b.steps


ALL = {"peacock": peacock, "garden": garden, "chip": chip}

def books():       # the files for the printed step books
    import gifts
    for which, make in ALL.items():
        _, title, who, build = make()
        build = [s for s in build if s[2]]
        ps, bad, need, _ = check(build)
        assert not bad, bad[:5]
        gifts.dump("fan-" + which, title, who, build, ps, need)


if __name__ == "__main__":
    if sys.argv[1] == "books":
        sys.exit(books())
    name, title, who, build = ALL[sys.argv[1]]()
    build = [s for s in build if s[2]]
    ps, bad, need, links = check(build)
    print(name, len(ps), "parts", len(build), "steps", tips(ps))
    print("\n".join(x[:200] for x in bad[:26]) or "check: every part is in the box, every part is held, no two parts share a place", len(bad))
    used = {}
    for p in ps:
        used[p["id"], p["col"]] = used.get((p["id"], p["col"]), 0) + 1
    print("left:", " ".join(f"{p}/{k}:{n - used.get((p, k), 0)}" for (p, k), n in BOX.items() if n > used.get((p, k), 0)))
    if len(sys.argv) > 2:
        open(sys.argv[2], "w").write("\n".join(l for _, _, ls in build for l in ls) + "\n")
