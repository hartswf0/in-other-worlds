"""Genome -> machine spec for the evolved hopper + funnel + throat + pocket-rotor meter.

Everything is on the LEGO lattice: lengths are studs (8.0 mm), half studs (4.0 mm, jumper offset),
plates (3.2 mm) or SNOT plate thicknesses (3.2 mm sideways). Slope faces use the angles MEASURED
from LDraw geometry by measure_slopes.py (slopes_measured.json):
  3298/4286 "33" -> face 26.6 deg, 3039/3040b "45" -> 45.0, 60481 "65" -> 65.6, 4460a "75" -> 73.6,
  60477 "18" -> 18.4. Each slope brick has a 4 LDU (1.6 mm) vertical lip at its low edge (LDraw bbox
  height 24 LDU minus 20 LDU of slope rise), so a stack of slopes is a staircase: face + 1.6 mm riser.

Frame (mm): rotor axis = z axis through (0, 0); deck top z = 0; the rotor turns +Z (CCW, seen from
above); the throat is centred on the +x axis over the pocket ring; the exit hole is at angle EXIT deg.
"""
import math

import numpy as np

STUD, HALF, PLATE, BRICK = 8.0, 4.0, 3.2, 9.6
LIP = 1.6
D_NOM = 16.0

# slope families: name -> (LDraw id, face tilt deg (measured), course height mm, run per course mm)
# run = horizontal extent of the slope face; course height = brick body height (24/48/72 LDU).
SLOPES = [
    ("18", "60477", 18.4, BRICK, 3 * STUD),   # face rises 20 LDU (8 mm) over 60 LDU
    ("33", "3298", 26.6, BRICK, 2 * STUD),    # 20 LDU over 40 LDU
    ("45", "3039", 45.0, BRICK, 1 * STUD),    # 20 over 20
    ("65", "60481", 65.6, 2 * BRICK, 1 * STUD),  # 44 over 20
    ("75", "4460a", 73.6, 3 * BRICK, 1 * STUD),  # 68 over 20
    ("90", "3010", 90.0, BRICK, 0.0),         # vertical wall of 1xN bricks
]

GENES = [
    # name, choices, unit/meaning
    ("n_pockets", [3, 4, 5, 6, 8], "pockets per rotor turn"),
    ("pocket_w", [17.6, 19.2, 20.0, 22.4, 24.0], "mm: 1 stud+3 SNOT plates, 2 studs+1 plate, 2.5 studs, 2 studs+2 plates, 3 studs"),
    ("pocket_l", [17.6, 19.2, 20.0, 22.4, 24.0], "mm radial length (open at the rim, closed by the collar)"),
    ("rotor_h", [16.0, 19.2, 22.4], "mm rotor thickness = pocket depth (5, 6, 7 plates)"),
    ("rotor_R", [24.0, 28.0, 32.0, 36.0, 40.0, 44.0, 48.0], "mm rotor radius (half-stud steps)"),
    ("cover_clear", [0.8, 4.0], "mm gap rotor top -> cover underside (running clearance, +1 plate)"),
    ("strike", [0, 1, 2], "trailing throat edge: 0 square, 1 45-deg ramp on the cover (3040b), 2 inverted-45 chamfer under it (3660a)"),
    ("throat_W", [20.0, 24.0, 32.0, 40.0, 48.0, 64.0, 80.0], "mm radial throat width (2.5..10 studs)"),
    ("throat_L", [20.0, 24.0, 32.0, 40.0, 48.0, 64.0, 80.0], "mm tangential throat length"),
    ("throat_dr", [-8.0, -4.0, 0.0, 4.0, 8.0], "mm radial offset of throat centre from the pocket ring"),
    ("throat_dt", [-8.0, -4.0, 0.0, 4.0, 8.0], "mm tangential offset (asymmetry)"),
    ("channel", [0.0, 9.6, 19.2], "mm vertical throat channel above the cover (0, 3, 6 plates)"),
    ("slope_xm", list(range(6)), "slope family of the -x (inner) wall"),
    ("slope_xp", list(range(6)), "slope family of the +x (outer) wall"),
    ("slope_ym", list(range(6)), "slope family of the -y (leading) wall"),
    ("slope_yp", list(range(6)), "slope family of the +y (trailing) wall"),
    ("courses_xm", [1, 2, 3, 4], "courses of slope on the -x wall"),
    ("courses_xp", [1, 2, 3, 4], ""),
    ("courses_ym", [1, 2, 3, 4], ""),
    ("courses_yp", [1, 2, 3, 4], ""),
    ("agitator", [0.0, 4.8, 8.0], "mm agitator pin height on the rotor top between pockets (0 none, 1x1 round plate+stud, half Technic pin)"),
    ("bump", [0, 1, 2, 3, 4], "bridge breaker: none, or a 1x1 brick protruding 4 mm into the throat from wall -x,+x,-y,+y"),
    ("exit_deg", [90, 135, 180, 225], "exit hole angle from the throat (rotation direction)"),
    ("gear", [1, 3, 5], "motor turns per rotor turn: direct, 8t:24t, 8t:40t"),
    ("speed_dps", [180, 360, 540, 720], "motor speed command deg/s (no-load ~951 deg/s net)"),
]
GN = [g[0] for g in GENES]
NG = len(GENES)
FOOTPRINT_MAX = 160.0   # mm: 20 studs, the hopper must fit a 20x20 stud baseplate area (ASSUMED limit)


def decode(genome):
    return {name: choices[int(genome[i])] for i, (name, choices, _) in enumerate(GENES)}


def random_genome(rng):
    return [int(rng.integers(len(c))) for _, c, _ in GENES]


def repair(genome):
    """Repair to a fixed point (repair_once is not always idempotent)."""
    g = list(int(x) for x in genome)
    for _ in range(6):
        g2 = repair_once(g)
        if g2 == g:
            return g2
        g = g2
    return g


def repair_once(genome):
    """Return a valid genome (pockets fit in the rotor; footprint <= max; exit not under the throat)."""
    g = list(int(x) for x in genome)
    for _ in range(40):
        p = decode(g)
        N, w, l, R = p["n_pockets"], p["pocket_w"], p["pocket_l"], p["rotor_R"]
        r_in = R - l
        ok = r_in >= 8.0 and (w / 2 + 2.0) <= r_in * math.tan(math.pi / N)
        if ok:
            break
        if g[4] < len(GENES[4][1]) - 1:
            g[4] += 1
        elif g[0] > 0:
            g[0] -= 1
        elif g[2] > 0:
            g[2] -= 1
        else:
            g[1] = 0
    # footprint
    for _ in range(40):
        s = spec_from_genome(g, check=False)
        fx, fy = s["foot"][1] - s["foot"][0], s["foot"][3] - s["foot"][2]
        if fx <= FOOTPRINT_MAX and fy <= FOOTPRINT_MAX:
            break
        # shrink the longest run
        best, bi = -1, None
        for k, cg in enumerate((16, 17, 18, 19)):
            run = SLOPES[g[12 + k]][4] * decode(g)[GN[cg]]
            if run > best and g[cg] > 0:
                best, bi = run, cg
        if bi is None:
            g[7] = max(0, g[7] - 1); g[8] = max(0, g[8] - 1)
        else:
            g[bi] -= 1
    # exit hole must not be under the throat opening: rotate exit further
    for _ in range(4):
        s = spec_from_genome(g, check=False)
        if not s["exit_under_throat"]:
            break
        if g[22] < 3:
            g[22] += 1
        else:
            g[7] = max(0, g[7] - 1); g[8] = max(0, g[8] - 1)
    return g


def _clip(poly, a, b, c):
    """Keep the part of convex polygon poly (Nx2) with a*x + b*y <= c (Sutherland-Hodgman, one plane)."""
    out = []
    n = len(poly)
    for i in range(n):
        P, Q = poly[i], poly[(i + 1) % n]
        fp, fq = a * P[0] + b * P[1] - c, a * Q[0] + b * Q[1] - c
        if fp <= 0:
            out.append(P)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
    return out


def rotor_pieces(N, w, l, R, r_out=None, nseg=48):
    """Disc of radius R minus N rectangular pockets (width w, from r_out-l to r_out; r_out=R: open rim).
    Returns a list of convex polygons (lists of (x, y)) whose union is the rotor top view."""
    r_out = R if r_out is None else r_out
    circle = [(R * math.cos(2 * math.pi * k / nseg), R * math.sin(2 * math.pi * k / nseg)) for k in range(nseg)]
    r_in = r_out - l
    angs = [2 * math.pi * i / N for i in range(N)]
    pieces = []
    # central polygon: inside every pocket's inner-end line  (u . x <= r_in)
    cen = list(circle)
    for a in angs:
        cen = _clip(cen, math.cos(a), math.sin(a), r_in)
    pieces.append(cen)
    # wedge between pocket i and i+1: left of pocket i's +side edge, right of pocket i+1's -side edge
    for i in range(N):
        a0, a1 = angs[i], angs[(i + 1) % N]
        # pocket frame: u = (cos a, sin a), v = (-sin a, cos a); pocket i occupies |v.x| <= w/2
        wd = list(circle)
        wd = _clip(wd, math.sin(a0), -math.cos(a0), -w / 2)       # v0.x >= w/2  -> -v0.x <= -w/2
        wd = _clip(wd, -math.sin(a1), math.cos(a1), -w / 2)       # v1.x <= -w/2
        if len(wd) >= 3:
            pieces.append(wd)
    if r_out < R - 0.5:
        for a in angs:   # rim caps beyond each pocket's outer end
            cap = _clip(list(circle), -math.cos(a), -math.sin(a), -r_out)
            if len(cap) >= 3:
                pieces.append(cap)
    return pieces


def _rect_overlap(a, b):
    return not (a[1] <= b[0] or b[1] <= a[0] or a[3] <= b[2] or b[3] <= a[2])


def spec_from_genome(genome, check=True):
    g = repair(genome) if check else list(genome)
    p = decode(g)
    N, w, l, h, R = p["n_pockets"], p["pocket_w"], p["pocket_l"], p["rotor_h"], p["rotor_R"]
    r_c = R - l / 2
    tx = r_c + p["throat_dr"]
    ty = p["throat_dt"]
    W, L = p["throat_W"], p["throat_L"]
    # snap the throat edges to the 4 mm half-stud lattice (buildable); <= 2 mm shift
    x0 = HALF * round((tx - W / 2) / HALF)
    y0 = HALF * round((ty - L / 2) / HALF)
    throat = (x0, x0 + W, y0, y0 + L)
    walls = {}
    for k, side in enumerate(("xm", "xp", "ym", "yp")):
        fam = SLOPES[g[12 + k]]
        walls[side] = {"family": fam[0], "ldraw": fam[1], "tilt": fam[2], "course_h": fam[3], "run": fam[4],
                       "courses": p["courses_" + side]}
    run = {s: walls[s]["run"] * walls[s]["courses"] for s in walls}
    foot = (throat[0] - run["xm"], throat[1] + run["xp"], throat[2] - run["ym"], throat[3] + run["yp"])
    ea = math.radians(p["exit_deg"])
    ex, ey = HALF * round(r_c * math.cos(ea) / HALF), HALF * round(r_c * math.sin(ea) / HALF)
    exit_hole = (ex - 12.0, ex + 12.0, ey - 12.0, ey + 12.0)
    spec = {
        "genome": g, "params": p, "kind": "evolved",
        "rotor": {"N": N, "w": w, "l": l, "h": h, "R": R, "r_out": R, "r_c": r_c, "agitator": p["agitator"]},
        "cover_clear": p["cover_clear"], "strike": p["strike"], "throat": throat, "channel": p["channel"],
        "walls": walls, "foot": foot, "bump": p["bump"], "exit_hole": exit_hole, "exit_deg": p["exit_deg"],
        "gear": p["gear"], "speed_dps": p["speed_dps"], "cover_mode": "full",
        "exit_under_throat": _rect_overlap(exit_hole, throat),
    }
    spec["z"] = zlevels(spec)
    return spec


def zlevels(spec):
    h = spec["rotor"]["h"]
    z_rt = 0.8 + h                       # rotor top
    z_cb = z_rt + spec["cover_clear"]    # cover underside
    z_ct = z_cb + PLATE                  # cover top
    z_fun = z_ct + spec["channel"]       # funnel (first slope course) starts here
    rise = max((w["course_h"] * w["courses"] if w["run"] > 0 else 0.0) for w in spec["walls"].values())
    return {"rotor_top": z_rt, "cover_bot": z_cb, "cover_top": z_ct, "funnel": z_fun, "funnel_top": z_fun + rise}


def surface_height(spec, x, y):
    """Height of the hopper floor (cover / funnel walls) at (x, y), np arrays; +inf outside the footprint."""
    t, f, z = spec["throat"], spec["foot"], spec["z"]
    hgt = np.full(np.shape(x), z["cover_top"], dtype=float)
    inside_t = (x > t[0]) & (x < t[1]) & (y > t[2]) & (y < t[3])
    hgt = np.where(inside_t, z["rotor_top"], hgt)
    for side, (dist) in (("xm", t[0] - x), ("xp", x - t[1]), ("ym", t[2] - y), ("yp", y - t[3])):
        wl = spec["walls"][side]
        if wl["run"] <= 0:
            continue
        tan = math.tan(math.radians(wl["tilt"]))
        # staircase: course k covers dist in [k*run, (k+1)*run]: z = funnel + k*H + LIP + (dist-k*run)*tan
        k = np.clip(np.floor(dist / wl["run"]), 0, wl["courses"] - 1)
        zz = z["funnel"] + k * wl["course_h"] + LIP + (dist - k * wl["run"]) * tan
        zz = np.where(dist > 0, zz, -np.inf)
        hgt = np.maximum(hgt, zz)
    out = (x < f[0]) | (x > f[1]) | (y < f[2]) | (y > f[3])
    return np.where(out, np.inf, hgt)


def capacity(spec, z_top, phi=0.58, d=D_NOM):
    """Volume between floor surface and z_top inside the footprint x phi / ball volume (phi ASSUMED)."""
    f = spec["foot"]
    xs = np.arange(f[0] + 1, f[1], 2.0)
    ys = np.arange(f[2] + 1, f[3], 2.0)
    X, Y = np.meshgrid(xs, ys)
    H = surface_height(spec, X, Y)
    V = np.sum(np.clip(z_top - H, 0, None)) * 4.0
    return phi * V / (math.pi / 6 * d ** 3)


def hopper_top(spec, need=165):
    """Lowest whole-brick wall top (above the funnel top) that holds `need` balls by the volume estimate."""
    z = spec["z"]["funnel_top"]
    for k in range(0, 60):
        zt = z + k * BRICK
        if capacity(spec, zt) >= need:
            return zt, k
    return z + 60 * BRICK, 60


def part_count(spec, z_top):
    """Rough LEGO part count (ASSUMED tiling: 4-stud-long slopes/bricks per course, plates for cover)."""
    f = spec["foot"]
    per = lambda length: math.ceil(length / 32.0)
    n = 0
    t = spec["throat"]
    for side, wl in spec["walls"].items():
        length = (f[1] - f[0]) if side in ("ym", "yp") else (f[3] - f[2])
        if wl["run"] > 0:
            n += wl["courses"] * per(length) * (2 if wl["family"] in ("18", "33") else 1)
    perim = 2 * ((f[1] - f[0]) + (f[3] - f[2]))
    n += int((z_top - spec["z"]["funnel_top"]) / BRICK) * per(perim)
    n += int(spec["channel"] / PLATE) * per(2 * ((t[1] - t[0]) + (t[3] - t[2])))
    n += math.ceil((f[1] - f[0]) * (f[3] - f[2]) / (64 * 32)) + 4      # cover plates (4x8 equiv) + jumpers
    r = spec["rotor"]
    n += 1 + r["N"] * int(r["h"] / PLATE) + 2                          # turntable + vane plate stacks + axle/gear
    if r["agitator"]:
        n += r["N"]
    if spec["bump"]:
        n += 1
    return n


def ref_spec():
    """The arena reference (seeds/ref_wheel.py) in this sim's terms: rotor D80 x 19.2 with 4 pockets
    D19.2 on r = 28 (modelled as 19.2 mm square pockets, closed rim), hopper 96 x 96 vertical walls straight
    over the rotor (no funnel), shear guard plate 32 x 32 0.8 mm above the rotor over the exit only,
    exit hole 32 x 32 at 45 deg from the rest pocket... here: exit at +x (angle 0); direct drive, 180 deg/s."""
    walls = {s: {"family": "90", "ldraw": "3010", "tilt": 90.0, "course_h": BRICK, "run": 0.0, "courses": 1}
             for s in ("xm", "xp", "ym", "yp")}
    spec = {
        "genome": None, "kind": "ref_wheel",
        "rotor": {"N": 4, "w": 19.2, "l": 19.2, "h": 19.2, "R": 40.0, "r_out": 37.6, "r_c": 28.0, "agitator": 0.0},
        "cover_clear": 0.8, "strike": 0, "throat": (-48.0, 48.0, -48.0, 48.0), "channel": 0.0,
        "walls": walls, "foot": (-48.0, 48.0, -48.0, 48.0), "bump": 0,
        "exit_hole": (16.0, 48.0, -16.0, 16.0), "exit_deg": 0, "gear": 1, "speed_dps": 180,
        "cover_mode": "guard_only", "guard": (16.0, 48.0, -16.0, 16.0), "exit_under_throat": False,
        "z_top_real": 112.0 - 35.2,   # ref wall top (8 courses) above the ref deck top
    }
    spec["z"] = zlevels(spec)
    return spec


NAIVE_GENOME = None


def naive_spec():
    """A naive funnel: symmetric 45-deg slopes (3 courses each side), throat 24 x 24 mm (1.5 d, 'just bigger
    than a ball') over the pocket ring, 4 pockets 20 x 20 x 19.2, R 40, square strike edge, no channel,
    no agitator, direct drive at 180 deg/s, exit at 180 deg."""
    g = [0] * NG
    sel = {"n_pockets": 4, "pocket_w": 20.0, "pocket_l": 20.0, "rotor_h": 19.2, "rotor_R": 40.0, "cover_clear": 0.8,
           "strike": 0, "throat_W": 24.0, "throat_L": 24.0, "throat_dr": 0.0, "throat_dt": 0.0, "channel": 0.0,
           "slope_xm": 2, "slope_xp": 2, "slope_ym": 2, "slope_yp": 2, "courses_xm": 3, "courses_xp": 3,
           "courses_ym": 3, "courses_yp": 3, "agitator": 0.0, "bump": 0, "exit_deg": 180, "gear": 1, "speed_dps": 180}
    for i, (name, choices, _) in enumerate(GENES):
        g[i] = choices.index(sel[name])
    return g
