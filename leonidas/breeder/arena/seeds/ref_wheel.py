"""REFERENCE SEED for the LEONIDAS breeder arena: a motorized horizontal pocket-wheel gumball dispenser.

Purpose: validate the arena end to end. It is deliberately plain, not a good design.

Layout (millimetres, Z up, world origin = centre of the base's underside; 1 stud = 8 mm,
plate = 3.2 mm, brick = 9.6 mm, studs NOT modelled — bodies only):
  * base: four Plate 8x8 (41539) -> 128 x 128 x 3.2
  * under-deck: four 2x2 brick columns (3003 x3), the motor body, two 1x4 brick cup walls
  * deck (z 32.0..35.2): stock plates tiling a 14x14-stud square with a 4x4-stud exit hole at
    x 16..48, y -16..16
  * rotor (joint "drive", continuous, +Z): a disc D80 x 19.2 with 4 pockets D19.2 on r = 28 mm,
    at rest turned 45 deg so no pocket is over the exit hole; on an Axle 4 (3705)
  * collar (z 52.0..55.2): a 96 x 96 plate with a D81.6 hole round the rotor (custom part)
  * guard: Plate 4x4 (3031) 0.8 mm above the rotor, over the exit hole (the shear plate)
  * hopper walls: 8 courses of 1xN bricks, inner 96 x 96, outer 112 x 112, from the deck up
  * markers: marker_hopper (fill region), marker_outlet (sensor volume under the exit hole)

Parts that are not LDraw parts are named *_custom (rotor disc, collar) or carry ASSUMED dims
(motor body: SPIKE Medium Angular Motor 45603, dims ASSUMED, not measured).
"""
import math

import sand3d as s3d

STUD, PLATE, BRICK = 8.0, 3.2, 9.6

PLATES = {1: {1: "3024", 2: "3023", 3: "3623", 4: "3710", 6: "3666", 8: "3460"},
          2: {1: "3023", 2: "3022", 3: "3021", 4: "3020", 6: "3795", 8: "3034"}}   # 2x1 = a 1x2 turned
BRICKS = {1: {1: "3005", 2: "3004", 3: "3622", 4: "3010", 6: "3009", 8: "3008"},
          2: {1: "3004", 2: "3003", 3: "3002", 4: "3001", 6: "2456", 8: "3007"}}
LENGTHS = (8, 6, 4, 3, 2, 1)

DECK_Z = 3.2 + 3 * BRICK          # 32.0: top of three brick courses on the base plates
DECK_TOP = DECK_Z + PLATE         # 35.2
ROTOR_Z0 = DECK_TOP + 0.8         # 36.0: 0.8 mm running clearance
ROTOR_H = 2 * BRICK               # 19.2
ROTOR_TOP = ROTOR_Z0 + ROTOR_H    # 55.2
ROTOR_D = 80.0
POCKET_D = 19.2
POCKET_R = 28.0
WALL_COURSES = 8
WALL_TOP = DECK_TOP + WALL_COURSES * BRICK   # 112.0


def _split(n):
    """Split n studs into stock lengths (greedy, largest first)."""
    out = []
    while n > 0:
        for L in LENGTHS:
            if L <= n:
                out.append(L)
                n -= L
                break
    return out


def layout():
    """The machine as data: (name, kind, (w, d, h) mm, (cx, cy, z0) mm, colour). kind: box/plate/brick/special."""
    P = []

    def tile(table, kind, x0, x1, y0, y1, z, h, colour, tag):
        nx, ny = round((x1 - x0) / STUD), round((y1 - y0) / STUD)
        along_x = nx >= ny
        width_studs = ny if along_x else nx
        pos = 0
        while pos < width_studs:
            w = 2 if width_studs - pos >= 2 else 1
            length_studs = nx if along_x else ny
            s = 0
            for L in _split(length_studs):
                pid = table[w][L]
                if along_x:
                    cx = x0 + (s + L / 2) * STUD
                    cy = y0 + (pos + w / 2) * STUD
                    dims = (L * STUD, w * STUD, h)
                else:
                    cx = x0 + (pos + w / 2) * STUD
                    cy = y0 + (s + L / 2) * STUD
                    dims = (w * STUD, L * STUD, h)
                P.append((f"{tag}_{kind}{w}x{L}_{pid}", kind, dims, (cx, cy, z), colour))
                s += L
            pos += w

    grey, dgrey, red, yellow = "#a0a5a9", "#6c6e68", "#c91a09", "#f2cd37"
    # base plates 8x8 (41539)
    for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        P.append((f"base{i}_plate8x8_41539", "plate", (64, 64, PLATE), (32 * sx, 32 * sy, 0.0), dgrey))
    # under-deck columns of 2x2 bricks (3003)
    for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
        for c in range(3):
            P.append((f"col{i}c{c}_brick2x2_3003", "brick", (16, 16, BRICK), (48 * sx, 48 * sy, 3.2 + c * BRICK), grey))
    # motor body (SPIKE Medium Angular Motor, part 45603; dims ASSUMED) under the rotor axis
    P.append(("motor_body_45603", "box", (24, 40, 24), (0.0, 0.0, 8.0), "#e8e8e8"))
    # cup side walls under the exit hole: Brick 1x4 (3010) x 3 courses each side
    for c in range(3):
        for sy in (-1, 1):
            P.append((f"cup{'n' if sy > 0 else 's'}c{c}_brick1x4_3010", "brick", (32, 8, BRICK), (32.0, 20.0 * sy, 3.2 + c * BRICK), yellow))
    # deck plates: 14x14 square minus the exit hole x 16..48, y -16..16
    tile(PLATES, "plate", -56, 16, -56, 56, DECK_Z, PLATE, grey, "deckW")
    tile(PLATES, "plate", 48, 56, -56, 56, DECK_Z, PLATE, grey, "deckE")
    tile(PLATES, "plate", 16, 48, 16, 56, DECK_Z, PLATE, grey, "deckN")
    tile(PLATES, "plate", 16, 48, -56, -16, DECK_Z, PLATE, grey, "deckS")
    # hopper walls: running bond, inner 96x96, outer 112x112
    for c in range(WALL_COURSES):
        z = DECK_TOP + c * BRICK
        if c % 2 == 0:
            tile(BRICKS, "brick", -56, 56, 48, 56, z, BRICK, red, f"wN{c}")
            tile(BRICKS, "brick", -56, 56, -56, -48, z, BRICK, red, f"wS{c}")
            tile(BRICKS, "brick", 48, 56, -48, 48, z, BRICK, red, f"wE{c}")
            tile(BRICKS, "brick", -56, -48, -48, 48, z, BRICK, red, f"wW{c}")
        else:
            tile(BRICKS, "brick", -48, 48, 48, 56, z, BRICK, red, f"wN{c}")
            tile(BRICKS, "brick", -48, 48, -56, -48, z, BRICK, red, f"wS{c}")
            tile(BRICKS, "brick", 48, 56, -56, 56, z, BRICK, red, f"wE{c}")
            tile(BRICKS, "brick", -56, -48, -56, 56, z, BRICK, red, f"wW{c}")
    # shear guard: Plate 4x4 (3031) 0.8 mm over the rotor, above the exit hole
    P.append(("guard_plate4x4_3031", "plate", (32, 32, PLATE), (32.0, 0.0, ROTOR_TOP + 0.8), yellow))
    return P


def bom():
    out = {}
    for name, kind, dims, pos, col in layout():
        pid = name.rsplit("_", 1)[-1]
        out[pid] = out.get(pid, 0) + 1
    out.update({"rotor_disc_custom": 1, "3705": 1, "collar_custom": 1})
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


META = {
    "name": "ref_wheel",
    "ball_diameter_mm": [15.5, 16.5],
    "hopper_capacity_claim": 100,
    "gear_ratio": 1.0,               # motor turns per rotor turn (direct drive)
    "motor_part": "LEGO SPIKE Medium Angular Motor 45603 (body dims ASSUMED)",
    "pockets_per_rev": 4,
    "open_loop_deg": 90.0,           # motor degrees per dispense for the open-loop controller
    "run_speed_dps": 180.0,          # motor speed command, deg/s (Pybricks run(speed) units)
    "parts": bom(),
    "notes": "studs not modelled; rotor disc and collar are custom (non-LDraw) parts",
}


def build():
    s3d.empty_scene()
    fixed = []
    for name, kind, (w, d, h), (cx, cy, z0), col in layout():
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        fixed.append(ob)
    deck_ref = fixed[0]
    with s3d.facets(48):
        collar = s3d.at(s3d.box("collar_custom", 96, 96, PLATE), z=ROTOR_TOP - PLATE)
        s3d.hole(collar, ROTOR_D + 1.6)
        s3d.material(collar, "plastic", color="#a0a5a9")
        disc = s3d.at(s3d.cylinder("rotor_disc_custom", ROTOR_D, ROTOR_H), z=ROTOR_Z0)
        pts = [(POCKET_R * math.cos(math.radians(a)), POCKET_R * math.sin(math.radians(a)))
               for a in (45, 135, 225, 315)]
        s3d.hole(disc, POCKET_D, on=pts)
        s3d.material(disc, "plastic", color="#0055bf")
        axle = s3d.at(s3d.cylinder("axle4_3705", 4.8, 32.0), z=ROTOR_TOP - 32.0)
    s3d.material(axle, "plastic", color="#05131d")
    rotor = s3d.group("rotor", disc, axle)
    s3d.joint("drive", rotor, s3d.local(deck_ref, 32, 32, DECK_TOP), kind="continuous", axis="+Z")
    hop = s3d.at(s3d.box("marker_hopper", 92, 92, WALL_TOP - (ROTOR_TOP + 4.8)), z=ROTOR_TOP + 4.8)
    outlet = s3d.at(s3d.box("marker_outlet", 32, 32, DECK_Z - 2.0 - 3.2), x=32.0, z=3.2)
    return s3d.assembly("ref_wheel", *fixed, collar, rotor, hop, outlet)
