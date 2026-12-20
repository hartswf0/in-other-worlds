"""g0u01 - DECOUPLED WIDE-THROAT HOPPER + HORIZONTAL POCKET WHEEL with a fixed strike-off (LEONIDAS gen 0).

SIMULATION ONLY (rung R3 at best). Nothing here was built on real LEGO.

Layout (mm, Z up, origin = centre of the base underside, 1 stud = 8, plate = 3.2, brick = 9.6; studs not modelled):
  z   0.0 ..   3.2  base: stock plates tiling 18 x 18 studs (144 x 144)
  z   3.2 ..  51.2  under-deck (5 brick courses): motor 54696 with an Axle 3 + 8t (3647) on 'drive' at (-16, 0);
                    hub 45601c01; exit chute (1x3 / 1x4 bricks, inside 20 x 24 mm) under the exit hole;
                    Colour Sensor 37308 in the chute's +X wall; four 2x2 brick columns
  z  36.0 ..  44.0  gear plane: 8t (drive) meshes the 24t CLUTCH gear 76019 on the rotor axle, 2 studs apart
  z  51.2 ..  54.4  deck: stock plates, a Technic plate 2x4 with holes (3709b) where the Axle 8 passes,
                    a 24 x 24 exit hole at x 24..48, y -32..-8
  z  55.2 ..  74.4  ROTOR (custom disc D112 x 19.2, 6 through-pockets D19.2 on r = 40), 0.8 mm over the deck,
                    on an Axle 8 (3707); follows 'drive' with ratio -1/3 (motor +  ->  rotor clockwise from above)
  z  54.4 ..  73.6  collar: two courses of stock bricks around the rotor (clearance >= 0.8 mm), top 0.8 mm
                    below the rotor top (bricks cannot reach the rotor top exactly: 20.0 mm is not a plate multiple)
  z  75.2 ..  78.4  STRIKE-OFF: Plate 4x6 (3032) x 16..64, y -32..0, 0.8 mm over the rotor; its leading edge y = 0
                    is radial (it lies on the line through the rotor axis)
  z  73.6 .. 160.0  hopper walls: 9 courses of 1xN bricks, inner 128 x 128; two Slope 65 2x1x2 (60481) per corner

Where the load goes in a jam (watching style S): a ball caught between a pocket's trailing wall and the strike-off
leading edge is held by guard_plate4x6_3032 (the shear plate) against rotor_disc_custom; the torque path is
rotor -> Axle 8 -> 24t clutch gear 76019 -> 8t 3647 -> motor. In a real build the clutch gear slips at its
torque limit (ASSUMED, no value read); in the arena the gear coupling is lossless, so the motor stalls and the
controller reverses.

Lane B (a second exit, picked by turning direction) is NOT modelled: with one Plate 4x6 there is no sector that
covers a second hole for the reverse direction without exposing it in the forward direction. Lane B is R0.
"""
import math
import os

import sand3d as s3d

STUD, PLATE, BRICK = 8.0, 3.2, 9.6
HALF = 72.0                      # base / deck half-size (18 studs)
N_CELLS = 18

UNDER_COURSES = 5
DECK_Z = PLATE + UNDER_COURSES * BRICK      # 51.2
DECK_TOP = DECK_Z + PLATE                   # 54.4
ROTOR_Z0 = DECK_TOP + 0.8                   # 55.2
ROTOR_H = 2 * BRICK                         # 19.2
ROTOR_TOP = ROTOR_Z0 + ROTOR_H              # 74.4
ROTOR_D = 112.0
POCKET_D = 19.2                             # 1.13 x d_max 17.0
POCKET_R = 40.0
N_POCKETS = 6
POCKET_PHASE = 30.0                         # at rest pockets sit at 30 + 60k deg: none over the exit hole
COLLAR_CLEAR = 0.8
COLLAR_TOP = DECK_TOP + 2 * BRICK           # 73.6
GUARD_Z0 = ROTOR_TOP + 0.8                  # 75.2
WALL_COURSES = 9
WALL_Z0 = COLLAR_TOP
WALL_TOP = WALL_Z0 + WALL_COURSES * BRICK   # 160.0
INNER = 64.0                                # hopper inner half-size (128 x 128)
EXIT_HOLE = (24.0, 48.0, -32.0, -8.0)       # x0, x1, y0, y1 (24 x 24)
GEAR_Z0 = 36.0                              # gear plane 36.0 .. 44.0
DRIVE_XY = (-16.0, 0.0)                     # 8t axis, 2 studs from the rotor axis
SLOPE_LIP = 2.0                             # ASSUMED: 19.2 - 8 tan(65 deg) = 2.04 mm front lip of 60481

PLATE_MENU = [  # (w studs, l studs, LDraw id) largest first
    (8, 8, "41539"), (6, 6, "3958"), (4, 8, "3035"), (4, 6, "3032"), (2, 8, "3034"), (4, 4, "3031"),
    (2, 6, "3795"), (2, 4, "3020"), (2, 3, "3021"), (1, 8, "3460"), (2, 2, "3022"), (1, 6, "3666"),
    (1, 4, "3710"), (1, 3, "3623"), (1, 2, "3023"), (1, 1, "3024")]
BRICK_MENU = [
    (2, 8, "3007"), (2, 6, "2456"), (2, 4, "3001"), (1, 8, "3008"), (2, 3, "3002"), (1, 6, "3009"),
    (2, 2, "3003"), (1, 4, "3010"), (1, 3, "3622"), (1, 2, "3004"), (1, 1, "3005")]
WALL_BRICKS = {1: "3005", 2: "3004", 3: "3622", 4: "3010", 6: "3009", 8: "3008"}
LENGTHS = (8, 6, 4, 3, 2, 1)

GREY, DGREY, RED, YELLOW, BLUE, WHITE, BLACK = ("#a0a5a9", "#6c6e68", "#c91a09", "#f2cd37", "#0055bf",
                                                "#f4f4f4", "#05131d")


def cell_box(i, j):
    x0, y0 = -HALF + i * STUD, -HALF + j * STUD
    return x0, x0 + STUD, y0, y0 + STUD


def tile_cells(cells, menu, prefer_x=True):
    """Greedy cover of a set of 8 mm cells (i, j) by stock pieces; returns [(id, x0, x1, y0, y1, w, l)]."""
    free = set(cells)
    out = []
    for j in range(N_CELLS):
        for i in range(N_CELLS):
            if (i, j) not in free:
                continue
            placed = False
            for w, l, pid in menu:
                orients = [(l, w), (w, l)] if prefer_x else [(w, l), (l, w)]
                for nx, ny in orients:
                    need = [(i + a, j + b) for a in range(nx) for b in range(ny)]
                    if all(c in free for c in need):
                        for c in need:
                            free.discard(c)
                        x0, _, y0, _ = cell_box(i, j)
                        out.append((pid, x0, x0 + nx * STUD, y0, y0 + ny * STUD, w, l))
                        placed = True
                        break
                if placed:
                    break
    return out


def _split(n):
    out = []
    while n > 0:
        for L in LENGTHS:
            if L <= n:
                out.append(L)
                n -= L
                break
    return out


def boxes():
    """Fixed box-shaped LEGO parts as data: (name, (w, d, h), (cx, cy, z0), colour)."""
    P = []
    all_cells = [(i, j) for i in range(N_CELLS) for j in range(N_CELLS)]
    # base plates
    for k, (pid, x0, x1, y0, y1, w, l) in enumerate(tile_cells(all_cells, PLATE_MENU)):
        P.append((f"base{k}_plate{w}x{l}_{pid}", (x1 - x0, y1 - y0, PLATE), ((x0 + x1) / 2, (y0 + y1) / 2, 0.0), DGREY))
    # under-deck columns: 2x2 bricks at the four corners
    for k, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        for c in range(UNDER_COURSES):
            P.append((f"col{k}c{c}_brick2x2_3003", (16, 16, BRICK), (64.0 * sx, 64.0 * sy, PLATE + c * BRICK), GREY))
    # motor: SPIKE / Technic Medium Angular Motor 45603 (LDraw 54696, 24 x 32 x 71.6). The output axle is 11.6 mm
    # from one end of the 71.6 length (LDraw 54696: axle hole at z = 0 of a -29..150 LDU span); long side along -Y.
    mx, my = DRIVE_XY
    P.append(("motor_body_54696", (24.0, 71.6, 32.0), (mx, my + (11.6 - 60.0) / 2, PLATE), WHITE))
    # hub: SPIKE Prime hub 45601c01 (LDraw 56 x 32 x 88), lying flat under the deck, clear of the gears
    P.append(("hub_45601c01", (88.0, 56.0, 32.0), (-4.0, 44.0, PLATE), YELLOW))
    # exit chute under the hole: inside x 26..46 (20 mm, single file), y -32..-8
    for c in range(UNDER_COURSES):
        z = PLATE + c * BRICK
        P.append((f"chuteW{c}_brick1x3_3622", (8, 24, BRICK), (22.0, -20.0, z), YELLOW))
        if c >= 3:   # +X wall above the colour sensor
            P.append((f"chuteE{c}_brick1x3_3622", (8, 24, BRICK), (50.0, -20.0, z), YELLOW))
        P.append((f"chuteN{c}_brick1x4_3010", (32, 8, BRICK), (36.0, -4.0, z), YELLOW))
        if c >= 2:   # -Y end open for the two lowest courses: the cup mouth where the ball is taken out
            P.append((f"chuteS{c}_brick1x4_3010", (32, 8, BRICK), (36.0, -36.0, z), YELLOW))
    # Colour Sensor 37308 (LDraw 24 x 23.2 x 23.6) forming the lower +X chute wall, face at x = 46 looking -X
    P.append(("exit_colour_sensor_37308", (23.2, 24.0, 23.6), (46.0 + 11.6, -20.0, PLATE), WHITE))
    # deck: stock plates minus the exit hole, with a Technic plate 2x4 with holes (3709b) at the rotor axle
    hx0, hx1, hy0, hy1 = EXIT_HOLE
    techplate = {(i, j) for i in range(7, 11) for j in range(8, 10)}          # x -16..16, y -8..8
    deck_cells = []
    for (i, j) in all_cells:
        x0, x1, y0, y1 = cell_box(i, j)
        if hx0 <= x0 and x1 <= hx1 and hy0 <= y0 and y1 <= hy1:
            continue
        if (i, j) in techplate:
            continue
        deck_cells.append((i, j))
    P.append(("deck_axleplate2x4_3709b", (32.0, 16.0, PLATE), (0.0, 0.0, DECK_Z), GREY))
    for k, (pid, x0, x1, y0, y1, w, l) in enumerate(tile_cells(deck_cells, PLATE_MENU, prefer_x=False)):
        P.append((f"deck{k}_plate{w}x{l}_{pid}", (x1 - x0, y1 - y0, PLATE), ((x0 + x1) / 2, (y0 + y1) / 2, DECK_Z), GREY))
    # collar: two brick courses on the deck around the rotor, cells whose nearest point is >= r + 0.8
    rc = ROTOR_D / 2 + COLLAR_CLEAR
    collar_cells = []
    for (i, j) in all_cells:
        x0, x1, y0, y1 = cell_box(i, j)
        nx = 0.0 if x0 <= 0 <= x1 else min(abs(x0), abs(x1))
        ny = 0.0 if y0 <= 0 <= y1 else min(abs(y0), abs(y1))
        if math.hypot(nx, ny) >= rc - 1e-9:
            collar_cells.append((i, j))
    for c in range(2):
        for k, (pid, x0, x1, y0, y1, w, l) in enumerate(tile_cells(collar_cells, BRICK_MENU, prefer_x=(c == 0))):
            P.append((f"collar{c}_{k}_brick{w}x{l}_{pid}", (x1 - x0, y1 - y0, BRICK),
                      ((x0 + x1) / 2, (y0 + y1) / 2, DECK_TOP + c * BRICK), GREY))
    # hopper walls: 9 courses, running bond, inner 128 x 128, outer 144 x 144

    def run(x0, x1, y0, y1, z, tag):
        along_x = (x1 - x0) >= (y1 - y0)
        n = round(((x1 - x0) if along_x else (y1 - y0)) / STUD)
        s = 0
        for q, L in enumerate(_split(n)):
            pid = WALL_BRICKS[L]
            if along_x:
                P.append((f"{tag}{q}_brick1x{L}_{pid}", (L * STUD, STUD, BRICK), (x0 + (s + L / 2) * STUD, (y0 + y1) / 2, z), RED))
            else:
                P.append((f"{tag}{q}_brick1x{L}_{pid}", (STUD, L * STUD, BRICK), ((x0 + x1) / 2, y0 + (s + L / 2) * STUD, z), RED))
            s += L

    for c in range(WALL_COURSES):
        z = WALL_Z0 + c * BRICK
        if c % 2 == 0:
            run(-72, 72, 64, 72, z, f"wN{c}"); run(-72, 72, -72, -64, z, f"wS{c}")
            run(64, 72, -64, 64, z, f"wE{c}"); run(-72, -64, -64, 64, z, f"wW{c}")
        else:
            run(-64, 64, 64, 72, z, f"wN{c}"); run(-64, 64, -72, -64, z, f"wS{c}")
            run(64, 72, -72, 72, z, f"wE{c}"); run(-72, -64, -72, 72, z, f"wW{c}")
    # strike-off: Plate 4x6 (3032), 6 studs along X (x 16..64), 4 along Y (y -32..0); leading edge y = 0 radial
    P.append(("strikeoff_guard_plate4x6_3032", (48.0, 32.0, PLATE), (40.0, -16.0, GUARD_Z0), YELLOW))
    return P


def slope_points(sx, sy, along):
    """Slope 65 2x1x2 (60481) as a convex prism in a hopper corner (sx, sy = +-1). along='x': footprint |x| 48..64,
    |y| 56..64, tall back at |x| 56..64, face descending toward the centre along X. along='y': |x| 56..64,
    |y| 40..56, back at |y| 48..56."""
    z0, z1 = COLLAR_TOP, COLLAR_TOP + 2 * BRICK
    prof = [(0.0, z0), (16.0, z0), (16.0, z0 + SLOPE_LIP), (8.0, z1), (0.0, z1)]   # u from the back (outer) end
    pts = []
    if along == "x":
        for u, z in prof:
            for wy in (56.0, 64.0):
                pts.append((sx * (64.0 - u), sy * wy, z))
    else:
        for u, z in prof:
            for wx in (56.0, 64.0):
                pts.append((sx * wx, sy * (56.0 - u), z))
    return pts


def bom():
    out = {}
    for name, *_ in boxes():
        pid = name.rsplit("_", 1)[-1]
        out[pid] = out.get(pid, 0) + 1
    out["60481"] = 8
    for pid in ("3707", "76019", "3647", "4519"):
        out[pid] = out.get(pid, 0) + 1
    out["rotor_disc_custom"] = 1
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


WHY_ONE = (
    "Each of the 6 pockets (D19.2, 1.13 x d_max 17.0) is a through-hole in a 19.2 mm disc riding 0.8 mm over a "
    "solid deck: one ball of 15.0-17.0 mm fits, two cannot sit side by side (needs >= 30 mm) and a second ball "
    "stacked on the first sticks up above the disc top (pocket depth 20.0 mm < 2 x 15.0 mm). The fixed Plate 4x6 "
    "strike-off, 0.8 mm above the disc, wipes everything above the disc top at its radial leading edge before "
    "the pocket reaches the exit hole; the hole (x 24..48, y -32..-8) starts 8 mm past that edge, so a ball can "
    "only drop once its pocket is covered (pocket fully under the plate from -13.9 to -34 deg). Pockets are "
    "60 deg apart and the closed loop brakes on the first sensor edge, so the next pocket is >= 45 deg away.")

META = {
    "name": "g0u01_wide_throat_pocket_wheel",
    "ball_diameter_mm": [15.5, 16.5],          # arena default; with +-3 % per seed the balls are 15.0-17.0 mm
    "hopper_capacity_claim": 200,
    "gear_ratio": 3.0,                          # 8t on the motor -> 24t clutch gear on the rotor
    "motor_part": "LEGO Technic/SPIKE Medium Angular Motor 45603 (LDraw 54696); torque = arena motor.json "
                  "(Pybricks model, CITED derived); real value ASSUMED",
    "pockets_per_rev": N_POCKETS,
    "open_loop_deg": 360.0 * 3.0 / N_POCKETS,   # 180 motor deg = 60 rotor deg per ball
    "run_speed_dps": 360.0,                     # motor deg/s -> rotor 120 deg/s, one pocket per 0.5 s
    "drive_direction": 1,
    "hub": "SPIKE Prime hub 45601c01 running Pybricks (control.py)",
    "sensor": "Colour Sensor 37308 (SPIKE 45605) in the exit chute wall = marker_outlet",
    "control_program": "control.py",
    "custom_parts": {"rotor_disc_custom": "D112 x 19.2 pocket disc with 6 through-holes D19.2 on r = 40; no LEGO "
                     "part has 6 ball-sized through-pockets on one disc (a real build could laser-cut it or "
                     "approximate it with a Technic turntable and plates; not checked)"},
    "lanes": {"A": "exit hole x 24..48, y -32..-8 (modelled)", "B": "not modelled (R0)"},
    "parts": bom(),
    "why_one_ball": WHY_ONE,
    "notes": "SIMULATION ONLY (R3 max). Studs not modelled. Collar = 2 brick courses (top 0.8 below the rotor top). "
             "Slope 65 profile (2.0 mm lip) ASSUMED. Strike-off and collar supports not modelled (float on the "
             "lattice like the reference guard). Clutch gear slip torque not modelled (arena gears are lossless).",
}

_ctrl = os.path.join(os.path.dirname(os.path.abspath(__file__)), "control.py")
PYBRICKS = open(_ctrl).read() if os.path.exists(_ctrl) else ""


def build():
    s3d.empty_scene()
    fixed = []
    for name, (w, d, h), (cx, cy, z0), col in boxes():
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        fixed.append(ob)
    k = 0
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        for along in ("x", "y"):
            sl = s3d.hull(f"corner{k}_slope65_2x1x2_60481", slope_points(sx, sy, along))
            s3d.material(sl, "plastic", color=RED)
            fixed.append(sl)
            k += 1
    ref = fixed[0]
    _, _, (rx, ry, rz), _ = boxes()[0]         # where the reference base plate was placed

    def L(x, y, z):  # world point -> frame bound to the base plate
        return s3d.local(ref, x - rx, y - ry, z - rz)

    with s3d.facets(48):
        disc = s3d.at(s3d.cylinder("rotor_disc_custom", ROTOR_D, ROTOR_H), z=ROTOR_Z0)
        pts = [(POCKET_R * math.cos(math.radians(POCKET_PHASE + 60 * i)),
                POCKET_R * math.sin(math.radians(POCKET_PHASE + 60 * i))) for i in range(N_POCKETS)]
        s3d.hole(disc, POCKET_D, on=pts)
        axle8 = s3d.at(s3d.cylinder("rotor_axle8_3707", 4.8, 64.0), z=ROTOR_TOP - 64.0)
        axle3 = s3d.at(s3d.cylinder("drive_axle3_4519", 4.8, 24.0), x=DRIVE_XY[0], y=DRIVE_XY[1], z=GEAR_Z0 + 8.0 - 24.0)
    s3d.material(disc, "plastic", color=BLUE)
    s3d.material([axle8, axle3], "plastic", color=BLACK)
    # gears: modules chosen so the tip diameters equal the LDraw boxes (8t 9.944 mm, 24t clutch 25.36 mm)
    g24 = s3d.at(s3d.gear("rotor_clutchgear24_76019", 24, 25.3604 / 26.0, 8.0), z=GEAR_Z0)
    g8 = s3d.at(s3d.gear("drive_gear8_3647", 8, 9.944 / 10.0, 8.0), x=DRIVE_XY[0], y=DRIVE_XY[1], z=GEAR_Z0)
    s3d.material(g24, "plastic", color=DGREY)
    s3d.material(g8, "plastic", color=GREY)

    motor_out = s3d.group("motor_out", axle3, g8)
    rotor = s3d.group("rotor", disc, axle8, g24)
    s3d.joint("drive", motor_out, L(DRIVE_XY[0], DRIVE_XY[1], GEAR_Z0), kind="continuous", axis="+Z")
    s3d.joint("rotor_turn", rotor, L(0.0, 0.0, DECK_TOP), kind="continuous", axis="+Z",
              follows="drive", ratio=-1.0 / 3.0)

    hop = s3d.at(s3d.box("marker_hopper", 124, 124, 158.0 - 94.0), z=94.0)
    outlet = s3d.at(s3d.box("marker_outlet", 18, 22, 20.0), x=36.0, y=-20.0, z=14.0)
    return s3d.assembly("g0u01", *fixed, motor_out, rotor, hop, outlet)
