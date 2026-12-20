"""LEGO-grid legality score (a static check of the exported geometry at rest).

Per part (markers excluded), in its own link frame (the fixed base's frame = world; a moving link's
frame = its joint origin):
  dims  : if the part name carries an LDraw ID that the library knows, its sorted bbox extents must equal
          the LDraw bbox extents (LDU x 0.4 mm; studs may be omitted: body height = LDraw height - 4 LDU)
          within 0.25 mm -> 1, else 0.  Without an ID: fraction of the 3 extents on the 0.8 mm lattice.
  xy    : the bbox centre's x and y each on the 4 mm half-stud lattice -> 1; on 0.8 mm -> 0.5; else 0.
  z     : the bbox bottom on the 3.2 mm plate lattice -> 1; 1.6 mm -> 0.75; 0.8 mm -> 0.5; else 0.
part score = (dims + xy + z) / 3;  legality = mean over parts.
Tolerance for "on a lattice": 0.05 mm. Lattice origin: world origin (the contract puts the base's
underside at z = 0 and the stud grid on x, y = 0). Joint origins are reported on the same lattices.
"""
import csv
import importlib.util
import json
import os

import numpy as np

FACTS = "/home/user/in-other-worlds/leonidas/forge/facts"
LDU = 0.4  # mm
TOL = 0.05
HERE = os.path.dirname(os.path.abspath(__file__))
_CACHE = os.path.join(HERE, "cache", "ldraw_dims.json")


def _on(v, step):
    r = v / step
    return abs(r - round(r)) * step <= TOL


def _ldraw_table():
    tab = {}
    p = os.path.join(FACTS, "parts.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p)):
            pid = r["file"][:-4] if r["file"].endswith(".dat") else r["file"]
            size = [float(x) for x in r["size"].split()]
            tab[pid] = {"size_ldu": size, "studs": int(r["studs"] or 0), "desc": r["description"], "src": "parts.csv"}
    if os.path.exists(_CACHE):
        for k, v in json.load(open(_CACHE)).items():
            tab.setdefault(k, v)
    return tab


def _resolve(pid, tab):
    if pid in tab:
        return tab[pid]
    try:
        spec = importlib.util.spec_from_file_location("ldraw_bbox", os.path.join(FACTS, "tools", "ldraw_bbox.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        lib = mod.Library(mod.DEFAULT_LIB)
        res = mod.analyse(lib, pid + ".dat")
        if "size" not in res:
            raise ValueError("no geometry")
        ent = {"size_ldu": res["size"], "studs": len(res["studs"]), "desc": res["description"], "src": "ldraw_bbox.py"}
    except Exception as e:  # unknown ID
        ent = {"size_ldu": None, "error": repr(e)[:200], "src": "ldraw_bbox.py"}
    tab[pid] = ent
    os.makedirs(os.path.dirname(_CACHE), exist_ok=True)
    cache = json.load(open(_CACHE)) if os.path.exists(_CACHE) else {}
    cache[pid] = ent
    json.dump(cache, open(_CACHE, "w"), indent=0)
    return ent


def score(machine):
    tab = _ldraw_table()
    rows = []
    for lname, L in machine["links"].items():
        for p in L["parts"]:
            lo, hi = np.array(p["bounds_link"][0]) * 1000, np.array(p["bounds_link"][1]) * 1000
            ext = hi - lo
            ctr = (lo + hi) / 2
            pid = p.get("ldraw_id")
            dims_src, dims = "lattice", None
            if pid:
                ent = _resolve(pid, tab)
                if ent.get("size_ldu"):
                    s = np.array(ent["size_ldu"]) * LDU
                    cands = [np.sort(s)]
                    if ent.get("studs", 0) > 0:
                        s2 = s.copy()
                        s2[1] -= 4 * LDU
                        cands.append(np.sort(s2))
                    ok = any(np.all(np.abs(np.sort(ext) - c) <= 0.25) for c in cands)
                    dims, dims_src = (1.0 if ok else 0.0), "ldraw"
            if dims is None:
                dims = float(np.mean([_on(e, 0.8) for e in ext]))
            xy = float(np.mean([1.0 if _on(c, 4.0) else (0.5 if _on(c, 0.8) else 0.0) for c in ctr[:2]]))
            z0 = lo[2]
            z = 1.0 if _on(z0, 3.2) else 0.75 if _on(z0, 1.6) else 0.5 if _on(z0, 0.8) else 0.0
            rows.append({"part": p["name"], "link": lname, "ldraw_id": pid, "dims_src": dims_src,
                         "dims": dims, "xy": xy, "z": z, "score": (dims + xy + z) / 3,
                         "extent_mm": ext.round(3).tolist(), "centre_mm": ctr.round(3).tolist()})
    joints = []
    for j in machine["joints"].values():
        child_T = np.array(machine["links"][j["child"]]["world_T"])
        o = child_T[:3, 3] * 1000
        joints.append({"joint": j["name"], "origin_mm": o.round(3).tolist(),
                       "xy_on_4mm": bool(_on(o[0], 4.0) and _on(o[1], 4.0)), "z_on_0.8mm": bool(_on(o[2], 0.8))})
    n = len(rows)
    with_id = [r for r in rows if r["ldraw_id"]]
    matched = [r for r in rows if r["dims_src"] == "ldraw" and r["dims"] == 1.0]
    worst = sorted(rows, key=lambda r: r["score"])[:10]
    return {
        "legality": round(float(np.mean([r["score"] for r in rows])), 4) if n else 0.0,
        "parts": n,
        "dims_on_lattice": round(float(np.mean([r["dims"] for r in rows])), 4) if n else 0.0,
        "xy_on_lattice": round(float(np.mean([r["xy"] for r in rows])), 4) if n else 0.0,
        "z_on_lattice": round(float(np.mean([r["z"] for r in rows])), 4) if n else 0.0,
        "ldraw_id_fraction": round(len(with_id) / n, 4) if n else 0.0,
        "ldraw_dims_match_fraction_of_ided": round(len(matched) / len(with_id), 4) if with_id else None,
        "ldraw_mismatches": [{"part": r["part"], "id": r["ldraw_id"], "extent_mm": r["extent_mm"]}
                             for r in with_id if r["dims_src"] == "ldraw" and r["dims"] < 1][:20],
        "unknown_ids": sorted({r["ldraw_id"] for r in with_id if r["dims_src"] != "ldraw"}),
        "joints": joints,
        "worst_parts": [{"part": r["part"], "score": round(r["score"], 3), "dims": r["dims"], "xy": r["xy"], "z": r["z"],
                         "extent_mm": r["extent_mm"], "centre_mm": r["centre_mm"]} for r in worst],
    }


if __name__ == "__main__":
    import sys
    m = json.load(open(sys.argv[1]))
    print(json.dumps(score(m), indent=1))
