#!/usr/bin/env python3
"""The other things on the table in that.html, all from real LDraw parts:

  data/truck.*     a small red tow truck, in the same format as the machines (mpd + json + steps.json)
  data/cat.*       a cat; every moving piece of it (head, legs, tail) is its own link, so the page can animate it
  data/raccoon.*   the same animal in other colours (after the raccoon in the Mega F.A.R.E. Lab's Mountain Build)
  data/{runner,wrecker,digger}.*  the vehicles of Up Back; data/upback.* what you bolt on to them, and the yard
  data/cerebro.*   a gumball machine with a face, in the pieces you build it from; data/loose.* single parts to build on
  data/props.mpd   trees, flowers, a fence and one 2 x 4 brick

Every part and every colour is a real LDraw one, placed on the stud grid. The animals' joints are drawn by the page,
not engineered: the head and legs of a real build would need hinges. Nothing here has been built by hand.
Run: python3 toys.py    (needs the LDraw library, like build_data.py)
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_data import Library, DEFAULT_LIB, pack, refs  # noqa: E402

I = (1, 0, 0, 0, 1, 0, 0, 0, 1)
Y90 = (0, 0, 1, 0, 1, 0, -1, 0, 0)         # part's x runs along z
Y180 = (-1, 0, 0, 0, 1, 0, 0, 0, -1)
Y270 = (0, 0, -1, 0, 1, 0, 1, 0, 0)        # part's -z (front) looks along +x
EYE = (1, 0, 0, 0, 0, -1, 0, 1, 0)          # a plate or tile on the front of a brick: its top looks along -z
FRONT = (0, -1, 0, 0, 0, 1, -1, 0, 0)      # a plate or tile on its side: its top looks along +x, its print upright
RED, BLACK, WHITE, GREY, DGREY, CLEAR, YEL, ORANGE = 4, 0, 15, 71, 72, 47, 14, 25


def P(part, col, x, y, z, m=I):
    return f"1 {col} {x:g} {y:g} {z:g} " + " ".join(f"{v:g}" for v in m) + f" {part}.dat"


BRICK = {(2, 4): "3001", (2, 3): "3002", (2, 2): "3003", (1, 6): "3009", (1, 4): "3010", (1, 3): "3622", (1, 2): "3004", (1, 1): "3005"}
PLATE = {(4, 6): "3032", (4, 4): "3031", (2, 6): "3795", (2, 4): "3020", (2, 3): "3021", (2, 2): "3022", (1, 4): "3710", (1, 3): "3623", (1, 2): "3023", (1, 1): "3024"}


def tile(cells, y, table, flip=False):
    """Cover one layer. cells = {(i, k): colour}, i along x, k along z, cell centre at (20i+10, 20k+10). Greedy, big parts first."""
    left, out = dict(cells), []
    sizes = sorted(table, key=lambda s: -s[0] * s[1])
    keys = sorted(cells, key=(lambda c: (-c[0], -c[1])) if flip else (lambda c: (c[0], c[1])))
    s = -1 if flip else 1
    for c in keys:
        if c not in left:
            continue
        for a, b in sizes:
            done = False
            for along_x in ((False, True) if flip else (True, False)):
                nx, nz = (b, a) if along_x else (a, b)
                sp = [(c[0] + s * i, c[1] + s * k) for i in range(nx) for k in range(nz)]
                if all(left.get(q) == left[c] for q in sp):
                    x = sum(20 * q[0] + 10 for q in sp) / len(sp)
                    z = sum(20 * q[1] + 10 for q in sp) / len(sp)
                    out.append(P(table[(a, b)], left[c], x, y, z, I if along_x else Y90))
                    for q in sp:
                        del left[q]
                    done = True
                    break
            if done:
                break
    return out


def box(x0, x1, z0, z1, col):
    f = col if callable(col) else (lambda i, k: col)
    return {(i, k): f(i, k) for i in range(x0, x1) for k in range(z0, z1) if f(i, k) is not None}


def truck():
    """12 studs long, faces +x. y = 0 is the top of the Technic chassis beams; the axle holes are at y = 10."""
    a = [P("3895", BLACK, 0, 0, 30), P("3895", BLACK, 0, 0, -30)]
    a += [P("3032", DGREY, 60, -8, 0), P("3032", DGREY, -60, -8, 0)]                                  # floor
    # nose
    a += [P("87087", RED, 110, -32, 30, Y270), P("87087", RED, 110, -32, -30, Y270), P("3004", RED, 110, -32, 0, Y90)]
    a += [P("98138", 46, 128, -22, 30, FRONT), P("98138", 46, 128, -22, -30, FRONT)]                    # headlamps
    a += [P("3010", RED, 90, -32, 0, Y90)]
    a += [P("3020", GREY, 100, -40, 0, Y90), P("15068", RED, 100, -40, 20, Y270), P("15068", RED, 100, -40, -20, Y270)]
    # cab
    a += [P("3829c01", BLACK, 50, -16, 0, Y270)]
    a += [P("3004", RED, 30, -32, 30), P("3004", RED, 30, -32, -30), P("3010", RED, 10, -32, 0, Y90)]
    a += [P("3005", RED, 70, -32, 30), P("3005", RED, 70, -32, -30)]
    a += [P("3023", WHITE, 30, -40, 30), P("3023", WHITE, 30, -40, -30), P("3710", WHITE, 10, -40, 0, Y90), P("3024", WHITE, 70, -40, 30), P("3024", WHITE, 70, -40, -30)]
    a += [P("3823", CLEAR, 60, -88, 0, Y270)]
    a += [P("3010", RED, 10, -64, 0, Y90), P("3010", RED, 10, -88, 0, Y90)]
    a += [P("3031", RED, 40, -96, 0)]
    a += [P("3069b", BLACK, 20, -104, 0, Y90), P("98138", 57, 20, -104, 30), P("98138", 57, 20, -104, -30)]   # light bar
    # bed and crane
    a += [P("3710", WHITE, -40, -16, 30), P("3710", WHITE, -40, -16, -30), P("3710", WHITE, -110, -16, 0, Y90)]
    a += [P("3003", BLACK, -40, -32, 0), P("3003", YEL, -40, -56, 0), P("3003", YEL, -40, -80, 0)]
    a += [P("3034", YEL, -100, -88, 0), P("3022", BLACK, -40, -96, 0)]
    a += [P("3062b", BLACK, -170, -80, 10), P("3062b", BLACK, -170, -56, 10), P("6141", RED, -170, -32, 10)]     # the tow cable
    wheels = []
    for x in (80, -80):
        w = [P("3707", BLACK, x, 10, 0, Y90)]
        for s in (1, -1):
            r = I if s > 0 else Y180
            w += [P("55982", WHITE, x, 10, 62 * s, r), P("58090", BLACK, x, 10, 62 * s, r)]
        wheels.append(w)
    return [("truck", a), ("front axle", wheels[0]), ("back axle", wheels[1])]


def animal(fur, dark, light, nose, tail, eye="14769p0p", mask=None):
    """Feet on y = 0, faces +x. Links: body, head, tail 1-4, legs front right / front left / back right / back left."""
    belly = lambda i, k: light if k in (-1, 0) else fur
    stripe = lambda i, k: dark if i in (-4, -2, 0, 2) else fur
    body = tile(box(-5, 4, -2, 2, fur), -80, PLATE) + tile(box(-5, 4, -2, 2, belly), -104, BRICK) + tile(box(-5, 4, -2, 2, fur), -128, BRICK, True)
    body += tile(box(-5, 4, -2, 2, stripe), -152, BRICK) + tile(box(-4, 4, -1, 1, stripe), -160, PLATE)
    eyes = {(7, k) for k in (-3, -2, 1, 2)}
    face = lambda i, k: None if (i, k) in eyes else (mask or fur) if i == 7 else fur
    top = lambda i, k: dark if k in (-1, 0) and i < 7 else fur
    muzz = lambda i, k: None if i == 7 and k in (-1, 0) else light if i == 7 else fur
    head = tile(box(4, 8, -3, 3, lambda i, k: light if i == 7 else fur), -128, BRICK) + tile(box(4, 8, -3, 3, muzz), -152, BRICK, True)
    head += [P("87087", light, 150, -152, 10, Y270), P("87087", light, 150, -152, -10, Y270)]
    head += tile(box(4, 8, -3, 3, face), -176, BRICK) + [P("87087", mask or fur, 150, -176, z, Y270) for z in (30, 50, -30, -50)]
    head += tile(box(4, 8, -3, 3, top), -200, BRICK, True)
    head += [P("3020", light, 168, -132, 0, (0, -1, 0, 0, 0, 1, -1, 0, 0)), P("3069b", nose, 176, -142, 0, FRONT), P("6141", light, 176, -122, 10, FRONT), P("6141", light, 176, -122, -10, FRONT)]
    head += [P(eye, WHITE, 168, -176, 40, FRONT), P(eye, WHITE, 168, -176, -40, FRONT)]
    for s in (1, -1):
        head += [P("3004", fur, 110, -224, 40 * s, Y90), P("3044b", dark, 110, -248, 40 * s)]
    tails = [[P("3941", tail[2 * i], -90, -152 - 48 * i - 24, 0), P("3941", tail[2 * i + 1], -90, -152 - 48 * i - 48, 0)] for i in range(4)]
    tails[3].append(P("553", tail[7], -90, -152 - 48 * 4 - 24, 0))
    legs = []
    for x, z in ((50, 30), (50, -30), (-70, 30), (-70, -30)):
        legs.append([P("3021", light, x + 10, -8, z), P("3003", light, x, -32, z), P("3003", fur, x, -56, z), P("3003", fur, x, -80, z)])
    return [("body", body), ("head", head)] + [(f"tail {i + 1}", t) for i, t in enumerate(tails)] + [(n, l) for n, l in zip(("leg fr", "leg fl", "leg br", "leg bl"), legs)]


# ---------------------------------------------------------------- Up Back: the vehicles, the parts you bolt on, the yard
BLUE, ORG, YELLOW, TORANGE, TYEL, BROWN, DTAN, TAN = 1, 25, 14, 57, 46, 70, 28, 19


def wheels(col, tyre="58090", rim="55982"):
    out = []
    for x in (80, -80):
        w = [P("3707", BLACK, x, 10, 0, Y90)]
        for s in (1, -1):
            r = I if s > 0 else Y180
            w += [P(rim, col, x, 10, 62 * s, r), P(tyre, BLACK, x, 10, 62 * s, r)]
        out.append(w)
    return out


def runner():
    """Number 47, after the blue rally truck in Up Back / Cross Country. Every deck that sticks out has free studs: those are the slots."""
    a = [P("3895", BLACK, 0, 0, 30), P("3895", BLACK, 0, 0, -30), P("3032", DGREY, 60, -8, 0), P("3032", DGREY, -60, -8, 0)]
    a += [P("3031", BLUE, 120, -16, 0), P("3031", BLUE, -120, -16, 0), P("3020", DGREY, 60, -16, 0, Y90), P("3020", DGREY, -60, -16, 0, Y90), P("3035", DGREY, 0, -16, 0, Y90)]
    # nose, doors, bed: one row of bricks
    a += [P("87087", BLUE, 110, -40, 30, Y270), P("87087", BLUE, 110, -40, -30, Y270), P("2877", BLACK, 110, -40, 0, Y90)]
    a += [P("98138", 46, 128, -30, 30, FRONT), P("98138", 46, 128, -30, -30, FRONT)]
    a += [P("3622", BLUE, 70, -40, z) for z in (30, -30)] + [P("3010", BLUE, x, -40, z) for x in (0, -80) for z in (30, -30)] + [P("3004", BLUE, -30, -40, 0, Y90)]
    a += [P("3829c01", BLACK, 30, -24, 0, Y270), P("2489", ORG, -80, -56, 0)]
    # the stripes run all the way round
    a += tile({c: v for c, v in box(-6, 6, -2, 2, lambda i, k: ORG if k in (-2, 1) else WHITE if i >= 2 else ORG if i == -2 else None).items()}, -48, PLATE)
    a += tile(box(-2, 4, -2, 2, lambda i, k: WHITE if (i >= 2 and k in (-1, 0)) or i < 2 and (k in (-2, 1) or i == -2) else BLUE if i >= 2 else None), -56, PLATE)
    a += [P("15068", BLUE, 100, -48, 20, Y270), P("15068", BLUE, 100, -48, -20, Y270)]
    # cab with its number
    for z, m, n4, n7 in ((30, Y180, 10, -10), (-30, I, -10, 10)):
        a += [P("3005pt4", WHITE, n4, -80, z, m), P("3005pt7", WHITE, n7, -80, z, m), P("3005", BLUE, 30, -80, z), P("3005", BLUE, 30, -104, z), P("3004", CLEAR, 0, -104, z)]
    a += [P("3010", BLUE, -30, -80, 0, Y90), P("3010", BLACK, -30, -104, 0, Y90), P("3823", CLEAR, 50, -104, 0, Y270), P("3032", WHITE, 0, -112, 0)]
    w = wheels(YELLOW)
    return [("runner", a), ("front axle", w[0]), ("back axle", w[1])]


def wrecker():
    """The red tow truck again, on a longer deck with free studs at the front, the back and both sides."""
    t = truck()
    a = [q for q in t[0][1] if not any(k in q for k in (" 3032.dat", " 3062b.dat", " 6141.dat", " 3710.dat")) or " 15 " in q[:6]]
    a[2:2] = [P("3032", DGREY, 100, -8, 0), P("3032", DGREY, -100, -8, 0), P("3035", DGREY, 0, -8, 0, Y90)]
    return [("wrecker", a), t[1], t[2]]


def digger():
    """A yellow digger on brick tracks. The tracks do not turn; the arm is one stiff piece."""
    a = []
    for z in (60, -60):
        a += [P("2456", BLACK, 0, 0, z), P("3660a", BLACK, 70, 0, z, Y270), P("3660a", BLACK, -70, 0, z, Y90), P("3006", DGREY, 0, -24, z)]
    a += [P("3035", BLACK, x, -32, 0, Y90) for x in (0, 80, -80)] + [P("3032", DGREY, -20, -40, 0)]
    a += tile(box(-4, 0, -2, 2, YELLOW), -64, BRICK) + tile(box(-4, 0, -2, 2, lambda i, k: BLACK if i == -4 else YELLOW), -88, BRICK, True) + [P("3031", YELLOW, -40, -96, 0)]
    a += [P("3003", YELLOW, 20, -64, -20), P("3003", CLEAR, 20, -88, -20), P("3003", CLEAR, 20, -112, -20), P("3022", YELLOW, 20, -120, -20)]
    a += [P("3003", BLACK, 20, y, 20) for y in (-64, -88)] + [P("3003", YELLOW, 20, -112, 20), P("3832", YELLOW, 100, -120, 20), P("3832", YELLOW, 100, -128, 20), P("3034", BLACK, 80, -136, 20)]
    a += [P("3003", YELLOW, 180, -112, 20), P("3003", DGREY, 180, -88, 20), P("3003", YELLOW, 180, -64, 20), P("3795", DGREY, 180, -40, 20, Y90)]
    a += [P("3039", BLACK, 190, -16, z, Y270) for z in (-20, 20, 60)]
    return [("digger", a)]


def extras():
    """Things to bolt on. Each stands on a 2 x 4 plate and looks along +x, away from the vehicle; bottom of the plate at y = 0."""
    base = [P("3020", DGREY, 0, -8, 0, Y90)]
    jet = base + [q for z in (20, -20) for q in (P("22885", BLACK, -10, -48, z, Y270), P("3941", WHITE, 24, -28, z, FRONT), P("3941", 4, 48, -28, z, FRONT), P("4740", DGREY, 56, -28, z, FRONT))]
    plow = base + [P("3034", BLACK, 0, -16, 0, Y90)] + [P("3039", YELLOW if i % 2 else BLACK, -10, -40, -60 + 40 * i, Y270) for i in range(4)] + [P("2431", YELLOW, -10, -48, z, Y90) for z in (40, -40)]
    wing = base + [P("3004", BLACK, 0, -32, z) for z in (30, -30)] + [P("3832", ORG, 0, -40, 0, Y90), P("6636", WHITE, 10, -48, 0, Y90)] + [P("3004", BLUE, 0, -64, z) for z in (90, -90)] + [P("3069b", ORG, 0, -72, z) for z in (90, -90)]
    lamp = base + [P("30414", BLACK, 10, y, 0, Y270) for y in (-32, -56)] + [P("98138", TYEL, 28, y, z, FRONT) for y in (-22, -46) for z in (-30, -10, 10, 30)] + [P("2431", BLACK, 10, -64, 0, Y90)]
    return [("jet", jet), ("plow", plow), ("wing", wing), ("lamp", lamp)]


def jump():
    """A dirt jump, 16 long, 8 wide, 3 bricks high, along x."""
    a = []
    for z in (40, -40):
        for s in (1, -1):
            for k in range(3):
                a.append(P("3297", (DTAN, TAN, DTAN)[(k + (z > 0)) % 3], -s * (110 - 40 * k), -24 * (k + 1) + 0, z, Y90 if s > 0 else Y270))
    mud = lambda i, k: TAN if (i * 7 + k * 5) % 11 == 0 else DTAN
    return a + tile(box(-5, 5, -4, 4, DTAN), -24, BRICK) + tile(box(-3, 3, -4, 4, DTAN), -48, BRICK) + tile(box(-1, 1, -4, 4, mud), -72, BRICK)


def shed():
    """The shed in the yard: 12 x 8 studs of brown brick, a red roof, an open door towards +z."""
    a, wood = [], (lambda i, k: (BROWN, 484, 6)[(i * 5 + k * 3) % 3])
    for r in range(6):
        y = -24 * (r + 1)
        ring = {(i, k) for i in range(-6, 6) for k in range(-4, 4) if i in (-6, 5) or k in (-4, 3)}
        door = {(i, 3) for i in range(-3, 3)} if r < 4 else {(i, 3) for i in range(-4, 3)} if r == 4 else set()
        c = (BROWN, 484, 6)[r % 3]
        a += tile({q: c for q in ring - door}, y, BRICK, r % 2 == 1)
        if r == 4:
            a += [P("3005pt" + ch if ch != " " else "3005", WHITE, 50 - 20 * i, y, 70, Y180) for i, ch in enumerate("up back")]
    y = -24 * 7
    for i, x in enumerate((-120, -40, 40, 120)):
        c = lambda j: (4, 4, 320)[(i + j) % 3]
        a += [P("3297", c(0), x, y, 70, Y180), P("3297", c(1), x, y, -70), P("3297", c(2), x, y - 24, 30, Y180), P("3297", c(3), x, y - 24, -30), P("3037", c(4), x, y - 48, 10, Y180), P("3037", c(5), x, y - 48, -10), P("3041", c(6), x, y - 72, 0)]
    return a


SLOTS = {"runner": {"front": [140, -16, 0], "back": [-140, -16, 0], "left": [0, -16, 60], "right": [0, -16, -60], "roof": [-10, -112, 0]},
         "wrecker": {"front": [140, -8, 0], "back": [-140, -8, 0], "left": [0, -8, 60], "right": [0, -8, -60], "roof": [50, -96, 0]},
         "digger": {"front": [100, -32, 0], "back": [-100, -32, 0], "left": [0, -32, 60], "right": [0, -32, -60], "roof": [-40, -96, 0]}}


# ---------------------------------------------------------------- Cerebro: a head with gumballs for a brain
SIZE = {(8, 16): "92438", (4, 8): "3035", (2, 8): "3034", (1, 8): "3460", (1, 6): "3666", (2, 3): "3021", (1, 1): "3024", (2, 4): "3020"}
BRK = {(2, 8): "3007", (1, 8): "3008", (2, 4): "3001", (1, 6): "3009", (1, 4): "3010", (1, 2): "3004", (1, 1): "3005", (2, 2): "3003"}
TIL = {(2, 4): "87079", (1, 8): "4162", (2, 2): "3068b"}


def cerebro():
    """A gumball machine you work by its tongue. Studs: x across, z towards you, y up. The head is 8 wide. Gumballs (12.7 mm, 1.6 studs)
    wait in a slab 2 deep behind clear bricks. Two 45 degree slopes lead them to a 2 x 2 hole over the
    tongue. The left slope starts two bricks higher, over a straight wall: with level slopes two gumballs lean on each other over the
    hole and stay there. The tongue is a drawer with a
    2 x 2 pocket that has no floor. Pull it 3.4 studs: the pocket passes the end of the bed and its one gumball drops in the tray, while the back
    of the tongue closes the hole. The order of the list is the order you build in."""
    YELLOW, BLUE, MOUTH, TONGUE, CLR = 14, 1, 320, 4, 43

    def b(table, col, x0, x1, z0, z1, top):
        w, d = x1 - x0, z1 - z0
        return P(table[(min(w, d), max(w, d))], col, 10 * (x0 + x1), -20 * top, -10 * (z0 + z1), I if w >= d else Y90)

    def slope(col, side, x, top):                       # x = middle of its stud row; the slope falls to the middle of the head
        return P("3039", col, 20 * side * x, -20 * top, -40, Y90 if side > 0 else Y270)
    body = [b(SIZE, 72, -4, 4, -7, 9, .4)] + [b(BRK, BLUE, x, x + 2, -4, 4, 1.6) for x in (-4, 2)] + [b(BRK, BLUE, -2, 2, z, z + 2, 1.6) for z in (-4, 2)] \
        + [b(BRK, BLUE, -4, 4, z, z + 2, 2.8) for z in (-4, -2, 0, 2)]
    jaw = [b(TIL, WHITE, x, x + 2, z, z + 4, 3.2) for x in (-2, 0) for z in (-4, 0)] + [b(BRK, YELLOW, x, x + 2, -4, 4, 4) for x in (-4, 2)] \
        + [b(SIZE, YELLOW, x, x + 2, -4, 4, t) for t in (4.4, 4.8) for x in (-4, 2)]
    tongue = [b(BRK, TONGUE, -2, 2, z, z + 2, 4.4) for z in (-3, -1, 3)] + [b(BRK, TONGUE, x, x + 1, 1, 3, 4.4) for x in (-2, 1)] \
        + [b(TIL, TONGUE, x, x + 1, -3, 5, 4.8) for x in (-2, 1)] + [b(TIL, TONGUE, -1, 1, 3, 5, 4.8), b(TIL, TONGUE, -1, 1, -3, 1, 4.8)]
    lip = [b(SIZE, YELLOW, -4, 4, -4, 0, 5.2), b(SIZE, YELLOW, -4, 4, 0, 1, 5.2)] + [b(SIZE, YELLOW, x, x + 3, 1, 3, 5.2) for x in (-4, 1)] \
        + [b(SIZE, YELLOW, x, x + 1, 3, 4, 5.2) for x in (-4, 3)] + [b(SIZE, MOUTH, -3, 3, 3, 4, 5.2)]
    face = [b(BRK, YELLOW, x, x + 1, 3, 4, 6.4) for x in (-4, 3)] + [b(BRK, MOUTH, x, x + 1, 3, 4, 6.4) for x in (-3, 2)] + [b(BRK, YELLOW, -2, 2, 3, 4, 6.4)] \
        + [b(BRK, YELLOW, x, x + 1, 3, 4, 7.6) for x in (-4, 3)] + [b(BRK, YELLOW, -1, 1, 3, 4, 7.6)] + [P("11211", YELLOW, x, -152, -70) for x in (-40, 40)] + [b(BRK, YELLOW, -3, 3, 3, 4, 8.8)] \
        + [b(BRK, YELLOW, x, x + 1, 3, 4, 8.8) for x in (-4, 3)] + [b(BRK, YELLOW, -4, 4, 3, 4, 10)] \
        + [P("4032a", WHITE, x, -152, -88, EYE) for x in (-40, 40)] + [P("98138", BLACK, x, -142, -96, EYE) for x in (-30, 30)]
    funnel = [b(BRK, YELLOW, -4, 4, 0, 1, t) for t in (6.4, 7.6, 10)] + [b(BRK, YELLOW, -3, 3, 0, 1, 8.8)] + [b(BRK, YELLOW, x, x + 1, 0, 1, 8.8) for x in (-4, 3)] \
        + [b(BRK, YELLOW, 3, 4, 1, 3, t) for t in (6.4, 8.8, 10)] + [slope(ORANGE, 1, 2.5, 6.4), slope(ORANGE, 1, 3.5, 7.6)] \
        + [b(BRK, YELLOW, -4, -3, 1, 3, t) for t in (6.4, 7.6, 8.8)] + [b(BRK, ORANGE, -3, -1, 1, 3, t) for t in (6.4, 7.6)] + [slope(ORANGE, -1, 2.5, 8.8), slope(ORANGE, -1, 3.5, 10)]
    brain = []
    for n, t in enumerate((11.2, 12.4, 13.6, 14.8)):
        if n % 2:
            brain += [b(BRK, CLR, -3, 3, z, z + 1, t) for z in (0, 3)] + [b(BRK, CLR, x, x + 1, 0, 4, t) for x in (-4, 3)]
        else:
            brain += [b(BRK, CLR, -4, 4, z, z + 1, t) for z in (0, 3)] + [b(BRK, CLR, x, x + 1, 1, 3, t) for x in (-4, 3)]
    tray = [b(TIL, WHITE, x, x + 2, 4, 8, .8) for x in (-2, 0)] + [b(BRK, TONGUE, x, x + 1, 4, 8, 1.6) for x in (-3, 2)] + [b(BRK, TONGUE, -3, 3, 8, 9, 1.6)]
    return [("body", body), ("jaw", jaw), ("tongue", tongue), ("lip", lip), ("funnel", funnel), ("face", face), ("brain", brain), ("tray", tray)]


# loose parts for the page where you make your own
LOOSE = [("3001", 4), ("3003", 1), ("3010", 43), ("3004", 14), ("3020", 10), ("3039", 25), ("3009", 43), ("3005", 14), ("3023", 15), ("3941", 5), ("3008", 43), ("3022", 0)]


def write(name, title, links, note, **more):
    lib = Library(DEFAULT_LIB)
    body = [f"0 FILE {name}.mpd", f"0 {title}", f"0 Name: {name}.mpd", "0 Author: LEONIDAS viewer/toys.py (placed by code on the stud grid; not a verified build)"]
    body += [f"1 16 0 0 0 1 0 0 0 1 0 0 0 1 link_{i}.ldr" for i in range(len(links))] + ["0 NOFILE"]
    for i, (n, ls) in enumerate(links):
        body += [f"0 FILE link_{i}.ldr", f"0 link {n}", f"0 Name: link_{i}.ldr"] + ls + ["0 NOFILE"]
    for key, text in pack(lib, refs("\n".join(l for _, ls in links for l in ls))):
        key = "parts/" + key if key.startswith("s/") else "p/" + key if key.startswith("48/") else key     # where three.js looks for them
        body += [f"0 FILE {key}", text, "0 NOFILE"]
    for ext in (".mpd", ".mpd.txt"):   # the same file twice: GitHub Pages compresses .txt but not .mpd
        open(os.path.join(HERE, "data", name + ext), "w").write("\n".join(body) + "\n")
    eye4 = [[1.0 if a == b else 0.0 for b in range(4)] for a in range(4)]
    json.dump({"id": name, "title": title, "note": note, "links": [n for n, _ in links], "link_rest_T": {n: eye4 for n, _ in links}, "custom": [], "static": True,
               "pieces": sum(len(l) for _, l in links), **more}, open(os.path.join(HERE, "data", name + ".json"), "w"), indent=1)
    json.dump({"id": name, "title": title, "assemblies": []}, open(os.path.join(HERE, "data", name + ".steps.json"), "w"))
    print(name, sum(len(l) for _, l in links), "parts")


if __name__ == "__main__":
    note = "Real LDraw parts on the stud grid. Not built by hand."
    write("truck", "Little red tow truck", truck(), note)
    subprocess.run([sys.executable, os.path.join(HERE, "steps.py"), "truck"], check=True)
    write("cat", "Brick cat", animal(ORANGE, 484, WHITE, 13, [25, 484, 25, 484, 25, 484, 15, 15]), note)
    write("raccoon", "Brick raccoon", animal(GREY, DGREY, WHITE, 0, [71, 0, 71, 0, 71, 0, 71, 0], mask=BLACK), note)
    write("props", "Trees, flowers, a fence, a brick", [("pine", [P("3471", 2, 0, -8, 0)]), ("tree", [P("3470", 10, 0, -8, 0)]), ("small pine", [P("2435", 288, 0, -8, 0)]),
          ("flowers", [P("4728", 14, 0, -24, 0)]), ("fence", [P("30055", 15, 0, -48, 0)]), ("brick", [P("3001", 16, 0, 0, 0)])], note)
    for k, title, f in (("runner", "Number 47", runner), ("wrecker", "Red wrecker", wrecker), ("digger", "Yellow digger", digger)):
        write(k, title, f(), note, slots=SLOTS[k])
        subprocess.run([sys.executable, os.path.join(HERE, "steps.py"), k], check=True)
    write("upback", "Up Back yard: parts to bolt on, a jump, the shed, autumn trees", extras() + [("jump", jump()), ("shed", shed()), ("stand", [P("3001", TAN, x, y, 0, Y90) for x in (-70, 70) for y in (-24, -48)])]
          + [(f"tree {c}", [P("3470", c, 0, -8, 0)]) for c in (25, 4, 14)] + [("barrel", [P("2489", ORG, 0, -40, 0)])], note)
    write("cerebro", "Cerebro, a gumball machine with a tongue", cerebro(), "Real LDraw parts on the stud grid. Tried only in the page's own ball physics. Not built by hand.")
    write("loose", "Loose parts", [(p, [P(p, c, 0, 0, 0)]) for p, c in LOOSE], note)
