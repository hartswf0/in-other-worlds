#!/usr/bin/env python3
"""Uncle Chip as a bonsai, from ONE LEGO Bonsai Tree box (10281).

A head grows in the black pot on the slatted stand. The beard is roots. The smoke is a branch with white leaves, and it blossoms.
Run: python3 -B bust.py   (needs the LDraw library)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, FACE, spin, check, tips  # noqa: E402
from big import elbow, STAND  # noqa: E402
from grow import Grower, Cloud  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, PALE, SKIN, OLIVE, PINK, MAGENTA, STONE, RED = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 72, 4


def stand(b):
    b.step("stand", "The stand. Two long bricks, then plates.")
    for x in (-170, 170):
        b.at("3008", BROWN, x, 0, 0, 90)
    for x in (-10, 10):
        b.at("3460", DARK, x, 0, 2, 90)
    for x in (-100, 100):
        for z, c in ((-70, BROWN), (-10, STONE), (10, STONE), (70, BROWN)):
            b.at("4477", c, x, z, 3)
    b.step("slats", "Slats. Leave a gap between them.")
    for x in (30, 70, 110, 150, 190):
        for s in (-1, 1):
            b.at("6636", BROWN, s * x, -60, 4, 90)
            if x in (30, 110, 190):
                b.at("6636", BROWN, s * x, 60, 4, 90)


def pot(b):
    b.step("pot", "The pot. Round feet, four long plates and two bricks.")
    for n in (4, 5, 6):
        b.at("4032a", DARK, 0, 0, n)
    for z in (-60, -20, 20, 60):
        b.at("2445", BLACK, 0, z, 7)
    for x in (-100, 100):
        for z in (-60, 60):
            for n in (6, 5):
                b.at("4032a", DARK, x, z, n)
        b.at("2456", BROWN, x, 0, 8, 90)
    b.step("walls", "The walls. The side studs point out.")
    for x in (-80, 80):
        b.at("30414", GREY, x, -70, 8)
        b.at("30414", GREY, x, 70, 8, 180)
        for z in (-70, 70):
            b.at("3460", DARK, x, z, 11)
    b.step("pot sides", "Black tiles on all four sides.")
    for x in (-120, -40, 40, 120):
        b.on("front", "87079", BLACK, x, 68, 80)
        b.on("back", "87079", BLACK, x, 68, 80)
    b.step("rim", "The rim of the pot. The low side is on the outside.")
    for s in (-1, 1):
        b.at("3795", DARK, 140 * s, 0, 11, 90)
        b.at("30414", GREY, 150 * s, 0, 8, -90 * s)
    for x in (-140, -100, -60, -20, 20, 60, 100, 140):
        b.at("15068", BLACK, x, -60, 12)
        b.at("15068", BLACK, x, 60, 12, 180)
    for f in ("left", "right"):
        for z in (-40, 40):
            b.on(f, "87079", BLACK, z, 68, 160)


def row(b, n, front, back, sides):
    for p, c, x in front:
        b.at(p, c, x, -30, n)
    for p, c, x in back:
        b.at(p, c, x, 10, n, 0 if p == "30137" else 180)
    b.at("87609", STONE, 0, -30, n + 3)
    for x in (-20, 20):
        b.at("3023", BROWN, x, 10, n + 3)
    for x in (-30, 30):
        b.at("35480", LEAF, x, 0, n + 4, 90)
    if sides:
        for x in (-50, 50):
            b.at("3700", BROWN, x, -20, n, 90)


def body(b):
    b.step("trunk", "The trunk stands in the pot.")
    for z in (-30, 10):
        for n in (8, 11):
            b.at("3008", BROWN, 0, z, n)
    for z in (-20, 20):
        b.at("3832", BROWN, 0, z, 14)
    b.at("41769", BROWN, 20, 0, 15)
    b.at("41770", BROWN, -20, 0, 15)
    side, two, log = [("30414", GREY, 0)], [("3700", BROWN, -20), ("3700", BROWN, 20)], [("30137", BROWN, 0)]
    b.step("neck", "The neck. The side studs look at you.")
    for x in (-20, 20):
        b.at("3004", BROWN, x, -30, 16)
    for x in (-30, -10, 10, 30):
        b.at("3005", GREY, x, 10, 16)
    row(b, 19, side, log, False)
    b.step("jaw", "The low half of the head.")
    row(b, 24, two, log, True)
    row(b, 29, two, log, True)
    b.step("head", "The high half of the head.")
    row(b, 34, side, log, True)
    row(b, 39, side, [("32064a", DARK, x) for x in (-20, 20)], True)
    row(b, 44, side, [("32064a", DARK, -20), ("87087", BROWN, 10)], False)


def lock(b, x, y, d, a, part="6636", hold=50):      # a tile that hangs from one stud at x, y and leans by a degrees
    t = np.radians(a)
    b.on("front", part, BROWN, x + hold * np.sin(t), y - hold * np.cos(t), d, 90 - a)


def face(b):
    on = lambda p, c, x, y, d, t=0: b.on("front", p, c, x, y, d, t)
    b.step("face", "The face starts here. Six long plates.")
    for y in range(286, 387, 20):
        on("3460", DARK, 0, y, 40)
    b.step("chin", "The beard starts here. Each plate is shorter than the last one.")
    on("3832", BROWN, 0, 256, 40)
    on("3832", BROWN, 0, 216, 40)
    for x in (-40, 40):
        for d in (48, 56):
            on("3023", DARK, x, 246, d)
        on("24866", LEAF, x * 3 / 4, 246, 64)
        on("24866", LEAF, x * 7 / 4, 226, 48)
    for d in (48, 56, 64, 72):
        on("35480" if d < 64 else "3023", LEAF if d < 64 else BROWN, 0, 226, d)
    for x in (-10, 10):
        on("99563", BROWN, x, 176, 40, 90)
        on("98138", SKIN, x, 246, 48)
        on("99563", BROWN, 3 * x, 176, 40, 90)
    b.step("skin", "Skin. Round tiles.")
    for x in range(-70, 71, 20):
        for y in range(306, 387, 20):
            if abs(x) < 15 and y < 350 or 320 < y < 370 and abs(x) > 15 or y == 386 and abs(x) in (30, 50):
                continue
            on("98138", SKIN, x, y, 48)
    b.step("eyes", "Eyes. Put grey plates above and below them.")
    for s in (-1, 1):
        on("98138", OLIVE, 50 * s, 346, 48)
        for y in (326, 366):
            on("3623", GREY, 50 * s, y, 48)
        for x in (30, 70):
            on("24866", LEAF, x * s, 346, 48)
        on("11477", DARK, 40 * s, 386, 48, -90 * s)
    on("3023", BROWN, 0, 346, 48)
    b.step("glasses", "Round white glasses. Build a ring for each eye.")
    for s in (-1, 1):
        on("27263", WHITE, 70 * s, 366, 56, 90 if s < 0 else 180)
        on("27263", WHITE, 30 * s, 326, 56, 270 if s < 0 else 0)
        on("6141", WHITE, 30 * s, 366, 56)
        on("6141", WHITE, 70 * s, 326, 56)
    on("3023", WHITE, 0, 346, 56)
    b.step("nose", "The nose.")
    for s in (-1, 1):
        on("92280", SKIN, 10 * s, 316, 48, 90)
    b.step("beard", "The beard. Each lock turns to the middle.")
    on("99563", BROWN, -90, 256, 48, 90)
    for s in (-1, 1):
        lock(b, 90 * s, 206, 48, -30 * s, "63864", 20)
        lock(b, 70 * s, 226, 56, -16 * s)
        lock(b, 50 * s, 246, 64, -4 * s)
        lock(b, 30 * s, 246, 72, 0)
        lock(b, 10 * s, 226, 80, 0)
    b.step("moustache", "Moustache. The low ends are on the outside.")
    for s in (-1, 1):
        on("3021", BLACK, 30 * s, 276, 48)
        on("15068", BROWN, 20 * s, 276, 56, -90 * s)
        on("15068", BROWN, 60 * s, 276, 56, -90 * s)


Z = -20


def hat(b):
    b.step("brim", "The brim of the straw hat. The ends are round.")
    for z in (-30, -10):
        b.at("3460", DARK, 0, z, 49)
    b.at("3036", TAN, 0, Z, 50, 90)
    for x, z, t in ((70, 10, 0), (70, -10, 90), (-70, -10, 180), (-70, 10, -90)):
        b.at("30357", BROWN, x, Z + z, 50, t)
    b.at("3036", TAN, 0, Z, 51)
    b.step("crown", "The high part of the hat. The studs point out.")
    for i in range(3):
        b.at("30503", BROWN, 0, Z, 52 + i, 90 * i)
    for x, z, t in ((0, -50, 0), (0, 50, 180), (50, 0, -90), (-50, 0, 90)):
        b.at("30414", BROWN, x, Z + z, 52, t)
    b.at("11213", TAN, 0, Z, 55)
    b.at("4032a", DARK, 0, Z, 56)
    b.step("straw", "Straw. Round tiles go on the hat.")
    for x in range(-50, 51, 20):
        for z in range(-50, 51, 20):
            if abs(x) + abs(z) < 70:
                b.at("98138", TAN, x, Z + z, 57 if abs(x) + abs(z) == 20 else 56)
    for f, u, d in (("front", 0, 60 - Z), ("back", 0, 60 + Z), ("left", Z, 60), ("right", Z, 60)):
        for i in (-30, -10, 10, 30):
            b.on(f, "98138", TAN, u + i, 430, d)
    b.step("brim straw", "Straw on the ends of the brim.")
    for s in (-1, 1):
        for x, z in ((110, 30), (110, 10), (110, -30), (110, -10), (90, -50)):
            b.at("98138", TAN, s * x, Z + z, 51)


def branch(b):
    b.step("branch", "A branch grows out of the pot. Two elbows.")
    axle = lambda: b.raw("32062", RED, (0, 0, 0), STAND)
    elbow(b, 100, 88, 20, 0)
    axle()
    b.at("4032a", DARK, 0, 0, 0)
    elbow(b, 0, 8, 0, 180)
    axle()
    b.at("4032a", DARK, 0, 0, 0)
    b.step("branch 2", "Two more elbows.")
    elbow(b, 0, 8, 0, 180)
    axle()
    b.at("4032a", DARK, 0, 0, 0)
    elbow(b, 0, 8, 0, 180)
    axle()
    b.at("4032a", GREEN, 0, 0, 0)
    b.frame(np.eye(3), b.O)
    b.at("99207", BLACK, 0, -10, 1)
    b.frame(np.eye(3), np.zeros(3))


def smoke(b):
    b.step("smoke", "Smoke. White leaves grow on the branch.")
    g = Grower(b)
    start = [s for s, d in g.ps[-1]["studs"] if d[2] < -.9]
    start += [np.array([90, -266, -48.]), np.array([90, -246, -48.])]
    cl = Cloud([(120, 272, 30), (165, 300, 40), (205, 335, 55), (235, 390, 60), (225, 450, 62), (175, 500, 55), (120, 530, 35)], (-150, 400), .03)
    n = g.leaves(start, cl, 40, per=14, name=lambda i: (f"smoke {i + 1}", "More smoke. Put leaves on the free studs."))
    b.step("blossom", "The smoke blossoms. Push the flowers into the open studs.")
    hi = lambda p, s, d: p["id"] == "2423" and d[2] < -.9
    f = g.blossom("32606", MAGENTA, 18, lambda s: (int(s[0] * 7 + s[1] * 3) * 7919) % 101 + s[1] * .6, hi)
    k = g.blossom("33320", PINK, 26, lambda s: (int(s[0] * 5 + s[1] * 11) * 7919) % 101 + s[1] * .8, hi)
    print("leaves", n, "flowers", f, "frogs", k)
    return g


def garden(b):
    b.step("moss", "Moss and earth. Fill the pot.")
    g = Grower(b)
    low = lambda p, s, d: d[1] < -.9 and -s[1] < 135 and -s[1] > 85 and abs(s[2]) < 45
    print("moss", g.blossom("32607", LEAF, 14, lambda s: (int(s[0] * 5 + s[2] * 11) * 7919) % 101, low), g.blossom("98138", PALE, 30, lambda s: (int(s[0] * 5 + s[2] * 11) * 7919) % 101, low))


def chip():
    b = Build()
    stand(b)
    pot(b)
    body(b)
    face(b)
    hat(b)
    b.step("shoulders", "Two big roots go over the ends of the pot.")
    for s in (-1, 1):
        b.at("30099", BROWN, 90 * s, -10, 12, 0 if s > 0 else 180)
        for x in (70, 90):
            b.at("60477", DARK, x * s, -30, 15)
    branch(b)
    garden(b)
    smoke(b)
    return "giant-chip", "Uncle Chip", "two builders", b.steps


if __name__ == "__main__":
    name, title, who, build = chip()
    build = [s for s in build if s[2]]
    ps, bad, need, links = check(build)
    print(name, len(ps), "parts", len(build), "steps", tips(ps))
    print("\n".join(x[:200] for x in bad[:30]) or "check: every part is in the box, every part is held, no two parts share a place", len(bad))
    from onebox import BOX
    used = {}
    for p in ps:
        used[p["id"], p["col"]] = used.get((p["id"], p["col"]), 0) + 1
    print("left:", " ".join(f"{p}/{k}:{n - used.get((p, k), 0)}" for (p, k), n in BOX.items() if n > used.get((p, k), 0)))
    if len(sys.argv) > 1:
        open(sys.argv[1], "w").write("\n".join(l for _, _, ls in build for l in ls) + "\n")
