#!/usr/bin/env python3
"""Is the LDraw model one self-contained, fully built LEGO structure?

Reads a .mpd/.ldr written by to_ldraw.py and answers, with real LDraw geometry:
  * custom      - parts that are not real LDraw library parts (CUSTOM comments) -> must be 0
  * components  - the connection graph's connected components -> must be exactly 1
  * floating    - parts outside the largest component (with the nearest part)
  * electronics - motor 21980, a Pybricks hub, and a real sensor present and connected

Connections (heuristic, documented; rung: geometric check, not a build):
  1. STUD: a stud of A (LDraw stud primitive, world position, axis -Y up) is clutched by B
     when B's bounding-box bottom lies on A's stud base plane (|dy| <= 1 LDU) and the stud
     centre lies inside B's footprint (x, z inside B's bbox shrunk by 2 LDU). Inverted parts
     (studs pointing +Y) are checked the same way mirrored.
  2. TECHNIC: two parts are coupled when one has an axle or pin line (axle primitive, or a
     part whose description says Axle / Pin / Bush / Connector) and the other a hole line
     (pin hole or axle hole) that are coaxial (parallel axes, line distance <= 1 LDU) and
     overlap along the axis (spans overlap, 2 LDU slack).
  3. Gear meshing is NOT a structural connection.
Parts that only touch, rest on, or sit beside each other are NOT connected.

Usage: connect.py MODEL.mpd [--json OUT.json]
Exit code 0 when self-contained (0 custom, 1 component, electronics present), else 1.
"""
import argparse
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "forge", "facts", "tools"))
from ldraw_bbox import Library, DEFAULT_LIB, analyse  # noqa: E402

MOTORS = {"21980"}
HUBS = {"22127", "88012", "45601", "45609", "88009", "28738", "67718"}
SENSORS = {"26912", "37308", "37316", "29034"}
CONNECTOR_WORDS = re.compile(r"\b(axle|pin|bush|connector)\b", re.I)


def parse_model(path):
    parts, custom = [], []
    for line in open(path, encoding="utf-8", errors="replace"):
        t = line.split()
        if not t:
            continue
        if t[0] == "0" and "CUSTOM" in line:
            custom.append(line.strip())
        if t[0] == "1" and len(t) >= 15:
            col = t[1]
            T = np.array(list(map(float, t[2:5])))
            R = np.array(list(map(float, t[5:14]))).reshape(3, 3)
            pid = os.path.splitext(" ".join(t[14:]))[0]
            parts.append({"i": len(parts), "id": pid, "col": col, "T": T, "R": R})
    return parts, custom


def world(p, a):
    v = np.asarray(a, float)
    return p["R"] @ v + p["T"]


def waxis(p, a):
    v = p["R"] @ np.asarray(a, float)
    n = np.linalg.norm(v)
    return v / n if n else v


def prepare(lib, parts):
    cache = {}
    for p in parts:
        if p["id"] not in cache:
            cache[p["id"]] = analyse(lib, p["id"] + ".dat")
        a = cache[p["id"]]
        lo, hi = np.array(a["bbox_min"]), np.array(a["bbox_max"])
        corners = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
        W = (p["R"] @ corners.T).T + p["T"]
        p["lo"], p["hi"] = W.min(0), W.max(0)
        p["desc"] = a["description"]
        p["studs"] = [(world(p, s["pos"]), waxis(p, s["axis"])) for s in a["studs"]]
        lines = []
        for t in a["technic"]:
            kind = "shaft" if t["kind"] == "technic-axle" else "hole"
            c, ax = world(p, t["pos"]), waxis(p, t["axis"])
            half = max(t["span"] / 2, 4.0)
            lines.append((kind, c, ax, half))
        if CONNECTOR_WORDS.search(a["description"]) and not re.search(r"\bbeam\b|\bliftarm\b|\bbrick\b", a["description"], re.I):
            # the part itself is a shaft along its longest bbox axis
            ext = p["hi"] - p["lo"]
            k = int(np.argmax(ext))
            ax = np.zeros(3)
            ax[k] = 1.0
            lines.append(("shaft", (p["lo"] + p["hi"]) / 2, ax, ext[k] / 2))
        p["lines"] = lines
    return parts


def stud_link(a, b):
    """True if a stud of a is clutched by b."""
    for s, ax in a["studs"]:
        up = ax[1]  # stud primitives are modelled along local +Y; +1 = an upright stud (points to -Y)
        if abs(ax[1]) < 0.9:
            continue
        if up > 0:
            plane_ok = abs(b["hi"][1] - s[1]) <= 1.0
        else:
            plane_ok = abs(b["lo"][1] - s[1]) <= 1.0
        if not plane_ok:
            continue
        if b["lo"][0] + 2 <= s[0] <= b["hi"][0] - 2 and b["lo"][2] + 2 <= s[2] <= b["hi"][2] - 2:
            return True
    return False


def technic_link(a, b):
    for ka, ca, xa, ha in a["lines"]:
        for kb, cb, xb, hb in b["lines"]:
            if ka == "hole" and kb == "hole":
                continue
            if abs(abs(float(xa @ xb)) - 1) > 1e-3:
                continue
            d = cb - ca
            perp = d - (d @ xa) * xa
            if np.linalg.norm(perp) > 1.0:
                continue
            along = abs(float(d @ xa))
            if along <= ha + hb + 2.0:
                return True
    return False


def boxes_near(a, b, slack=2.0):
    return np.all(a["lo"] - slack <= b["hi"]) and np.all(b["lo"] - slack <= a["hi"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("--json")
    ap.add_argument("--lib", default=DEFAULT_LIB)
    a = ap.parse_args()
    lib = Library(a.lib)
    parts, custom = parse_model(a.model)
    prepare(lib, parts)
    n = len(parts)
    adj = {i: set() for i in range(n)}
    kinds = {}
    for i in range(n):
        for j in range(i + 1, n):
            A, B = parts[i], parts[j]
            if not boxes_near(A, B):
                continue
            how = None
            if stud_link(A, B) or stud_link(B, A):
                how = "stud"
            elif technic_link(A, B):
                how = "technic"
            if how:
                adj[i].add(j)
                adj[j].add(i)
                kinds[how] = kinds.get(how, 0) + 1
    seen, comps = set(), []
    for i in range(n):
        if i in seen:
            continue
        stack, comp = [i], []
        seen.add(i)
        while stack:
            k = stack.pop()
            comp.append(k)
            for m in adj[k]:
                if m not in seen:
                    seen.add(m)
                    stack.append(m)
        comps.append(sorted(comp))
    comps.sort(key=len, reverse=True)
    main_c = set(comps[0]) if comps else set()

    def label(p):
        return f"{p['id']} ({p['desc']}) at {np.round(p['T'], 1).tolist()}"

    floating = [label(parts[i]) for c in comps[1:] for i in c]
    ids_main = {parts[i]["id"] for i in main_c}
    elec = {
        "motor_21980": bool(MOTORS & ids_main),
        "hub": bool(HUBS & ids_main),
        "sensor": bool(SENSORS & ids_main),
    }
    rep = {
        "model": a.model, "parts": n, "custom_parts": len(custom), "custom": custom,
        "components": len(comps), "largest_component": len(main_c),
        "connected_fraction": round(len(main_c) / n, 3) if n else 0.0,
        "links": kinds, "floating": floating[:60],
        "electronics_connected": elec,
        "self_contained": (len(custom) == 0 and len(comps) == 1 and all(elec.values())),
        "method": "geometric stud-plane + coaxial Technic heuristic on real LDraw geometry; not a physical build",
    }
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=1)
    short = {k: v for k, v in rep.items() if k not in ("floating", "custom")}
    short["floating_n"] = len(floating)
    print(json.dumps(short))
    for f in floating[:15]:
        print("  floating:", f)
    sys.exit(0 if rep["self_contained"] else 1)


if __name__ == "__main__":
    main()
