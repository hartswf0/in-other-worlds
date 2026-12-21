#!/usr/bin/env python3
"""LDraw resolver: exact axis-aligned bounding box (LDU) and connection features.

Usage:
    python3 ldraw_bbox.py [--lib DIR] [--json] PART.dat [PART.dat ...]

* Recursively expands type-1 references through parts/, parts/s/, p/, p/48/
  (and parts/textures is ignored), composing the 3x4 transforms.
* The bounding box covers every vertex of type 2, 3, 4 and 5 lines
  (type 5 = optional line: only its first two points are geometry; the last
  two are control points and are NOT included).
* Connection features are detected by the name of the primitive referenced
  (see classify()).  For each one we report the position (the primitive's
  origin) and the axis (the primitive's local +Y, mapped into part space).
  LDraw primitives are modelled along their local Y axis.

LDraw conventions (file format spec, not read here): -Y is up; units are LDU.
"""
import argparse
import json
import os
import re
import sys
from functools import lru_cache

import numpy as np

DEFAULT_LIB = "/home/user/ldraw/ldraw-parts-library/complete/ldraw"


class Library:
    def __init__(self, root=DEFAULT_LIB):
        self.root = root
        self.dirs = [os.path.join(root, d) for d in ("parts", "p", "models")]
        self.index = {}
        # case-insensitive index of relative names -> absolute path
        for base, prefixes in ((os.path.join(root, "parts"), ""),
                               (os.path.join(root, "p"), ""),
                               (os.path.join(root, "models"), "")):
            if not os.path.isdir(base):
                continue
            for dirpath, _dirs, files in os.walk(base):
                rel = os.path.relpath(dirpath, base)
                if rel.startswith("textures"):
                    continue
                for f in files:
                    if not f.lower().endswith((".dat", ".ldr", ".mpd")):
                        continue
                    key = f.lower() if rel == "." else (rel.replace(os.sep, "\\") + "\\" + f).lower()
                    self.index.setdefault(key, os.path.join(dirpath, f))
        self._flat = {}

    def find(self, name):
        key = name.replace("/", "\\").lower().strip()
        if key in self.index:
            return self.index[key]
        # 2026-12-21 (arena integrator, motor 21980): tolerate the forms callers actually pass --
        # a bare ID ("21980"), a library-relative path ("parts/21980.dat", "parts\\s\\x.dat", "p/48/x.dat")
        # or an absolute path inside the library. Before, these raised FileNotFoundError.
        if os.path.isabs(name) and os.path.exists(name):
            return name
        k2 = key
        for pre in ("parts\\", "p\\"):
            if k2.startswith(pre):
                k2 = k2[len(pre):]
                break
        cands = [k2] if k2.endswith((".dat", ".ldr", ".mpd")) else [k2 + ".dat", k2]
        for c in cands:
            if c in self.index:
                return self.index[c]
        raise FileNotFoundError(name)

    def header(self, name):
        path = self.find(name)
        desc, org = "", ""
        with open(path, encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh):
                s = line.strip()
                if i == 0 and s.startswith("0"):
                    desc = s[1:].strip()
                if s.startswith("0 !LDRAW_ORG"):
                    org = s.split(None, 3)[2] if len(s.split()) > 2 else ""
                    break
                if i > 40:
                    break
        return desc, org

    def flatten(self, name):
        """Return (vertices Nx3 array in file space, list of features)."""
        key = name.replace("/", "\\").lower().strip()
        if key in self._flat:
            return self._flat[key]
        self._flat[key] = (np.zeros((0, 3)), [])  # recursion guard
        path = self.find(key)
        verts = []
        feats = []
        with open(path, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                tok = line.split()
                if not tok:
                    continue
                t = tok[0]
                if t == "1" and len(tok) >= 15:
                    x, y, z = map(float, tok[2:5])
                    a, b, c, d, e, f, g, h, i = map(float, tok[5:14])
                    sub = " ".join(tok[14:])
                    M = np.array([[a, b, c], [d, e, f], [g, h, i]])
                    T = np.array([x, y, z])
                    kind = classify(sub, self)
                    if kind:
                        ax = M @ np.array([0.0, 1.0, 0.0])
                        n = np.linalg.norm(ax)
                        ax = ax / n if n else ax
                        feats.append({"kind": kind, "prim": base_name(sub),
                                      "pos": T.copy(), "axis": ax})
                    try:
                        sv, sf = self.flatten(sub)
                    except FileNotFoundError:
                        print(f"warning: missing {sub} (in {name})", file=sys.stderr)
                        continue
                    if len(sv):
                        verts.append(sv @ M.T + T)
                    if not kind:  # features inside a feature primitive are not re-counted
                        for ft in sf:
                            p = M @ ft["pos"] + T
                            ax = M @ ft["axis"]
                            n = np.linalg.norm(ax)
                            feats.append({"kind": ft["kind"], "prim": ft["prim"],
                                          "pos": p, "axis": ax / n if n else ax})
                elif t in ("2", "3", "4", "5"):
                    npts = {"2": 2, "3": 3, "4": 4, "5": 2}[t]
                    nums = list(map(float, tok[2:2 + 3 * npts]))
                    verts.append(np.array(nums).reshape(npts, 3))
        V = np.vstack(verts) if verts else np.zeros((0, 3))
        self._flat[key] = (V, feats)
        return self._flat[key]


def base_name(ref):
    return ref.replace("/", "\\").split("\\")[-1].lower()


# Primitive description lines decide stud vs tube; names decide Technic kinds.
_DESC_CACHE = {}


def classify(ref, lib):
    """Return a feature kind for a referenced file, or None."""
    full = ref.replace("/", "\\").lower()
    b = base_name(ref)
    if full.startswith("s\\"):
        return None  # part subfiles are expanded, not features themselves
    if b.startswith("stud") and not b.startswith("stug"):
        if "logo" in b or "high-contrast" in b or b == "studline.dat":
            return "stud"
        desc = _DESC_CACHE.get(b)
        if desc is None:
            try:
                desc = lib.header(ref)[0].lower()
            except FileNotFoundError:
                desc = ""
            _DESC_CACHE[b] = desc
        if "duplo" in desc or "scala" in desc:
            return "other-stud-system"
        if "tube" in desc:
            return "antistud-tube"      # stud3*, stud4*, stud16/18/21/22/23, stud2s*
        if "underside" in desc:
            return "antistud-underside"
        return "stud"
    if re.match(r"^(axlehol|axl\dhol|axleho)", b) or b in ("daxlehole.dat",):
        return "technic-axle-hole"
    if re.match(r"^(npeghol|dnpeghole)", b):
        return None  # "Peg Hole Negative": the face surface between/around holes; its origin is not a hole centre
    if re.match(r"^(peghole|connhol|beamhol|dconnhole)", b):
        return "technic-pin-hole"
    if b in ("axle.dat", "axles.dat", "axlebeam.dat", "axleend.dat", "axlesphe.dat"):
        return "technic-axle"
    if b.startswith("bushloc"):
        return "technic-clutch"          # "Bush Lock" primitive: clutch-gear driving ring
    if re.match(r"^tooth(b?\d+[a-z]?)\.dat$", b):
        return "gear-tooth"              # "Single Tooth for Technic Gear ..."
    return None


def dedupe(feats, tol=0.51):
    """Merge features of the same kind at the same position with parallel axes."""
    out = []
    for f in feats:
        for g in out:
            if g["kind"] == f["kind"] and np.allclose(g["pos"], f["pos"], atol=tol) \
                    and abs(abs(float(g["axis"] @ f["axis"])) - 1) < 1e-6:
                g["count"] += 1
                break
        else:
            h = dict(f)
            h["count"] = 1
            out.append(h)
    return out


def hole_lines(feats):
    """Group hole/axle features lying on one common line (same axis, collinear)
    into one connection; report the midpoint of the extreme instances."""
    lines = []
    for f in feats:
        if not f["kind"].startswith("technic"):
            continue
        kind = "technic-axle" if f["kind"] == "technic-axle" else "technic-hole"
        for L in lines:
            if L["kind"] != kind or abs(abs(float(L["axis"] @ f["axis"])) - 1) > 1e-6:
                continue
            d = f["pos"] - L["pts"][0]
            perp = d - (d @ L["axis"]) * L["axis"]
            if np.linalg.norm(perp) < 0.51:
                L["pts"].append(f["pos"])
                L["prims"].add(f["prim"])
                if f["kind"] == "technic-axle-hole":
                    L["axle_shaped"] = True
                break
        else:
            lines.append({"kind": kind, "axis": f["axis"], "pts": [f["pos"]],
                          "prims": {f["prim"]},
                          "axle_shaped": f["kind"] == "technic-axle-hole"})
    out = []
    for L in lines:
        P = np.array(L["pts"])
        s = P @ L["axis"]
        mid = (P[np.argmin(s)] + P[np.argmax(s)]) / 2
        out.append({"kind": L["kind"] + ("(axle-shaped)" if L["axle_shaped"] and L["kind"] == "technic-hole" else ""),
                    "pos": mid, "axis": L["axis"], "span": float(s.max() - s.min()),
                    "prims": sorted(L["prims"])})
    return out


def r(v):
    v = np.asarray(v, dtype=float)
    v = np.where(np.abs(v) < 1e-9, 0.0, v)
    return [round(float(x), 4) for x in v]


def analyse(lib, name):
    V, feats = lib.flatten(name)
    desc, org = lib.header(name)
    res = {"file": name, "description": desc, "ldraw_org": org,
           "unofficial": org.lower().startswith("unofficial")}
    if len(V):
        lo, hi = V.min(axis=0), V.max(axis=0)
        res["bbox_min"] = r(lo)
        res["bbox_max"] = r(hi)
        res["size"] = r(hi - lo)
    feats = dedupe(feats)
    res["studs"] = [{"pos": r(f["pos"]), "axis": r(f["axis"]), "prim": f["prim"]}
                    for f in feats if f["kind"] == "stud"]
    res["antistud_tubes"] = [{"pos": r(f["pos"]), "axis": r(f["axis"]), "prim": f["prim"]}
                             for f in feats if f["kind"].startswith("antistud")]
    res["technic_raw"] = [{"kind": f["kind"], "pos": r(f["pos"]), "axis": r(f["axis"]), "prim": f["prim"]}
                          for f in feats if f["kind"].startswith("technic")]
    res["technic"] = [{"kind": L["kind"], "pos": r(L["pos"]), "axis": r(L["axis"]),
                       "span": round(L["span"], 3), "prims": L["prims"]}
                      for L in hole_lines(feats)]
    res["gear_teeth_primitives"] = sum(1 for f in feats if f["kind"] == "gear-tooth")
    res["clutch_rings"] = [{"pos": r(f["pos"]), "axis": r(f["axis"]), "prim": f["prim"]}
                           for f in feats if f["kind"] == "technic-clutch"]
    res["vertex_count"] = int(len(V))
    return res


def summary_line(res):
    def cnt(k):
        return len(res[k])
    holes = [t for t in res["technic"] if t["kind"].startswith("technic-hole")]
    axles = [t for t in res["technic"] if t["kind"] == "technic-axle"]
    return (f"{res['file']}\t{res['description']}\tmin={res.get('bbox_min')}\tmax={res.get('bbox_max')}"
            f"\tsize={res.get('size')}\tstuds={cnt('studs')}\ttubes={cnt('antistud_tubes')}"
            f"\tholes={len(holes)}\taxles={len(axles)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lib", default=DEFAULT_LIB)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("parts", nargs="+")
    a = ap.parse_args()
    lib = Library(a.lib)
    out = [analyse(lib, p) for p in a.parts]
    if a.json:
        json.dump(out, sys.stdout, indent=1)
        print()
    else:
        for res in out:
            print(summary_line(res))
            for s in res["studs"]:
                print("   stud", s["pos"], "axis", s["axis"], s["prim"])
            for s in res["antistud_tubes"]:
                print("   tube", s["pos"], "axis", s["axis"], s["prim"])
            for s in res["technic"]:
                print("  ", s["kind"], s["pos"], "axis", s["axis"], "span", s["span"], ",".join(s["prims"]))


if __name__ == "__main__":
    main()
