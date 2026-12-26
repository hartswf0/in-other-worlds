#!/usr/bin/env python3
"""One box, nearly every part: a turtle that carries a tree. All from ONE LEGO Bonsai Tree box (10281).

The shell is a hill: each layer is a ring of plates, a little smaller than the ring below. A search fills each ring with the plates that are left.
Run: python3 -B turtle.py [out.ldr]   (needs the LDraw library)
"""
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, BOX, own, spin, check, tips  # noqa: E402
from big import elbow, STAND  # noqa: E402
from grow import Grower, solid  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, PALE, SKIN, OLIVE, PINK, MAGENTA, STONE, RED = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 72, 4
UP = lambda p, s, d: d[1] < -.9
def oval(a, c, x0=0, z0=0):
    return {(x, z) for x in range(-16, 16) for z in range(-16, 16) if ((x + .5 - x0) / a) ** 2 + ((z + .5 - z0) / c) ** 2 <= 1}


def dome(a, c, H, r):       # how high the hill is on each stud
    out = {}
    for x, z in oval(a, c):
        q = ((x + .5) / a) ** 2 + ((z + .5) / c) ** 2
        out[x, z] = max(1, int(round(H * (1 - q ** (r / 2)) ** (1 / r))))
    return out


def box(x0, x1, z0, z1, n0, n1):       # blocks, the ends included
    return {(x, z, n) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1) for n in range(n0, n1 + 1)}


def ring(L, D, cut, w=0, lcut=0):       # an L x D block with cut corners, one plate high. w: a ring that is w studs wide
    f = lambda L, D, c: {(x, z) for x in range(-L // 2, L // 2) for z in range(-D // 2, D // 2) if (L / 2 - abs(x + .5) + .5 - 1) + (D / 2 - abs(z + .5) + .5 - 1) >= c}
    return f(L, D, cut) - (f(L - 2 * w, D - 2 * w, lcut) if w else set())


def blocks(part, x, z, n, turn):       # the blocks that a placed part fills
    from fill import shapes, RECT
    P, H = next((P, H) for t, P, H in shapes(part) if t == turn % (180 if part in RECT else 360) or len(shapes(part)) == 1)
    return [((px + x) // 20, (pz + z) // 20, n + k) for px, pz in P for k in range(H)]


ROWS = (20, 25, 30, 35)          # the four courses of the trunk start at these heights, in plates


def body():
    """The turtle as blocks: walls of bricks, and decks of plates. n of each deck goes up."""
    wall, deck = {}, {}
    lay = lambda W, c, n, w: W.update({(x, z, n): w for x, z in c})
    for x in (-7, 4):
        for z in (-8, 6):
            for n in (1, 2, 3):
                lay(wall, {(x + i, z + j) for i in range(4) for j in range(2)}, n, 3)
    A, B = 4, 5
    neck, tail = {(x, z) for x in range(-14, -6) for z in range(-2, 2)} | {(x, z) for x in range(-17, -14) for z in (-1, 0)}, {(x, z) for x in range(7, 14) for z in (-1, 0)}
    lay(deck, {(x, z) for z in (-8, -7, 6, 7) for x in range(-9, 9)}, A, 2)
    lay(deck, ring(18, 16, 3, 2, 1), A, 2)
    lay(deck, ring(20, 18, 3, 3, 1) | neck | tail, B, 3)
    lay(deck, {c for c in neck | tail if not -9 <= c[0] <= 8}, A, 2)
    lay(wall, {(x, z) for x in (-13, -12) for z in (-1, 0)}, B + 1, 3), lay(wall, {(x, z) for x in (-13, -12) for z in (-1, 0)}, B + 2, 3), lay(wall, {(x, z) for x in (-13, -12) for z in (-1, 0)}, B + 3, 3)
    lay(deck, {(x, z) for x in range(-14, -10) for z in range(-2, 2)}, B + 4, 6)
    n = B + 1
    for L, D, c, ci in ((16, 14, 2, 1), (12, 10, 1, 0), (8, 6, 0, 0)):
        for k in range(3):
            lay(wall, ring(L, D, c, 1, c), n + k, 1)
        n += 3
        if L > 8:
            lay(deck, ring(L, D, c, 3, ci), n, 1), lay(deck, ring(L, D, c, 3, ci), n + 1, 3)
            n += 2
    for m in (23, 24, 28, 29, 33, 34, 38):
        lay(deck, {(x, z) for x in range(-2, 2) for z in range(-2, 2)}, m, 9 if m == 38 else 4)
    return wall, deck


def solve():
    from fill import fill, RECT
    wall, deck = body()
    left, hard = collections.Counter(BOX), []

    def put(step, part, col, x, z, n, turn=0):
        left[part, col] -= 1
        assert left[part, col] >= 0, (part, col)
        hard.append((step, part, col, x, z, n, turn))
    for x in (-100, 100):
        for z in (-160, 160):
            put("feet", "30503", BROWN, x, z, 0, {(-1, -1): 90, (1, -1): 0, (-1, 1): 180, (1, 1): -90}[np.sign(x), np.sign(z)])
    put("deck", "3036", TAN, 0, 0, 15), put("top", "3036", TAN, 0, 0, 19)
    put("table", "3795", DARK, 220, 0, 4)
    for s in (-1, 1):
        put("head", "30414", BROWN, -240, 30 * s, 6, 0 if s < 0 else 180)
    for k in range(4):
        for s in (-1, 1):
            put("trunk" if k < 2 else "trunk 2", "30414", GREY, *((0, 30 * s) if k % 2 == 0 else (30 * s, 0)), ROWS[k], ((0 if s < 0 else 180) if k % 2 == 0 else (90 if s < 0 else -90)))
    return wall, deck, left, hard


def assemble(seconds=30, rounds=7, seed=1):
    from fill import fill, RECT
    wall, deck, left, hard = solve()
    fixed = {}
    for i, g in enumerate(hard):
        fixed.update({q: i for q in blocks(g[1], g[3], g[4], g[5], g[6])})
    wall = {q: w for q, w in wall.items() if q not in fixed}
    brick, no = fill(wall, left, fixed, seconds=8, rounds=1, seed=seed, touch=False, only=lambda p, c: p in RECT and RECT[p][2] == 3)
    for i, g in enumerate(brick):
        left[g[:2]] -= 1
        fixed.update({q: 1000 + i for q in blocks(g[0], *g[2:])})
    print("no brick", len(no) / 3)
    deck = {q: w for q, w in deck.items() if q not in fixed}
    left[("4032a", DARK)] -= 4      # for the ends of the boughs
    got, gone = fill(deck, left, fixed, seconds=seconds, rounds=rounds, seed=seed, only=lambda p, c: p not in RECT or RECT[p][2] == 1,
                     top={q for q in deck if not -9 <= q[0] <= 8 or q[2] > 22}, clear={(x, z, n) for x in range(-20, 20) for z in range(-20, 20) for n in range(60) if n < 9 or n > 15 or x < -9})
    for g in got:
        left[g[:2]] -= 1
    print("empty", sorted(collections.Counter(n for _, _, n in gone).items()))
    return hard, brick, got, left


class Ball:       # a round cloud in the air: a leaf scores for new ground in it
    def __init__(self, c, r):
        self.c, self.r, self.seen = np.array(c, float), r, collections.Counter()

    def cells(self, P):
        return {tuple(np.floor(p / 22).astype(int)) for p in P}

    def __call__(self, P):
        d = np.linalg.norm(P - self.c, axis=1)
        return sum(1 / (1 + self.seen[c]) for c in self.cells(P)) - .06 * np.maximum(0, d - self.r).sum()

    def take(self, P):
        for i, j, k in self.cells(P):
            for a in (-1, 0, 1):
                for e in (-1, 0, 1):
                    for f in (-1, 0, 1):
                        self.seen[i + a, j + e, k + f] += 1 if (a, e, f) == (0, 0, 0) else .3


def coat(b, left):       # everything that goes on the body. left: what the box still has
    def on(part, col, n=1):
        left[part, col] -= n
        assert left[part, col] >= 0, (part, col)
        return part, col
    b.step("tail", "The tail.")
    for z in (-10, 10):
        b.at(*on("60477", DARK), 210, z, 6, -90)
    b.step("snout", "A nose and a round head.")
    b.raw(*on("93606", DARK), (-300, -72, 0), spin(90))
    for x, z, a in ((-260, -20, 90), (-260, 20, 90), (-220, -20, -90), (-220, 20, -90)):
        b.at(*on("15068", BROWN), x, z, 10, a)
    b.step("eyes", "Two eyes.")
    for f, z in (("front", 40), ("back", 40)):
        b.on(f, *on("4032a", DARK), -260, 72, z)
        b.on(f, *on("6141", WHITE), -270, 82, z + 8)
    b.step("rim", "Black slopes go round the edge. Now it is a shell.")
    g = Grower(b)
    def slope(x, z, n, a, col):
        l = g.line(*on("15068", col), (20 * x + 20, -8 * n, 20 * z + 20), spin(a))
        if g.fits(solid(l), {g.key((20 * x + i, -8 * n, 20 * z + j)) for i in (10, 30) for j in (10, 30)}):
            g.add(l)
        else:
            left["15068", col] += 1
            print("no slope", x, z, n)
    for x in range(-7, 7, 2):
        slope(x, -9, 6, 0, BLACK), slope(x, 7, 6, 180, BLACK)
    for z in (-6, -4, 2, 4):
        slope(-10, z, 6, 90, BLACK)
    for z in (-6, -4, 2, 4):
        slope(8, z, 6, -90, BLACK)
    b.step("roots", "Four roots.")
    b.step("bark", "Bark. Long tiles stand on the trunk.")
    for u in (-30, -10, 10, 30):
        for f, y in (("front", 224), ("back", 224), ("left", 244), ("right", 244)):
            b.on(f, *on("6636", BROWN), u, y, 40, 90)
    ends = []
    for i, (x, z, a) in enumerate(((20, 20, 0), (20, -20, 90), (-20, -20, 180), (-20, 20, -90))):
        b.step(f"bough {i + 1}", "A bough. It bends to the outside.")
        elbow(b, x, 39 * 8, z, a) if on("65473", BROWN) else 0
        b.raw(*on("32062", RED), (0, 0, 0), STAND)
        b.at("4032a", DARK, 0, 0, 0)
        import onebox
        onebox.FACE[f"bough {i}"] = b.M.copy()
        ends.append((b.O.copy(), b.M @ np.array([0, -1., 0])))
        b.frame(np.eye(3), np.zeros(3))
    for i, (O, up) in enumerate(ends):
        b.step(f"cloud {i + 1}", "White leaves. Each leaf holds the next leaf.")
        g = Grower(b)
        start = [s for p in g.ps[-400:] if p["id"] == "4032a" and np.linalg.norm(p["T"] - O) < 30 for s, d in p["studs"]]
        print("cloud", g.leaves(start, Ball(O + up * 62, 92), 10, face=f"bough {i}", step=30))
    left["2423", WHITE] -= 40
    g = Grower(b)
    out = []
    b.step("bloom", "Pink frogs are the flowers of the tree.")
    mid = np.mean([O for O, _ in ends], 0)
    high = lambda p, s, d: p["id"] == "2423" and d[1] < -.1
    out.append(g.blossom("33320", PINK, 72, lambda s: (int(s[0] * 7 + s[1] * 3 + s[2] * 5) * 7919) % 101, high))
    b.step("bloom 2", "Flowers go between the frogs.")
    out.append(g.blossom("32606", MAGENTA, 34, lambda s: -np.linalg.norm(s - mid), high))
    b.step("shell", "Round tiles go on the shell. Follow the colours.")
    def scute(s):
        ring = 0 if s[1] > -90 else 1 if s[1] > -130 else 2
        u = (np.arctan2(s[2], s[0]) / (2 * np.pi) * (8, 6, 4)[ring] + .5 * (ring % 2)) % 1
        return OLIVE if u < .16 or u > .84 else (SKIN, TAN, PALE)[ring] if .3 < u < .7 else (TAN, PALE, SKIN)[ring]
    deck = lambda p, s, d: UP(p, s, d) and -170 < s[1] < -76 and abs(s[0]) < 165
    for col in (OLIVE, SKIN, TAN, PALE):
        out.append(g.blossom("98138", col, 50, lambda s: 0, lambda p, s, d: deck(p, s, d) and scute(s) == col))
    out.append(g.blossom("98138", PALE, 20, lambda s: 0, lambda p, s, d: UP(p, s, d) and p["id"] == "30503" and -s[1] < 12))
    b.step("garden", "Leaves, frogs and flowers where a stud is free.")
    free = lambda p, s, d: UP(p, s, d) and 40 < -s[1] < 170 and p["id"] not in ("2423", "2417", "32607")
    mixed = lambda s: (int(s[0] * 7 + s[1] * 3 + s[2] * 5) * 7919) % 101
    out += [g.blossom("2417", GREEN, 10, lambda s: s[1], free), g.blossom("32607", LEAF, 33, mixed, free), g.blossom("33320", PINK, 28, mixed, free),
            g.blossom("32606", MAGENTA, 6, mixed, lambda p, s, d: p["id"] in ("2417", "32607") and UP(p, s, d))]
    print("coat", out)


def settle(b):       # a part that nothing holds yet waits for the next stage
    for i in range(len(b.steps) - 1):
        ls = [l for _, _, q in b.steps[:i + 1] for l in q]
        bad = {int(t.split(":")[1]) for t in check(b.steps[:i + 1])[1] if t.startswith("not held")}
        k = len(ls) - len(b.steps[i][2])
        b.steps[i + 1][2][:0] = [l for j, l in enumerate(b.steps[i][2]) if j + k in bad]
        b.steps[i][2][:] = [l for j, l in enumerate(b.steps[i][2]) if j + k not in bad]


def steps(hard, brick, got, left):
    b = Build()
    allp = [tuple(h) for h in hard] + [("", *g) for g in brick + got]
    def part_of(n, x, k):
        if k:
            return {"deck": "hill 2", "top": "hill 3"}.get(k, k)
        if x < -205 and n > 5:
            return "head"
        return "legs" if n < 4 else "table" if n == 4 else "table 2" if n == 5 else "hill" if n < 11 else "hill 2" if n < 16 else "hill 3" if n < 20 else "trunk" if n < 30 else "trunk 2"
    say = {"feet": "Four feet.", "legs": "Four legs.", "table": "Long plates join the legs. It is a table.", "table 2": "The plates go the other way.", "hill": "A wall of bricks. Then a deck of plates.", "hill 2": "A smaller wall and a smaller deck. It is a hill.",
           "hill 3": "The top of the hill.", "head": "Bricks for the head. The studs look to the side.", "trunk": "A thick trunk. The studs look to all sides.", "trunk 2": "The trunk grows."}
    for key in say:
        b.step(key, say[key])
        for k, part, col, x, z, n, t in sorted(allp, key=lambda q: q[5]):
            if part_of(n, x, k) == key:
                b.at(part, col, x, z, n, t)
    settle(b)
    bad = {int(t.split(":")[1]) for t in check([s for s in b.steps if s[2]])[1] if t.startswith(("not held", "loose"))}
    k = 0
    for s in b.steps:          # the few plates that nothing holds go back to the box
        keep = [l for j, l in enumerate(s[2], k) if j not in bad]
        k += len(s[2])
        for l in set(s[2]) - set(keep):
            left[l.split()[14][:-4], int(l.split()[1])] += 1
        s[2][:] = keep
    print("back in the box", len(bad))
    coat(b, left)
    b.steps = [s for s in b.steps if s[2]]
    return b


def make():
    import json
    hard, brick, got = json.load(open(os.path.join(HERE, "data", "turtle.json")))
    left = collections.Counter(BOX)
    for g in [h[1:] for h in hard] + brick + got:
        left[g[0], g[1]] -= 1
    return "The turtle", steps(hard, brick, got, left).steps


if __name__ == "__main__":
    import json
    if len(sys.argv) > 2 and not os.path.exists(sys.argv[2]):
        hard, brick, got, left = assemble()
        json.dump([hard, brick, got], open(sys.argv[2], "w"), default=int)
    hard, brick, got = json.load(open(sys.argv[2]))
    left = collections.Counter(BOX)
    for g in [h[1:] for h in hard] + brick + got:
        left[g[0], g[1]] -= 1
    b = steps(hard, brick, got, left)
    open(sys.argv[1], "w").write("\n".join(l for _, _, ls in b.steps for l in ls))
    ps, bad, need, links = check(b.steps)
    print(len(ps), "parts", len(bad), "problems", links, tips(ps))
    print("\n".join(bad[:30]))
    use = collections.Counter((p["id"], p["col"]) for p in ps)
    print("still in the box", {k: v - use[k] for k, v in BOX.items() if v - use[k]})
