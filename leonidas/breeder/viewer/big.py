#!/usr/bin/env python3
"""Three big builds for gifts.html, each from ONE LEGO Bonsai Tree box (10281). One at a time.

  data/gift-chip.*  Uncle Chip: a tall man who is half a tree. Straw hat, round white glasses, a beard of leaves, smoke of white leaves
  data/gift-hound.* The tree dog: the tail is a small tree
  data/gift-ship.*  The leaf ship: black hull, sails of white leaves, a crew of pink frogs
Run: python3 -B big.py [chip|hound|ship]   (needs the LDraw library)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from onebox import Build, R45, E2, spin, check, tips  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, LEAF, TAN, SKIN, CHEEK, OLIVE, PINK, ROSE, RED, STONE = 70, 308, 0, 71, 15, 10, 2, 28, 78, 84, 330, 29, 5, 4, 72


TURN = R45 @ np.diag([1., -1, 1])       # the frame at the far end of an elbow: up is out of the elbow
STAND = np.array([[0, -1., 0], [1, 0, 0], [0, 0, 1]])      # an axle on its end


def elbow(b, x, y, z, turn, down=False):
    """One 45 degree elbow with its foot at x, y, z (LDU, y up). The frame moves to its far end and looks out of it."""
    R = np.diag([1., -1, -1]) @ spin(turn) if down else spin(turn)
    b.raw("65473", BROWN, (x, -y, z), R)
    b.frame(b.M @ R @ TURN, b.M @ (R @ E2 + np.array([x, -y, z])) + b.O)


def puff(b, x, y, d, way):
    """A chain of white leaves. Each leaf holds the tip of the leaf before it. way = the angles, 0 is up."""
    out = []
    for i, a in enumerate(way):
        b.on("front", "2423", WHITE, x, y, d + 8 * (i % 2), 180 + a)
        t = np.radians(a)
        out.append((x, y, t, d + 8 * (i % 2)))
        x, y = x + 60 * np.sin(t), y + 60 * np.cos(t)
    return out


def branch(b, leaf, side, a):       # one more leaf on a side stud of that leaf
    x, y, t, d = leaf
    b.on("front", "2423", WHITE, x + 20 * side * np.cos(t) + 40 * np.sin(t), y - 20 * side * np.sin(t) + 40 * np.cos(t), d + 8, 180 + a)


def leg(b, name, words, face, x):
    """A leg is a trunk cut into planks: a long plate, two narrow ones, a long plate, and bark. It stands on its end."""
    b.step(name, words)
    b.on(face, "3832", BROWN, x, 120, 20, 90)
    for u in (-10, 10):
        b.on(face, "4477", BROWN, x + u, 120, 28, 90)
    b.on(face, "3832", BROWN, x, 120, 36, 90)


def bark(b, face, x, s):
    b.on(face, "6636", BROWN, x - 10 * s, 80, 44, 90)
    b.on(face, "63864", BROWN, x - 10 * s, 170, 44, 90)
    b.on(face, "63864", BROWN, x + 10 * s, 50, 44, 90)
    b.on(face, "6636", BROWN, x + 10 * s, 140, 44, 90)


def hang(b, x, y, d, col=GREEN):       # a big leaf that hangs from its tip. The tip is at x, y
    b.on("front", "2417", col, x, y - 60, d, 180)


def twig(b, x, z, n, turn=0, flip=False, up=True, tip=0, part="11476", col=BROWN):
    """A plate with a clip, and a forked twig in the clip. up: the two ends point to the stud side of the plate."""
    b.at(part, col, x, z, n, turn, flip)
    R = spin(turn) @ np.diag([1., -1, -1]) if flip else spin(turn)
    T = np.array([x, -8 * n - (0 if flip else 8), z], float)
    s = -1. if up else 1.
    F, c = np.array([[-s, 0, 0], [0, 0, 1], [0, s, 0]], float), np.array([0, 2, -20.])
    if part == "63868":
        Q = np.array([[0, 0, -1.], [0, 1, 0], [1, 0, 0]])
        F, c = Q @ F, np.array([30., 2, 0])
    a = np.radians(tip)
    b.raw("98397", BROWN, R @ c + T, R @ F @ np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]))


def chip():
    b = Build()
    b.step("ground", "The ground. Four black plates on four dark strips.")
    for x in (-90, -30, 30, 90):
        b.at("3460", DARK, x, 0, 0, 90)
    for z in (-60, -20, 20, 60):
        b.at("2445", BLACK, 0, z, 1)
    b.step("feet", "Feet. Three long roots go out from each foot.")
    for s, t in ((1, 0), (-1, 180)):
        b.at("30414", GREY, 40 * s, -10 * s, 2, t)
        b.at("99206", GREY, 40 * s, -10 * s, 5, t)
        b.at("60477", DARK, -10 * s, -30 * s, 2, t)
        b.at("60477", DARK, 90 * s, -30 * s, 2, t - 90)
        b.at("11477", DARK, 70 * s, -60 * s, 2, t)
    leg(b, "front leg", "The front leg. A trunk made of planks.", "front", 40)
    leg(b, "back leg", "The back leg. The same again.", "back", -40)
    for name, words, n in (("hips", "Hips. They join the two legs.", 17), ("waist", "The waist. The same again.", 22)):
        b.step(name, words)
        b.at("30414", GREY, 20, -10, n)
        b.at("30414", GREY, -20, 10, n, 180)
        b.at("3700", BROWN, -40, -10, n)
        b.at("3700", BROWN, 40, 10, n)
        if n == 17:
            for m in (20, 21):
                b.at("3795", DARK, 0, 0, m)
    b.step("bark", "Bark on both legs. The ends are not level.")
    bark(b, "front", 40, 1)
    bark(b, "back", -40, -1)
    b.step("ribs", "Ribs. Two long plates and two long bricks.")
    for z in (-10, 10):
        b.at("3460", DARK, 0, z, 25)
        b.at("3008", BROWN, 0, z, 26)
    b.step("shoulders", "Shoulders. One long plate to each side.")
    for x in (-40, 40):
        b.at("35044", BROWN, x, 0, 29, 0 if x < 0 else 90)
    b.at("3832", BROWN, -60, 0, 30)
    b.at("4032a", DARK, 80, 0, 30)
    for z in (-30, 30):
        b.at("3460", DARK, 0, z, 30)
        b.at("3460", DARK, 0, z, 31)
    b.at("3832", BROWN, 100, 0, 31)
    b.at("4032a", DARK, -60, 0, 31)
    b.step("chest", "Chest. The studs point out.")
    for x in (-40, 40):
        b.at("30414", GREY, x, -30, 32)
    for z in (10, 30):
        b.at("3008", BROWN, 0, z, 32)
    for z in (-30, 30):
        b.at("3460", DARK, 0, z, 35)
    b.at("30503", BROWN, 0, 0, 36)
    b.step("slope", "The trunk gets wide at the shoulders. Two arches. The low end is on the outside.")
    b.at("30099", BROWN, 70, -10, 32)
    b.at("30099", BROWN, -70, -10, 31, 180)
    for s in (-1, 1):
        b.at("11477", DARK, 60 * s, 30, 36, -90 * s)
        b.at("11477", DARK, 60 * s, -30, 36, -90 * s)
    b.step("chin", "The head starts here. Logs at the back.")
    for i, n in enumerate((37, 42, 47, 52)):
        b.at("30414", BROWN, 0, -30, n)
        b.at("30137", BROWN, 0, 30, n)
        if n < 52:
            b.at("30503", BROWN, 0, 0, n + 3, 90 * i)
        if n == 42:
            b.step("head", "The high half of the head.")
            for x in (-30, 30):
                for z in (-20, 20):
                    b.at("44728", BROWN, x, z, 46, 90 if x < 0 else -90)
            for z in (-30, 30):
                b.at("3023", BROWN, 0, z, 46)
        elif n < 52:
            for x in (-20, 20):
                for z in (-30, 30):
                    b.at("3023", BROWN, x, z, n + 4)
    b.step("ears", "Bark on the sides of the head. The ends are not level.")
    for f in ("left", "right"):
        for z, y in ((-30, 376), (-10, 356), (10, 356), (30, 376)):
            b.on(f, "6636", BROWN, z, y, 44, 90)
    b.step("face", "The face. Three plates. Their studs look at you.")
    for x in (-30, 30):
        b.on("front", "3021", BLACK, x, 400, 40)
    b.on("front", "3666", BROWN, 0, 430, 40)
    b.step("glasses", "Round white glasses. Two corners and two round plates for each eye.")
    for s in (-1, 1):
        X = 30 * s
        b.on("front", "27263", WHITE, X + 20 * s, 430, 48, 90 if s < 0 else 180)
        b.on("front", "27263", WHITE, X - 20 * s, 390, 48, 270 if s < 0 else 0)
        b.on("front", "6141", WHITE, X - 20 * s, 430, 48)
        b.on("front", "6141", WHITE, X + 20 * s, 390, 48)
    b.step("nose", "A long nose. The thick end is down.")
    b.on("front", "93606", DARK, 0, 340, 40, 0)
    b.step("beard root", "The beard starts here. Two big green leaves hang from their tips.")
    b.on("front", "15573", BROWN, 0, 270, 40)
    b.on("front", "15573", BROWN, 0, 270, 48)
    for d in (56, 64):
        b.on("front", "24866", LEAF, 0, 270, d)
    for s in (-1, 1):
        for i in range(3):
            b.on("front", "24866", LEAF, 50 * s, 270, 40 + 8 * i)
        hang(b, 50 * s, 270, 64)
        b.on("front", "24866", LEAF, 50 * s, 210, 72)
        b.on("front", "32607", LEAF, 70 * s, 270, 40, 225)
    b.step("beard", "White leaves. They go down to a point.")
    for i, d in enumerate((72, 80, 72, 80)):
        b.on("front", "2423", WHITE, 0, 270 - 60 * i, d)
    for s in (-1, 1):
        x, y = 50 * s, 210
        for a, d in ((0, 80), (-14, 88)):
            b.on("front", "2423", WHITE, x, y, d, -a * s)
            x, y = x + 60 * np.sin(np.radians(a)) * s, y - 60 * np.cos(np.radians(a))
    b.step("side beard", "The sides of the beard.")
    for s in (-1, 1):
        x, y = 70 * s, 270
        for a, d in ((40, 48), (0, 40), (-20, 48)):
            b.on("front", "2423", WHITE, x, y, d, -a * s)
            x, y = x + 60 * np.sin(np.radians(a)) * s, y - 60 * np.cos(np.radians(a))
    b.step("moustache", "Moustache. Two white leaves to each side.")
    for s in (-1, 1):
        b.on("front", "6141", WHITE, 30 * s, 350, 40)
        b.on("front", "2423", WHITE, 30 * s, 350, 48, -74 * s)
        for d in (40, 48, 56):
            b.on("front", "32607", LEAF, 30 * s, 310, d, 90 - 90 * s + (270 if s < 0 and d == 40 else 0))
        b.on("front", "6141", WHITE, 30 * s, 310, 64)
        b.on("front", "32607", LEAF, 30 * s, 310, 72, 225)
        b.on("front", "2423", WHITE, 30 * s, 310, 80, -50 * s)
    b.step("arm", "The long arm. Two elbows, like a branch.")
    for z in (-10, 10):
        b.at("3700", BROWN, -140, z, 27)
    b.at("4032a", DARK, -140, 0, 26)
    b.raw("32062", RED, (-140, -26 * 8, 0), STAND)
    elbow(b, -140, 26 * 8, 0, 180, down=True)
    for i in range(2):
        b.at("4032a", DARK, 0, 0, i, 0, True)
    b.raw("32062", RED, (0, -16, 0), STAND)
    elbow(b, 0, 16, 0, 180)
    b.at("4032a", DARK, 0, 0, 0, 0, True)
    for x in (-10, 10):
        b.at("3700", BROWN, x, 0, 1, 90, True)
    b.at("4032a", DARK, 0, 0, 4, 0, True)
    b.step("fingers", "Fingers. Push two forked twigs into the clips.")
    twig(b, 0, -10, 5, 180, True, False)
    twig(b, 0, 10, 5, 0, True, False)
    b.frame(np.eye(3), np.zeros(3))
    b.step("high arm", "The other arm. Two elbows. An axle goes through each joint.")
    elbow(b, 180, 32 * 8, 0, 0)
    b.raw("32062", RED, (0, 0, 0), STAND)
    for i in range(3):
        b.at("4032a", DARK, 0, 0, i)
    elbow(b, 0, 24, 0, 180)
    b.raw("32062", RED, (0, 4, 0), STAND)
    for i in range(2):
        b.at("4032a", DARK, 0, 0, i)
    b.at("4032a", GREEN, 0, 0, 2)
    b.frame(np.eye(3), b.O)
    b.at("99207", BLACK, 0, -10, 3)
    b.step("smoke", "Smoke. White leaves go up from the hand.")
    one = puff(b, -10, 54, 24, (-20, 20, 60, 70))
    two = puff(b, 10, 34, 24, (55, 20, 5))
    b.step("more smoke", "The smoke grows to a cloud. Put leaves on the sides.")
    for leaf, side, a in ((one[0], -1, -48), (one[1], -1, -40), (one[1], 1, 75), (one[2], -1, 5), (one[3], -1, 45), (two[0], 1, 100), (two[1], 1, 65), (two[2], 1, 60)):
        branch(b, leaf, side, a)
    b.frame(np.eye(3), np.zeros(3))
    b.step("brim", "The brim of the straw hat. The ends are round.")
    b.at("3036", TAN, 0, 0, 55, 90)
    for x, z, t in ((70, 10, 0), (70, -10, 90), (-70, -10, 180), (-70, 10, -90)):
        b.at("30357", BROWN, x, z, 55, t)
    b.at("3036", TAN, 0, 0, 56)
    b.at("11213", TAN, 0, 0, 57)
    b.step("crown", "The high part of the hat. The studs point out.")
    b.at("41769", BROWN, 20, 0, 58)
    b.at("41770", BROWN, -20, 0, 58)
    b.at("30414", GREY, 0, -30, 59)
    b.at("30414", GREY, 0, 30, 59, 180)
    for x in (-30, 30):
        b.at("3700", BROWN, x, 0, 59, 90)
        b.at("44728", BROWN, x, 0, 62, 90 if x < 0 else -90)
    for s in (-1, 1):
        b.at("3623", GREY, 10 * s, 10 * s, 62, 90)
        b.at("3023", DARK, 20 * s, -30 * s, 62)
    b.step("straw", "Straw. Round tiles go on every stud.")
    for x in (-30, -10, 10, 30):
        for z in (-30, -10, 10, 30):
            if (x, z) != (30, -30):
                b.at("98138", TAN, x, z, 62 if x == z and abs(x) == 30 else 63)
        b.on("front", "98138", TAN, x, 486, 40)
        b.on("back", "98138", TAN, x, 486, 40)
    for f in ("left", "right"):
        for z in (-10, 10):
            b.on(f, "98138", TAN, z, 494, 44)
    b.step("straw edge", "More straw. It goes on the ends of the brim.")
    for s in (-1, 1):
        for x, z in ((90, -50), (90, -30), (90, -10), (110, -30), (110, -10), (90, 50), (90, 30), (90, 10), (110, 30), (110, 10)):
            b.at("98138", TAN, x * s, z, 56)
    b.step("moss", "Moss on the shoulders. Turn each leaf.")
    for x, n, t in ((-70, 43, 90), (-150, 32, 90), (70, 44, 0)):
        b.at("32607", LEAF, x, -10, n, t)
    b.step("stones", "Stones. Put them where you like.")
    for i, (x, z) in enumerate([(x, z) for z in (-70, -50, -30, -10, 10, 30, 50, 70) for x in range(-110, 111, 20)]):
        if (x * 7 + z * 3 + i) % 5 < 2 and not (-20 < x < 100 and -80 < z < 0) and not (-100 < x < 20 and 0 < z < 80) and (x, z) not in ((110, -30), (-110, 30)):
            b.at("98138", (CHEEK, OLIVE, SKIN, TAN)[(i * 5 + z) // 10 % 3], x, z, 2)
    b.step("stowaway", "The one brown frog hides on the hat.")
    b.at("33320", BROWN, 30, -30, 63)
    return "gift-chip", "Uncle Chip", "two builders", b.steps


def hound():
    b, H = Build(), -80
    b.step("belly", "Belly. Four long plates and four long bricks.")
    for z in (-30, -10, 10, 30):
        b.at("3460", DARK, 0, z, 6)
        b.at("3008", BROWN, 0, z, 7)
    b.step("back legs", "Two back legs. Turn the bricks. Put three round plates below them.")
    for i, x in enumerate((60, -60)):
        if i:
            b.step("front legs", "Two front legs. The same again.")
        for z in (-20, 20):
            for u in (-10, 10):
                b.at("3700", BROWN, x, z + u, 3)
            for n in range(3):
                b.at("4032a", DARK, x, z, 2 - n)
    b.step("back", "Back. Two square plates, four logs and one wide brick.")
    b.at("2456", BROWN, 20, 0, 11)
    for x in (-40, 40):
        b.at("35044", BROWN, x, 0, 10, 0 if x < 0 else 90)
        for z in (-30, 30):
            b.at("30137", BROWN, x, z, 11)
    for z in (-30, -10, 10, 30):
        b.at("3460", DARK, 0, z, 14)
    b.step("neck", "Neck. A square plate with cut corners.")
    b.at("30503", BROWN, H, 0, 15)
    b.step("chin", "The low half of the head. The studs look at you.")
    b.at("30414", BROWN, H, -30, 16)
    b.at("30414", BROWN, H, 30, 16, 180)
    b.at("30503", BROWN, H, 0, 19, 90)
    b.at("30503", BROWN, H, 0, 20, 180)
    b.step("head", "The high half of the head.")
    b.at("30414", BROWN, H, -30, 21)
    b.at("30414", BROWN, H, 30, 21, 180)
    for z in (-20, 20):
        b.at("3795", DARK, H, z, 24)
    b.step("ears", "Ears. They hang from the dark plates.")
    for x in (H - 50, H + 50):
        b.at("32064a", DARK, x, 0, 21, 90)
        for n in (20, 19):
            b.at("3023", DARK, x, 0, n, 90)
    b.step("forehead", "Top of the head. Six round slopes.")
    for x in (-40, 0, 40):
        b.at("15068", BROWN, H + x, -20, 25, 0)
        b.at("15068", BROWN, H + x, 20, 25, 180)
    b.step("snout", "Snout. Two round plates, then the nose.")
    for d in (40, 48):
        b.on("front", "4032a", DARK, H, 152, d)
    b.on("front", "37352", STONE, H, 162, 56)
    for s in (-1, 1):
        b.on("front", "98138", SKIN, H + 10 * s, 142, 56)
    b.step("eyes", "Eyes. The bar of each eye points up.")
    for s in (-1, 1):
        b.on("front", "32828", BLACK, H + 30 * s, 182, 40, 270 + 20 * s)
    b.step("coat", "Coat. Black and round on both sides.")
    for x in (-20, 20):
        b.at("15068", BLACK, x, -20, 15, 0)
        b.at("15068", BLACK, x, 20, 15, 180)
    for z in (-30, 30):
        b.at("99563", BROWN, 60, z, 15)
    b.step("tail", "Tail. Two elbows. An axle goes through the joint.")
    elbow(b, 60, 120, 0, 0)
    b.raw("32062", RED, (0, 0, 0), STAND)
    for i in range(2):
        b.at("4032a", GREEN, 0, 0, i)
    elbow(b, 0, 16, 0, 180)
    b.step("tail leaves", "The tail is a small tree. Turn each leaf.")
    b.raw("32062", RED, (0, 4, 0), STAND)
    b.at("4032a", GREEN, 0, 0, 0)
    b.at("15573", BROWN, 0, -10, 1)
    for i in range(4):
        b.at("2417", GREEN, 0, -10, 2 + 2 * i, 20 + 80 * i)
        b.at("24866", LEAF, 0, -10, 3 + 2 * i)
    b.step("friend", "A pink frog rides on top.")
    b.at("33320", PINK, 0, -10, 10, 160)
    b.frame(np.eye(3), np.zeros(3))
    return "gift-hound", "The tree dog", "two builders", b.steps


def main():
    from gifts import dump
    for f in [f for f in (chip, hound, ship) if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]]:
        name, title, who, build = f()
        build = [s for s in build if s[2]]
        ps, bad, need, links = check(build)
        keys = [k for k, _, _ in build]
        for k, after in (("moss", "straw edge"), ("stones", "straw edge"), ("stowaway", "straw edge"), ("captain", "crew")):      # the last things come last on the screen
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
                       (50, 30, 13, 60), (-230, 50, 10, 90), (-190, -50, 10, 90)):
        b.at("33320", PINK, x, z, n, t)
    b.step("captain", "The one brown frog is the captain.")
    b.at("33320", BROWN, 50, -10, 13, 90)
    return "gift-ship", "The leaf ship", "two builders", b.steps


if __name__ == "__main__":
    sys.exit(main())
