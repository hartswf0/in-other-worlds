"""HARNESS TEST: ref_wheel driven through an 8t -> 24t gear pair (tests URDF mimic -> MJCF equality).

The motor output ("drive") carries an Axle 2 (3704) and an 8-tooth gear (3647) at x = -16 mm; the rotor
joint "rotor_turn" FOLLOWS drive with ratio -1/3 (24t gear 3648b on the rotor axle; centre distance
(8 + 24) / 16 = 2 studs = 16 mm, the LEONIDAS-verified spur rule). Gears do not collide in the arena
(machine parts never collide with each other); the coupling is kinematic.
"""
import os
import sys

import sand3d as s3d

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "seeds"))
import ref_wheel as R  # noqa: E402

META = dict(R.META, name="gear_wheel", gear_ratio=3.0, run_speed_dps=540.0, open_loop_deg=270.0,
            notes="harness test: 8t->24t reduction, rotor follows drive with ratio -1/3")


def build():
    import math
    s3d.empty_scene()
    fixed = []
    for name, kind, (w, d, h), (cx, cy, z0), col in R.layout():
        if name.startswith("motor_body"):
            cx = -24.0                      # motor moved off the rotor axis
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        fixed.append(ob)
    ref = fixed[0]                          # base0 sits at (-32, -32): local = world + (32, 32)
    with s3d.facets(48):
        collar = s3d.at(s3d.box("collar_custom", 96, 96, R.PLATE), z=R.ROTOR_TOP - R.PLATE)
        s3d.hole(collar, R.ROTOR_D + 1.6)
        s3d.material(collar, "plastic", color="#a0a5a9")
        disc = s3d.at(s3d.cylinder("rotor_disc_custom", R.ROTOR_D, R.ROTOR_H), z=R.ROTOR_Z0)
        pts = [(R.POCKET_R * math.cos(math.radians(a)), R.POCKET_R * math.sin(math.radians(a)))
               for a in (45, 135, 225, 315)]
        s3d.hole(disc, R.POCKET_D, on=pts)
        s3d.material(disc, "plastic", color="#0055bf")
        axle = s3d.at(s3d.cylinder("axle4_3705", 4.8, 32.0), z=R.ROTOR_TOP - 32.0)
        g24 = s3d.at(s3d.gear("gear24_3648b", 24, 1.0, 7.7, bore=4.8), z=20.0)
        g8 = s3d.at(s3d.gear("gear8_3647", 8, 1.0, 8.0, bore=4.8), x=-16.0, z=20.0)
        a2 = s3d.at(s3d.cylinder("axle2_3704", 4.8, 16.0), x=-16.0, z=16.0)
    s3d.material([g24, g8], "plastic", color="#6c6e68")
    s3d.material([axle, a2], "plastic", color="#05131d")
    motor_out = s3d.group("motor_out", a2, g8)
    rotor = s3d.group("rotor", disc, axle, g24)
    s3d.joint("drive", motor_out, s3d.local(ref, 32 - 16, 32, 16.0), kind="continuous", axis="+Z")
    s3d.joint("rotor_turn", rotor, s3d.local(ref, 32, 32, R.DECK_TOP), kind="continuous", axis="+Z",
              follows="drive", ratio=-1.0 / 3.0)
    hop = s3d.at(s3d.box("marker_hopper", 92, 92, R.WALL_TOP - (R.ROTOR_TOP + 4.8)), z=R.ROTOR_TOP + 4.8)
    outlet = s3d.at(s3d.box("marker_outlet", 32, 32, R.DECK_Z - 2.0 - 3.2), x=32.0, z=3.2)
    return s3d.assembly("gear_wheel", *fixed, collar, motor_out, rotor, hop, outlet)
