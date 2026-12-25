#!/usr/bin/env python3
"""Two big builds for gifts.html, each from ONE LEGO Bonsai Tree box (10281). One at a time.

  data/gift-chip.*  Uncle Chip: a frontier man who is half a tree. Black hat, black coat, bark, a beard of white leaves
  data/gift-ship.*  The leaf ship: black hull, sails of white leaves, a crew of pink frogs
Run: python3 -B big.py [chip|ship]   (needs the LDraw library)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, R45, E2, spin, check, tips  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, SKIN, CHEEK, OLIVE, PINK, ROSE, RED = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 4


TURN = R45 @ np.diag([1., -1, 1])       # the frame at the far end of an elbow: up is out of the elbow
STAND = np.array([[0, -1., 0], [1, 0, 0], [0, 0, 1]])      # an axle on its end


def elbow(b, x, y, z, turn, down=False):
    """One 45 degree elbow with its foot at x, y, z (LDU, y up). The frame moves to its far end and looks out of it."""
    R = np.diag([1., -1, -1]) @ spin(turn) if down else spin(turn)
    b.raw("65473", BROWN, (x, -y, z), R)
    b.frame(b.M @ R @ TURN, b.M @ (R @ E2 + np.array([x, -y, z])) + b.O)


def chip():
    b = Build()
    b.step("ground", "The mesa. Two big plates.")
    for s in (-1, 1):
        b.at("3036", TAN, 60 * s, 0, 0, 90)
    b.at("4477", BROWN, 0, 70, 1)
    b.step("feet", "Feet. They hold the two plates together.")
    for s in (-1, 1):
        b.at("30503", BROWN, 60 * s, -40, 1, 180 if s < 0 else 90)
        for z in (10, 30):
            b.at("3023", DARK, 60 * s, z, 1)
    b.step("toes", "Toes. Four small round slopes.")
    for x in (-90, -70, 70, 90):
        b.at("11477", DARK, x, -60, 2, 0)
    b.step("low legs", "Legs. Logs on the outside.")
    for s in (-1, 1):
        b.at("30137", BROWN, 70 * s, 0, 2, 90)
        for z in (-20, 20):
            b.at("3700", BROWN, 50 * s, z, 2, 90)
        for z in (-30, -10, 10, 30):
            b.at("3023", BROWN, 60 * s, z, 5)
    b.step("high legs", "Legs. The same again.")
    for s in (-1, 1):
        b.at("30137", BROWN, 70 * s, 0, 6, 90)
        for z in (-20, 20):
            b.at("3700", BROWN, 50 * s, z, 6, 90)
    b.step("hips", "Hips. Four long plates join the legs.")
    for z in (-30, -10, 10, 30):
        b.at("3460", DARK, 0, z, 9)
    b.step("belly", "Belly. The studs point out.")
    b.at("35044", BROWN, -40, 0, 10, -90)
    b.at("35044", BROWN, 40, 0, 10, 180)
    for x in (-40, 40):
        b.at("30414", GREY, x, -30, 11)
        b.at("30414", GREY, x, 30, 11, 180)
    for z in (-10, 10):
        b.at("3008", BROWN, 0, z, 11)
    b.step("ribs", "Ribs. The brackets on the sides hold the bark.")
    for z in (-20, 20):
        b.at("44728", BROWN, 70, z, 14, -90)
        b.at("44728", BROWN, -70, z, 14, 90)
        for x in (-30, -10, 10, 30):
            b.at("3023", BROWN, x, z, 14, 90)
    for z in (-30, -10, 10, 30):
        b.at("3460", DARK, 0, z, 15)
    b.step("chest", "Chest. The studs point out.")
    for x in (-40, 40):
        b.at("30414", GREY, x, -30, 16)
        b.at("30414", GREY, x, 30, 16, 180)
    for z in (-10, 10):
        b.at("3008", BROWN, 0, z, 16)
    b.step("shoulders", "Shoulders. One long plate to each side.")
    b.at("3832", BROWN, -60, 0, 19)
    b.at("4032a", DARK, 60, 0, 19)
    for z in (-30, 30):
        b.at("3460", DARK, 0, z, 19)
        b.at("3460", DARK, 0, z, 20)
    b.at("3832", BROWN, 60, 0, 20)
    b.at("4032a", DARK, -60, 0, 20)
    b.step("neck", "The low half of the head.")
    b.at("30414", BROWN, 0, -30, 21)
    b.at("30414", BROWN, 0, 30, 21, 180)
    b.at("2456", BROWN, 0, 0, 21)
    b.at("30503", BROWN, 0, 0, 24, 0)
    b.at("30503", BROWN, 0, 0, 25, 180)
    b.step("head", "The high half of the head.")
    b.at("30414", BROWN, 0, -30, 26)
    b.at("30414", BROWN, 0, 30, 26, 180)
    b.at("2456", BROWN, 0, 0, 26)
    b.step("brow", "Brow. It keeps the sun off the eyes.")
    for z in (-40, 40):
        b.at("3795", DARK, 0, z, 29)
    for x in (-50, -10, 10, 50):
        b.at("15573", BROWN, x, 0, 29, 90)
    b.step("shirt", "Bark on the front. Four short planks.")
    for x in (-30, -10, 10, 30):
        b.on("front", "63864", BROWN, x, 82, 40, 90)
    b.step("side bark", "Bark on the sides. The ends are not level.")
    for f in ("left", "right"):
        for z, y in ((-30, 100), (-10, 80), (10, 80), (30, 100)):
            b.on(f, "6636", BROWN, z, y, 84, 90)
    b.step("coat", "Coat. Black and smooth. Leave the front open.")
    for y in (72, 152):
        for x in (-60, 60):
            b.on("front", "87079", BLACK, x, y, 40, 90)
    b.step("coat back", "The back of the coat.")
    for y in (72, 152):
        for x in (-60, -20, 20, 60):
            b.on("back", "87079", BLACK, x, y, 40, 90)
    b.step("eyes", "Eyes. A leaf ring and a pale tile.")
    for x in (-30, 30):
        b.on("front", "24866", LEAF, x, 222, 40)
        b.on("front", "98138", SKIN, x, 222, 48)
    b.step("nose", "Nose. The thick end is down.")
    b.on("front", "93606", DARK, 0, 192, 40, 0)
    b.step("beard root", "The beard starts here. Three white leaves.")
    b.on("front", "15573", BROWN, 0, 142, 40)
    for d in (48, 56):
        b.on("front", "6141", WHITE, 0, 142, d)
    for x in (-30, 30):
        b.on("front", "6141", WHITE, x, 142, 40)
        b.on("front", "2423", WHITE, x, 142, 48)
    b.on("front", "2423", WHITE, 0, 142, 64)
    b.step("beard", "The beard grows. Three more leaves on the ends.")
    for x in (-30, 30):
        b.on("front", "2423", WHITE, x, 82, 56)
    b.on("front", "2423", WHITE, 0, 82, 72)
    b.step("moustache", "Moustache. One leaf to each side.")
    for s in (-1, 1):
        for d in (40, 48):
            b.on("front", "6141", WHITE, 30 * s, 182, d)
        b.on("front", "2423", WHITE, 30 * s, 182, 56, -56 * s)
    b.step("hair", "Long hair at the back.")
    for s in (-1, 1):
        b.on("back", "35480", LEAF, 20 * s, 222, 40)
        b.on("back", "2423", WHITE, 30 * s, 222, 48, 12 * s)
    b.step("brim", "Brim of the hat. Four long plates.")
    for z in (-20, 20):
        b.at("2445", BLACK, 0, z, 30)
    for z in (-60, 60):
        b.at("3832", BROWN, 0, z, 30)
    b.step("brim edge", "The edge of the hat. It slopes down on every side.")
    for x in (-80, -40, 0, 40, 80):
        b.at("15068", BLACK, x, -60, 31, 0)
        b.at("15068", BLACK, x, 60, 31, 180)
    for z in (-20, 20):
        b.at("15068", BLACK, 100, z, 31, -90)
        b.at("15068", BLACK, -100, z, 31, 90)
    b.step("crown", "The high part of the hat.")
    for x in (-70, 70):
        for z in (-20, 20):
            b.at("99563" if x < 0 or z > 0 else "15573", BROWN, x, z, 31, 90)
    for z in (-30, 30):
        b.at("3666" if z < 0 else "3023", BROWN if z < 0 else DARK, 0, z, 31)
        if z > 0:
            for x in (-40, 40):
                b.at("3023", DARK, x, z, 31)
        for x in (-40, 0, 40):
            b.at("3004" if x == 0 else "3700", BROWN, x, z, 32)
    for x in (-50, 50):
        for n in (31, 32, 33, 34):
            b.at("15573", BROWN, x, 0, n, 90)
    b.step("top", "Top of the hat.")
    for x in (-40, 0, 40):
        b.at("15068", BLACK, x, -20, 35, 0)
        b.at("15068", BLACK, x, 20, 35, 180)
    b.step("stowaway", "The one brown frog hides on the hat.")
    b.at("33320", BROWN, 70, -20, 32, 20)
    b.step("shoulder caps", "Round shoulders.")
    b.at("15068", BROWN, 100, 0, 21, -90)
    b.at("15068", BROWN, -100, 0, 20, 90)
    b.at("15068", BROWN, -140, 0, 20, 90)
    b.step("low arm", "Arm. Round plates, an axle and an elbow.")
    for i in range(4):
        b.at("4032a", DARK, -140, 0, 18 - i)
    b.raw("32062", RED, (-140, -15 * 8, 0), STAND)
    elbow(b, -140, 15 * 8, 0, -90, down=True)
    for i in range(2):
        b.at("4032a", DARK, 0, 0, i, 0, True)
    for x, z, t in ((-10, -10, 0), (10, -10, -90), (10, 10, 180), (-10, 10, 90)):
        b.at("32607", LEAF, x, z, 2, t, True)
    b.frame(np.eye(3), np.zeros(3))
    b.step("high arm", "Arm. Two elbows. An axle goes through each joint.")
    elbow(b, 140, 21 * 8, 0, 0)
    b.raw("32062", RED, (0, 0, 0), STAND)
    for i in range(3):
        b.at("4032a", DARK, 0, 0, i)
    elbow(b, 0, 24, 0, 180)
    b.raw("32062", RED, (0, 4, 0), STAND)
    for i in range(2):
        b.at("4032a", DARK, 0, 0, i)
    b.at("4032a", GREEN, 0, 0, 2)
    b.at("15573", BROWN, 0, -10, 3)
    b.step("leaves", "The hand is a small tree. Turn each leaf a third of the way.")
    for i in range(3):
        b.at("2417", GREEN, 0, -10, 4 + 2 * i, 20 + 120 * i)
        if i < 2:
            b.at("24866", LEAF, 0, -10, 5 + 2 * i)
    b.step("blossom", "Pink frogs are the blossom.")
    b.at("33320", PINK, 0, -10, 9, 30)
    for i, (u, v) in enumerate(((40, 40), (-40, 40), (0, -60))):
        p = spin(20 + 240) @ np.array([u, 0, v])
        b.at("33320", PINK, p[0], -10 + p[2], 9, 70 + 110 * i)
    b.frame(np.eye(3), np.zeros(3))
    b.step("cactus", "A cactus.")
    for i in range(5):
        b.at("24866", LEAF, 110, 50, 1 + i, 36 * i)
    b.step("stones", "Stones. Put each colour in its own row.")
    for x in (-110, 110):
        for z, c in ((-70, OLIVE), (-50, OLIVE), (-30, CHEEK), (-10, CHEEK), (10, SKIN), (30, SKIN), (50, TAN)):
            if (x, z) != (110, 50):
                b.at("98138", c, x, z, 1)
    for x in (-10, 10):
        for z, c in ((-30, CHEEK), (-10, CHEEK), (10, SKIN), (30, SKIN)):
            b.at("98138", c, x, z, 1)
    return "gift-chip", "Uncle Chip", "two builders", b.steps


def main():
    from gifts import dump
    for f in [f for f in (chip, ship) if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]:
        name, title, who, build = f()
        build = [s for s in build if s[2]]
        ps, bad, need, links = check(build)
        keys = [k for k, _, _ in build]
        for k, after in (("cactus", "blossom"), ("stones", "cactus"), ("captain", "crew")):      # the last things come last on the screen
            if k in keys:
                need[keys.index(k)].append(keys.index(after))
        dump(name, title, who, build, ps, need)
        print(name, len(ps), "parts", len({(p["id"], p["col"]) for p in ps}), "kinds", len(build), "steps", links, "stud links", tips(ps))
        print("\n".join(bad[:40]) or "check: every part is in the box, every part is held, no two parts share a place", len(bad))


def boom(b, x, n, name, say):
    """Two long plates along the ship at level n on the mast at x, and two brackets under them. The studs look at you."""
    b.step(name, say)
    for dx in (-40, 40):
        b.at("44728", BROWN, x + dx, -10, n - 1)
    for z in (-10, 10):
        b.at("3460", DARK, x, z, n)


def tier(b, name, say, x, y, up, lean, spacer=None, d=24, inner=True, outer=True):
    """One row of a sail: two leaves on the outside, two more in front of them on the inside."""
    b.step(name, say)
    t = 180 if up else 0
    for s in (-1, 1):
        if outer:
            b.on("front", "2423", WHITE, x + 50 * s, y, d, t + lean * s)
        if inner:
            for i in (0, 8) if spacer else ():
                b.on("front", spacer[0], spacer[1], x + 30 * s, y, d + i)
            b.on("front", "2423", WHITE, x + 30 * s, y, d + 16, t + lean * s)


def middle(b, x, y, up):      # a small plate joins the two leaves in front. One more leaf goes on it
    b.on("front", "15573", BROWN, x, y + (20 if up else -20), 48)
    b.on("front", "2423", WHITE, x, y + (20 if up else -20), 56, 180 if up else 0)


def grow(b, name, words, x, y, lean):
    tier(b, name + " sail", words, x, y, True, 0, ("32607", LEAF))
    middle(b, x, y, True)
    b.step(name + " sail 2", "The sail grows. A leaf goes on the end of each leaf.")
    for s in (-1, 1):
        b.on("front", "2423", WHITE, x + 50 * s, y + 60, 32, 180 - lean * s)
        b.on("front", "2423", WHITE, x + 30 * s, y + 60, 48, 180)


def ship():
    b = Build()
    b.step("stand", "The stand and the floor. Four logs and two big plates.")
    for x in (-110, -90, 90, 110):
        b.at("30137", BROWN, x, 0, 0, 90)
    for x in (-80, 80):
        b.at("3036", TAN, x, 0, 3)
    b.step("ribs", "Ribs. The side studs point out.")
    for x in (-120, 0, 120):
        b.at("87609", 72, x, -50, 4)
        b.at("87609", 72, x, 50, 4, 180)
    b.step("keel", "Long plates tie the ribs together.")
    for x in (-100, 100):
        b.at("3832", BROWN, x, 0, 4)
    for x in (-120, 120):
        for z in (-20, 20):
            b.at("2445", BLACK, x, z, 5)
    b.step("bow and stern", "Push four slopes up under the ends.")
    for z in (-20, 20):
        b.at("3660a", BROWN, -210, z, 2, 90)
        b.at("3660a", BROWN, 210, z, 2, -90)
    b.step("hull", "Black planks on both sides.")
    for f in ("front", "back"):
        for x in (-160, -80, 0, 80, 160):
            b.on(f, "87079", BLACK, x, 52, 60)
    b.step("deck", "The deck. Lay the planks from front to back.")
    for z in (-50, 50):
        b.at("63864", BROWN, -110, z, 6)
        b.at("6636", BROWN, 0, z, 6)
    for z in (-30, 30):
        b.at("6636", BROWN, -60, z, 6)
        b.at("63864", BROWN, 30, z, 6)
    b.step("prow", "The prow. It ends in a point.")
    b.at("3832", BROWN, -200, 0, 6)
    b.at("66956", DARK, -280, 0, 7, 90)
    for z in (-30, 30):
        b.at("3008", BROWN, -200, z, 6)
    b.step("front deck", "The front deck. Round at the bow.")
    b.at("30357", BROWN, -230, -10, 9, 180)
    b.at("30357", BROWN, -230, 10, 9, -90)
    for x in (-200, -160):
        b.at("3795", DARK, x, 0, 9, 90)
    b.step("bowsprit", "A long pole at the front.")
    for x in (-250, -230):
        b.at("15573", BROWN, x, 0, 10, 90)
    b.at("4477", BROWN, -320, 0, 11)
    b.step("cabin", "The cabin. Long bricks for the walls.")
    for z in (-50, 50):
        b.at("3008", BROWN, 160, z, 6)
    b.at("30414", GREY, 230, 0, 6, -90)
    for z in (-30, 30):
        b.at("3700", BROWN, 100, z, 6)
    b.step("portholes", "Portholes. Pale tiles, as if a lamp is on.")
    for x in (120, 200):
        for z, t, f in ((-50, 0, "front"), (50, 180, "back")):
            b.at("30414", BROWN, x, z, 9, t)
            for u in (-30, -10, 10, 30):
                b.on(f, "98138", SKIN if u in (-30, 10) else CHEEK, x + u, 86, 60)
    b.at("30414", GREY, 230, 0, 9, -90)
    for z in (-30, 30):
        b.at("3700", BROWN, 100, z, 9)
    b.step("back deck", "The back deck. It looks out over the ship.")
    for z in (-40, 0, 40):
        b.at("3832", BROWN, 140, z, 12)
    for z in (-30, 30):
        b.at("6636", BROWN, 180, z, 13)
    for z in (-10, 10):
        for x in (180, 220):
            b.at("99563", BROWN, x, z, 13)
    b.step("back rail", "Rails for the back deck.")
    for z, t in ((-50, 180), (50, 0)):
        for x in (120, 200):
            b.at("30413", BROWN, x, z, 13, t)
    b.step("stern windows", "The stern. One black tile and two white windows.")
    b.on("right", "87079", BLACK, 0, 52, 240)
    for u in (-30, 10):
        b.on("right", "27263", WHITE, u, 86, 240)
    b.step("main mast", "The main mast. Turn the bricks in each layer.")
    X = -40
    for i in range(3):
        for d in (-10, 10):
            b.at("3700", BROWN, X + (0 if i % 2 else d), d if i % 2 else 0, 6 + 3 * i, 0 if i % 2 else 90)
    b.step("main mast 2", "Twelve round plates.")
    for i in range(12):
        b.at("4032a", DARK, X, 0, 15 + i)
    boom(b, X, 27, "main yard", "The main yard. The brackets go under it.")
    W = ("6141", WHITE)
    tier(b, "main sail", "The main sail. The leaves hang from the yard.", X, 186, False, 0, W)
    middle(b, X, 186, False)
    b.step("main sail 2", "More sail. A leaf goes on the end of each leaf.")
    for s in (-1, 1):
        b.on("front", "2423", WHITE, X + 50 * s, 126, 32)
        b.on("front", "2423", WHITE, X + 30 * s, 126, 48)
    b.step("top sail", "The top sail. The leaves point up.")
    for s in (-1, 1):
        b.on("front", "2423", WHITE, X + 30 * s, 206, 24, 180)
    b.step("crow's nest", "The high end of the mast.")
    b.at("4032a", DARK, X, 0, 28)
    b.at("4032a", GREEN, X, 0, 29)
    L = ("32607", LEAF)
    b.step("front mast", "The front mast.")
    X = -200
    for i, (p, c) in enumerate((("3004", BROWN), ("32064a", DARK))):
        for d in (-10, 10):
            b.at(p, c, X + (0 if i % 2 else d), d if i % 2 else 0, 10 + 3 * i, 0 if i % 2 else 90)
    boom(b, X, 16, "front boom", "The front boom.")
    for d in (-10, 10):
        b.at("3700", BROWN, X + d, 0, 17, 90)
    for i in range(2):
        b.at("4032a", DARK, X, 0, 20 + i)
    b.at("4032a", GREEN, X, 0, 22)
    grow(b, "front", "The front sail. The leaves point up.", X, 118, 10)
    b.step("back mast", "The back mast. Two small plates in each layer. Turn each layer.")
    X = 140
    for i in range(6):
        for d in (-10, 10):
            b.at("3023", BROWN, X + (0 if i % 2 else d), d if i % 2 else 0, 13 + i, 0 if i % 2 else 90)
    boom(b, X, 19, "back boom", "The back boom.")
    for i in range(5):
        for d in (-10, 10):
            b.at("3023", DARK if i in (0, 2, 4) else BROWN, X + (0 if i % 2 else d), d if i % 2 else 0, 20 + i, 0 if i % 2 else 90)
    b.at("4032a", GREEN, X, 0, 25)
    grow(b, "back", "The back sail. The leaves point up.", X, 142, 10)
    b.step("crew", "The crew. Pink frogs go where a stud is free.")
    for x, z, n, t in ((-90, 10, 6, 90), (-70, 10, 6, 180), (10, 10, 6, 90), (30, -10, 6, 90), (50, 10, 6, 0), (-410, 0, 12, 90), (-50, -10, 30, 70), (-110, 10, 28, 90), (30, 10, 28, -90),
                       (50, 30, 13, 60), (-230, 50, 10, 90), (-230, -50, 10, 90)):
        b.at("33320", PINK, x, z, n, t)
    b.step("captain", "The one brown frog is the captain.")
    b.at("33320", BROWN, 50, -10, 13, 90)
    return "gift-ship", "The leaf ship", "two builders", b.steps


if __name__ == "__main__":
    sys.exit(main())
