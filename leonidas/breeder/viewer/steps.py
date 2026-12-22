#!/usr/bin/env python3
"""Turn a packed viewer model (data/<id>.mpd) into building instructions.

For every sub-model link_<i>.ldr it
  * orders the parts the way a person would place them: bottom layer first, and after that only parts that
    clutch (studs) or slide onto (Technic) something already placed, staying near the part just placed;
  * cuts that order into steps (one layer at a time, a few part kinds per step, like printed instructions);
  * rewrites the section with the parts in that order and standard LDraw "0 STEP" lines between steps
    (so the .mpd also opens step by step in LDraw tools);
and writes data/<id>.steps.json for the page:

  {"id", "assemblies": [{"id", "name", "link", "kind": "main"|"sub", "bag", "steps": [{"n", "start", "count",
      "parts": [{"id", "color", "desc", "qty"}], "custom": [...]}], "merge": {"into", "before_step"} }],
   "bags": [{"n", "assembly", "from_step", "to_step", "after": [bag ns]}],
   "parts_total", "kinds"}

"start"/"count" index the PART LINES of that link's section in the rewritten file (three.js LDrawLoader keeps
them as the link group's children in file order). A sub-assembly (a moving link: wheel, rotor, pinion ...)
is built on its own and joined to the main build just before the first main step that would close it in.

Geometry only. Connection test = arena/connect.py (stud planes + coaxial Technic lines on real LDraw part
geometry): a heuristic, not a physical build. Usage: steps.py ID [ID ...]
"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "arena"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "forge", "facts", "tools"))
import connect  # noqa: E402
from ldraw_bbox import Library, DEFAULT_LIB, analyse  # noqa: E402

LAYER = 6.0          # LDU: parts whose bottoms are within this are one layer (a plate is 8 LDU)
MAX_STEP = 8         # parts in one step, unless they are all the same kind (then up to MAX_SAME)
MAX_SAME = 12
MAX_KINDS = 3
BAG_STEPS = 6        # main-build steps per bag


def sections(text):
    head, secs, cur = [], [], None
    for ln in text.splitlines():
        if ln.startswith("0 FILE "):
            cur = [ln[7:].strip(), []]
            secs.append(cur)
        elif cur is None:
            head.append(ln)
        else:
            cur[1].append(ln)
    return head, secs


def part_line(ln):
    t = ln.split()
    return len(t) >= 15 and t[0] == "1"


def parse_line(ln, i):
    t = ln.split()
    return {"i": i, "line": ln, "id": os.path.splitext(" ".join(t[14:]))[0], "ref": " ".join(t[14:]), "col": t[1],
            "T": np.array(list(map(float, t[2:5]))), "R": np.array(list(map(float, t[5:14]))).reshape(3, 3)}


def own_bbox(name, own, lib, cache, depth=0):
    """bbox (lo, hi) of one of the file's own sub-models, in its own frame."""
    if name in cache:
        return cache[name]
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    for ln in own.get(name, []):
        if not part_line(ln):
            continue
        p = parse_line(ln, 0)
        key = p["ref"].replace("\\", "/").lower()
        if key in own and depth < 6:
            blo, bhi = own_bbox(key, own, lib, cache, depth + 1)
        else:
            try:
                a = analyse(lib, p["ref"] if p["ref"].lower().endswith(".dat") else p["id"] + ".dat")
            except Exception:
                continue
            blo, bhi = np.array(a["bbox_min"]), np.array(a["bbox_max"])
        if not np.all(np.isfinite(blo)):
            continue
        c = np.array([[x, y, z] for x in (blo[0], bhi[0]) for y in (blo[1], bhi[1]) for z in (blo[2], bhi[2])])
        W = (p["R"] @ c.T).T + p["T"]
        lo, hi = np.minimum(lo, W.min(0)), np.maximum(hi, W.max(0))
    if not np.all(np.isfinite(lo)):
        lo, hi = np.zeros(3), np.zeros(3)
    cache[name] = (lo, hi)
    return cache[name]


def prepare(lib, parts, own):
    """connect.prepare for library parts; an own sub-model reference gets its bbox and no features."""
    libparts = [p for p in parts if p["ref"].replace("\\", "/").lower() not in own]
    connect.prepare(lib, libparts)
    cache = {}
    for p in parts:
        key = p["ref"].replace("\\", "/").lower()
        if key in own:
            lo, hi = own_bbox(key, own, lib, cache)
            c = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
            W = (p["R"] @ c.T).T + p["T"]
            p.update(lo=W.min(0), hi=W.max(0), desc="Sub-model " + p["ref"], studs=[], lines=[], submodel=True)
    return parts


def adjacency(parts):
    n = len(parts)
    adj = {i: set() for i in range(n)}
    for i in range(n):
        for j in range(i + 1, n):
            A, B = parts[i], parts[j]
            if not connect.boxes_near(A, B):
                continue
            if A.get("submodel") or B.get("submodel"):
                ok = connect.boxes_near(A, B, 0.5)       # no features for a sub-model: touching counts
            else:
                ok = connect.stud_link(A, B) or connect.stud_link(B, A) or connect.technic_link(A, B)
            if ok:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def order_parts(parts, adj):
    """Greedy placement order. LDraw -Y is up, so a part's bottom is hi[1] and larger means lower."""
    n = len(parts)
    if not n:
        return []
    bottom = np.array([p["hi"][1] for p in parts])
    floor = bottom.max()
    placed, order = set(), []
    last = None
    while len(order) < n:
        cand = [i for i in range(n) if i not in placed and (bottom[i] >= floor - LAYER or adj[i] & placed)]
        if not cand:   # nothing attaches to what is placed: start the lowest loose part (reported as floating)
            cand = [i for i in range(n) if i not in placed]
        low = max(bottom[i] for i in cand)
        cand = [i for i in cand if bottom[i] >= low - LAYER]       # lowest layer first

        def key(i):
            p = parts[i]
            same = 0 if last is not None and p["id"] == parts[last]["id"] and p["col"] == parts[last]["col"] else 1
            d = float(np.linalg.norm(((p["lo"] + p["hi"]) - (parts[last]["lo"] + parts[last]["hi"])) / 2)) if last is not None else 0.0
            c = (p["lo"] + p["hi"]) / 2
            return (same, round(d / 20), p["id"], p["col"], round(float(c[0])), round(float(c[2])), p["line"])
        nxt = min(cand, key=key)
        order.append(nxt)
        placed.add(nxt)
        last = nxt
    return order


def cut_steps(parts, order):
    steps, cur = [], []
    n = len(parts)
    max_step = int(min(16, max(MAX_STEP, n / 30)))     # bigger builds get fuller steps, as printed kits do
    max_same = 2 * max_step if n > 120 else MAX_SAME
    max_kinds = MAX_KINDS + (1 if n > 120 else 0)
    span = 24.0 if n > 60 else LAYER                    # a step may cover one brick height of layers

    def kinds(ix):
        return {(parts[i]["id"], parts[i]["col"]) for i in ix}
    for i in order:
        if cur:
            layer_change = abs(parts[i]["hi"][1] - parts[cur[0]]["hi"][1]) > span
            k = kinds(cur)
            all_same = len(k | {(parts[i]["id"], parts[i]["col"])}) == 1
            full = len(cur) >= (max_same if all_same else max_step)
            new_kind = (parts[i]["id"], parts[i]["col"]) not in k and len(k) >= max_kinds
            if layer_change or full or new_kind or parts[i].get("submodel") or parts[cur[-1]].get("submodel"):
                steps.append(cur)
                cur = []
        cur.append(i)
    if cur:
        steps.append(cur)
    # fold a lone part into the previous step when that step is small and on the same layer
    out = []
    for s in steps:
        if out and len(s) == 1 and len(out[-1]) < 4 and not parts[s[0]].get("submodel") \
                and abs(parts[s[0]]["hi"][1] - parts[out[-1][0]]["hi"][1]) <= span and len(kinds(out[-1] + s)) <= max_kinds:
            out[-1] = out[-1] + s
        else:
            out.append(s)
    return out


def callout(parts, ix, cols):
    agg = {}
    for i in ix:
        p = parts[i]
        k = (p["ref"], p["col"])
        if k not in agg:
            agg[k] = {"id": p["ref"], "color": int(p["col"]) if p["col"].isdigit() else p["col"],
                      "color_name": cols.get(p["col"], ""), "desc": p.get("desc", ""), "qty": 0}
        agg[k]["qty"] += 1
    return list(agg.values())


def colours(lib):
    out = {}
    try:
        for ln in open(os.path.join(lib.root, "LDConfig.ldr"), encoding="utf-8", errors="replace"):
            m = re.match(r"0 !COLOUR (\S+)\s+CODE\s+(\d+)", ln)
            if m:
                out[m.group(2)] = m.group(1).replace("_", " ")
    except OSError:
        pass
    return out


def nice(name):
    s = re.sub(r"_21980$|_v2$", "", name).replace("_", " ").strip()
    return s[:1].upper() + s[1:]


def main(ids):
    lib = Library(DEFAULT_LIB)
    cols = colours(lib)
    for bid in ids:
        mpd = os.path.join(HERE, "data", f"{bid}.mpd")
        info = json.load(open(os.path.join(HERE, "data", f"{bid}.json")))
        head, secs = sections(open(mpd, encoding="utf-8", errors="replace").read())
        own_all = {nm.replace("\\", "/").lower(): body for nm, body in secs}
        # the file's own sub-models (not the embedded library parts/primitives)
        own = {k: v for k, v in own_all.items() if k.endswith((".ldr", ".mpd"))}
        links = [nm for nm, _ in secs if re.fullmatch(r"link_\d+\.ldr", nm)]
        link_names = info.get("links") or links
        asm, new_secs = [], {}
        geo = {}
        for li, nm in enumerate(links):
            body = own[nm]
            meta = [ln for ln in body if not part_line(ln) and ln.strip() != "0 STEP"]
            plines = [ln for ln in body if part_line(ln)]
            parts = prepare(lib, [parse_line(ln, i) for i, ln in enumerate(plines)], own)
            adj = adjacency(parts)
            order = order_parts(parts, adj)
            steps = cut_steps(parts, order)
            floating = sum(1 for i in range(len(parts)) if not adj[i]) if len(parts) > 1 else 0
            lines, sj, k = [], [], 0
            for n, s in enumerate(steps, 1):
                for i in s:
                    lines.append(parts[i]["line"])
                lines.append("0 STEP")
                sj.append({"n": n, "start": k, "count": len(s), "parts": callout(parts, s, cols),
                           "sub": [parts[i]["ref"] for i in s if parts[i].get("submodel")]})
                k += len(s)
            new_secs[nm] = meta + lines
            # sub-model children inside this link (e.g. FORGE's rotor.ldr) are their own kind of sub-assembly
            lo = np.min([p["lo"] for p in parts], 0) if parts else np.zeros(3)
            hi = np.max([p["hi"] for p in parts], 0) if parts else np.zeros(3)
            geo[li] = (lo, hi, parts, steps)
            cust = [c["name"] for c in (info.get("custom") or []) if c.get("link", 0) == li]
            if cust:
                sj.append({"n": len(sj) + 1, "start": k, "count": 0, "parts": [], "custom": cust, "sub": []})
            ln_name = link_names[li] if li < len(link_names) else nm
            asm.append({"id": f"a{li}", "link": li, "section": nm, "name": "Main build" if li == 0 else nice(ln_name),
                        "kind": "main" if li == 0 else "sub", "steps": sj, "parts": len(parts), "floating": floating})
        # where does each sub-assembly join the main build? Just before the first main step that puts a part
        # over its footprint, above its top (it could not go in after that), else at the end.
        if geo:
            mlo, mhi, mparts, msteps = geo[0]
            for a in asm[1:]:
                lo, hi = geo[a["link"]][0], geo[a["link"]][1]
                before = len(msteps) + 1
                if geo[a["link"]][2]:
                    for n, s in enumerate(msteps, 1):
                        hit = False
                        for i in s:
                            p = mparts[i]
                            over = p["lo"][0] < hi[0] and p["hi"][0] > lo[0] and p["lo"][2] < hi[2] and p["hi"][2] > lo[2]
                            above = p["hi"][1] <= lo[1] + LAYER
                            if over and above:
                                hit = True
                                break
                        if hit:
                            before = n
                            break
                a["merge"] = {"into": "a0", "before_step": before}
        # bags: the main build in runs of BAG_STEPS steps; every sub-assembly is a bag of its own (parallel)
        bags = []
        if asm:
            ms = len(asm[0]["steps"])
            for b0 in range(0, max(ms, 1), BAG_STEPS):
                bags.append({"n": len(bags) + 1, "assembly": "a0", "from_step": b0 + 1,
                             "to_step": min(ms, b0 + BAG_STEPS), "after": [bags[-1]["n"]] if bags else []})
            for a in asm[1:]:
                if not a["steps"]:
                    continue
                bags.append({"n": len(bags) + 1, "assembly": a["id"], "from_step": 1, "to_step": len(a["steps"]),
                             "after": []})
                a["bag"] = bags[-1]["n"]
            # a main bag that starts at/after a merge needs that sub-assembly's bag done
            for a in asm[1:]:
                if "bag" not in a:
                    continue
                for b in bags:
                    if b["assembly"] == "a0" and b["from_step"] <= a["merge"]["before_step"] <= b["to_step"] + 1 \
                            and b["from_step"] <= a["merge"]["before_step"]:
                        if b["from_step"] <= a["merge"]["before_step"] <= b["to_step"]:
                            b["after"].append(a["bag"])
                            a["merge"]["bag"] = b["n"]
                if "bag" not in a["merge"]:
                    a["merge"]["bag"] = bags[[b["assembly"] for b in bags].index("a0") + (ms - 1) // BAG_STEPS]["n"] if ms else None
            for a in asm:
                if a["kind"] == "main":
                    a["bags"] = [b["n"] for b in bags if b["assembly"] == "a0"]
        out = {"id": bid, "title": info.get("title"), "assemblies": asm, "bags": bags,
               "parts_total": sum(a["parts"] for a in asm),
               "steps_total": sum(len(a["steps"]) for a in asm) + sum(1 for a in asm[1:] if a.get("merge")),
               "method": "bottom-up, connection-aware order on real LDraw geometry (arena/connect.py heuristic); "
                         "steps cut by layer and part kind. Not checked by building it."}
        json.dump(out, open(os.path.join(HERE, "data", f"{bid}.steps.json"), "w"), indent=1)
        text = "\n".join(head) + ("\n" if head else "")
        for nm, body in secs:
            text += f"0 FILE {nm}\n" + "\n".join(new_secs.get(nm, body)) + "\n"
        for f in (mpd, mpd + ".txt"):   # the same file twice: GitHub Pages compresses .txt but not .mpd
            open(f, "w").write(text)
        print(json.dumps({"id": bid, "assemblies": [(a["name"], a["parts"], len(a["steps"]), a.get("merge", {}).get("before_step"))
                                                    for a in asm], "bags": len(bags), "steps": out["steps_total"]}))


if __name__ == "__main__":
    main(sys.argv[1:])
