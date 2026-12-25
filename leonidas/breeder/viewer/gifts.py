#!/usr/bin/env python3
"""Three small builds for gifts.html, all from ONE LEGO Bonsai Tree set (10281), all three at the same time:

  data/gift-dog.*   Mom: a long dog        data/gift-man.*   Dad: a little man with a straw hat
  data/gift-raft.*  Bro: a raft with a palm tree and a crew of frogs

Each build is a list of steps. A step is what one hand puts on in one move. The page, the book and the check all use
the same steps. The check stops this script if a part is not in the set in that colour and number, if a part is not
held by a stud, or if two parts want the same place.

Part counts: public inventories of set 10281 (Brick Owl, Brickset). They differ a little from list to list and the set
changed a little after 2021, so count your own bags. Computer check only. Nothing here has been built by hand.
Run: python3 -B gifts.py   (needs the LDraw library, like build_data.py)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import steps as st  # noqa: E402
from build_data import Library, DEFAULT_LIB  # noqa: E402
from toys import P, Y90, EYE, write  # noqa: E402

BROWN, DARK, BLACK, GREY, WHITE, GREEN, TAN, SKIN, CHEEK, PINK = 70, 308, 0, 71, 15, 10, 28, 78, 84, 29
# (part, colour): how many are in the box. Only the kinds that these builds use.
BOX = {("3023", BROWN): 16, ("15573", BROWN): 28, ("3832", BROWN): 6, ("3008", BROWN): 6, ("2456", BROWN): 2, ("3004", BROWN): 2,
       ("30137", BROWN): 4, ("30414", BROWN): 4, ("15068", BROWN): 6, ("4032a", DARK): 15, ("3460", DARK): 14, ("3023", DARK): 7,
       ("3795", DARK): 2, ("11477", DARK): 8, ("3022", BLACK): 4, ("3021", BLACK): 2, ("87079", BLACK): 12, ("15068", BLACK): 24, ("3005", GREY): 4,
       ("3623", GREY): 4, ("2423", WHITE): 40, ("6141", WHITE): 8, ("2417", GREEN): 10, ("4032a", GREEN): 3, ("11213", TAN): 1,
       ("3036", TAN): 2, ("98138", TAN): 50, ("98138", SKIN): 50, ("98138", CHEEK): 50, ("33320", PINK): 100}
Y0 = -28                       # a plate or tile on the side studs of 30414 (its front is z = -20)


def spin(deg):
    a = np.radians(deg)
    c, s = float(np.cos(a)), float(np.sin(a))
    return (round(c, 5), 0, round(s, 5), 0, 1, 0, round(-s, 5), 0, round(c, 5))


def ear(x):
    return [P("3004", BROWN, x, -128, 0, Y90), P("3023", BROWN, x, -104, 0, Y90)] + [P("3023", DARK, x, y, 0, Y90) for y in (-96, -88, -80)]


def dog():
    return [
        ("legs", "Legs. Four grey bricks under a long plate.", [P("3005", GREY, x, -24, z) for x in (-70, 70) for z in (-10, 10)] + [P("3832", BROWN, 0, -32, 0)]),
        ("body", "Body. Three long plates.", [P("3832", BROWN, 0, y, 0) for y in (-40, -48, -56)]),
        ("back", "Back. One more long plate.", [P("3832", BROWN, 0, -64, 0)]),
        ("coat", "Coat. Black and smooth.", [P("87079", BLACK, 0, -72, 0), P("15068", BLACK, 60, -64, 0, spin(-90))]),
        ("tail", "Tail. Each plate moves half a stud.", [P("15573", BROWN, 90, -72, 0, Y90)] + [P("15573", BROWN, 100 + 10 * i, -80 - 8 * i, 0) for i in range(3)] + [P("6141", WHITE, 120, -104 - 8 * i, 0) for i in range(2)]),
        ("collar", "Collar. It holds the head.", [P("4032a", DARK, -80, -72, 0), P("4032a", GREEN, -80, -80, 0)]),
        ("head", "Head. The studs point to you.", [P(p, BROWN, -80, y, z) for y in (-104, -128) for p, z in (("30414", -10), ("30137", 10))]),
        ("snout", "Snout. It goes on the low studs.", [P("4032a", DARK, -80, -84, Y0 - 8 * i, EYE) for i in range(2)]),
        ("nose", "Nose. One small plate, then three round tiles.", [P("15573", BROWN, -80, -94, Y0 - 16, EYE), P("98138", SKIN, -80, -94, Y0 - 24, EYE)] + [P("98138", CHEEK, x, -74, Y0 - 16, EYE) for x in (-90, -70)]),
        ("eyes", "Eyes. They go on the high studs.", [P("6141", WHITE, x, -118, Y0, EYE) for x in (-110, -50)]),
        ("cap", "Two long plates on the head. The ears hang from them.", [P("3460", DARK, -80, -136, z) for z in (-10, 10)]),
        ("left ear", "Ear. Push it up under the end of the plates.", ear(-150)),
        ("right ear", "Ear. Push it up under the other end.", ear(-10)),
        ("crown", "Top of the head. Round and smooth.", [P("11477", DARK, x, -136, 0) for x in (-150, -130, -30, -10)] + [P("3023", BROWN, x, -144, z) for x in (-100, -60) for z in (-10, 10)] + [P("15068", BROWN, x, -144, 0) for x in (-100, -60)]),
    ]


def man():
    return [
        ("legs", "Boots and legs. The long brick holds them.", [q for x in (-40, 40) for q in (P("3021", BLACK, x, -8, -10, Y90), P("3022", BLACK, x, -16, 0), P("3022", BLACK, x, -24, 0))] + [P("2456", BROWN, 0, -48, 0)]),
        ("belt", "Belt. One dark plate.", [P("3795", DARK, 0, -56, 0)]),
        ("belly", "Belly. One big brick.", [P("2456", BROWN, 0, -80, 0)]),
        ("shoulders", "Shoulders. The arms join here.", [P("3460", DARK, 0, -88, z) for z in (-10, 10)]),
        ("low arm", "Arm. It hangs below the shoulder.", [P("3023", BROWN, -70, y, 0, Y90) for y in (-80, -72, -64, -56, -48)] + [P("3623", GREY, -70, -40, -10, Y90)]),
        ("tree", "A small tree for his hand.", [P("4032a", GREEN, -80, -48, -40), P("33320", PINK, -90, -48, -50, spin(60))]),
        ("high arm", "Arm. It goes up. He waves.", [P("3023", BROWN, 70, y, 0, Y90) for y in (-96, -104, -112, -120, -128)] + [P("98138", SKIN, 70, -136, z) for z in (-10, 10)]),
        ("head", "Head. The studs point to you.", [P(p, BROWN, 0, y, z) for y in (-112, -136) for p, z in (("30414", -10), ("30137", 10))]),
        ("face", "Face. Use the tile that matches your dad.", [P("98138", c, x, y, Y0, EYE) for x, y, c in ((-30, -126, SKIN), (30, -126, SKIN), (-30, -102, CHEEK), (30, -102, CHEEK))] + [P("6141", WHITE, x, -126, Y0, EYE) for x in (-10, 10)]),
        ("beard", "Beard. A white leaf. The nose goes on top.", [P("15573", BROWN, 0, -102, Y0, EYE), P("2423", WHITE, 0, -102, Y0 - 8, EYE), P("98138", SKIN, 0, -102, Y0 - 16, EYE)]),
        ("hat", "Hat. The round plate keeps the sun off.", [P("11213", TAN, 0, -144, 20)]),
        ("crown", "Top of the hat.", [P("4032a", DARK, 0, -152 - 8 * i, 20) for i in range(2)] + [P("98138", TAN, x, -168, z) for x in (-10, 10) for z in (10, 30)]),
    ]


def raft():
    X, Z = 40, 20
    return [
        ("logs", "Logs. Four long bricks and a deck.", [P("3008", BROWN, x, -24, 0, Y90) for x in (-70, -30, 30, 70)] + [P("3036", TAN, 0, -32, 0)]),
        ("trunk", "Trunk. Four round plates.", [P("4032a", DARK, X, -40 - 8 * i, Z) for i in range(4)]),
        ("trunk 2", "Trunk. Four more round plates.", [P("4032a", DARK, X, -72 - 8 * i, Z) for i in range(4)] + [P("15573", BROWN, X, -104, Z - 10)]),
        ("leaf 1", "Leaf. It turns on one stud.", [P("2417", GREEN, X, -112, Z - 10, spin(10)), P("6141", WHITE, X, -120, Z - 10)]),
        ("leaf 2", "Leaf. Turn it a third of the way.", [P("2417", GREEN, X, -128, Z - 10, spin(130)), P("6141", WHITE, X, -136, Z - 10)]),
        ("leaf 3", "Leaf. Turn it a third of the way.", [P("2417", GREEN, X, -144, Z - 10, spin(250))]),
        ("seat", "Seat for the captain.", [P("4032a", DARK, -40, -40, 20), P("4032a", GREEN, -40, -48, 20), P("15573", BROWN, -40, -56, 10)]),
        ("captain", "The captain sits on the seat.", [P("33320", PINK, -40, -56, 10, spin(-65))]),
        ("lookout", "A frog at the top. It looks for land.", [P("33320", PINK, X, -144, Z - 10, spin(70))]),
        ("swimmer", "A frog on a log.", [P("33320", PINK, -30, -24, -70, spin(-75))]),
        ("sailor", "One more frog on the deck.", [P("33320", PINK, 30, -32, -50, spin(60))]),
    ]


def lay(line):   # turn a part line so that the front (-z) points up (-y)
    t = line.split()
    v, R = np.array([float(a) for a in t[2:5]]), np.array([float(a) for a in t[5:14]]).reshape(3, 3)
    B = np.array(EYE, float).reshape(3, 3).T
    return P(t[14][:-4], int(t[1]), *(B @ v), [float(a) for a in (B @ R).ravel()])


def check(lib, name, build):
    lines = [(n, l) for n, _, ls in build for l in ls]
    parts = st.prepare(lib, [st.parse_line(l, i) for i, (_, l) in enumerate(lines)], {})
    adj = st.adjacency(parts)
    # the same build, laid on its back: now the studs on the front of the head point up and the check can see them
    back = st.prepare(lib, [st.parse_line(lay(l), i) for i, (_, l) in enumerate(lines)], {})
    for i, js in st.adjacency(back).items():
        adj[i] |= js
    who = lambda i: f"{i}:{lines[i][0]}:{parts[i]['id']}@{[round(float(v)) for v in parts[i]['T']]}"
    bad, k = [], 0
    for s, (n, _, ls) in enumerate(build):          # a step holds together by itself or on what is there already
        ix, have = list(range(k, k + len(ls))), set(range(k))
        if s:
            todo, on = set(ix), set(have)
            while True:
                new = [i for i in todo if adj[i] & on]
                if not new:
                    break
                on |= set(new)
                todo -= set(new)
            bad += [f"not held: {who(i)}" for i in todo]
        k += len(ls)
    seen, go = {0}, [0]
    while go:
        for j in adj[go.pop()] - seen:
            seen.add(j)
            go.append(j)
    bad += [f"loose: {who(i)}" for i in range(len(parts)) if i not in seen]
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            A, B = parts[i], parts[j]
            d = np.minimum(A["hi"], B["hi"]) - np.maximum(A["lo"], B["lo"])
            if (d > 4.7).all():      # studs go 4 into the part above
                bad.append(f"same place: {who(i)} {who(j)} {[round(float(v), 1) for v in d]}")
    # what must be there before a step can go on: the earlier steps that hold it
    at = [s for s, (_, _, ls) in enumerate(build) for _ in ls]
    need = [sorted({at[j] for i in range(len(parts)) if at[i] == s for j in adj[i] if at[j] < s}) for s in range(len(build))]
    return parts, bad, need


def main():
    lib = Library(DEFAULT_LIB)
    cols = st.colours(lib)
    used, wrong = {}, []
    todo = [("gift-dog", "The long dog", "Mom", dog()), ("gift-man", "The little man", "Dad", man()), ("gift-raft", "The frog raft", "Bro", raft())]
    move = lambda l, dx, dz: " ".join(l.split()[:2] + [f"{float(l.split()[2]) + dx:g}", l.split()[3], f"{float(l.split()[4]) + dz:g}"] + l.split()[5:])
    todo.append(("gift-all", "Three gifts from one box", "everyone", [(k, say, [move(l, dx, dz) for _, _, ls in b for l in ls]) for k, say, b, dx, dz in (
        ("dog", "Mom. The long dog.", todo[0][3], 40, -110), ("man", "Dad. The little man.", todo[1][3], 170, 90), ("raft", "Bro. The frog raft.", todo[2][3], -180, 80))]))
    for name, title, who, build in todo:
        parts, bad, need = check(lib, name, build)
        wrong += [f"{name} {b}" for b in bad if name != "gift-all" or b.startswith("same")]
        for p in parts if name != "gift-all" else []:
            k = (p["ref"].replace(".dat", ""), int(p["col"]))
            used[k] = used.get(k, 0) + 1
        write(name, title, [("all", [l for _, _, ls in build for l in ls])], "From the parts of one LEGO Bonsai Tree set, 10281. Checked by computer. Not built by hand.", species=f"For {who}", gift=who)
        sj, k = [], 0
        for n, (key, say, ls) in enumerate(build, 1):
            ix = list(range(k, k + len(ls)))
            sj.append({"n": n, "start": k, "count": len(ls), "key": key, "say": say, "need": [build[i][0] for i in need[n - 1]], "parts": st.callout(parts, ix, cols), "sub": []})
            k += len(ls)
        json.dump({"id": name, "title": title, "assemblies": [{"id": "a0", "link": 0, "section": "link_0.ldr", "name": "Main build", "kind": "main", "steps": sj, "parts": k, "floating": 0}],
                   "bags": [], "parts_total": k, "kinds": len({(p["ref"], p["col"]) for p in parts})}, open(os.path.join(HERE, "data", name + ".steps.json"), "w"), indent=1)
    for k, n in sorted(used.items()):
        if n > BOX.get(k, 0):
            wrong.append(f"box: {k} used {n}, the set has {BOX.get(k, 0)}")
    print("all three:", sum(used.values()), "parts,", len(used), "kinds")
    print("\n".join(wrong) or "check: every part is in the box, every part is held, no two parts share a place")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
