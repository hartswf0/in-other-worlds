#!/usr/bin/env python3
"""bonsai.py: the showpieces from one LEGO Bonsai Tree box, 10281. One source for the book, the step viewer, the game and the LDraw file.

  python3 -B bonsai.py freeze <key> <file.py> <function>   keep a design as it is now: bonsai/<key>.json (title, stages, part lines)
  python3 -B bonsai.py make [key ...]                      check it, cut the stages into small steps, and write
        data/box-<key>.json .mpd .mpd.txt .steps.json      for index.html and book.html (small steps)
        ldraw/<key>.mpd, ldraw/<key>-parts.csv             the model to edit: one named submodel for each stage; then read again and checked
        dishes.js                                          for the game, gifts.html (one piece for each stage)
  python3 -B giant_bake.py bonsai.py <key> play-<key>      the shapes for the game
  node make_books.cjs all box-<key>                        the book and the picture
  python3 -B bonsai.py index                               the cards of index.html
"""
import collections
import csv
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import steps as st  # noqa: E402
from build_data import Library, DEFAULT_LIB  # noqa: E402
from onebox import BOX, check, tips  # noqa: E402
import axles  # noqa: E402

# key: noun, what the page says when it is finished, what it looks like after a stage, what else it could be, new names for stages, what the critics said
D = {
    "hut": dict(noun="hut", done="The hut walks away. Its chimney still smokes.", now={"front foot": "One bird foot.", "back foot": "Two bird feet, one step apart.", "back shin": "Two legs. Nobody is on them.", "belly": "A bird with no head.", "floor": "A table that walks.", "walls": "A box that walks.", "left roof": "A bird house on legs.", "door": "The hut has a mouth.", "right eye": "The hut looks at you."},
                could=["Stop after the belly. Add a neck and a head. It is a big bird.", "Stop after the floor. It is a table that walks.", "Turn the black bar in each eye. The hut looks sad."], names={"front shin": "front lower leg", "back shin": "back lower leg", "loft": "wide bricks", "gable": "front and back wall"}, said=["walking house", 4, 7]),
    "chiptree": dict(noun="tree", done="Uncle Chip walks out of the pot.", now={"pot floor": "A small table.", "pot rim": "A black pot.", "back leg": "A stump that leans.", "head": "A tall tower.", "roots": "A stump takes a step.", "right arm": "A stump waves.", "nose and brows": "A monkey looks at you.", "low blossom, right": "Now it has a flower hat.", "top blossom": "A cherry tree in bloom."},
                     could=["Stop after the nose. Add a round belly. It is a monkey.", "Take the arms off. Add two wings. It is an owl on a stump.", "Take the beard off. It is a young tree."], names={}, said=["tree", 4, 6]),
    "loco": dict(noun="engine", done="A steam engine. It is afraid of a snake.", now={"rails": "A short railway.", "rims": "A cannon on two wheels.", "ribs 2": "A cart that tips back.", "eye": "Somebody looks at you.", "crown": "An engine.", "frogs": "A cart full of frogs.", "snake head": "Now you see why."},
                 could=["Look at the snake alone. It is a tap.", "Look at the wagon alone. It is a market cart.", "Turn the head of the snake. It looks at the frogs."], names={"ribs 2": "more ribs", "stand": "posts", "cab low": "cab"}, said=["steam locomotive", 4, 6]),
    "skunk": dict(noun="skunk", done="The skunk smells a flower.", now={"back leg right": "Two legs. Nobody is on them.", "belly": "A box on legs.", "neck": "A black cat with no head.", "tail tip": "A tall black hook.", "skull": "It looks to one side.", "face": "A badger.", "white hair": "A skunk."},
                  could=["Take the tail off. It is a badger.", "Take the flower off. Put it in a vase."], names={"nod": "neck joint", "stem": "flower stem", "bark": "log bark", "joke": "frogs", "secret": "hidden frog"}, said=["skunk", 4, 6]),
    "dancer": dict(noun="dancer", done="The flower dancer turns on one foot.", now={"lid": "A box.", "golden ring": "A cake.", "guests": "A cake with eight guests.", "thigh": "A lamp.", "chest": "A chess piece.", "skull": "A robot on one leg.", "back leg": "She kicks.", "white lace 2": "A snow tree.", "skirt of frogs": "A skirt made of frogs.", "flowers": "Her hair is a garden."},
                   could=["Take the dancer off. It is a cake.", "Give her a leaf for a hat.", "Turn her on the axle."], names={"skirt frame 2": "small plates", "white lace 2": "more lace", "moss 2": "more moss", "white shoe 2": "other shoe", "floor of the stage": "stage floor"}, said=["ballerina", 4, 6]),
    "scorpion": dict(noun="scorpion", done="The scorpion does not see the frog in its claw.", now={"leg left 4": "A table with eight legs.", "arm right": "A robot that wants a hug.", "claw right": "A crab.", "armour": "A crab with a coat.", "tail": "A teapot, or a crane.", "sting": "Do not touch."},
                     could=["Take the tail off. It is a crab.", "Turn the head. It looks at the frog."], names={"patch": "ground", "guests": "frogs in the shell", "mimic": "brown frog", "catch": "small frog"}, said=["scorpion", 4, 6]),
    "chiphead": dict(noun="head", done="Uncle Chip tells a story. The frogs listen.", now={"coat": "A low hill.", "neck": "A hill with a post.", "face": "A blank sign on a post.", "sides of the head": "A box on a post.", "glasses": "An owl looks at you.", "nose": "A bird with a long beak.", "pipe": "A puppet with a pipe.", "back hair": "Long hair. No hat.", "brim": "A head under a table.", "crown": "An old face in a brown hat.", "sides of the hat": "A garden on a hat."}, could=["Stop after the nose. It is a bird on a post.", "Take the hat off. Put flowers in the head.", "Take the pipe away. Put a flower there."], names={"lean": "brackets"}, said=["person in a wide hat", 4, 6]),
    "snail": dict(noun="snail", done="The snail looks back. Three frogs ride on its tail.", now={"tail": "A raft with a tail.", "riders": "A raft with three frogs.", "shell 2": "A boat with a table.", "shell 5": "A barrel on a boat.", "front line": "A wall with a ring.", "front spiral": "Half a shell.", "back spiral": "A shell with two faces.", "neck": "A shell with a bent pipe.", "face": "A snail smiles. It has no eyes."}, could=["Stop after the riders. It is a ferry with three passengers.", "Stop after the neck. Add a beak. It is a swan.", "Turn the head. The snail looks at you."], names={"shell 1": "shell", "shell 2": "first ring", "shell 3": "second ring", "shell 4": "third ring", "shell 5": "last ring", "riders": "frogs"}, said=["snail", 4, 5]),
    "gramophone": dict(noun="gramophone", done="The gramophone plays flowers.", now={"back leg": "Two posts on a mat.", "gold band": "A box on two posts.", "back legs": "A box on four legs.", "record": "A table with a black record.", "crank": "A record player with a crank.", "neck": "A record player with a pipe.", "small rings": "A small lamp.", "round rim": "A gramophone.", "frogs": "The horn is full of flowers.", "rug frogs": "Petals fall on the rug."}, could=["Take the crank off. Turn the horn down. It is a desk lamp.", "Leave the box out. The horn is a sunflower.", "Turn the horn. The gramophone plays to you."], names={}, said=["gramophone", 4, 6]),
    "peacock": dict(noun="peacock", done="The peacock lifts one foot. The frog looks up.", now={"standing leg": "One leg.", "belly": "A tray on one leg.", "smooth back": "A boat on one leg.", "high feathers": "A chair with a high back.", "side feathers": "A big fan.", "lifted leg": "A fan takes a step.", "neck": "A bird with no head.", "head": "A peacock with no crest."}, could=["Take the neck off. It is a tree in bloom.", "Close the fan. It is an ostrich.", "Turn the head. The peacock looks at the frog."], names={"tie": "top plate", "glow": "inner feathers"}, said=["peacock", 3, 6]),
    "rooster": dict(noun="rooster", done="The rooster shouts. Two frogs run away.", now={"legs": "Two thin legs.", "claws": "Two feet with big claws.", "back": "A box on legs.", "breast feathers": "A box with a round shield.", "wings": "A bird with no head.", "neck": "A bird with a short neck.", "face": "A bird shouts.", "comb": "A hen with no tail.", "big tail feather": "A hen with a big handle.", "right gold lines": "A rooster with half a tail."}, could=["Open the tail. It is a turkey.", "Take the tail and the comb off. It is a chick.", "Take the comb off. Make the tail flat. It is a roadrunner."], names={"right fan": "right half of the tail", "left fan": "left half of the tail", "tail root": "tail foot", "right side": "right side of the body", "left side": "left side of the body"}, said=["rooster", 3, 5]),
    "octopus": dict(noun="octopus", done="The octopus gives you a flower.", now={"rock top": "A black rock.", "right tip": "A snake on a rock.", "hanging arm": "A starfish on a rock.", "flower": "A flower in a vase.", "head box top": "A box with arms.", "eyes": "It looks at the flower.", "scales": "A shy octopus."}, could=["Take the head off. It is a starfish.", "Stop after the flower. It is a vase.", "Turn the head down. The octopus sleeps."], names={"nod joint": "head joint", "hub": "middle plates", "scales": "skin"}, said=["octopus", 3, 5]),
    "mermaid": dict(noun="mermaid", done="The mermaid looks in the mirror.", now={"rock top": "A rock in the sea.", "tail front": "A ramp on a rock.", "fin": "A whale dives.", "shoulders": "A tail with shoulders.", "mirror": "She holds a mirror. She has no head.", "face": "She sees you.", "back lock 3": "Half of her hair.", "front lock 3": "Her hair is made of frogs.", "back scales 2": "A fish tail with scales.", "fin scales": "A pale fin."}, could=["Stop after the fin. It is a whale that dives.", "Take the hair off. Put a hat on. It is a sailor with a fish tail.", "Turn the head. She looks at you."], names={"back lock 1": "hair back, first lock", "back lock 2": "hair back, second lock", "back lock 3": "hair back, third lock", "front lock 1": "hair front, first lock", "front lock 2": "hair front, second lock", "front lock 3": "hair front, third lock", "fin": "fork of the tail", "weed": "flowers on the rock"}, said=["mermaid", 3, 5]),
    "cow": dict(noun="cow", done="The cow brings you a flower.", now={"four legs": "Four posts in the grass.", "flowers": "A small garden.", "belly": "A table in a meadow.", "neck": "A table with a tongue.", "side hair": "A pink sheep with no head.", "tail": "A cow with no head.", "horns": "A bull with no face.", "eyes and nose": "A calf looks at you."},
                could=["Take the horns off. It is a sheep.", "Take the head off. It is a pink sofa.", "Turn the frogs. Now the cow has curls."], names={"ruff": "ears and top of the head", "skull": "head", "pins": "neck pins"}, said=["bull", 4, 6]),
    "strongman": dict(noun="strongman", done="The strongman lifts two flowers.", now={"leg right": "A bridge.", "back": "A table with boots.", "forearm right": "Hands up.", "jaw": "A robot.", "nose": "He has a frog for a nose.", "bar": "He dries the washing.", "disc right": "A strong robot.", "moustache": "An old man."},
                      could=["Take the bar away. He surrenders.", "Put a long plate on his hands. He is a table.", "Stop after the legs. It is a bridge for frogs."], names={"disc left": "left weight", "disc right": "right weight", "bar skin": "bar top", "singlet front": "shirt front", "singlet back": "shirt back", "breast bone front": "front frame", "breast bone back": "back frame"}, said=["weightlifter", 4, 5]),
    "teapot": dict(noun="teapot", done="The teapot boils. The frogs lift the lid.", now={"bottom": "A plate.", "wall": "A round tower.", "handle": "A mug.", "bath": "Who is in there?", "lid": "A pagoda."},
                   could=["Take the spout off. It is a mug.", "Put flowers in it. It is a vase."], names={}, said=["teapot", 4, 6]),
    "ostrich": dict(noun="ostrich", done="The ostrich takes a big step. The frog looks up.", now={"feet": "Two shoes. Nobody is in them.", "front shin": "A post with a shoe.", "back thigh": "Two legs walk away.", "belly": "A long table that walks.", "back": "A beetle on two legs.", "neck": "A long neck. It has no head.", "eyes": "It sees you.", "right wing": "It has one wing.", "collar": "It is dressed for a party.", "frog": "The frog has the best seat."}, could=["Stop after the ribs. It is a table that walks.", "Take the wings off. It is a dinosaur.", "Put pink frogs on the body. It is a flamingo."], names={"stern": "back end", "front shin": "thin front leg", "back shin": "thin back leg", "big plate": "strong floor", "right fringe": "end of the right wing", "left fringe": "end of the left wing", "frog": "frog and plants"}, said=["ostrich", 3, 6]),
    "cat": dict(noun="cat", done="The cat looks at the frog. The frog sits on its tail.", now={"legs": "A chair with paws.", "deck": "A small table.", "neck": "A sofa with no cat.", "tail": "A pipe. A frog lives on it.", "head": "A box on a neck.", "eyes": "It sees you.", "muzzle": "It smells a flower.", "left ear": "It hears with one ear.", "right ear": "It hears everything."}, could=["Stop after the grass. It is a sofa for a frog.", "Put the ears on the side. It is a dog.", "Take the ears off. It is an owl."], names={"rug": "ground", "deck": "two joined layers", "face plates": "front of the face", "right fur": "fur on one side", "left fur": "fur on the other side"}, said=["cat", 4, 6]),
    "flamingo": dict(noun="flamingo", done="The flamingo stands on one leg. Two frogs look up.", now={"bent leg": "The number four.", "belly": "A table on one leg.", "back": "A boat on a post.", "breast": "A bird with no neck.", "neck": "A question with no word.", "beak": "A bird with a black hook.", "face": "It sees you.", "breast feathers": "It has a pink shirt.", "back feathers 2": "Ninety-eight feathers. Each one is a frog.", "shore 2": "It has cold feet."}, could=["Stop after the belly. It is a table for a frog.", "Take the head off. Put a lamp there.", "Take the frogs off. It is a brown stork."], names={"smooth leg": "smooth leg and toes", "deep water": "green in the water", "deep water 2": "more green in the water", "shore 2": "end of the shore", "frogs": "frogs and flowers", "left feathers 2": "more left feathers", "right feathers 2": "more right feathers", "back feathers 2": "last feathers"}, said=["flamingo", 4, 6]),
    "umbrella": dict(noun="umbrella", done="Ninety-six frogs make a roof. Three frogs stay dry under it. One frog likes the rain.", now={"hook": "A big hook.", "stick": "A walking stick for a giant.", "arms": "A sign with no words.", "corners": "A table on one leg.", "third row": "A table with a small hill.", "top": "A dark umbrella. Where are the frogs?", "roof frogs, first side": "Twenty-four frogs climb on the roof.", "roof frogs, fourth side": "An umbrella made of frogs.", "puddle": "One frog likes the rain."}, could=["Stop after the hook. It is a hook for a giant's coat.", "Stop after the corners. It is a table for a frog family.", "Take the hook off. It is a tree with pink flowers."], names={"arms": "cross on the stick", "ribs": "black ribs", "top": "top and tip", "moss": "moss on the wall", "corners": "four corners"}, said=["umbrella", 4, 6]),
}
KEYS = [k for k in D if os.path.exists(f"{HERE}/bonsai/{k}.json")]
SMALL = {"98138", "33320", "32606", "2423", "32607", "24866", "6141", "2417", "15068", "11477"}


def load(key):
    o = json.load(open(f"{HERE}/bonsai/{key}.json"))
    names = D[key]["names"]
    return o["title"], [(names.get(k, k), say, ls) for k, say, ls in o["stages"]]


for _k in KEYS:          # giant_bake.py asks for bonsai.<key>()
    globals()[_k] = lambda k=_k: load(k)


def small_steps(stages):
    """Each stage in steps of a few parts. In each step every part goes on something that is there already, the lowest first."""
    ps, bad, _, _ = check(stages)
    if bad:
        raise SystemExit("\n".join(bad))
    out, k, on = [], 0, set()
    for key, say, ls in stages:
        todo, line, loose = set(range(k, k + len(ls))), [], False
        while todo:
            can = [i for i in todo if ps[i]["on"] & on]
            loose |= not can and bool(line)                     # parts that lie side by side on the table until the next stage
            can = can or [max(todo, key=lambda i: ps[i]["hi"][1])]
            last = ps[line[-1]] if line else None
            low = max(ps[i]["hi"][1] for i in can)
            i = min((i for i in can if ps[i]["hi"][1] > low - 9), key=lambda i: (last is not None and (ps[i]["id"], ps[i]["col"]) != (last["id"], last["col"]), last is not None and ps[i]["id"] != last["id"], -ps[i]["hi"][1], ps[i]["T"][0], ps[i]["T"][2]))
            line.append(i); todo.discard(i); on.add(i)
        cuts, now = [], []
        for i in line:
            kinds = {(ps[j]["id"], ps[j]["col"]) for j in now + [i]}
            if now and not loose and (len(kinds) > 5 or len(now) >= (24 if all(ps[j]["id"] in SMALL for j in now + [i]) and len(kinds) < 4 else 10)):
                cuts.append(now); now = []
            now.append(i)
        cuts.append(now)
        if len(cuts) > 1 and len(cuts[-1]) < 3:
            rest = cuts.pop(); cuts[-1] += rest
        for n, c in enumerate(cuts, 1):
            out.append((key if n == 1 else f"{key} ({n})", say if n == 1 else f"More for the {re.sub(r'^more ', '', key)}. Part {n} of {len(cuts)}.", [ls[i - k] for i in c]))
        k += len(ls)
    bad = check(out)[1]
    if bad:
        raise SystemExit("small steps\n" + "\n".join(bad))
    return out


def ldraw(key, title, stages):
    """The model to edit, and the list of parts. The file is read again by a second, small reader, and that is what gets checked."""
    slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    names = [f"{i:02d}-{slug(k)}.ldr" for i, (k, _, _) in enumerate(stages, 1)]
    fine = small_steps(stages)
    L = [f"0 FILE {key}.mpd", f"0 {title}", f"0 Name: {key}.mpd", "0 // All parts come from one LEGO Bonsai Tree box, 10281. LEGO is a trademark of the LEGO Group, which has no part in this."]
    for n, (_, say, _) in zip(names, stages):
        L += [f"0 // {say}", f"1 16 0 0 0 1 0 0 0 1 0 0 0 1 {n}", "0 STEP"]
    L.append("0 NOFILE")
    for n, (k, say, _) in zip(names, stages):
        L += [f"0 FILE {n}", f"0 {say}", f"0 Name: {n}"]
        for q, _, ls in fine:
            if q == k or q.startswith(k + " ("):
                L += [*ls, "0 STEP"]
        L.append("0 NOFILE")
    path = f"{HERE}/ldraw/{key}.mpd"
    open(path, "w", newline="").write("\r\n".join(L) + "\r\n")
    files, cur = {}, None
    for l in open(path, newline="").read().splitlines():
        if l.startswith("0 FILE "): cur = l[7:].strip().lower(); files[cur] = []
        elif l.startswith("0 NOFILE"): cur = None
        elif cur: files[cur].append(l)
    lib, got, bad = Library(DEFAULT_LIB), [], []

    def walk(n, R, T, col, inside):
        if n in inside:
            bad.append("a model that holds itself: " + n); return
        for l in files[n]:
            t = l.split()
            if not t or t[0] != "1": continue
            c, v, q = int(t[1]), np.array(t[2:14], float), " ".join(t[14:]).lower()
            c, r = col if c == 16 else c, v[3:].reshape(3, 3)
            if abs(r @ r.T - np.eye(3)).max() > 2e-3 or np.linalg.det(r) < 0: bad.append("stretched or mirrored: " + l)
            if q in files: walk(q, R @ r, R @ v[:3] + T, c, inside + (n,))
            else:
                if not lib.find(q): bad.append("no such part: " + q)
                got.append((q[:-4], c, R @ v[:3] + T, R @ r))
    walk(next(iter(files)), np.eye(3), np.zeros(3), 16, ())
    again, i = [], 0
    for k, _, ls in stages:
        again.append((k, "", ["1 %d %s %s %s.dat" % (c, " ".join("%.5f" % x for x in T), " ".join("%.6f" % x for x in R.ravel()), a) for a, c, T, R in got[i:i + len(ls)]])); i += len(ls)
    ps, b2, _, links = check(again)
    twice = collections.Counter((a, *np.round(T, 1), *np.round(R.ravel(), 2)) for a, _, T, R in got)
    bad += b2 + ["twice at one place: " + k[0] for k, n in twice.items() if n > 1]
    bad += [f"axle turned {g} degrees in {w}: {x} in {y}. Only quarter turns fit" for g, w, x, _, y in axles.check(again)[2]]
    use = collections.Counter((a, c) for a, c, _, _ in got)
    with open(f"{HERE}/ldraw/{key}-parts.csv", "w", newline="") as h:
        w = csv.writer(h); w.writerow(["part", "colour", "in the box", "used", "left"])
        for (a, c), n in sorted(BOX.items()): w.writerow([a, c, n, use.get((a, c), 0), n - use.get((a, c), 0)])
    return len(got), links, bad, tips(ps), fine


def main(todo):
    from gifts import dump
    lib = Library(DEFAULT_LIB); cols = st.colours(lib); wrong = 0
    for key in todo:
        title, stages = load(key)
        n, links, bad, t, fine = ldraw(key, title, stages)
        wrong += len(bad)
        need = check(fine)[2]
        prep = st.prepare(lib, [st.parse_line(l, i) for i, l in enumerate(l for _, _, ls in fine for l in ls)], {})
        dump(f"box-{key}", title, "box", fine, prep, need, cols)
        # does a part go on from above (1) or from below (-1), seen from its own studs? The arrow in the book shows it
        ps, way, on = check(fine)[0], [], set()
        for i, p in enumerate(ps):
            side = [float((ps[j]["T"] - p["T"]) @ p["R"][:, 1]) for j in p["on"] if j in on]
            way.append(-1 if side and max(side) < -1 else 1); on.add(i)
        f = f"{HERE}/data/box-{key}.steps.json"; o = json.load(open(f))
        for q in o["assemblies"][0]["steps"]:
            q["way"] = way[q["start"]:q["start"] + q["count"]]
        json.dump(o, open(f, "w"), indent=1)
        f = f"{HERE}/data/box-{key}.json"; o = json.load(open(f)); s = D[key]["said"]
        o.update(dish=key, species="From one Bonsai Tree box", said=s, lineage="one box", group="From one Bonsai Tree box", order=0, real_parts=n)
        json.dump(o, open(f, "w"), indent=1)
        print(f"{key}: {n} parts, {len(stages)} stages, {len(fine)} small steps, {links} stud links, {len(bad)} problems in the file, balance room {t.get('room')}"); print("\n".join(bad[:10]))
    rows = [{"id": f"play-{k}", "noun": D[k]["noun"], "done": D[k]["done"], "now": {D[k]["names"].get(a, a): b for a, b in D[k]["now"].items()}, "could": D[k]["could"], "book": f"box-{k}"} for k in KEYS]
    open(f"{HERE}/dishes.js", "w").write("// written by bonsai.py: the builds from one Bonsai Tree box, for the game\nexport const DISHES = " + json.dumps(rows, indent=1) + ";\n")
    return 1 if wrong else 0


def index():
    """The rows for index.html. Run it after the books and the pictures are there."""
    import base64
    f = f"{HERE}/data/builds.json"
    rows = [r for r in json.load(open(f)) if not r["id"].startswith("box-")]
    for k in KEYS:
        i, s = json.load(open(f"{HERE}/data/box-{k}.json")), json.load(open(f"{HERE}/data/box-{k}.steps.json"))
        t = f"{HERE}/data/thumbs/box-{k}.webp"
        rows.append({"id": i["id"], "title": i["title"], "species": i["species"], "lineage": i["lineage"], "group": i["group"], "order": 0, "note": i["note"], "static": True, "real_parts": i["pieces"], "custom": 0,
                     "components": 1, "self_contained": True, "gates_passed": None, "motor": None, "run": None, "pieces": i["pieces"], "steps": s["assemblies"][0]["steps"][-1]["n"], "bags": 0, "subassemblies": [],
                     "book": os.path.exists(f"{HERE}/books/box-{k}.pdf"), "dish": k, "said": i["said"], "thumb": "data:image/webp;base64," + base64.b64encode(open(t, "rb").read()).decode()})
    json.dump(rows, open(f, "w"), indent=1)
    print(len(rows), "builds in the list")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "index":
        sys.exit(index())
    if a[0] == "freeze":
        import importlib.util
        key, path, fn = a[1:4]
        try: import clay  # noqa: F401  (the kitchen has a file of this name in each folder: take the shared one first)
        except ImportError: pass
        sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
        sp = importlib.util.spec_from_file_location("dish", path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
        title, stages = getattr(m, fn)()
        json.dump({"title": title, "stages": [s for s in stages if s[2]]}, open(f"{HERE}/bonsai/{key}.json", "w"), indent=0)
        print(key, title, sum(len(s[2]) for s in stages), "parts")
    else:
        sys.exit(main(a[1:] or KEYS))
