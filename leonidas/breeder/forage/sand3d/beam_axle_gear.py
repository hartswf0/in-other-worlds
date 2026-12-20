"""LEGO-dimensioned test: a Technic Brick 1 x 4 with Holes (LDraw 3701), two Axles 4 (3705)
through its outer holes, an 8 tooth gear (3647) driven on a continuous joint and a 24 tooth
gear (3648b) that follows it at -8/24 (spur mesh, centre distance (8+24)/16 = 2 studs).

Millimetres. 1 LDU = 0.4 mm. Every LEGO number below is a named LDU count from the LDraw
library (see forage/sand3d.md); x along the brick, y through the holes, z up.
"""
import json
import sys

import sand3d as s3d

LDU = 0.4
STUD = 20 * LDU            # stud pitch and Technic hole pitch, 8 mm
BRICK = 24 * LDU           # 9.6 mm
HOLE_D = 12 * LDU          # p/connhole.dat cylinder r 6 -> 4.8 mm
CBORE = (16 * LDU, 2 * LDU)  # p/peghole.dat ring r 8, 2 deep -> 6.4 mm x 0.8 mm
AXLE_D = 12 * LDU          # p/axle.dat cross tips r 6 -> 4.8 mm
AXLE_ARM = 4 * LDU         # p/axle.dat arms +-2 -> 1.6 mm


def beam_axle_gear(drive_x=-STUD, driven_x=STUD):
    beam = technic_brick_1x4()
    f8 = s3d.local(beam, x=drive_x, z=hole_z(), rx=-90)          # hole axis, Z -> +Y
    drive = s3d.at(gear_on_axle("3647_gear_8t", 8), on=f8)
    s3d.joint("motor", drive, f8, kind="continuous")             # axis "normal": +Y
    f24 = s3d.local(beam, x=driven_x, z=hole_z(), rx=-90)
    driven = s3d.at(gear_on_axle("3648b_gear_24t", 24, phase=180 / 24), on=f24)
    s3d.joint("mesh_24", driven, f24, kind="continuous", follows="motor", ratio=-8 / 24)
    return s3d.assembly("beam_axle_gear", beam, drive, driven)


def hole_z():
    return BRICK - 10 * LDU      # 3701: hole centre 10 LDU below the top face


def technic_brick_1x4(n=4, depth=STUD, stud_d=12 * LDU, stud_h=4 * LDU):
    brick = s3d.box("3701_technic_brick_1x4", n * STUD, depth, BRICK)
    studs = s3d.at(s3d.cylinder("stud", stud_d, stud_h), on=s3d.grid(n, 1, STUD), z=BRICK)
    s3d.join(brick, studs)
    holes = s3d.grid(n - 1, 1, STUD, on=brick.face("-Y").move(y=hole_z()))
    s3d.hole(brick, HOLE_D, on=holes, cbore=CBORE)
    s3d.pocket(brick, s3d.circle(CBORE[0]), CBORE[1], on=s3d.grid(n - 1, 1, STUD, on=brick.face("+Y").move(y=hole_z())))
    s3d.material(brick, "plastic", color="#969696")     # LDraw 71 Light_Bluish_Grey (colour ASSUMED)
    return brick


def axle_cross():
    return (s3d.rect(AXLE_D, AXLE_ARM) + s3d.rect(AXLE_ARM, AXLE_D))


def gear_on_axle(name, teeth, length=4, phase=0, module=1.0, width=STUD):
    """Axle `length` studs, centred on the hole; the gear in the next stud slot on +Y (axle +Z)."""
    axle = s3d.extrude("3705_axle_4", axle_cross(), length * STUD, both=True)
    s3d.material(axle, "plastic", color="#1B2A34")      # LDraw 0 Black
    gear = s3d.gear(name, teeth, module, width)
    s3d.pocket(gear, axle_cross(), on=gear.face("top"))
    gear = s3d.at(gear, z=STUD / 2, rz=phase)
    s3d.material(gear, "plastic", color="#646464")      # LDraw 72 Dark_Bluish_Grey
    return s3d.group(name + "_on_axle", axle, gear)


if __name__ == "__main__":
    s3d.empty_scene()
    out = sys.argv[1] if len(sys.argv) > 1 else "beam_axle_gear"
    root = beam_axle_gear()
    s3d.export(root, out + ".urdf")
    s3d.export(root, out + ".glb", trace=True)
