"""g0u07 - TWO-LANE GRAVITY COLUMNS OVER A ROCKING PHASED DRUM GATE (LEONIDAS breeder, generation 0).

Species: multi-lane gravity columns with a per-lane gate. Two payload columns (lane A gumballs, lane B
prize balls, both 16 mm) stand side by side along X over ONE horizontal drum. Each lane's gate is its own
pocket in the drum plus its own fixed half-tube shroud. The emotion picks the lane by the drum's swing
direction (Pybricks rocking, see control.py). The arena only turns the drum continuously; then the lanes
alternate A (drum 110 deg) and B (drum 250 deg).

Frame: millimetres, Z up, base underside z = 0, stud grid on x, y = 0 (1 stud = 8, plate 3.2, brick 9.6).
Studs are not modelled (bodies only). Drum axis along X at ZC = 124.8 (39 plates).

Drum angle psi: measured from the top (+Z) toward +Y. Motor 'drive' turns +; the drum follows at -1/3
about +X, which carries the top of the drum toward +Y, i.e. psi increases.
  * lane A pocket at x = -48, lane B pocket at x = +48, both at psi = 0 (top) at rest, under the columns.
  * column window (bulk on the drum): |psi| < 47 deg (48 mm exposed across, strike-off edges at y = +-24).
  * shroud A (x -96..0): closed except the column window and the exit window psi 110..200 (+Y side).
  * shroud B (x 0..96):  closed except the column window and the exit window psi -110..-47 (-Y side).
  So continuous rotation: A's pocket drops its ball at psi 110 (drum 110), B's at psi -110 (= drum 250).
  Rocking (control.py): A = swing to psi +110 and back, B's pocket stays in its closed shroud; B = swing to
  psi -110 and back, A's pocket stays in its closed shroud.
Exit: each lane's ball drops through its own 19.2 mm drop chute (shroud outer face to a chute wall) onto
one shared 30-degree cone that funnels both lanes to a 20.8 mm hole over the sensor cup (Colour Sensor
37308). marker_outlet = the cup volume under that hole.
"""
import math

import sand3d as s3d

STUD, PLATE, BRICK = 8.0, 3.2, 9.6
D_NOM, D_MAX = 16.0, 17.0

ZC = 124.8                      # drum axis height (39 plates)
DRUM_D, DRUM_L = 64.0, 176.0    # custom drum, x -88..88
R_DRUM = DRUM_D / 2
CLEAR = 0.8                     # running clearance drum <-> shroud
R_IN = R_DRUM + CLEAR           # 32.8 shroud bore radius
R_OUT = R_IN + 4.0              # 36.8 shroud outer radius
DECK = ZC + 22.4                # 147.2 (46 plates): shroud top / slope bricks' bottom; bore meets it at |y| = 23.96
POCKET_D, POCKET_DEPTH = 19.2, 19.2   # 1.13 d_max
POCKET_X = 48.0                 # lane A at -48, lane B at +48
PSI_A_OPEN, PSI_A_END = 110.0, 200.0
PSI_B_OPEN, PSI_B_END = -110.0, -40.0
WIN_W = 24.0                    # exit window width along X (pocket 19.2 + 2 x 2.4)
COURSES = 12
SLOPE_H = 2 * BRICK             # 60481 is 2 bricks tall
WALL_Z0 = DECK
WALL_TOP = WALL_Z0 + COURSES * BRICK      # 262.4
HOP_Z0 = DECK + SLOPE_H                   # 166.4 top of the funnel slopes
FUN_Z0, FUN_APEX, FUN_TOP = 32.0, 44.8, 86.4   # shared cone funnel box (custom)
HOLE_D = 20.8                   # single-file exit hole (1.3 d nominal, 1.22 d_max)
CONE_DEG = 30.0                 # cone wall from horizontal
MOTOR_Z = ZC - 16.0             # 8t + 24t: centre distance (8+24)/16 studs = 16 mm
GEAR_X = 104.0

BRICKS = {1: {1: "3005", 2: "3004", 3: "3622", 4: "3010", 6: "3009", 8: "3008"},
          2: {1: "3004", 2: "3003", 3: "3002", 4: "3001", 6: "2456", 8: "3007"}}
LENGTHS = (8, 6, 4, 3, 2, 1)


def _split(n):
    out = []
    while n > 0:
        for L in LENGTHS:
            if L <= n:
                out.append(L)
                n -= L
                break
    return out


def _tile(P, x0, x1, y0, y1, z, colour, tag):
    """1-stud-wide (or 2) brick runs filling the rectangle, along its long side."""
    nx, ny = round((x1 - x0) / STUD), round((y1 - y0) / STUD)
    along_x = nx >= ny
    width = ny if along_x else nx
    pos = 0
    while pos < width:
        w = 1                                    # walls: 1xN bricks only
        s = 0
        for L in _split(nx if along_x else ny):
            pid = BRICKS[w][L]
            if along_x:
                c = (x0 + (s + L / 2) * STUD, y0 + (pos + w / 2) * STUD)
                dims = (L * STUD, w * STUD, BRICK)
            else:
                c = (x0 + (pos + w / 2) * STUD, y0 + (s + L / 2) * STUD)
                dims = (w * STUD, L * STUD, BRICK)
            P.append((f"{tag}_brick{w}x{L}_{pid}", dims, (c[0], c[1], z), colour))
            s += L
        pos += w


def layout():
    """Fixed LEGO boxes: (name, (w, d, h), (cx, cy, z0), colour)."""
    P = []
    dgrey, grey, red, blue, yellow, white = "#6c6e68", "#a0a5a9", "#c91a09", "#0055bf", "#f2cd37", "#f4f4f4"
    # base: 4 x 3 Plate 8x8 (41539), x -96..160, y -96..96
    for i, cx in enumerate((-64, 0, 64, 128)):
        for j, cy in enumerate((-64, 0, 64)):
            P.append((f"base{i}{j}_plate8x8_41539", (64, 64, PLATE), (cx, cy, 0.0), dgrey))
    # funnel pillars: 2x2 bricks (3003), 3 courses, under the funnel box corners
    for k, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        for c in range(3):
            P.append((f"pil{k}c{c}_brick2x2_3003", (16, 16, BRICK), (88 * sx, 80 * sy, PLATE + c * BRICK), grey))
    # sensor cup walls: Brick 1x4 (3010), 3 courses (z 3.2..32)
    for c in range(3):
        z = PLATE + c * BRICK
        P.append((f"cupN{c}_brick1x4_3010", (32, 8, BRICK), (0.0, 20.0, z), yellow))
        P.append((f"cupS{c}_brick1x4_3010", (32, 8, BRICK), (0.0, -20.0, z), yellow))
        P.append((f"cupW{c}_brick1x4_3010", (8, 32, BRICK), (-20.0, 0.0, z), yellow))
    # column corner posts: Brick 2x2 (3003) from the funnel top (86.4) to the deck (147.2) = 6 bricks + 1 plate
    for k, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        for c in range(6):
            P.append((f"post{k}c{c}_brick2x2_3003", (16, 16, BRICK), (88 * sx, 48 * sy, FUN_TOP + c * BRICK), grey))
        P.append((f"post{k}cap_plate2x2_3022", (16, 16, PLATE), (88 * sx, 48 * sy, FUN_TOP + 6 * BRICK), grey))
    # drop-chute walls (19.2 mm from the shroud's outer face at its equator, 36.8 -> 56):
    # lane A on +Y at x -64..-32, lane B on -Y at x 32..64; 4 courses from the funnel top.
    for c in range(4):
        z = FUN_TOP + c * BRICK
        P.append((f"chuteA{c}_brick1x4_3010", (32, 8, BRICK), (-48.0, 60.0, z), white))
        P.append((f"chuteB{c}_brick1x4_3010", (32, 8, BRICK), (48.0, -60.0, z), white))
        for sx in (-1, 1):   # side cheeks, Brick 1x2 along Y, between the shroud and the chute wall
            P.append((f"chuteA{c}s{sx:+d}_brick1x2_3004", (8, 16, BRICK), (-48.0 + 16.0 * sx, 48.0, z), white))
            P.append((f"chuteB{c}s{sx:+d}_brick1x2_3004", (8, 16, BRICK), (48.0 + 16.0 * sx, -48.0, z), white))
    # column walls: 12 courses of 1xN bricks, running bond. Outer x -96..96, y -48..48.
    for c in range(COURSES):
        z = WALL_Z0 + c * BRICK
        col = red if c % 2 == 0 else "#d67923"
        if c % 2 == 0:
            _tile(P, -96, 96, 40, 48, z, col, f"wN{c}")
            _tile(P, -96, 96, -48, -40, z, col, f"wS{c}")
            _tile(P, 88, 96, -40, 40, z, col, f"wE{c}")
            _tile(P, -96, -88, -40, 40, z, col, f"wW{c}")
        else:
            _tile(P, -88, 88, 40, 48, z, col, f"wN{c}")
            _tile(P, -88, 88, -48, -40, z, col, f"wS{c}")
            _tile(P, 88, 96, -48, 48, z, col, f"wE{c}")
            _tile(P, -96, -88, -48, 48, z, col, f"wW{c}")
        if c >= 2:   # middle wall (two 1xN rows, x -8..8) above the drum + saddle
            _tile(P, -8, 0, -40, 40, z, col, f"wMa{c}")
            _tile(P, 0, 8, -40, 40, z, col, f"wMb{c}")
    # Colour Sensor 37308 looking -X into the cup (LDraw bbox 60 x 58 x 59 LDU = 24 x 23.2 x 23.6 mm)
    P.append(("sensor_colour_37308", (23.6, 24.0, 23.2), (28.0, 0.0, PLATE), white))
    # SPIKE Medium Angular Motor 45603 = LDraw 54696 (24 x 32 x 71.6): 32 along the output axis (X),
    # output 11.6 mm from the top end (LDraw axle hole at z = 0 of -29..150 LDU). Body only.
    P.append(("motor_spike_medium_54696", (32.0, 24.0, 71.6), (128.0, 0.0, MOTOR_Z - 60.0), "#e8e8e8"))
    return P


def _slope(name, x, side):
    """Slope Brick 65 2x1x2 (60481) on the deck, sloping down toward the drum (side = +1: +Y wall)."""
    prof = [(24.0, 0.0), (40.0, 0.0), (40.0, SLOPE_H), (32.0, SLOPE_H), (24.0, 2.0)]
    pts = []
    for (u, v) in prof:
        for dx in (-4.0, 4.0):
            pts.append((x + dx, side * u, DECK + v))
    return s3d.hull(name, pts)


def _xcyl(name, d, x0, x1, y=0.0, z=ZC):
    return s3d.at(s3d.cylinder(name, d, x1 - x0), ry=90, x=x0, y=y, z=z)


def _sector(name, x0, x1, a0, a1, R=70.0):
    """Convex pie slice about the drum axis between drum angles a0..a1 (deg, psi from +Z toward +Y)."""
    n = max(2, int(abs(a1 - a0) // 10) + 1)
    pts = [(x0, 0.0, ZC), (x1, 0.0, ZC)]
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        for x in (x0, x1):
            pts.append((x, R * math.sin(a), ZC + R * math.cos(a)))
    return s3d.hull(name, pts)


def _shroud(name, x0, x1, bore0, bore1, a0, a1, wx, axle_hole=False):
    sh = _xcyl(name, 2 * R_OUT, x0, x1)
    bore = _xcyl(name + "_bore", 2 * R_IN, bore0, bore1)
    top = s3d.at(s3d.box(name + "_top", (x1 - x0) + 2, 2 * R_OUT + 2, 40), x=(x0 + x1) / 2, z=DECK)
    win = _sector(name + "_win", wx - WIN_W / 2, wx + WIN_W / 2, a0, a1)
    tools = [bore, top, win]
    if axle_hole:
        tools.append(_xcyl(name + "_axh", 5.6, x0 - 1, x1 + 1))
    return s3d.cut(sh, *tools)


def build():
    s3d.empty_scene()
    fixed = []
    for name, (w, d, h), (cx, cy, z0), col in layout():
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        fixed.append(ob)
    ref = [o for o in fixed if o.name.startswith("base10_")][0]   # Plate 8x8 centred on the origin
    with s3d.facets(64):
        # funnel slopes: Slope Brick 65 2x1x2 (60481), 22 per side along the whole column row x -88..88
        for i in range(22):
            x = -84.0 + 8.0 * i
            for side, tag in ((1, "N"), (-1, "S")):
                ob = _slope(f"slope{tag}{i:02d}_60481", x, side)
                s3d.material(ob, "plastic", color="#237841")
                fixed.append(ob)
        # lane shrouds (custom half-tubes with 0.8 mm clearance; the column window cut flat at DECK)
        shA = _shroud("shroudA_custom", -96.0, 0.0, -88.0, 0.5, PSI_A_OPEN, PSI_A_END, -POCKET_X)
        shB = _shroud("shroudB_custom", 0.0, 96.0, -0.5, 88.0, PSI_B_OPEN, PSI_B_END, POCKET_X, axle_hole=True)
        s3d.material(shA, "plastic", color="#f2cd37")
        s3d.material(shB, "plastic", color="#0a8fd6")
        # lane divider saddle under the middle wall (custom): stops 15 mm balls crossing lanes over the drum
        sad = s3d.at(s3d.box("saddle_custom", 16.0, 48.0, HOP_Z0 - DECK), z=DECK)
        sad = s3d.cut(sad, _xcyl("sad_bore", 2 * R_IN, -10, 10))
        s3d.material(sad, "plastic", color="#a0a5a9")
        # shared cone funnel over the sensor cup (custom): 30 deg walls, 20.8 mm hole
        fun = s3d.at(s3d.box("funnel_custom", 192.0, 176.0, FUN_TOP - FUN_Z0), z=FUN_Z0)
        h = 60.0
        d2 = HOLE_D + 2 * h / math.tan(math.radians(CONE_DEG))
        cone = s3d.at(s3d.cone("fun_cone", HOLE_D, h, d2=d2), z=FUN_APEX)
        hole = s3d.at(s3d.cylinder("fun_hole", HOLE_D, FUN_APEX - FUN_Z0 + 2), z=FUN_Z0 - 1)
        fun = s3d.cut(fun, cone, hole)
        s3d.material(fun, "plastic", color="#f4f4f4")
        fixed += [shA, shB, sad, fun]

        # drum (custom) with one pocket per lane, at the top at rest
        drum = _xcyl("drum_custom", DRUM_D, -DRUM_L / 2, DRUM_L / 2)
        pk = [s3d.at(s3d.cylinder(f"pocket{i}", POCKET_D, POCKET_DEPTH + 5), x=sx * POCKET_X,
                     z=ZC + R_DRUM - POCKET_DEPTH) for i, sx in enumerate((-1, 1))]
        drum = s3d.cut(drum, *pk)
        s3d.material(drum, "plastic", color="#c91a09")
        axle12 = _xcyl("axle12_3708", 4.8, 24.0, 120.0)               # Technic Axle 12 (96 mm)
        g24 = s3d.at(s3d.gear("gear24_3648b", 24, 1.0, 7.7), ry=90, x=GEAR_X - 3.85, z=ZC)
        s3d.material(axle12, "plastic", color="#05131d")
        s3d.material(g24, "plastic", color="#a0a5a9")
        drum_grp = s3d.group("drum", drum, axle12, g24)

        # motor output: 8t (3647) on an Axle 3 (4519) = joint 'drive'
        g8 = s3d.at(s3d.gear("gear8_3647", 8, 1.0, 8.0), ry=90, x=GEAR_X - 4.0, z=MOTOR_Z)
        axle3 = _xcyl("axle3_4519", 4.8, GEAR_X - 4.0, GEAR_X + 20.0, z=MOTOR_Z)
        s3d.material(g8, "plastic", color="#a0a5a9")
        s3d.material(axle3, "plastic", color="#05131d")
        drive_grp = s3d.group("motor_out", g8, axle3)

    s3d.joint("drive", drive_grp, s3d.local(ref, GEAR_X, 0.0, MOTOR_Z), kind="continuous", axis="+X")
    s3d.joint("drum_turn", drum_grp, s3d.local(ref, 0.0, 0.0, ZC), kind="continuous", axis="+X",
              follows="drive", ratio=-1.0 / 3.0)

    hop = s3d.at(s3d.box("marker_hopper", 176.0, 80.0, WALL_TOP - HOP_Z0), z=HOP_Z0)
    outlet = s3d.at(s3d.box("marker_outlet", 24.0, 24.0, FUN_Z0 - 2.0 - PLATE), z=PLATE)
    return s3d.assembly("g0u07_two_lane_drum", *fixed, drum_grp, drive_grp, hop, outlet)


def bom():
    out = {}
    for name, dims, pos, col in layout():
        pid = name.rsplit("_", 1)[-1]
        out[pid] = out.get(pid, 0) + 1
    out["60481"] = 44
    out.update({"3708": 1, "3648b": 1, "3647": 1, "4519": 1})
    rows = [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]
    rows += [{"custom": n, "count": 1, "why": w} for n, w in (
        ("drum_custom", "D64 x 176 drum with two D19.2 x 19.2 pockets; no LEGO part has a pocketed cylinder this size"),
        ("shroudA_custom", "lane A half-tube shroud, bore 65.6 (0.8 clearance), exit window psi 110..200"),
        ("shroudB_custom", "lane B half-tube shroud, exit window psi -110..-47, axle hole"),
        ("saddle_custom", "lane divider under the middle wall, bored to the drum (0.8 clearance)"),
        ("funnel_custom", "shared 30 deg cone that joins both drop chutes at one 20.8 mm hole over the sensor cup"),
    )]
    return rows


BALL_VOL = math.pi / 6 * D_NOM ** 3          # 2144.7 mm3
_lane_gross = 80 * 80 * (WALL_TOP - DECK)      # 737 280 mm3 per column, deck to rim
_slope_vol = (16 * SLOPE_H - 0.5 * 8 * (SLOPE_H - 2.0)) * 8   # 1907 mm3 per 60481 (modelled body)
_lane_net = _lane_gross - 20 * _slope_vol     # 699 136 mm3
_box = 176 * 80 * (WALL_TOP - HOP_Z0)          # marker_hopper volume 1 351 680 mm3

META = {
    "name": "g0u07 two-lane gravity columns over a rocking phased drum gate",
    "ball_diameter_mm": [15.5, 16.5],      # arena default; with its +-3 % factor 15.0..17.0; designed to d_max 17
    "hopper_capacity_claim": 300,
    "gear_ratio": 3.0,                      # 8t on the motor -> 24t on the drum
    "motor_part": "LEGO SPIKE/Technic Medium Angular Motor 45603 (LDraw 54696, 24 x 32 x 71.6 mm); torque per arena motor.json, real value ASSUMED",
    "pockets_per_rev": 2,
    "run_speed_dps": 360.0,
    "open_loop_deg": 540.0,                 # 180 drum degrees per command: A at 110, B at 250, A at 470 ...
    "drive_direction": 1,
    "parts": bom(),
    "notes": (
        "Ball count (S): per lane column 80x80 inside x 115.2 (12 courses) = %.0f cm3 gross, %.0f cm3 net of 20 "
        "slope bricks; both lanes %.0f cm3 (P said ~1450). Balls per lane at packing 0.58 (ASSUMED) = %.0f; both "
        "= %.0f (derived). Arena volume estimate from marker_hopper (176x80x96 = %.0f cm3, includes the 16 mm middle "
        "wall) = %.0f balls; the fill test pours 1.25x that + 10, capped at 260, so the fill test can show at most 260. "
        "Target 150; reference ref_wheel held 138 (README). Claim 300 (below the 378 derived, for wall effects). "
        "Balls per drum turn: 2 (one per lane pocket); per command 1. "
        "Continuous rotation (arena): A pocket opens at drum 110 deg, B at 250 deg; rocking lane selection "
        "(control.py: A swings to +110 and back, B to -110 and back) is R0, not tested by the arena. "
        "Custom parts: drum, two shrouds, saddle, funnel (see parts). Studs not modelled. Drum keyed to the axle "
        "is ASSUMED (no axle bore modelled). Motor body is a box with the LDraw 54696 envelope; output position "
        "from the LDraw axle hole. B's window is met from below in continuous rotation: the ball must roll out "
        "within ~20 drum degrees (psi -110..-90) or it rides back into the column (a zero, not a double)."
        % (_lane_gross / 1e3, _lane_net / 1e3, 2 * _lane_net / 1e3, _lane_net * 0.58 / BALL_VOL,
           2 * _lane_net * 0.58 / BALL_VOL, _box / 1e3, _box * 0.58 / BALL_VOL)),
}
