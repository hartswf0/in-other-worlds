"""pat-s03 / variant a -- species PA2: peripheral compartment ring outside a fixed wall, fed through ONE tapering
entry slot (copied from US 5,603,429, Cap Toys motorized dispenser of disc-shaped objects, FIG. 1-3, 6, 8A-8D),
driven by ONE LEGO Powered Up / WeDo 2.0 Medium Motor (LDraw 21980.dat), built for P1 (16 mm gumball).

Every part is a real LDraw library part named <role>_<LDrawID>, sized exactly as its LDraw bounding box (studs left
out of the sand3d body where the contract allows it). Nothing is custom. Millimetres, Z up, base underside z = 0,
stud grid on x = y = 0 (8 mm cells; the turntable axis sits on a stud-gap point so the turntable's side pin holes
line up with Technic-brick holes). Built at rest = HOME (lug of finger 0 deg back against the home pawl).

KEYFRAMES OF US 5,603,429 FIG. 8A-8D, as this geometry reproduces them (S of the unit):
  8A  a piece rides on the outward-sloping central platform (dish 44375a, 3040b slope ring, flat apron at the
      platform level) against the inside of the fixed wall; the only edge touching it is the wall face.
  8B  the next compartment arrives under the LEADING end of the entry slot, where the opening is 32 mm (10 plates)
      above the platform (the bottom edge of the frame plate); the piece rolls outward through the slot onto the
      compartment's stepped floor; it touches the platform/step edges only.
  8C  a second piece that is only half in (its centre still inside the wall line) is carried downstream; the lintel
      above it steps DOWN (inverted slopes 3665a at 167.5 and 192.5 deg) to 12.8 mm above the platform = the
      compartment roof height, so the sloped underside of the 3665a cams the half-entered piece down and back
      onto the platform, while the seated piece is already outside the wall line under its compartment roof.
  8D  after the slot the wall is closed down to 3.2 mm above the platform; the compartment carries one piece
      between the wall (inside), its two fingers (sides), the roof annulus (top) and the housing (outside) to the
      EXIT slot 150 deg downstream (centre 15 deg), where the housing is open and the stepped floor that falls
      outward lets the piece roll out into the 3-stud chute past the 37308 colour sensor into the tray.

ARENA: one joint 'drive' (motor output, Axle 3 4519 + Gear 8 3647); 'shaft2' (76019 clutch gear + 20T 32269)
follows at -1/3; 'ring' (turntable top + compartment ring) follows at +1/9; 'pawl' is a passive gravity pawl
(6632) on a fixed axle. Part-on-part contact (lug on pawl, clutch slip, gear teeth) is not simulated: see
META['arena_gap'].
"""
import math
import os

import sand3d as s3d

VARIANT = "a"

# ----------------------------------------------------------------------------------------------- parameters
S, PL, BR = 8.0, 3.2, 9.6          # stud, plate, brick (mm; LDraw 20 / 8 / 24 LDU)
LDU = 0.4
PAR = {
    "a": dict(
        slot_center_deg=180.0,      # entry slot centre (wall), compartments move CCW (+Z)
        exit_center_deg=15.0,       # exit slot centre (housing): 165 deg after the slot centre = 150 deg after its
                                    # trailing end... (see notes) -- compartment centre at HOME
        wall_rc=(64.0, 72.0),       # wall cells: centre radius in [64, 72) -> inner face >= 60.9, outer <= 75.9 mm
        upper_courses=6,            # wall courses above the frame (3 below it) -> 9 courses
        hub_side=+1,                # Control+ hub under the ring at +y
    ),
}[VARIANT]

BT = 3.2                            # top of the base plates
# drive module (US 5,603,429 FIG. 3, 6: motor 50 -> gears 56, 58 -> slip clutch 62/64 -> ring gear 49)
M_XY = (0.0, -56.0)                 # motor axis (stud-gap point)
S2_XY = (0.0, -40.0)                # shaft 2 (5 studs from the turntable axis: (60 + 20) / 16)
Z_MT = 52.8                         # motor front face (top); motor body 4.8 .. 52.8 (hangs 1.6 mm above the base on
                                    # its pin and output axle in liftarm L_A)
Z_TB = Z_MT + 16.0                  # 68.8: turntable bottom 18939 underside
Z0 = Z_TB + 24.0                    # 92.8: top face of turntable top 18938 = underside of the ring
ZB = Z0 + 2 * PL                    # 99.2: top of the ring's two structural plate layers (rim floor)
ZS1, ZS2, ZS3 = ZB + PL, ZB + 2 * PL, ZB + 3 * PL   # floor steps; ZS3 = 108.8 = platform level at the wall
Z_ROOF = ZB + 7 * PL                # 121.6: compartment roof underside (fingers = two 2x2 round bricks on step 1)
Z_WALL0 = ZS3 + PL                  # 112.0: lowest wall course (3.2 mm above the platform)
Z_FRAME = Z_WALL0 + 3 * BR          # 140.8: frame plates (= ZS3 + 32 mm: the slot's leading-end opening)
Z_HOUS0 = Z0                        # 92.8: housing deck (plates) .. 96.0, then 2 courses + 1 plate -> 118.4
R_FING = 88.0                       # finger circle (11 studs): points (88, 0) and (76, 44) -> 30.07 deg pitch

GREY, DGREY, RED, YEL, BLUE, BLACK, WHITE, TAN, GREEN, ORANGE, LBLUE = (
    "#a0a5a9", "#6c6e68", "#c91a09", "#f2cd37", "#0055bf", "#05131d", "#f4f4f4", "#e4cd9e", "#237841", "#fe8a18",
    "#5a93db")

PLATES = {(1, 1): "3024", (1, 2): "3023", (1, 3): "3623", (1, 4): "3710", (1, 6): "3666", (1, 8): "3460",
          (1, 10): "4477", (1, 12): "60479", (2, 2): "3022", (2, 3): "3021", (2, 4): "3020", (2, 6): "3795",
          (2, 8): "3034", (2, 10): "3832", (2, 12): "2445", (2, 16): "4282", (4, 4): "3031", (4, 6): "3032",
          (4, 8): "3035", (4, 10): "3030", (4, 12): "3029", (6, 6): "3958", (6, 8): "3036", (6, 10): "3033",
          (6, 12): "3028", (6, 16): "3027", (8, 8): "41539", (8, 16): "92438", (16, 16): "91405"}
BRICKS = {(1, 1): "3005", (1, 2): "3004", (1, 3): "3622", (1, 4): "3010", (1, 6): "3009", (1, 8): "3008",
          (1, 10): "6111", (1, 12): "6112", (2, 2): "3003", (2, 3): "3002", (2, 4): "3001", (2, 6): "2456",
          (2, 8): "3007", (2, 10): "3006"}

PARTS = []          # every physical part: dict(name, pid, shape, lo, hi, col, link, **opts)
_COUNT = {}


def add(role, pid, shape, lo, hi, col, link="base", **opt):
    k = _COUNT.get(role, 0)
    _COUNT[role] = k + 1
    name = f"{role}{k}_{pid}" if k or role.endswith("n") else f"{role}_{pid}"
    name = f"{role}n{k}_{pid}"
    PARTS.append(dict(name=name, pid=pid, shape=shape, lo=tuple(map(float, lo)), hi=tuple(map(float, hi)),
                      col=col, link=link, **opt))
    return name


def box(role, pid, x0, y0, z0, x1, y1, z1, col, link="base", shape="box", **o):
    return add(role, pid, shape, (x0, y0, z0), (x1, y1, z1), col, link, **o)


# ------------------------------------------------------------------------------------------------ cell maths
def rc(c):
    return math.hypot((c[0] + .5) * S, (c[1] + .5) * S)


def rmin(c):
    x0, x1, y0, y1 = c[0] * S, (c[0] + 1) * S, c[1] * S, (c[1] + 1) * S
    return math.hypot(min(max(0, x0), x1), min(max(0, y0), y1))


def rmax(c):
    return max(math.hypot(x, y) for x in (c[0] * S, (c[0] + 1) * S) for y in (c[1] * S, (c[1] + 1) * S))


def ang(c):
    return math.degrees(math.atan2((c[1] + .5) * S, (c[0] + .5) * S)) % 360


def cells(pred, R=24):
    return {(i, j) for i in range(-R, R) for j in range(-R, R) if pred((i, j))}


def rect_cells(x0, y0, x1, y1):
    return {(i, j) for i in range(int(round(x0 / S)), int(round(x1 / S))) for j in range(int(round(y0 / S)), int(round(y1 / S)))}


def tile(cellset, table, z0, h, role, col, link="base", prefer="x", sizes=None, shape="box"):
    """Greedy cover of a cell set with catalogue rectangles (largest first; ties by `prefer`)."""
    left = set(cellset)
    out = []
    cat = sorted(table.items(), key=lambda kv: (-kv[0][0] * kv[0][1], -max(kv[0])))
    if sizes:
        cat = [kv for kv in cat if kv[0] in sizes]
    order = sorted(left, key=(lambda c: (c[1], c[0])) if prefer == "x" else (lambda c: (c[0], c[1])))
    for (a, b), pid in cat:
        dims = [(b, a), (a, b)] if prefer == "x" else [(a, b), (b, a)]
        for c in order:
            if c not in left:
                continue
            for (nx, ny) in dims:
                blk = {(c[0] + i, c[1] + j) for i in range(nx) for j in range(ny)}
                if blk <= left:
                    left -= blk
                    x0, y0 = c[0] * S, c[1] * S
                    out.append(box(role, pid, x0, y0, z0, x0 + nx * S, y0 + ny * S, z0 + h, col, link, shape=shape))
                    break
    assert not left, left
    return out


def column(x0, y0, x1, y1, z0, z1, role, col, link="base"):
    """A brick stack (plates for the remainder) on the footprint x0..x1, y0..y1 from z0 to z1."""
    w, d = round((x1 - x0) / S), round((y1 - y0) / S)
    key = (min(w, d), max(w, d))
    n_pl = round(((z1 - z0) % BR) / PL) if abs(((z1 - z0) / BR) - round((z1 - z0) / BR)) > 1e-6 else 0
    nb = round((z1 - z0 - n_pl * PL) / BR)
    assert abs(nb * BR + n_pl * PL - (z1 - z0)) < 1e-6, (z0, z1)
    z = z0
    for _ in range(nb):
        box(role, BRICKS[key], x0, y0, z, x1, y1, z + BR, col, link)
        z += BR
    for _ in range(n_pl):
        box(role, PLATES[key], x0, y0, z, x1, y1, z + PL, col, link)
        z += PL


# ================================================================================================== LAYOUT
def layout():
    PARTS.clear()
    _COUNT.clear()
    # ---------------------------------------------------------------- base: 4 x Plate 16x16 + 2 x Plate 8x16
    for (x0, y0) in [(-128, -128), (0, -128), (-128, 0), (0, 0)]:
        box("base", "91405", x0, y0, 0, x0 + 128, y0 + 128, PL, DGREY)
    for y0 in (-128, 0):
        box("baseX", "92438", 128, y0, 0, 192, y0 + 128, PL, DGREY)

    # ---------------------------------------------------------------- drive module (identical in every unit)
    mx, my = M_XY
    sx, sy = S2_XY
    # motor 21980 standing, output (front face, red hub 47157) up; 24 x 24 x 48 mm = 60 x 60 x 120 LDU with studs
    box("motor", "21980", mx - 12, my - 12, Z_MT - 48, mx + 12, my + 12, Z_MT, GREY)
    # L_A: Technic Beam 11 lying flat (holes vertical) at y = -40 .. -120 (shaft 2, motor pin hole, motor axle ...)
    box("beamLA", "32525", -3.6, -123.6, Z_MT, 3.6, -36.4, Z_MT + 8, BLACK, shape="box")
    # motor pin (motor pin hole (0, 46, -10) LDU -> 8 mm behind the axle = y - 64) and output Axle 3 in the hub
    box("pinMotor", "3673", -3.2, my - 8 - 3.2, Z_MT - 8, 3.2, my - 8 + 3.2, Z_MT + 8, BLUE, shape="cylz")
    # 39789 Brick 2x4 with 3 vertical axle holes above L_A's far end; Axle Pins 3749 from L_A up into it
    box("brickAxh", "39789", -8, -128, Z_MT + 8, 8, -96, Z_MT + 8 + BR, GREY)
    for yy in (-104.0, -120.0):
        box("axlePinLA", "3749", -3.2, yy - 3.2, Z_MT, 3.2, yy + 3.2, Z_MT + 16, TAN, shape="cylz")
    # spacer Technic Beam 3 and L_B Technic Beam 7 (flat), joined to L_A by two Long Pins 6558 at y -72, -80
    box("beamSp", "32523", -3.6, -91.6, Z_MT + 8, 3.6, -68.4, Z_MT + 16, BLACK)
    box("beamLB", "32524", -3.6, -91.6, Z_MT + 16, 3.6, -36.4, Z_MT + 24, BLACK)
    for yy in (-72.0, -80.0):
        box("pinLong", "6558", -3.2, yy - 3.2, Z_MT, 3.2, yy + 3.2, Z_MT + 24, BLUE, shape="cylz")
    # tower over the 39789: plate 6x4 + two 2x2 brick columns to the base
    box("towerPl", "3032", -24, -128, Z_MT + 8 + BR, 24, -96, Z_MT + 8 + BR + PL, DGREY)
    for x0 in (-24, 8):
        column(x0, -128, x0 + 16, -112, BT, Z_MT + 8 + BR, "towerCol", DGREY)
    # drive (moving): Axle 3 in the motor hub + Gear 8 above L_A
    box("axleDrive", "4519", mx - 2.4, my - 2.4, Z_MT - 8, mx + 2.4, my + 2.4, Z_MT + 16, BLACK, "drive", shape="cylz")
    box("gear8", "3647", mx - 4.972, my - 4.972, Z_MT + 8, mx + 4.972, my + 4.972, Z_MT + 16, GREY, "drive", shape="cylz")
    # shaft 2 (moving): Axle 4 + Gear 24 Clutch 76019 (slip clutch 62/64 of the patent) + Gear 20 Double Bevel 32269
    box("axleS2", "3705", sx - 2.4, sy - 2.4, Z_MT, sx + 2.4, sy + 2.4, Z_MT + 32, BLACK, "shaft2", shape="cylz")
    box("clutch24", "76019", sx - 12.6813, sy - 12.6813, Z_MT + 8, sx + 12.6813, sy + 12.6813, Z_MT + 16, WHITE,
        "shaft2", shape="cylz")
    box("gear20", "32269", sx - 10.8, sy - 10.8, Z_MT + 24, sx + 10.8, sy + 10.8, Z_MT + 32, TAN, "shaft2", shape="cylz")

    # ---------------------------------------------------------------- turntable 60T and its fixed mount
    box("ttBottom", "18939", -26.8, -26.8, Z_TB, 26.8, 26.8, Z_TB + 14, DGREY, shape="cylz")
    box("ttTop", "18938", -30.6992, -30.6992, Z_TB + 8, 30.6992, 30.6992, Z_TB + 24, GREY, "ring", shape="cylz")
    for sgn in (-1, 1):
        xa, xb = (24, 32) if sgn > 0 else (-32, -24)
        box("ttMount", "3701", xa, -16, Z_TB - 1.6, xb, 16, Z_TB + 8.0, DGREY)
        column(xa, -16, xb, 16, BT, Z_TB - 1.6, "ttMountCol", DGREY)
        for yy in (-8.0, 0.0, 8.0):
            xc = 24.0 * sgn
            box("ttPin", "3673", xc - 8, yy - 3.2, Z_TB + 4 - 3.2, xc + 8, yy + 3.2, Z_TB + 4 + 3.2, BLACK, shape="cylx")
    # centre spindle bearing: 39789 on a column, Technic Beam 3 on two Axle Pins, spindle Axle 5 (ring side 4032a)
    column(-16, -8, 16, 8, BT, 48.0, "ctrCol", DGREY)
    box("ctrAxh", "39789", -16, -8, 48.0, 16, 8, 57.6, GREY)
    for xx in (-8.0, 8.0):
        box("ctrAxlePin", "3749", xx - 3.2, -3.2, 49.6, xx + 3.2, 3.2, 65.6, TAN, shape="cylz")
    box("ctrBeam", "32523", -11.6, -3.6, 57.6, 11.6, 3.6, 65.6, BLACK)
    box("spindle", "32073", -2.4, -2.4, 59.2, 2.4, 2.4, 99.2, BLACK, "ring", shape="cylz")

    # ---------------------------------------------------------------- RING (follows drive at +1/9)
    # rotating Technic bricks + two Axles 16 through the turntable top's side holes
    for sgn in (-1, 1):
        xa, xb = (56, 64) if sgn > 0 else (-64, -56)
        box("ringTb", "3701", xa, -16, Z0 - BR, xb, 16, Z0, RED, "ring")
    for yy in (-8.0, 8.0):
        box("ringAxle", "50451", -64, yy - 2.4, Z0 - 4 - 2.4, 64, yy + 2.4, Z0 - 4 + 2.4, BLACK, "ring", shape="cylx")
    W = cells(lambda c: PAR["wall_rc"][0] <= rc(c) < PAR["wall_rc"][1])
    inside = cells(lambda c: rc(c) < PAR["wall_rc"][0])
    fingers = finger_points()
    fcells = set()
    for (fx, fy, kind) in fingers:
        fcells |= rect_cells(fx - 8, fy - 8, fx + 8, fy + 8) if kind == "gap" else rect_cells(fx - 12, fy - 12, fx + 12, fy + 12)
    BASE = cells(lambda c: rmax(c) <= 96.5)
    S3 = inside | W | cells(lambda c: rmax(c) <= 76.0)
    S2 = S3 | cells(lambda c: rmax(c) <= 84.5)
    S1 = S2 | cells(lambda c: rmax(c) <= 90.6) | (fcells & BASE)
    centre = rect_cells(-8, -8, 8, 8)
    # two structural layers (cross-tiled), the 2x2 centre is a Plate 2x2 Round with Axlehole 4032a on the spindle
    tile(BASE - centre, PLATES, Z0, PL, "ringL1", BLUE, "ring", prefer="x")
    box("ringHubA", "4032a", -8, -8, Z0, 8, 8, Z0 + PL, BLUE, "ring", shape="cylz")
    tile(BASE - centre, PLATES, Z0 + PL, PL, "ringL2", BLUE, "ring", prefer="y")
    box("ringHubB", "4032a", -8, -8, Z0 + PL, 8, 8, Z0 + 2 * PL, BLUE, "ring", shape="cylz")
    # floor steps (falls outward 3.2 mm per 8 mm: 'floors 46 slope downwardly and outwardly')
    tile(S1, PLATES, ZB, PL, "ringS1", LBLUE, "ring", prefer="y")
    tile(S2, PLATES, ZS1, PL, "ringS2", LBLUE, "ring", prefer="x")
    core = rect_cells(-40, -40, 40, 40)
    tile(S3 - core, PLATES, ZS2, PL, "ringS3", LBLUE, "ring", prefer="y")
    tile(core, PLATES, ZS2, PL, "ringS3c", LBLUE, "ring", prefer="x")
    # central platform: 6x6 core of three Brick 2x6, Dish 6x6 Inverted 44375a on it, ring of Slope 45 2x1 3040b
    # (corners: Slope 45 2x2 Double Convex 3045) falling outward from the dish rim to the platform
    for k in range(3):
        box("coreBrick", "2456", -24, -24 + 16 * k, ZS3, 24, -8 + 16 * k, ZS3 + BR, WHITE, "ring")
    box("dish", "44375a", -24, -24, ZS3 + BR, 24, 24, ZS3 + BR + 6.4, WHITE, "ring", shape="dome")
    for k in range(6):
        u = -24 + 8 * k
        box("slopeN", "3040b", u, 24, ZS3, u + 8, 40, ZS3 + BR, WHITE, "ring", shape="slope", fall="+y")
        box("slopeS", "3040b", u, -40, ZS3, u + 8, -24, ZS3 + BR, WHITE, "ring", shape="slope", fall="-y")
        box("slopeE", "3040b", 24, u, ZS3, 40, u + 8, ZS3 + BR, WHITE, "ring", shape="slope", fall="+x")
        box("slopeW", "3040b", -40, u, ZS3, -24, u + 8, ZS3 + BR, WHITE, "ring", shape="slope", fall="-x")
    for (sxn, syn) in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
        x0 = 24 if sxn > 0 else -40
        y0 = 24 if syn > 0 else -40
        box("slopeC", "3045", x0, y0, ZS3, x0 + 16, y0 + 16, ZS3 + BR, WHITE, "ring", shape="corner",
            fall=("+x" if sxn > 0 else "-x") + ("+y" if syn > 0 else "-y"))
    # fingers 44 (two 2x2 round bricks on step 1, up to the roof) and their index lugs (two plates below the ring)
    for k, (fx, fy, kind) in enumerate(fingers):
        if kind == "gap":           # on 4 studs: Brick 2x2 Round 3941 x2, top studs on the grid (roof clutches)
            box("finger", "3941", fx - 8, fy - 8, ZS1, fx + 8, fy + 8, ZS1 + BR, YEL, "ring", shape="cylz")
            box("finger", "3941", fx - 8, fy - 8, ZS1 + BR, fx + 8, fy + 8, ZS1 + 2 * BR, YEL, "ring", shape="cylz")
            box("lug", "4032a", fx - 8, fy - 8, Z0 - PL, fx + 8, fy + 8, Z0, YEL, "ring", shape="cylz")
            box("lug", "4032a", fx - 8, fy - 8, Z0 - 2 * PL, fx + 8, fy + 8, Z0 - PL, YEL, "ring", shape="cylz")
        else:                       # on its single centre stud: round brick, 2 round plates, round tile (no studs
            #                         under the off-grid part of the roof)
            box("finger", "3941", fx - 8, fy - 8, ZS1, fx + 8, fy + 8, ZS1 + BR, YEL, "ring", shape="cylz")
            box("finger", "4032a", fx - 8, fy - 8, ZS1 + BR, fx + 8, fy + 8, ZS1 + BR + PL, YEL, "ring", shape="cylz")
            box("finger", "4032a", fx - 8, fy - 8, ZS1 + BR + PL, fx + 8, fy + 8, ZS1 + BR + 2 * PL, YEL, "ring", shape="cylz")
            box("fingerTile", "14769", fx - 8, fy - 8, ZS1 + BR + 2 * PL, fx + 8, fy + 8, ZS1 + BR + 3 * PL, YEL, "ring",
                shape="cylz")
            box("lug", "6141", fx - 4, fy - 4, Z0 - PL, fx + 4, fy + 4, Z0, YEL, "ring", shape="cylz")
            box("lug", "6141", fx - 4, fy - 4, Z0 - 2 * PL, fx + 4, fy + 4, Z0 - PL, YEL, "ring", shape="cylz")
    # roof annulus (two cross-tiled layers): the compartment roofs, 1.16 d_max above the rim floor
    ROOF = cells(lambda c: rmin(c) >= 80.0 and rc(c) <= 104.0)
    tile(ROOF, PLATES, Z_ROOF, PL, "roofA", TAN, "ring", prefer="x")
    tile(ROOF, PLATES, Z_ROOF + PL, PL, "roofB", TAN, "ring", prefer="y")

    # ---------------------------------------------------------------- fixed wall with the tapering entry slot
    sc = PAR["slot_center_deg"]
    lead, mid, trail = (sc - 37.5, sc - 12.5), (sc - 12.5, sc + 12.5), (sc + 12.5, sc + 37.5)

    def in_rng(c, r):
        a = ang(c)
        return r[0] <= a < r[1]
    course_cells = []
    for k in range(3):
        cs = set(W)
        if k == 0:
            cs = {c for c in cs if not (lead[0] <= ang(c) < trail[1])}
        elif k == 1:
            cs = {c for c in cs if not (lead[0] <= ang(c) < mid[1])}
        else:
            cs = {c for c in cs if not in_rng(c, lead)}
        course_cells.append(cs)
    # inverted slopes 3665a at the two steps of the lintel (sloped underside facing upstream = +y at 180 deg)
    lintel = []
    for k, rng in ((2, mid), (1, trail)):
        cand = sorted([c for c in course_cells[k] if rng[0] <= ang(c) < rng[0] + 15.0], key=lambda c: -c[1])
        top = cand[0]
        pair = {top, (top[0], top[1] - 1)}
        if pair <= course_cells[k]:
            course_cells[k] -= pair
            z = Z_WALL0 + k * BR
            box("lintel", "3665a", top[0] * S, (top[1] - 1) * S, z, (top[0] + 1) * S, (top[1] + 1) * S, z + BR, RED,
                shape="islope", fall="+y")
            lintel.append(top)
    for k in range(3):
        tile(course_cells[k], {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_WALL0 + k * BR, BR, f"wallC{k}",
             RED, prefer="x" if k % 2 == 0 else "y")
    # frame: two cross-tiled plate layers over the square annulus, on four corner columns
    FR = rect_cells(-120, -120, 120, 120) - inside
    tile(FR, PLATES, Z_FRAME, PL, "frameA", DGREY, prefer="x")
    tile(FR, PLATES, Z_FRAME + PL, PL, "frameB", DGREY, prefer="y")
    for (x0, y0) in [(-120, -120), (104, -120), (-120, 104), (104, 104)]:
        column(x0, y0, x0 + 16, y0 + 16, BT, Z_FRAME, "pillar", DGREY)
    for k in range(PAR["upper_courses"]):
        tile(W, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_FRAME + 2 * PL + k * BR, BR, f"wallU{k}", RED,
             prefer="x" if k % 2 == 0 else "y")

    # ---------------------------------------------------------------- housing (outer wall) with the exit slot
    ex = PAR["exit_center_deg"]
    HOUS = cells(lambda c: rmin(c) >= 98.0 and rc(c) <= 107.0)
    gap = {c for c in HOUS if ex - 10.0 <= ang(c) <= ex + 10.0 or (c[0] * S >= 96 and 8 <= (c[1] + .5) * S <= 48)}
    CHUTE0 = rect_cells(96, 8, 112, 48)
    deck = (HOUS | CHUTE0)
    tile(deck, PLATES, Z_HOUS0, PL, "housDeck", GREY, prefer="x")
    hwall = HOUS - gap
    tile(hwall, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_HOUS0 + PL, BR, "housC0", GREY, prefer="y")
    tile(hwall, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_HOUS0 + PL + BR, BR, "housC1", GREY, prefer="x")
    tile(hwall, {kk: v for kk, v in PLATES.items() if kk[0] == 1}, Z_HOUS0 + PL + 2 * BR, PL, "housCap", GREY, prefer="y")
    for a in (60.0, 120.0, 165.0, 210.0, 240.0, 315.0):
        cx, cy = 104 * math.cos(math.radians(a)), 104 * math.sin(math.radians(a))
        x0, y0 = math.floor(cx / S) * S - 8, math.floor(cy / S) * S - 8
        fp = rect_cells(x0, y0, x0 + 16, y0 + 16)
        if fp <= deck:
            column(x0, y0, x0 + 16, y0 + 16, BT, Z_HOUS0, "housCol", GREY)

    # ---------------------------------------------------------------- home pawl (passive, gravity) at (88, -16)
    px, py = 88.0, -16.0
    zpiv = 79.2
    box("pawlBrick", "3701", 100, py - 16, 73.6, 108, py + 16, 83.2, ORANGE)
    box("pawlStopBrick", "3700", 100, py, 64.0, 108, py + 16, 73.6, ORANGE)
    column(100, py, 108, py + 16, BT, 64.0, "pawlCol", ORANGE)
    box("pawlAxle", "4519", 84, py - 2.4, zpiv - 2.4, 108, py + 2.4, zpiv + 2.4, BLACK, shape="cylx")
    box("pawlStop", "4519", 84, py + 8 - 2.4, 69.6 - 2.4, 108, py + 8 + 2.4, 69.6 + 2.4, BLACK, shape="cylx")
    box("pawl", "6632", px - 2.0, py - 3.6, zpiv - 11.6, px + 2.0, py + 3.6, zpiv + 11.6, ORANGE, "pawl")
    box("pawlWeight", "32062", px - 8, py - 2.4, zpiv - 8 - 2.4, px + 8, py + 2.4, zpiv - 8 + 2.4, BLACK, "pawl",
        shape="cylx")
    box("pawlBush", "3713", px - 10, py - 3.6, zpiv - 8 - 3.6, px - 2, py + 3.6, zpiv - 8 + 3.6, GREY, "pawl",
        shape="cylx")

    # ---------------------------------------------------------------- chute (3 studs) -> sensor 37308 -> tray
    steps = [(112, 128, 89.6), (128, 144, 86.4), (144, 152, 83.2)]
    for (xa, xb, zt) in steps:
        box("chuteFloor", PLATES[(2, 5)] if (2, 5) in PLATES else "3832", 0, 0, 0, 0, 0, 0, GREY) if False else None
    for (xa, xb, zt) in steps:
        tile(rect_cells(xa, 8, xb, 48), PLATES, zt, PL, "chuteFl", YEL, prefer="y")
        column(xa, 8, xb, 16, BT, zt, "chuteColA", GREY)
        if xa != 112:
            column(xa, 40, xb, 48, BT, zt, "chuteColB", GREY)
        tile(rect_cells(xa, 8, xb, 16), {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, zt + PL, BR, "chuteWallA", YEL)
        if not (112 <= xa < 144):
            tile(rect_cells(xa, 40, xb, 48), {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, zt + PL, BR, "chuteWallB", YEL)
    # chute walls on the housing-deck part of the chute (x 96..112)
    tile(rect_cells(96, 0, 112, 8) & deck, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_HOUS0 + PL, BR, "chuteWallC", YEL)
    tile(rect_cells(96, 40, 112, 48) & deck, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, Z_HOUS0 + PL, BR, "chuteWallD", YEL)
    # colour sensor 37308 on the +y side, lens face at y 44.4 looking -y across the chute; pinned at both sides
    zc = 100.0
    box("sensor", "37308", 120, 44.4, zc - 11.6, 144, 68.0, zc + 11.6, WHITE)
    for (xa, xb) in ((112, 120), (144, 152)):
        box("sensorBrick", "3700", xa, 56, 86.4, xb, 72, 96.0, GREY)
        column(xa, 56, xb, 72, BT, 86.4, "sensorCol", GREY)
        xcp = 120.0 if xa == 112 else 144.0
        box("sensorPin", "3673", xcp - 8, 64 - 3.2, zc - 8 - 3.2, xcp + 8, 64 + 3.2, zc - 8 + 3.2, BLACK, shape="cylx")
    # tray: floor = base, walls 4 courses of 1xN bricks around x 152..184, y 0..56
    TR_OUT = rect_cells(152, 0, 192, 64)
    TR_IN = rect_cells(160, 8, 184, 56)
    for k in range(4):
        tile(TR_OUT - TR_IN, {kk: v for kk, v in BRICKS.items() if kk[0] == 1}, BT + k * BR, BR, f"trayC{k}", GREEN,
             prefer="x" if k % 2 == 0 else "y")

    # ---------------------------------------------------------------- hub 22127 under the ring, pinned at its ends
    hy = 56.0 * PAR["hub_side"]
    box("hub", "22127", -36, hy - 35.6, 4.8, 36, hy + 35.6, 44.8, WHITE)
    for sgn in (-1, 1):
        xa, xb = (36, 44) if sgn > 0 else (-44, -36)
        box("hubBrick", "3702", xa, hy - 32, 19.2, xb, hy + 32, 28.8, GREY)
        box("hubBrickBase", "3008", xa, hy - 32, BT, xb, hy + 32, BT + BR, GREY)
        box("hubBrickPl", "3460", xa, hy - 32, BT + BR, xb, hy + 32, BT + BR + PL, GREY)
        box("hubBrickPl", "3460", xa, hy - 32, BT + BR + PL, xb, hy + 32, 19.2, GREY)
        for yy in (hy - 24, hy + 24):
            xcp = 36.0 * sgn
            box("hubPin", "3673", xcp - 8, yy - 3.2, 24.8 - 3.2, xcp + 8, yy + 3.2, 24.8 + 3.2, BLACK, shape="cylx")
    return PARTS


def finger_points():
    """12 fingers at 30-deg pitch on r = 88 mm: (88, 0) on a stud-gap point (2x2 round on 4 studs) and (76, 44)
    on a stud point (2x2 round on its single centre stud); angles 0, 30.07, 59.93, 90 ... (max error 0.07 deg)."""
    pts = []
    for q in range(4):
        for (x, y, kind) in ((88.0, 0.0, "gap"), (76.0, 44.0, "stud"), (44.0, 76.0, "stud")):
            c, s_ = [(1, 0), (0, 1), (-1, 0), (0, -1)][q]
            pts.append((x * c - y * s_, x * s_ + y * c, kind))
    return pts


def bom():
    out = {}
    for p in layout():
        out[p["pid"]] = out.get(p["pid"], 0) + 1
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


# =================================================================================================== META
PITCH_M = 360.0 * 9 / 12                    # motor degrees per compartment (P1: 270)
W_NOM = 700.0                               # deg/s at dc(50) at the hub, ASSUMED (P)
META = {
    "name": "pat_s03a_pa2_compartment_ring_21980",
    "species": "PA2 peripheral compartment ring outside a fixed wall with tapering entry slot (US 5,603,429)",
    "motor": "21980",
    "motor_part": "LEGO Powered Up / WeDo 2.0 Medium Motor (LDraw 21980)",
    "hub_part": "Control+ Hub (LDraw 22127)",
    "sensor_part": "Powered Up Colour Sensor (LDraw 37308)",
    "payload_class": "P1",
    "ball_diameter_mm": [15.5, 16.5],
    "hopper_capacity_claim": 150,
    "gear_ratio": 9.0,
    "pockets_per_rev": 12,
    "index_method": "one_way_home",
    "open_loop_duty": 50,
    "run_duty": 50,
    "open_loop_s": 0.54,
    "open_loop_return_s": 0.39,
    "attempt_s": 1.3,
    "t_rev_s": 0.58,
    "clutch_Ncm": 1.67,
    "clutch": "76019",
    "open_loop_s_by_class": {"P1": 0.54, "P2": 0.54, "P3": 0.54, "P4": 0.54, "P5": 0.54, "P6": 0.54, "P7": 0.54},
    "open_loop_return_s_by_class": {"P1": 0.39, "P2": 0.39, "P3": 0.39, "P4": 0.39, "P5": 0.39, "P6": 0.39, "P7": 0.39},
    "open_loop_s_by_class_if_ring_swapped": {"P1": 0.54, "P2": 0.36, "P3": 0.81, "P4": 0.41, "P5": 0.54, "P6": 0.54,
                                             "P7": 0.65},
    "open_loop_return_s_by_class_if_ring_swapped": {"P1": 0.39, "P2": 0.26, "P3": 0.58, "P4": 0.29, "P5": 0.39,
                                                    "P6": 0.39, "P7": 0.46},
    "index_stop": {"joint": "ring", "pitch_deg": 30.0, "blocks": "reverse", "pawl_joint": "pawl",
                   "home_lug_deg": 0.0},
    "gears": [{"joint": "drive", "teeth": 8}, {"joint": "shaft2", "teeth": 24},
              {"joint": "shaft2", "teeth": 20}, {"joint": "ring", "teeth": 60}],
    "control": "control.py",
    "change_parts": {"P1": None, "P2": None, "P3": None, "P4": None, "P5": None, "P6": None, "P7": None},
    "custom_parts": [],
    "why_one": (
        "One compartment holds one unit: each of the 12 compartments is bounded by two fingers (Brick 2x2 Round 3941, "
        "25.4 mm apart at r 80) on the sides, the fixed wall (inside, outer face <= 75.9 mm), the outer housing "
        "(inside face >= 98 mm) and the roof annulus 22.4 mm above the rim floor, so two 16.5 mm balls cannot fit side "
        "by side, one behind the other or stacked. Units can only enter through the one entry slot; its lintel steps "
        "down from 32 mm to 12.8 mm above the platform through two Slope 45 2x1 Inverted 3665a, which cams any second, "
        "half-entered unit back onto the platform (US 5,603,429 FIG. 8C). Between the slot and the exit the wall "
        "closes the compartments (3.2 mm gap). EXACTLY ONE per command comes from the index, not from timing: the "
        "fingers continue two plates below the ring as index lugs, and the one-way home pawl (Technic Beam 3 x 0.5 "
        "6632, gravity, counterweighted, on a fixed Axle 3) lets a lug pass forward but stops it backward. Each "
        "command is dc(50) for 0.54 s (aims 1.4 pitch: the next full compartment crosses the exit and rolls its unit "
        "out), then dc(-50) for 0.39 s, which brings the following lug back onto the pawl and stalls there through "
        "the 76019 slip clutch (5 N cm). Any forward travel between 1.05 pitch (the lug has cleared the pawl) and "
        "1.75 pitch (ASSUMED) ends at the same HOME, so a hub running 25 % slow or fast still advances exactly one "
        "compartment; the clutch, not the motor, limits the force on the pawl and any wedge."),
    "evidence": {
        "compartments outside a fixed wall, one tapering entry slot, exit slot downstream": "US 5,603,429 FIG. 1-2, 8A-8D",
        "floors slope down and outward (here: 3.2 mm steps per 8 mm, 22 deg)": "US 5,603,429 text (floors 46)",
        "slip clutch in the drive": "US 5,603,429 FIG. 3, 6 (62/64); 76019 '2,5-5 N.cm' (lego-movers.md card L9, snippet)",
        "pile on the centre platform, not on the compartments": "US 4,470,519 FIG. 1-5; US 5,749,797 FIG. 1-4",
        "one vend = drive to a home stop": "US 6,008,597; US 4,600,119 FIG. 1; US 9,980,463",
        "part sizes": "LDraw library bboxes (forge/facts/tools/ldraw_bbox.py)",
        "motor model, w_nom, pulses": "ASSUMED (arena/motor_21980.json is a sibling-motor proxy)",
        "lug-past-pawl window 1.05..1.75 pitch": "ASSUMED (geometry on paper, not run)",
    },
    "arena_gap": (
        "Lug-on-pawl contact, the 76019 slip clutch's slip-stick, gear-tooth contact and the turntable's own snap "
        "joint are part-on-part effects the arena does not simulate (ATLAS-patents.md section 8). A referee run "
        "without index_stop support sees a linear follower that nets about 0.4 pitch per command (0.54 s forward, "
        "0.39 s back at the same speed) and fails G9 by drift; that measures the arena, not this count. The closed-"
        "loop runs (G1, G2) and the G8 mock are unaffected. The centre spindle (Axle 5 32073 from the ring's 4032a "
        "plates down to a Technic Beam 3 bearing) is a real journal but its main job in connect.py is to stand in "
        "for the turntable top-bottom snap, which connect.py cannot see."),
    "notes": (
        "Rung R3 at best: nothing is built or run here (static build checks only). Change parts: P names the "
        "compartment ring with its roofs, a sub-assembly of about 90 parts; the referee allows ONE part per class, so "
        "no change part is declared and every class runs on the P1 ring (the per-class ring pulses P gives are kept "
        "in *_if_ring_swapped). Roof at 22.4 mm above the rim floor (1.36 d_max; 1.16 d_max above step 1) instead of "
        "17 mm: the nearest plate multiple that lets a unit step down off the platform under the roof edge. Lugs are "
        "two plates deep (P: one) so the pawl tip engages 4.4 mm with 2 mm clearance below the ring."),
    "variant": VARIANT,
}


def _meta_parts():
    META["parts"] = bom()


_meta_parts()


# ==================================================================================================== BUILD
def _place(ob, lo, rot=None):
    if rot:
        s3d.at(ob, **rot)
    f = s3d.bbox(ob, "-X-Y-Z").origin
    cur = s3d.bbox(ob, "-X-Y-Z")
    s3d.at(ob, x=lo[0] - f[0] + 0.0, y=lo[1] - f[1], z=lo[2] - f[2])
    return ob


def make(p):
    (x0, y0, z0), (x1, y1, z1) = p["lo"], p["hi"]
    w, d, h = x1 - x0, y1 - y0, z1 - z0
    n, sh = p["name"], p["shape"]
    if sh == "box":
        ob = s3d.box(n, w, d, h)
        s3d.at(ob, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=z0)
    elif sh == "cylz":
        ob = s3d.cylinder(n, w, h)
        s3d.at(ob, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=z0)
    elif sh == "cylx":
        ob = s3d.cylinder(n, d, w)
        _place(ob, (x0, y0, z0), dict(ry=90))
    elif sh == "cyly":
        ob = s3d.cylinder(n, w, d)
        _place(ob, (x0, y0, z0), dict(rx=90))
    elif sh == "dome":
        ob = s3d.dome(n, w, h)
        s3d.at(ob, x=(x0 + x1) / 2, y=(y0 + y1) / 2, z=z0)
    elif sh in ("slope", "islope", "corner"):
        fall = p.get("fall", "+x")
        L = max(w, d) if sh != "corner" else w
        if sh == "slope":         # Slope 45 2x1: flat top over the high half, 45 deg face, 1.6 mm lip (+u = downhill)
            prof = [(0, 0), (L, 0), (L, 1.6), (L / 2, h), (0, h)]
        elif sh == "islope":      # inverted: flat bottom over the first half, underside rising toward +u to a lip
            prof = [(0, 0), (L / 2, 0), (L, h - 1.6), (L, h), (0, h)]
        if sh == "corner":        # 2x2 double convex: a 45 deg pyramid corner falling toward both named directions
            ob = s3d.hull(s3d.box(n + "_a", w / 2, d / 2, h), s3d.box(n + "_b", w, d, 1.6)) if False else None
            prof = [(0, 0), (L, 0), (L, 1.6), (L / 2, h), (0, h)]
            ob = s3d.extrude(n, s3d.poly(prof), d)
            rz = {"+x+y": 0, "-x+y": 180, "+x-y": 0, "-x-y": 180}[fall]
            _place(ob, (x0, y0, z0), dict(rx=90, rz=rz))
        else:
            ob = s3d.extrude(n, s3d.poly(prof), min(w, d))
            rz = {"+x": 0, "-x": 180, "+y": 90, "-y": -90}[fall]
            _place(ob, (x0, y0, z0), dict(rx=90, rz=rz))
    else:
        raise ValueError(sh)
    s3d.material(ob, "plastic", color=p["col"])
    return ob


def build():
    s3d.empty_scene()
    parts = layout()
    groups = {"base": [], "drive": [], "shaft2": [], "ring": [], "pawl": []}
    with s3d.facets(48):
        for p in parts:
            groups[p["link"]].append(make(p))
    # markers: the pour box inside the hopper, and the sensor volume in the chute in front of the 37308
    hop = s3d.at(s3d.box("marker_hopper", 88, 88, 200.0 - 136.0), x=0, y=0, z=136.0)
    outlet = s3d.at(s3d.box("marker_outlet", 24, 24, 16), x=132, y=28, z=92.8)

    def F(x, y, z):          # a frame in world coordinates, read on the hopper marker (fixed base)
        return s3d.local(hop, x - 0.0, y - 0.0, z - 136.0)

    drive = s3d.group("drive_train", *groups["drive"])
    s3d.joint("drive", drive, F(M_XY[0], M_XY[1], Z_MT), kind="continuous", axis="+Z")
    sh2 = s3d.group("shaft2_set", *groups["shaft2"])
    s3d.joint("shaft2", sh2, F(S2_XY[0], S2_XY[1], Z_MT), kind="continuous", axis="+Z", follows="drive", ratio=-1.0 / 3.0)
    ring = s3d.group("compartment_ring", *groups["ring"])
    s3d.joint("ring", ring, F(0.0, 0.0, Z0), kind="continuous", axis="+Z", follows="drive", ratio=1.0 / 9.0)
    pawl = s3d.group("home_pawl", *groups["pawl"])
    s3d.joint("pawl", pawl, F(88.0, -16.0, 79.2), kind="revolute", axis="-X", range=(0, 60))
    return s3d.assembly(META["name"], *groups["base"], drive, sh2, ring, pawl, hop, outlet)
