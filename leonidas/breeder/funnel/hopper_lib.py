"""hopper_lib: the evolved funnel + throat + pocket meter as sand3d parts with LDraw-ID names.

    import sys; sys.path.insert(0, "/home/user/in-other-worlds/leonidas/breeder/funnel")
    import hopper_lib
    root, meta = hopper_lib.hopper()                      # best_genome.json, deck top at z = 35.2
    root, meta = hopper_lib.hopper(genome=[...], z0=35.2, x0=0, y0=0)

`hopper(genome)` returns (sand3d group "hopper_meter", META-dict). The group contains:
  * the stationary parts (deck plates round the exit hole, collar, cover plates, throat channel, slope
    courses, hopper walls, strike-off, bridge-breaker bump), each named <what>_<LDrawID> or *_custom,
  * a group "rotor" (pocket rotor + axle + driven gear) on a joint "drive" (continuous, +Z) when
    gear == 1, or on joint "rotor_joint" following "drive" (gear ratio) when gear > 1 with an 8t pinion
    on the "drive" joint (pinion axis offset by the spur centre distance (8 + t)/16 studs along -x),
  * marker parts "marker_hopper" (the fill box) and "marker_outlet" (sensor under the exit hole).
Geometry is the same as the simulator's (geom.py / fsim.py): the frame is moved so that the simulator's
deck top (z = 0) sits at z0 and the rotor axis at (x0, y0).

Custom (non-LDraw) parts, declared in META["custom_parts"]: the pocket rotor disc (a real build would
be plates on a Technic turntable 18938/18939, see notes) and the collar ring round it.
Studs are not modelled (bodies only), as in arena/seeds/ref_wheel.py.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom as G  # noqa: E402

import sand3d as s3d  # noqa: E402

PLATES = {1: {1: "3024", 2: "3023", 3: "3623", 4: "3710", 6: "3666", 8: "3460"},
          2: {1: "3023", 2: "3022", 3: "3021", 4: "3020", 6: "3795", 8: "3034"}}
BRICKS1 = {1: "3005", 2: "3004", 3: "3622", 4: "3010", 6: "3009", 8: "3008"}
LENGTHS = (8, 6, 4, 3, 2, 1)
# slope family -> (2-wide id, 1-wide id or None); profile depth = run + 1 stud
SLOPE_IDS = {"18": ("30363", "60477"), "33": ("3298", "4286"), "45": ("3039", "3040b"),
             "65": (None, "60481"), "75": ("3684a", "4460a")}
COLORS = {"wall": "#c91a09", "slope": "#f2cd37", "cover": "#a0a5a9", "rotor": "#0055bf", "deck": "#6c6e68",
          "strike": "#fe8a18", "dark": "#05131d"}


def _split(n):
    out = []
    while n > 0:
        for L in LENGTHS:
            if L <= n:
                out.append(L)
                n -= L
                break
    return out


def _studs(mm):
    return max(1, int(math.ceil(mm / G.STUD - 1e-6)))


class Builder:
    def __init__(self, x0, y0, z0):
        self.x0, self.y0, self.z0 = x0, y0, z0
        self.parts = []
        self.bom = {}
        self.custom = []
        self.n = 0

    def _name(self, what, pid):
        self.n += 1
        self.bom[pid] = self.bom.get(pid, 0) + 1
        return f"{what}{self.n}_{pid}"

    def box(self, what, pid, x0, x1, y0, y1, z0, z1, col):
        if x1 - x0 < 0.1 or y1 - y0 < 0.1 or z1 - z0 < 0.1:
            return None
        ob = s3d.box(self._name(what, pid), x1 - x0, y1 - y0, z1 - z0)
        s3d.at(ob, x=self.x0 + (x0 + x1) / 2, y=self.y0 + (y0 + y1) / 2, z=self.z0 + z0)
        s3d.material(ob, "plastic", color=col)
        self.parts.append(ob)
        return ob

    def tile_plates(self, what, x0, x1, y0, y1, z, h, col, table=PLATES, kind="plate"):
        """Tile a rectangle (mm, snapped outward to the stud grid) with stock 1xN / 2xN plates or bricks."""
        nx, ny = _studs(x1 - x0), _studs(y1 - y0)
        along_x = nx >= ny
        width = ny if along_x else nx
        length = nx if along_x else ny
        pos = 0
        while pos < width:
            w = 2 if (width - pos >= 2 and 2 in table) else 1
            s = 0
            for L in _split(length):
                pid = table[w][L] if isinstance(table[w], dict) else table[L]
                if along_x:
                    bx0, by0 = x0 + s * G.STUD, y0 + pos * G.STUD
                    self.box(what, pid, bx0, bx0 + L * G.STUD, by0, by0 + w * G.STUD, z, z + h, col)
                else:
                    bx0, by0 = x0 + pos * G.STUD, y0 + s * G.STUD
                    self.box(what, pid, bx0, bx0 + w * G.STUD, by0, by0 + L * G.STUD, z, z + h, col)
                s += L
            pos += w

    def prism(self, what, pid, profile, length, side, edge, d0, a_start, zb, col):
        """Slope-type part: profile (d, z) in mm (d outward from `edge`), extruded `length` along the wall."""
        ob = s3d.extrude(self._name(what, pid), s3d.poly(profile), length)
        X, Y, Z = self.x0, self.y0, self.z0 + zb
        if side == "xp":
            s3d.at(ob, x=X + edge + d0, y=Y + a_start + length, z=Z, rx=90, rz=0)
        elif side == "yp":
            s3d.at(ob, x=X + a_start, y=Y + edge + d0, z=Z, rx=90, rz=90)
        elif side == "xm":
            s3d.at(ob, x=X + edge - d0, y=Y + a_start, z=Z, rx=90, rz=180)
        else:
            s3d.at(ob, x=X + a_start + length, y=Y + edge - d0, z=Z, rx=90, rz=-90)
        s3d.material(ob, "plastic", color=col)
        self.parts.append(ob)
        return ob


def load_best():
    p = os.path.join(HERE, "best_genome.json")
    return json.load(open(p))["genome"]


def hopper(genome=None, z0=35.2, x0=0.0, y0=0.0, need_capacity=165):
    """Build the evolved hopper/funnel/throat/meter. Returns (sand3d group, meta dict)."""
    genome = load_best() if genome is None else genome
    spec = G.spec_from_genome(genome)
    z = spec["z"]
    t, f = spec["throat"], spec["foot"]
    z_top, extra_courses = G.hopper_top(spec, need=need_capacity)
    B = Builder(x0, y0, z0)
    r = spec["rotor"]
    R = r["R"]
    ext = max(R + 24.0, max(abs(v) for v in f) + 8.0)
    ext = G.STUD * math.ceil(ext / G.STUD)
    # deck (one plate thick) round the exit hole
    e = spec["exit_hole"]
    B.tile_plates("deckW", -ext, e[0], -ext, ext, -G.PLATE, G.PLATE, COLORS["deck"])
    B.tile_plates("deckE", e[1], ext, -ext, ext, -G.PLATE, G.PLATE, COLORS["deck"])
    B.tile_plates("deckS", e[0], e[1], -ext, e[2], -G.PLATE, G.PLATE, COLORS["deck"])
    B.tile_plates("deckN", e[0], e[1], e[3], ext, -G.PLATE, G.PLATE, COLORS["deck"])
    # collar (custom): square plate stack with a round hole R + 0.8 round the rotor
    with s3d.facets(64):
        col = s3d.box("collar_custom", 2 * ext, 2 * ext, z["rotor_top"])
        s3d.at(col, x=x0, y=y0, z=z0)
        s3d.hole(col, 2 * (R + 0.8))
        s3d.material(col, "plastic", color=COLORS["cover"])
    B.parts.append(col)
    B.custom.append("collar_custom: plate stack round the rotor with a D%.1f hole (closes the open pocket rims); "
                    "a LEGO build would approximate it with curved/round bricks" % (2 * (R + 0.8)))
    # cover plates round the throat
    cb = z["cover_bot"]
    st = spec["strike"]
    B.tile_plates("coverW", -ext, t[0], -ext, ext, cb, G.PLATE, COLORS["cover"])
    B.tile_plates("coverE", t[1], ext, -ext, ext, cb, G.PLATE, COLORS["cover"])
    B.tile_plates("coverS", t[0], t[1], -ext, t[2], cb, G.PLATE, COLORS["cover"])
    yN = t[3] + (12.0 if st == 2 else 0.0)
    B.tile_plates("coverN", t[0], t[1], yN, ext, cb, G.PLATE, COLORS["cover"])
    ct = z["cover_top"]
    L_t = t[1] - t[0]
    if st == 1:
        for k in range(_studs(L_t)):
            B.prism("strike45_", "3040b", [(0, 0), (0, G.LIP), (8, G.BRICK), (16, G.BRICK), (16, 0)],
                    G.STUD, "yp", t[3], 0.0, t[0] + k * G.STUD, ct, COLORS["strike"])
    elif st == 2:
        for k in range(_studs(L_t) // 2 + _studs(L_t) % 2):
            B.prism("strikeInv45_", "3660a", [(0, 6.4), (6.4, 0), (16, 0), (16, G.BRICK), (0, G.BRICK)],
                    2 * G.STUD, "yp", t[3], 0.0, t[0] + 2 * k * G.STUD, cb, COLORS["strike"])
    # throat channel (plates, 1 stud thick ring)
    zf = z["funnel"]
    if spec["channel"] > 0:
        nplates = int(round(spec["channel"] / G.PLATE))
        for k in range(nplates):
            zz = ct + k * G.PLATE
            B.tile_plates("chanW", t[0] - 8, t[0], t[2] - 8, t[3] + 8, zz, G.PLATE, COLORS["wall"])
            B.tile_plates("chanE", t[1], t[1] + 8, t[2] - 8, t[3] + 8, zz, G.PLATE, COLORS["wall"])
            B.tile_plates("chanS", t[0], t[1], t[2] - 8, t[2], zz, G.PLATE, COLORS["wall"])
            B.tile_plates("chanN", t[0], t[1], t[3], t[3] + 8, zz, G.PLATE, COLORS["wall"])
    # slope courses
    corner_overlaps = 0
    for side, wl in spec["walls"].items():
        if wl["run"] <= 0:
            continue
        ids = SLOPE_IDS[wl["family"]]
        tan = math.tan(math.radians(wl["tilt"]))
        run, H = wl["run"], wl["course_h"]
        depth = run + G.STUD
        a0, a1 = (f[2], f[3]) if side in ("xm", "xp") else (f[0], f[1])
        nst = _studs(a1 - a0)
        edge = {"xm": t[0], "xp": t[1], "ym": t[2], "yp": t[3]}[side]
        for k in range(wl["courses"]):
            prof = [(0, 0), (0, G.LIP), (run, G.LIP + run * tan), (depth, G.LIP + run * tan), (depth, 0)]
            pos = 0
            while pos < nst:
                w = 2 if (nst - pos >= 2 and ids[0]) else 1
                pid = ids[0] if w == 2 else ids[1]
                if pid is None:
                    pid, w = ids[0], 2
                B.prism(f"slope{side}{k}_", pid, prof, w * G.STUD, side, edge, k * run, a0 + pos * G.STUD,
                        zf + k * H, COLORS["slope"])
                pos += w
        corner_overlaps += 2
    # hopper vertical walls: 1xN bricks from the cover top to z_top, running bond
    nwall = int(math.ceil((z_top - ct) / G.BRICK))
    for c in range(nwall):
        zz = ct + c * G.BRICK
        if c % 2 == 0:
            B.tile_plates(f"wN{c}", f[0] - 8, f[1] + 8, f[3], f[3] + 8, zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wS{c}", f[0] - 8, f[1] + 8, f[2] - 8, f[2], zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wE{c}", f[1], f[1] + 8, f[2], f[3], zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wW{c}", f[0] - 8, f[0], f[2], f[3], zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
        else:
            B.tile_plates(f"wN{c}", f[0], f[1], f[3], f[3] + 8, zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wS{c}", f[0], f[1], f[2] - 8, f[2], zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wE{c}", f[1], f[1] + 8, f[2] - 8, f[3] + 8, zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
            B.tile_plates(f"wW{c}", f[0] - 8, f[0], f[2] - 8, f[3] + 8, zz, G.BRICK, COLORS["wall"], {1: BRICKS1}, "brick")
    # bridge-breaker bump
    bmp = spec["bump"]
    if bmp:
        cx, cy = (t[0] + t[1]) / 2, (t[2] + t[3]) / 2
        pos = {1: (t[0], cy), 2: (t[1], cy), 3: (cx, t[2]), 4: (cx, t[3])}[bmp]
        B.box("bump", "3005", pos[0] - 4, pos[0] + 4, pos[1] - 4, pos[1] + 4, ct, ct + G.BRICK, COLORS["strike"])
    # rotor (custom disc with N rectangular pockets open at the rim) + axle + driven gear
    rot_parts = []
    with s3d.facets(64):
        disc = s3d.cylinder("rotor_pocketwheel_custom", 2 * R, r["h"])
        s3d.at(disc, x=x0, y=y0, z=z0 + 0.8)
        tools = []
        for i in range(r["N"]):
            a = 360.0 * i / r["N"]
            cut = s3d.box(f"pocketcut{i}", r["l"] + 2.0, r["w"], r["h"] + 2.0)
            rc = R - r["l"] / 2 + 1.0
            s3d.at(cut, x=x0 + rc * math.cos(math.radians(a)), y=y0 + rc * math.sin(math.radians(a)),
                   z=z0 + 0.8 - 1.0, rz=a)
            tools.append(cut)
        s3d.cut(disc, *tools)
        s3d.material(disc, "plastic", color=COLORS["rotor"])
        rot_parts.append(disc)
        B.custom.append("rotor_pocketwheel_custom: D%.0f x %.1f disc, %d pockets %.1f wide x %.1f long open at the rim "
                        "(a LEGO build: plate stacks on a Technic turntable 18938/18939; N=4 is lattice-true)"
                        % (2 * R, r["h"], r["N"], r["w"], r["l"]))
        if r["agitator"] > 0:
            for i in range(r["N"]):
                a = 2 * math.pi * (i + 0.5) / r["N"]
                rr = max(R - r["l"] / 2, 8.0)
                pid = "6141" if r["agitator"] < 6 else "4274"
                pin = s3d.cylinder(B._name("agitator", pid), 4.8 if pid == "4274" else 8.0, r["agitator"])
                s3d.at(pin, x=x0 + rr * math.cos(a), y=y0 + rr * math.sin(a), z=z0 + z["rotor_top"])
                s3d.material(pin, "plastic", color=COLORS["strike"])
                rot_parts.append(pin)
        axle = s3d.cylinder(B._name("axle", "3706"), 4.8, 48.0)
        s3d.at(axle, x=x0, y=y0, z=z0 + z["rotor_top"] - 48.0)
        s3d.material(axle, "plastic", color=COLORS["dark"])
        rot_parts.append(axle)
    gear = spec["gear"]
    driven_t = {1: None, 3: 24, 5: 40}[gear]
    if driven_t:
        gid = {24: "3648b", 40: "3649"}[driven_t]
        gw = s3d.cylinder(B._name("drivengear", gid), driven_t + 2.0, G.STUD)
        s3d.at(gw, x=x0, y=y0, z=z0 - 20.0)
        s3d.material(gw, "plastic", color="#a0a5a9")
        rot_parts.append(gw)
    rotor = s3d.group("rotor", *rot_parts)
    deck_ref = B.parts[0]
    motor_link = None
    if driven_t:
        cd = (8 + driven_t) / 16 * G.STUD          # spur centre distance (t1 + t2)/16 studs
        pin8 = s3d.cylinder(B._name("pinion", "3647"), 10.0, G.STUD)
        s3d.at(pin8, x=x0 - cd, y=y0, z=z0 - 20.0)
        s3d.material(pin8, "plastic", color="#a0a5a9")
        ax2 = s3d.cylinder(B._name("motoraxle", "3705"), 4.8, 32.0)
        s3d.at(ax2, x=x0 - cd, y=y0, z=z0 - 44.0)
        s3d.material(ax2, "plastic", color=COLORS["dark"])
        motor_link = s3d.group("motor_out", pin8, ax2)
        s3d.joint("drive", motor_link, s3d.local(deck_ref, 0, 0, 0), kind="continuous", axis="+Z")
        s3d.joint("rotor_joint", rotor, s3d.local(deck_ref, 0, 0, 0), kind="continuous", axis="+Z",
                  follows="drive", ratio=-1.0 / gear)
    else:
        s3d.joint("drive", rotor, s3d.local(deck_ref, 0, 0, 0), kind="continuous", axis="+Z")
    # markers
    pad = 1.0
    mh = s3d.box("marker_hopper", f[1] - f[0] - 2 * pad, f[3] - f[2] - 2 * pad, max(10.0, z_top - z["funnel_top"]))
    s3d.at(mh, x=x0 + (f[0] + f[1]) / 2, y=y0 + (f[2] + f[3]) / 2, z=z0 + z["funnel_top"])
    mo = s3d.box("marker_outlet", e[1] - e[0], e[3] - e[2], 24.0)
    s3d.at(mo, x=x0 + (e[0] + e[1]) / 2, y=y0 + (e[2] + e[3]) / 2, z=z0 - 32.0)
    children = B.parts + [rotor, mh, mo] + ([motor_link] if motor_link else [])
    root = s3d.group("hopper_meter", *children)
    meta = {
        "genome": spec["genome"], "params": spec["params"],
        "throat_mm": [round(v, 2) for v in t], "footprint_mm": [round(v, 2) for v in f],
        "z_levels_mm_rel_deck": {k: round(v, 2) for k, v in z.items()}, "z_top_rel_deck": round(z_top, 2),
        "capacity_estimate_balls": int(G.capacity(spec, z_top)), "capacity_phi_ASSUMED": 0.58,
        "gear_ratio": gear, "pockets_per_rev": r["N"], "run_speed_dps": spec["speed_dps"],
        "parts": [{"ldraw_id": k, "count": v} for k, v in sorted(B.bom.items())],
        "custom_parts": B.custom, "corner_overlaps_unresolved": corner_overlaps,
        "notes": "studs not modelled; slope courses of adjacent walls overlap at the funnel corners (the simulator "
                 "uses the union); a real build needs corner slopes (e.g. 3045 double convex) or cut-backs there. "
                 "Deck/cover rectangles are snapped outward to whole studs.",
    }
    return root, meta


def legality_from_trace(trace_path):
    """Arena legality rules (arena/legality.py) applied to the sand3d trace bboxes (world frame, at rest)."""
    sys.path.insert(0, os.path.join(HERE, "..", "arena"))
    import numpy as np
    import legality as LG
    tab = LG._ldraw_table()
    tr = json.load(open(trace_path))
    rows = []

    def walk(p):
        for c in p.get("parts", []):
            yield c
            yield from walk(c)
    for p in walk(tr):
        if p.get("parts") or p["name"].startswith("marker_"):
            continue
        lo, hi = np.array(p["bbox"][0]) * 1000, np.array(p["bbox"][1]) * 1000
        ext, ctr = hi - lo, (lo + hi) / 2
        tok = p["name"].rsplit("_", 1)
        pid = tok[1] if len(tok) == 2 and tok[1] != "custom" else None
        dims = None
        if pid:
            ent = LG._resolve(pid, tab)
            if ent.get("size_ldu"):
                sz = np.array(ent["size_ldu"]) * LG.LDU
                cands = [np.sort(sz)]
                if ent.get("studs", 0) > 0:
                    s2 = sz.copy(); s2[1] -= 4 * LG.LDU; cands.append(np.sort(s2))
                dims = 1.0 if any(np.all(np.abs(np.sort(ext) - c) <= 0.25) for c in cands) else 0.0
        if dims is None:
            dims = float(np.mean([LG._on(e, 0.8) for e in ext]))
        xy = float(np.mean([1.0 if LG._on(c, 4.0) else (0.5 if LG._on(c, 0.8) else 0.0) for c in ctr[:2]]))
        z = 1.0 if LG._on(lo[2], 3.2) else 0.75 if LG._on(lo[2], 1.6) else 0.5 if LG._on(lo[2], 0.8) else 0.0
        rows.append({"part": p["name"], "id": pid, "dims": dims, "xy": xy, "z": z, "score": (dims + xy + z) / 3,
                     "ext": ext.round(2).tolist()})
    ided = [r for r in rows if r["id"]]
    return {"parts": len(rows), "legality": round(float(np.mean([r["score"] for r in rows])), 4),
            "ldraw_id_fraction": round(len(ided) / len(rows), 4),
            "ldraw_dims_match_fraction": round(float(np.mean([r["dims"] for r in ided])), 4) if ided else None,
            "custom": [r["part"] for r in rows if not r["id"]],
            "mismatches": [(r["part"], r["ext"]) for r in ided if r["dims"] < 1][:12],
            "worst": sorted(rows, key=lambda r: r["score"])[:6]}


if __name__ == "__main__":
    import time
    t0 = time.time()
    s3d.empty_scene()
    root, meta = hopper()
    out = os.path.join(HERE, "export")
    os.makedirs(out, exist_ok=True)
    s3d.export(root, os.path.join(out, "hopper_meter.urdf"))
    s3d.export(root, os.path.join(out, "hopper_meter.glb"), trace=True)
    meta["legality_check"] = legality_from_trace(os.path.join(out, "hopper_meter.trace.json"))
    json.dump(meta, open(os.path.join(out, "hopper_meter_meta.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in meta["legality_check"].items() if k != "worst"}, indent=1))
    print(json.dumps({k: meta[k] for k in ("throat_mm", "footprint_mm", "capacity_estimate_balls", "custom_parts")}, indent=1))
    print("parts:", sum(p["count"] for p in meta["parts"]), "LDraw-ID parts,", len(meta["custom_parts"]), "custom;",
          "build+export", round(time.time() - t0, 1), "s")
