"""Loader: candidate program -> sand3d URDF -> harness-controlled machine description.

Stage 1 (subprocess, timeout): build_candidate.py builds the program and exports URDF + GLB.
Stage 2 (here): parse the URDF ourselves (sand3d's URDF has VISUAL meshes only), and for every
visual mesh compute
  * collision: convex pieces (single hull if the part is nearly convex; else CoACD;
    fallback V-HACD via trimesh/vhacdx; last fallback: voxel boxes) -- the method is recorded,
  * mass properties from mesh volume x density (ABS 1.04 g/cm3, solid -- ASSUMED: real bricks are hollow),
and collect markers (parts named marker_*), the drive joint, mimic couplings and the LEGO legality data.
The result is a JSON-able dict ("machine") consumed by mjcf.py.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

import numpy as np
import trimesh
from scipy.spatial.transform import Rotation

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache", "decomp")
PY = sys.executable
ABS_DENSITY = 1040.0          # kg/m3, ABS 1.04 g/cm3 (task spec)
DECOMP_VERSION = "v2-adaptive"
PROTRUSION_TOL = 0.0005        # m: collision pieces may stick out of the visual mesh by at most this


class LoadError(RuntimeError):
    pass


def build(candidate, outdir, timeout=180):
    os.makedirs(outdir, exist_ok=True)
    t0 = time.time()
    try:
        p = subprocess.run([PY, os.path.join(HERE, "build_candidate.py"), candidate, outdir],
                           capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise LoadError(f"build timed out after {timeout} s")
    meta_path = os.path.join(outdir, "meta.json")
    if not os.path.exists(meta_path):
        raise LoadError("build produced no meta.json: " + p.stderr[-2000:])
    meta = json.load(open(meta_path))
    if not meta.get("ok"):
        raise LoadError("build failed: " + meta.get("error", "?") + "\n" + meta.get("traceback", "")[-1500:])
    meta["build_wall_seconds"] = round(time.time() - t0, 2)
    return meta


def _origin(el):
    o = el.find("origin")
    xyz = np.zeros(3)
    rpy = np.zeros(3)
    if o is not None:
        if o.get("xyz"):
            xyz = np.array([float(v) for v in o.get("xyz").split()])
        if o.get("rpy"):
            rpy = np.array([float(v) for v in o.get("rpy").split()])
    T = np.eye(4)
    T[:3, :3] = Rotation.from_euler("xyz", rpy).as_matrix()   # URDF rpy: fixed X, then Y, then Z
    T[:3, 3] = xyz
    return T


def ldraw_id(name):
    """'beam15_32278' -> '32278'; dedupe suffixes tolerated: 'x_3001.002', 'x_3023_2' -> '3001', '3023'."""
    base = re.sub(r"\.\d+$", "", name)
    toks = base.split("_")
    if len(toks) < 2:
        return None
    if re.fullmatch(r"\d{1,2}", toks[-1]) and len(toks) >= 3:
        toks = toks[:-1]
    tok = toks[-1]
    if re.fullmatch(r"\d{3,6}(?:[a-z]\d{0,2})?", tok):
        return tok
    return None


def _cache_key(mesh_bytes):
    return hashlib.sha1(mesh_bytes + DECOMP_VERSION.encode()).hexdigest()


def _voxel_boxes(mesh, max_boxes=64):
    """Last-resort collision: boxes from a voxelisation (runs merged along X)."""
    ext = mesh.extents.max()
    pitch = max(ext / 24.0, 1e-4)
    vox = mesh.voxelized(pitch).fill()
    idx = vox.sparse_indices
    if len(idx) == 0:
        return [mesh.convex_hull.vertices]
    boxes = []
    occ = set(map(tuple, idx))
    done = set()
    for (i, j, k) in sorted(occ):
        if (i, j, k) in done:
            continue
        n = 0
        while (i + n, j, k) in occ and (i + n, j, k) not in done:
            done.add((i + n, j, k))
            n += 1
        lo = vox.indices_to_points(np.array([[i, j, k]]))[0] - pitch / 2
        hi = vox.indices_to_points(np.array([[i + n - 1, j, k]]))[0] + pitch / 2
        boxes.append(trimesh.creation.box(bounds=[lo, hi]).vertices)
    if len(boxes) > max_boxes:   # too many: coarsen to the hull of chunks
        chunks = np.array_split(np.arange(len(boxes)), max_boxes)
        boxes = [np.vstack([boxes[c] for c in ch]) for ch in chunks if len(ch)]
    return boxes


def protrusion(mesh, pieces, n=300):
    """Max distance (m) by which the convex pieces stick OUT of the original mesh (sampled)."""
    if not mesh.is_watertight:
        return None
    pq = trimesh.proximity.ProximityQuery(mesh)
    worst = 0.0
    for v in pieces:
        h = trimesh.convex.convex_hull(np.asarray(v))
        pts = np.vstack([h.sample(n, seed=0) if "seed" in h.sample.__code__.co_varnames else h.sample(n), h.vertices])
        sd = pq.signed_distance(pts)          # > 0 inside the original
        worst = max(worst, float(-sd.min()))
    return worst


def decompose(mesh, raw_bytes, log, tol=PROTRUSION_TOL):
    """Return (list of convex vertex arrays, method, protrusion_m).

    Order: single convex hull if it sticks out of the mesh by <= tol; else CoACD with thresholds
    0.05, 0.02, 0.01 until <= tol (the best is kept otherwise); else V-HACD; else voxel boxes."""
    os.makedirs(CACHE, exist_ok=True)
    key = _cache_key(raw_bytes)
    cpath = os.path.join(CACHE, key + ".npz")
    if os.path.exists(cpath):
        z = np.load(cpath, allow_pickle=True)
        return list(z["pieces"]), str(z["method"]), (None if float(z["prot"]) < 0 else float(z["prot"]))
    pieces, method, prot = None, None, None
    hull = [mesh.convex_hull.vertices]
    ph = protrusion(mesh, hull)
    if ph is not None and ph <= tol:
        pieces, method, prot = hull, "hull", ph
    if pieces is None:
        best = None
        try:
            import coacd
            coacd.set_log_level("error")
            for th in (0.05, 0.02, 0.01):
                res = coacd.run_coacd(coacd.Mesh(mesh.vertices, mesh.faces), threshold=th,
                                      max_convex_hull=-1, seed=0)
                pcs = [np.asarray(v) for v, f in res if len(v) >= 4]
                pr = protrusion(mesh, pcs)
                if best is None or (pr is not None and pr < best[2]):
                    best = (pcs, f"coacd(th={th},n={len(pcs)})", pr if pr is not None else 1.0)
                if pr is not None and pr <= tol:
                    break
        except Exception as e:
            log.append(f"coacd failed: {e!r}")
        if best:
            pieces, method, prot = best
    if not pieces:
        try:
            res = trimesh.decomposition.convex_decomposition(mesh)
            res = res if isinstance(res, list) else [res]
            pieces = [np.asarray(r["vertices"] if isinstance(r, dict) else r.vertices) for r in res]
            method = f"vhacd(n={len(pieces)})"
            prot = protrusion(mesh, pieces)
        except Exception as e:
            log.append(f"vhacd failed: {e!r}")
    if not pieces:
        pieces = _voxel_boxes(mesh)
        method = f"voxel_boxes(n={len(pieces)})"
        prot = protrusion(mesh, pieces)
    np.savez(cpath, pieces=np.array(pieces, dtype=object), method=method, prot=-1.0 if prot is None else prot)
    return pieces, method, prot


def convert(urdf_path, log=None):
    """Parse the URDF; return the machine dict (all lengths metres)."""
    log = log if log is not None else []
    root = ET.parse(urdf_path).getroot()
    udir = os.path.dirname(os.path.abspath(urdf_path))
    links, joints = {}, {}
    for L in root.findall("link"):
        parts = []
        for v in L.findall("visual"):
            g = v.find("geometry/mesh")
            if g is None:
                log.append(f"visual without mesh in {L.get('name')} skipped")
                continue
            col = v.find("material/color")
            rgba = [float(c) for c in col.get("rgba").split()] if col is not None else [0.7, 0.7, 0.7, 1]
            parts.append({"name": v.get("name"), "file": os.path.join(udir, g.get("filename")),
                          "T": _origin(v).tolist(), "rgba": rgba})
        links[L.get("name")] = {"name": L.get("name"), "parts": parts}
    for J in root.findall("joint"):
        ax = J.find("axis")
        lim = J.find("limit")
        mim = J.find("mimic")
        joints[J.get("name")] = {
            "name": J.get("name"), "type": J.get("type"),
            "parent": J.find("parent").get("link"), "child": J.find("child").get("link"),
            "T": _origin(J).tolist(),
            "axis": [float(a) for a in ax.get("xyz").split()] if ax is not None else [1, 0, 0],
            "limit": [float(lim.get("lower", 0)), float(lim.get("upper", 0))] if lim is not None else None,
            "mimic": {"joint": mim.get("joint"), "multiplier": float(mim.get("multiplier", 1)),
                      "offset": float(mim.get("offset", 0))} if mim is not None else None,
        }
    for j in joints.values():
        if j["type"] not in ("continuous", "revolute", "prismatic", "fixed"):
            raise LoadError(f"joint {j['name']}: type {j['type']} not supported (free/floating parts are refused)")
    children = {j["child"] for j in joints.values()}
    roots = [n for n in links if n not in children]
    if len(roots) != 1:
        raise LoadError(f"expected one root link, got {roots}")
    if "drive" not in joints:
        raise LoadError("no joint named 'drive'")
    if joints["drive"]["type"] not in ("continuous", "revolute"):
        raise LoadError(f"drive joint must be continuous or revolute, is {joints['drive']['type']}")
    # world transforms at rest
    world = {roots[0]: np.eye(4)}
    pending = list(joints.values())
    while pending:
        nxt = []
        for j in pending:
            if j["parent"] in world:
                world[j["child"]] = world[j["parent"]] @ np.array(j["T"])
                links[j["child"]]["joint"] = j["name"]
                links[j["child"]]["parent"] = j["parent"]
            else:
                nxt.append(j)
        if len(nxt) == len(pending):
            raise LoadError("joint tree is not connected")
        pending = nxt
    markers = {}
    stats = {"parts": 0, "methods": {}, "pieces": 0, "nonwatertight": 0, "max_protrusion_mm": 0.0}
    for lname, L in links.items():
        L["world_T"] = world[lname].tolist()
        keep = []
        mass_tot, m1, I_tot = 0.0, np.zeros(3), np.zeros((3, 3))
        items = []
        for p in L["parts"]:
            raw = open(p["file"], "rb").read()
            mesh = trimesh.load(p["file"], force="mesh", process=True)
            Tp = np.array(p["T"])
            if not np.allclose(Tp, np.eye(4)):
                mesh.apply_transform(Tp)
            Wb = trimesh.transform_points(mesh.bounds, world[lname])
            p["bounds_link"] = mesh.bounds.tolist()
            p["bounds_world"] = [Wb.min(0).tolist(), Wb.max(0).tolist()]
            if p["name"].startswith("marker_"):
                if lname != roots[0]:
                    raise LoadError(f"marker {p['name']} must be on the fixed base, is on {lname}")
                markers[p["name"][len("marker_"):]] = p["bounds_world"]
                continue
            stats["parts"] += 1
            p["ldraw_id"] = ldraw_id(p["name"])
            if not mesh.is_watertight:
                stats["nonwatertight"] += 1
                log.append(f"{p['name']}: mesh not watertight; mass from convex hull")
            pieces, method, prot = decompose(mesh, raw + Tp.tobytes(), log)
            p["collision_method"] = method
            p["collision_protrusion_mm"] = None if prot is None else round(prot * 1000, 3)
            if prot is None or prot > PROTRUSION_TOL:
                log.append(f"{p['name']}: collision sticks out of the mesh by "
                           f"{'?' if prot is None else round(prot * 1000, 2)} mm ({method})")
            stats["max_protrusion_mm"] = max(stats["max_protrusion_mm"], 0 if prot is None else round(prot * 1000, 3))
            p["pieces"] = [np.asarray(v, dtype=float).tolist() for v in pieces]
            stats["pieces"] += len(pieces)
            key = method.split("(")[0]
            stats["methods"][key] = stats["methods"].get(key, 0) + 1
            mm = mesh if mesh.is_watertight and mesh.volume > 0 else mesh.convex_hull
            mm.density = ABS_DENSITY
            p["volume_m3"] = float(mm.volume)
            p["mass_kg"] = float(mm.mass)
            items.append((float(mm.mass), np.array(mm.center_mass), np.array(mm.moment_inertia)))
            keep.append(p)
        L["parts"] = keep
        for m, c, I in items:
            mass_tot += m
            m1 += m * c
        com = m1 / mass_tot if mass_tot > 0 else np.zeros(3)
        for m, c, I in items:
            d = c - com
            I_tot += I + m * (np.dot(d, d) * np.eye(3) - np.outer(d, d))
        L["mass_kg"] = mass_tot
        L["com"] = com.tolist()
        L["inertia"] = I_tot.tolist()
    for need in ("hopper", "outlet"):
        if need not in markers:
            log.append(f"marker_{need} missing; META regions will be tried")
    # machine AABB at rest (markers excluded)
    allb = np.array([b for L in links.values() for p in L["parts"] for b in p["bounds_world"]])
    machine = {"root": roots[0], "links": links, "joints": joints, "markers": markers,
               "aabb": [allb.min(0).tolist(), allb.max(0).tolist()], "stats": stats, "log": log}
    return machine


def load(candidate, workdir, timeout=180):
    """Build + convert. Returns machine dict (also written to workdir/machine.json)."""
    t0 = time.time()
    meta = build(candidate, os.path.join(workdir, "export"), timeout=timeout)
    t1 = time.time()
    log = []
    machine = convert(os.path.join(workdir, "export", "machine.urdf"), log)
    machine["META"] = meta["META"]
    machine["build"] = {k: meta.get(k) for k in ("sand3d_version", "build_seconds", "build_wall_seconds", "glb")}
    machine["glb"] = os.path.join(workdir, "export", "machine.glb")
    regions = meta["META"].get("regions", {})
    for k, v in regions.items():   # META boxes in mm, world frame: [[x0,y0,z0],[x1,y1,z1]]
        if k not in machine["markers"]:
            machine["markers"][k] = (np.array(v, dtype=float) / 1000.0).tolist()
    for need in ("hopper", "outlet"):
        if need not in machine["markers"]:
            raise LoadError(f"no {need} region: add a part named marker_{need} or META['regions']['{need}']")
    machine["timing"] = {"build_s": round(t1 - t0, 2), "convert_s": round(time.time() - t1, 2)}
    with open(os.path.join(workdir, "machine.json"), "w") as f:
        json.dump(machine, f)
    return machine


if __name__ == "__main__":
    m = load(sys.argv[1], sys.argv[2])
    print(json.dumps({"stats": m["stats"], "markers": m["markers"], "aabb": m["aabb"],
                      "timing": m["timing"], "log": m["log"][:20]}, indent=1))
