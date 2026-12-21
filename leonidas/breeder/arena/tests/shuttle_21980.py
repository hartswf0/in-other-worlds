"""HARNESS TEST MACHINE (not a bred design): a tiny reciprocating dispenser on the 21980 motor, built ONLY from real
LDraw parts, for the referee fixes of 2026-12-21 (CONTRACT_V2.md '## Motor 21980', 'Strokes, index models, change
parts'). Species S1 of forage2/ATLAS.md ("oscillating sector pocket plate": vertical axis, one pocket, end stops).

What it is (millimetres, Z up, stud centres on multiples of 8 mm, rotor axle at x = y = 0):
  * drive: motor 21980 lying on the base plates (output face toward -y, axle 15.2 mm up). Axle 3 (4519) in its
    output -> Gear 8 Tooth (3647) -> Gear 24 Tooth Crown (3650c) on a vertical Axle 6 (3706): 1:3. The drive joint is
    revolute 0..270 deg: the two hard stops are the joint range (CONTRACT_V2 'End stops and clutches'), so the rotor
    turns 0..-90 deg, home stop to drop stop.
  * bearings: the Axle 6 runs in the round holes of two Technic Plate 1x4 with Holes (4263), one in the deck, one in
    the cover; it drives the rotor through the centre axle hole of a Technic Rotor 2 Blade with 4 Studs (32124).
  * rotor (follower 'rotor', ratio -1/3): plates incl. 32124 + 1 brick course + 1 plate course (16.0 mm; pocket
    17.6 mm deep with the 1.6 mm floor gap), one 3x3-stud pocket at r = 32 mm. A 19.2 mm rotor was tried first: the
    next ball dipped 4.3 mm into the pocket and the trailing wall pinched it against the cover edge (drive never
    moved, rotor axle radial 62 N, smoke test 2026-12-21). Home: the pocket is under the tube. Drop (-90 deg): the pocket is over the deck hole
    and the rotor's solid top closes the tube.
  * deck: plates (incl. one 4263) + tiles (smooth floor the ball slides on), a 3x3-stud exit hole; under it a brick
    cup (the output tray) whose -x wall is the Boost Colour & Distance Sensor 26912 (the real sensor on the ball path;
    the arena's marker_outlet box is its model).
  * hopper: a single-file tube 3x3 studs inside (24 mm = 1.5 d: two balls cannot sit side by side, so no arch),
    TUBE_COURSES bricks tall, on a two-layer plate cover held by brick columns outside the rotor's sweep.
  * hub: Control+ Hub 22127 hung on two Axle 12 (3708) through its side channels into four Technic Brick 1x2 with
    Hole (3700) columns on the base.
Every part is a real LDraw part sized to its LDraw bounding box (studs left out of the height). Part-on-part contact is
not simulated by the arena (gear mesh, axle in bearing, stop faces): see CONTRACT.md.

Change part (G10 demo): the pocket's outer wall at brick level is one Brick 1x3 (3622, 'pocketwall_3622'). With
LEONIDAS_PAYLOAD=P2 it is swapped for one Brick 2x3 (3002, 'pocketwallP2_3002') covering the wall and one pocket
column (pocket 2 x 3 studs for the 10 mm class), clutched by the rotor plates above and below. META['change_parts']
declares both. (A first try, a loose 1x3 brick dropped into the pocket, was caught by the referee: floating part.)
"""
import os

import sand3d as s3d

STUD, PLATE, BRICK = 8.0, 3.2, 9.6
TUBE_COURSES = 14         # holds ~8 balls single file (a 16-ball column jammed at the strike-off edge, see README)

PLATES = {(1, 1): "3024", (1, 2): "3023", (1, 3): "3623", (1, 4): "3710", (1, 6): "3666", (1, 8): "3460",
          (2, 2): "3022", (2, 3): "3021", (2, 4): "3020", (2, 6): "3795", (2, 8): "3034",
          (4, 4): "3031", (6, 6): "3958", (8, 8): "41539"}
BRICKS = {(1, 1): "3005", (1, 2): "3004", (1, 3): "3622", (1, 4): "3010", (1, 6): "3009", (1, 8): "3008",
          (2, 2): "3003", (2, 3): "3002", (2, 4): "3001", (2, 6): "2456", (2, 8): "3007"}
TILES = {(1, 1): "3070b", (1, 2): "3069b", (1, 3): "63864", (1, 4): "2431", (1, 6): "6636", (1, 8): "4162",
         (2, 2): "3068b", (2, 3): "26603", (2, 4): "87079"}

# ------------------------------------------------------------------ levels (z of the underside, mm)
Z_BASE = 0.0
BASE_T = 2 * PLATE                         # two crossed plate layers (bonded base)
Z_DECK = BASE_T + 2 * BRICK + 2 * PLATE    # 32.0: deck plates (columns: 2 bricks + 2 plates on the base)
Z_TILE = Z_DECK + PLATE                    # 35.2: deck tiles
Z_ROTOR = Z_TILE + PLATE + 1.6             # 40.0: rotor underside, 1.6 mm above the tiles
ROTOR_H = PLATE + BRICK + PLATE           # 16.0 = 1.0 d: a deeper pocket lets the next ball dip in and get pinched
Z_COVER = Z_ROTOR + ROTOR_H + 1.6          # 57.6: cover underside, 1.6 mm above the rotor top (56.0)
Z_TUBE = Z_COVER + 2 * PLATE               # 64.0
AXLE_Z = BASE_T + 12.0                     # 18.4: motor output axle (21980: 12.0 mm above its underside, measured)
CROWN_Z0 = AXLE_Z + 4.0                    # 22.4: crown pitch plane on the 8t pinion (r 4 mm)
MOTOR_Y0 = 20.0                            # motor output face (body y 20..68)

# ------------------------------------------------------------------ regions (cell boundaries at 4 + 8k)
POCKET = (20, 44, -12, 12)                 # rotor-local = world at home (centre (32, 0), r = 32 mm)
HOLE = (-12, 12, -44, -20)                 # pocket after -90 deg (world)
TUBE = POCKET


def cells(x0, x1, y0, y1):
    return {(i, j) for i in range(int((x0 + 4) // 8), int((x1 + 4) // 8)) for j in range(int((y0 + 4) // 8), int((y1 + 4) // 8))}


def tile_cells(cs, table, prefer="x", order="row"):
    """Greedy cover of a cell set with the parts in `table` ({(w, l): id}); returns [(pid, (w, l) cells, (cx, cy))]."""
    free = set(cs)
    sizes = sorted(table, key=lambda s: -s[0] * s[1])
    keys = sorted(free, key=(lambda c: (c[1], c[0])) if order == "row" else (lambda c: (c[0], c[1])))
    out = []
    for c in keys:
        if c not in free:
            continue
        for (w, l) in sizes:
            dims = [(l, w), (w, l)] if prefer == "x" else [(w, l), (l, w)]
            placed = False
            for (nx, ny) in dims:
                blk = {(c[0] + a, c[1] + b) for a in range(nx) for b in range(ny)}
                if blk <= free:
                    free -= blk
                    cx = 8 * (c[0] + (nx - 1) / 2)
                    cy = 8 * (c[1] + (ny - 1) / 2)
                    out.append((table[(w, l)], (nx, ny), (cx, cy)))
                    placed = True
                    break
            if placed:
                break
    return out


def payload():
    return os.environ.get("LEONIDAS_PAYLOAD", "P1")


def layout():
    """Fixed parts and rotor parts as data: (name, pid, kind, dims (w, d, h), pos (cx, cy, z0), link, colour)."""
    F, Rt = [], []
    n = {"k": 0}

    def add(lst, tag, pid, dims, pos, col, kind="box"):
        n["k"] += 1
        lst.append((f"{tag}{n['k']}_{pid}", pid, kind, dims, pos, col))

    def layer(lst, tag, cs, table, h, z, col, prefer="x", order="row"):
        for pid, (nx, ny), (cx, cy) in tile_cells(cs, table, prefer, order):
            add(lst, tag, pid, (nx * STUD, ny * STUD, h), (cx, cy, z), col)

    grey, dgrey, red, yellow, blue, white = "#a0a5a9", "#6c6e68", "#c91a09", "#f2cd37", "#0055bf", "#f4f4f4"
    # base: two crossed plate layers (bonded)
    base = cells(-124, -28, -36, 44) | cells(-28, 68, -68, 28) | cells(-12, 12, 28, 68)   # hub | deck | motor
    layer(F, "baseA", base, PLATES, PLATE, Z_BASE, dgrey, prefer="x", order="row")
    layer(F, "baseB", base, PLATES, PLATE, Z_BASE + PLATE, dgrey, prefer="y", order="col")
    zb1 = Z_BASE + BASE_T
    # motor 21980 (bbox without studs 24 x 48 x 22.4, output face toward -y)
    add(F, "motor", "21980", (24.0, 48.0, 22.4), (0.0, MOTOR_Y0 + 24.0, zb1), white)
    # deck columns base -> deck: 2x2 bricks x2 + 2x2 plates x2
    cols = [(-28, -12, 12, 28), (52, 68, 12, 28), (52, 68, -28, -12), (52, 68, -68, -52), (20, 36, -68, -52),
            (-28, -12, -68, -52), (20, 36, 12, 28), (-36, -20, -12, 4)]
    for k, (x0, x1, y0, y1) in enumerate(cols):
        cs = cells(x0, x1, y0, y1)
        for c in range(2):
            layer(F, f"col{k}b{c}_", cs, BRICKS, BRICK, zb1 + c * BRICK, grey)
        for c in range(2):
            layer(F, f"col{k}p{c}_", cs, PLATES, PLATE, zb1 + 2 * BRICK + c * PLATE, grey)
    # cup (output tray) under the exit hole: ring [-20,20]x[-52,-12] minus the hole; -x wall = sensor 26912
    ring = cells(-20, 20, -52, -12) - cells(*HOLE)
    sensor_cells = cells(-28, -12, -44, -12)
    low = {c for c in ring if c[1] == -2} - sensor_cells       # +y wall (y -20..-12): low, under the crown
    full = ring - low - sensor_cells
    for c in range(2):
        layer(F, f"cup{c}_", full, BRICKS, BRICK, zb1 + c * BRICK, yellow, prefer="y" if c else "x")
    for c in range(2):
        layer(F, f"cupp{c}_", full | (sensor_cells & ring), PLATES, PLATE, zb1 + 2 * BRICK + c * PLATE, yellow,
              prefer="x" if c else "y")
    layer(F, "cuplow", low, BRICKS, BRICK, zb1, yellow)
    add(F, "sensor", "26912", (16.0, 32.0, 19.2), (-20.0, -28.0, zb1), white)   # Boost Colour & Distance Sensor
    # hub 22127 hung on two Axle 12 through its side channels (y = 28, -20; z = 28.0) into 3700 columns
    HUB_CX, HUB_CY = -80.0, 4.0
    HUB_Z0 = zb1 + 2 * BRICK + 5.6 - 20.0     # 3700 hole 5.6 mm above its underside; hub channel 20 mm above its own
    add(F, "hub", "22127", (72.0, 71.2, 40.0), (HUB_CX, HUB_CY, HUB_Z0), white)
    for k, (xc, yc) in enumerate([(-120, 28), (-120, -20), (-40, 28), (-40, -20)]):
        for c in range(2):
            add(F, f"hubcol{k}b{c}_", "3004", (8.0, 16.0, BRICK), (xc, yc, zb1 + c * BRICK), grey)
        add(F, f"hubcol{k}t", "3700", (8.0, 16.0, BRICK), (xc, yc, zb1 + 2 * BRICK), grey)
    # deck: plates (one 4263 bearing at the pivot) + tiles
    deck = cells(-28, 68, -68, 28) - cells(*HOLE)
    bear = cells(-4, 28, -4, 4)
    add(F, "deckbear", "4263", (32.0, 8.0, PLATE), (12.0, 0.0, Z_DECK), grey)
    layer(F, "deck", deck - bear, PLATES, PLATE, Z_DECK, grey, prefer="y", order="col")
    kcols = [(60, 68, -20, -4), (60, 68, 4, 20), (20, 36, -68, -60)]
    kc = set().union(*[cells(*k) for k in kcols])
    layer(F, "tile", deck - cells(-4, 4, -4, 4) - kc, TILES, PLATE, Z_TILE, grey, prefer="x", order="row")
    # cover columns deck -> cover (2 bricks + 2 plates, outside the rotor's sweep r <= 55.7 mm)
    for k, kk in enumerate(kcols):
        cs = cells(*kk)
        for c in range(2):
            layer(F, f"kol{k}b{c}_", cs, BRICKS, BRICK, Z_TILE + c * BRICK, grey)
        for c in range(2):
            layer(F, f"kol{k}p{c}_", cs, PLATES, PLATE, Z_TILE + 2 * BRICK + c * PLATE, grey)
    # cover: two crossed plate layers, a 4263 top bearing at the pivot, the tube opening
    cover = (cells(-4, 68, -20, 20) | cells(12, 44, -68, -20) | cells(-4, 12, -28, -20)) - cells(*TUBE)
    cbear = cells(-4, 4, -28, 4)
    add(F, "coverbear", "4263", (8.0, 32.0, PLATE), (0.0, -12.0, Z_COVER), grey)
    layer(F, "coverA", cover - cbear, PLATES, PLATE, Z_COVER, grey, prefer="y", order="col")
    layer(F, "coverB", cover - cells(-4, 4, -4, 4), PLATES, PLATE, Z_COVER + PLATE, grey, prefer="x", order="row")
    # tube walls: ring [12,52]x[-20,20] minus the tube, running bond
    tring = cells(12, 52, -20, 20) - cells(*TUBE)
    for c in range(TUBE_COURSES):
        layer(F, f"tube{c}_", tring, BRICKS, BRICK, Z_TUBE + c * BRICK, red,
              prefer="x" if c % 2 == 0 else "y", order="row" if c % 2 == 0 else "col")
    # ---------------- rotor (moving link; at rest = home)
    R = (cells(12, 52, -20, 20) | cells(-20, 20, -12, 52) | cells(-4, 12, -12, 20)) - cells(*POCKET)
    hubc = cells(-20, 20, -4, 4)
    add(Rt, "rhub", "32124", (40.0, 8.0, PLATE), (0.0, 0.0, Z_ROTOR), blue)
    # The pocket is a U: two side rows (y = +-12..20) and the outer wall column (x = 44..52).  The rows'
    # plates (L0, L2) run x = 12..44 and the rows' bricks (L1) run x = 20..52, so every course laps the
    # next; the outer column then hangs on the bricks' corners.  (Tiled straight, the U became a floating
    # island of plate/brick/plate stacks.)
    srow_p = cells(12, 44, 12, 20) | cells(12, 44, -20, -12)
    srow_b = cells(20, 52, 12, 20) | cells(20, 52, -20, -12)
    shaft = cells(-4, 4, -4, 4)                 # the Axle 6 runs up through the rotor to the cover bearing
    wall = cells(44, 52, -12, 12)               # the pocket's outer wall at brick level: the change part's place
    for k, yc in enumerate((16.0, -16.0)):
        add(Rt, f"rL0side{k}", "3710", (32.0, 8.0, PLATE), (28.0, yc, Z_ROTOR), blue)
        add(Rt, f"rL1side{k}", "3010", (32.0, 8.0, BRICK), (36.0, yc, Z_ROTOR + PLATE), blue)
        add(Rt, f"rL2side{k}", "3710", (32.0, 8.0, PLATE), (28.0, yc, Z_ROTOR + PLATE + BRICK), blue)
    layer(Rt, "rL0_", R - hubc - srow_p, PLATES, PLATE, Z_ROTOR, blue, prefer="y", order="col")
    layer(Rt, "rL1_", R - shaft - wall - srow_b, BRICKS, BRICK, Z_ROTOR + PLATE, blue, prefer="y", order="row")
    if payload() == "P2":     # change part for the 10 mm class: a 2x3 brick = the wall + one pocket column (2x3 pocket)
        Rt.append(("pocketwallP2_3002", "3002", "box", (16.0, 24.0, BRICK), (44.0, 0.0, Z_ROTOR + PLATE), yellow))
    else:
        Rt.append(("pocketwall_3622", "3622", "box", (8.0, 24.0, BRICK), (48.0, 0.0, Z_ROTOR + PLATE), blue))
    layer(Rt, "rL2_", R - shaft - srow_p, PLATES, PLATE, Z_ROTOR + PLATE + BRICK, blue, prefer="y", order="col")
    return F, Rt


def bom():
    F, Rt = layout()
    out = {}
    for name, pid, *_ in F + Rt:
        out[pid] = out.get(pid, 0) + 1
    for pid in ("4519", "3647", "3650c", "3706", "3708"):
        out[pid] = out.get(pid, 0) + (2 if pid == "3708" else 1)
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


DUTY = 35.0
META = {
    "name": "shuttle_21980",
    "motor": "21980",
    "motor_part": "LEGO Powered Up / WeDo 2.0 Medium Motor 21980 (LDraw 21980.dat)",
    "hub_part": "LEGO Control+ Hub 22127 (Pybricks TechnicHub), hung on two Axle 12",
    "sensor_part": "Boost Colour & Distance Sensor 26912, the -x wall of the output cup",
    "ball_diameter_mm": [15.5, 16.5],
    "hopper_capacity_claim": 8,
    "gear_ratio": 3.0,
    "pockets_per_rev": 4,             # one pocket per 90 deg rotor stroke (only for v1 defaults; the stroke rules)
    "index": "endstop_cycle",         # G8 mock: one ball per forward-to-stop + return-to-stop cycle
    "stroke": {"fwd_s": 0.9, "dwell_s": 0.1, "ret_s": 0.9, "duty_fwd": DUTY, "duty_ret": DUTY},
    "open_loop_duty": DUTY,
    "run_duty": DUTY,
    "gears": [{"joint": "drive", "teeth": 8}, {"joint": "rotor", "teeth": 24}],
    "change_parts": {"P1": ["pocketwall_3622"], "P2": ["pocketwallP2_3002"]},
    "parts": bom(),
    "notes": "harness test for the stroke controller, the endstop_cycle G8 mock, change parts and the self-contained "
             "G7 rule; every part real LDraw; drive range 0..270 deg = the two end stops; duty 35 % (ASSUMED) keeps "
             "the start torque 0.35 x 12.39 = 4.3 N cm under the G4 peak limit 6.19",
}


def build():
    s3d.empty_scene()
    F, Rt = layout()
    objs = []
    for name, pid, kind, (w, d, h), (cx, cy, z0), col in F:
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        objs.append(ob)
    ref = objs[0]
    rx0, ry0 = F[0][4][0], F[0][4][1]          # local(ref, x - rx0, y - ry0, z) = world (x, y, z)

    def W(x, y, z):
        return s3d.local(ref, x - rx0, y - ry0, z)
    rot = []
    for name, pid, kind, (w, d, h), (cx, cy, z0), col in Rt:
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        rot.append(ob)
    with s3d.facets(32):
        crown = s3d.at(s3d.cylinder("crown_3650c", 26.4, 8.0), x=0.0, y=0.0, z=CROWN_Z0)
        vax = s3d.at(s3d.cylinder("vaxle_3706", 4.8, 48.0), x=0.0, y=0.0, z=AXLE_Z - 0.8)   # through the cover bearing
        pin = s3d.at(s3d.cylinder("pinion_3647", 9.92, 8.0), x=0.0, y=16.0, z=AXLE_Z, rx=90)     # y 8..16
        hax = s3d.at(s3d.cylinder("maxle_4519", 4.8, 24.0), x=0.0, y=28.0, z=AXLE_Z, rx=90)     # y 4..28
        hub_axles = [s3d.at(s3d.cylinder(f"hubaxle{k}_3708", 4.8, 96.0), x=-128.0, y=yc, z=BASE_T + 2 * BRICK + 5.6, ry=90)
                     for k, yc in enumerate((28.0, -20.0))]                                        # x -128..-32
    for ob, col in ((crown, "#a0a5a9"), (vax, "#05131d"), (pin, "#a0a5a9"), (hax, "#05131d")):
        s3d.material(ob, "plastic", color=col)
    for ob in hub_axles:
        s3d.material(ob, "plastic", color="#05131d")
    rotor = s3d.group("rotorg", crown, vax, *rot)
    drv = s3d.group("pinion", pin, hax)
    s3d.joint("drive", drv, W(0.0, 12.0, AXLE_Z), kind="revolute", axis="+Y", range=(0, 270))
    s3d.joint("rotor", rotor, W(0.0, 0.0, Z_ROTOR), kind="continuous", axis="+Z", follows="drive", ratio=-1.0 / 3.0)
    x0, x1, y0, y1 = TUBE
    hop = s3d.at(s3d.box("marker_hopper", x1 - x0 - 1.0, y1 - y0 - 1.0, TUBE_COURSES * BRICK),
                 x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=Z_TUBE)
    hx0, hx1, hy0, hy1 = HOLE
    outlet = s3d.at(s3d.box("marker_outlet", hx1 - hx0 - 1.0, hy1 - hy0 - 1.0, 20.0),
                    x=(hx0 + hx1) / 2, y=(hy0 + hy1) / 2, z=BASE_T)
    return s3d.assembly("shuttle_21980", *objs, *hub_axles, rotor, drv, hop, outlet)
