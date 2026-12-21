"""REFERENCE SEED (motor 21980): ref_wheel driven by the LEGO Powered Up / WeDo 2.0 Medium Motor (LDraw 21980.dat)
through a 1:3 crown-gear reduction, with a Control+ Hub (22127) beside it. Validates the arena's 21980 path
(CONTRACT_V2.md '## Motor 21980'): DCMotor controller, timed open-loop pulses (G9), DCMotor G8 mock, 21980 stall in G4.
Like ref_wheel it is deliberately plain, not a good design: a plain pocket wheel does NOT self-index, so timed pulses
are expected to drift (G9 measures how badly).

Changes from seeds/ref_wheel.py (everything else is imported from it unchanged):
  * motor: motor_body_45603 removed; motor_21980 lies on the base under the deck, studs up, output face toward +X.
    Body box 48 x 24 x 22.4 mm = the LDraw bbox of 21980.dat without its studs (60 x 56 x 120 LDU, measured with
    forge/facts/tools/ldraw_bbox.py: case u9327c01 + hub 47157, bbox X -30..30, Y -4..56, Z -20..100 LDU).
    Output axle 12.0 mm above the motor's underside (LDraw hub at Y = 26, underside at Y = 56: 30 LDU, measured).
  * drive train: Gear 8 Tooth (3647) on the motor output (joint 'drive', axis +X) meshing a Gear 24 Tooth Crown
    (3650c) on the rotor axle (joint 'wheel', follows drive, ratio 1/3); rotor axle is now an Axle 5 (32073) so it
    reaches the crown gear. Pitch radius 0.5 x teeth mm (forge/facts/units.md): 8t 4 mm, crown 12 mm. Mesh geometry
    is approximate (machine parts do not collide with each other in the arena).
  * hub: Control+ Hub 22127 (72 x 40 x 71.2 mm, LDraw bbox measured) lying on the floor beside the base at -X.
  * why a reduction: the 21980 model (motor_21980.json, ASSUMED proxy) turns 255 rpm = 1530 deg/s free at 100 %;
    direct drive would spin the pocket wheel ~8x faster than ref_wheel's 180 deg/s.
  * duty 60 % (ASSUMED design choice): free wheel speed 0.6 x 1530 / 3 = 306 deg/s; wheel stall torque
    0.6 x 12.39 x 3 = 22.3 N cm (ref_wheel 45603: 18 N cm at the wheel).
  * open_loop_s: seconds of dc(60) per dispense command (G9); calibrated in simulation so the mean motor travel per
    pulse is ~270 deg (= 90 deg at the wheel = one pocket); see README (Motor 21980).
"""
import os
import sys

import sand3d as s3d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ref_wheel as R  # noqa: E402

GEAR8_D, GEAR8_T = 24.86 * 0.4, 20 * 0.4          # 3647 LDraw bbox 24.86 x 24.86 x 20 LDU (measured)
CROWN_D, CROWN_T = 65.9603 * 0.4, 20.0006 * 0.4   # 3650c LDraw bbox 65.96 x 65.96 x 20.0 LDU (measured)
MOTOR_L, MOTOR_W, MOTOR_H = 48.0, 24.0, 22.4      # 21980 bbox without studs (measured)
HUB_W, HUB_D, HUB_H = 72.0, 71.2, 40.0            # 22127 LDraw bbox 180 x 178 x 100 LDU (measured)
AXLE_Z = R.PLATE + 12.0                           # 15.2: output axle height (motor on the base plates)
CROWN_Z0 = AXLE_Z + 4.0                           # 19.2: crown pitch plane on top of the 8t pinion (r 4 mm)
AXLE5_L = 40.0                                    # 32073: 100 LDU


def layout():
    P = [p for p in R.layout() if not p[0].startswith("motor_body")]
    # motor 21980 under the deck, front (output) face at x = -16, body to x = -64
    P.append(("motor_21980", "box", (MOTOR_L, MOTOR_W, MOTOR_H), (-16.0 - MOTOR_L / 2, 0.0, R.PLATE), "#a0a5a9"))
    # Control+ Hub beside the base (floor level, -X side)
    P.append(("hub_22127", "box", (HUB_W, HUB_D, HUB_H), (-64.0 - HUB_W / 2, 0.0, 0.0), "#e8e8e8"))
    return P


def bom():
    out = {}
    for name, kind, dims, pos, col in layout():
        pid = name.rsplit("_", 1)[-1]
        out[pid] = out.get(pid, 0) + 1
    out.update({"rotor_disc_custom": 1, "32073": 1, "3650c": 1, "3647": 1, "collar_custom": 1})
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


META = {
    "name": "ref_wheel_21980",
    "motor": "21980",                # LEGO Powered Up / WeDo 2.0 Medium Motor: no rotation sensor (Pybricks DCMotor)
    "motor_part": "LEGO Powered Up / WeDo 2.0 Medium Motor 21980 (LDraw 21980.dat; bbox measured)",
    "hub_part": "LEGO Control+ Hub 22127 (Pybricks TechnicHub)",
    "ball_diameter_mm": [15.5, 16.5],
    "hopper_capacity_claim": 100,
    "gear_ratio": 3.0,               # motor turns per rotor turn (8t pinion -> 24t crown)
    "pockets_per_rev": 4,
    "open_loop_s": 0.305,            # s of dc(60) per command: sim-calibrated (seed 0, 25 pulses: 267.0 +- 5.2 motor deg)
    "open_loop_duty": 60.0,          # % (ASSUMED design choice)
    "run_duty": 60.0,                # % closed loop (= open_loop_duty)
    "gears": [{"joint": "drive", "teeth": 8}, {"joint": "wheel", "teeth": 24}],
    "parts": bom(),
    "notes": "ref_wheel with a 21980 motor, 1:3 crown-gear reduction and a 22127 hub; studs not modelled; "
             "rotor disc and collar are custom (non-LDraw) parts",
}


def build():
    s3d.empty_scene()
    fixed = []
    for name, kind, (w, d, h), (cx, cy, z0), col in layout():
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        fixed.append(ob)
    deck_ref = fixed[0]          # base0 plate, centre (-32, -32): local(deck_ref, x, y, z) = world (x - 32, y - 32, z)
    with s3d.facets(48):
        collar = s3d.at(s3d.box("collar_custom", 96, 96, R.PLATE), z=R.ROTOR_TOP - R.PLATE)
        s3d.hole(collar, R.ROTOR_D + 1.6)
        s3d.material(collar, "plastic", color="#a0a5a9")
        disc = s3d.at(s3d.cylinder("rotor_disc_custom", R.ROTOR_D, R.ROTOR_H), z=R.ROTOR_Z0)
        import math
        pts = [(R.POCKET_R * math.cos(math.radians(a)), R.POCKET_R * math.sin(math.radians(a)))
               for a in (45, 135, 225, 315)]
        s3d.hole(disc, R.POCKET_D, on=pts)
        s3d.material(disc, "plastic", color="#0055bf")
        axle = s3d.at(s3d.cylinder("axle5_32073", 4.8, AXLE5_L), z=R.ROTOR_TOP - AXLE5_L)
        crown = s3d.at(s3d.cylinder("crown24_3650c", CROWN_D, CROWN_T), z=CROWN_Z0)
        pinion = s3d.at(s3d.cylinder("gear8_3647", GEAR8_D, GEAR8_T), x=-16.0, y=0.0, z=AXLE_Z, ry=90)
    s3d.material(axle, "plastic", color="#05131d")
    s3d.material(crown, "plastic", color="#a0a5a9")
    s3d.material(pinion, "plastic", color="#a0a5a9")
    rotor = s3d.group("rotor", disc, axle, crown)
    drv = s3d.group("pinion", pinion)
    s3d.joint("drive", drv, s3d.local(deck_ref, 32 - 12.0, 32, AXLE_Z), kind="continuous", axis="+X")
    s3d.joint("wheel", rotor, s3d.local(deck_ref, 32, 32, R.DECK_TOP), kind="continuous", axis="+Z",
              follows="drive", ratio=1.0 / 3.0)
    hop = s3d.at(s3d.box("marker_hopper", 92, 92, R.WALL_TOP - (R.ROTOR_TOP + 4.8)), z=R.ROTOR_TOP + 4.8)
    outlet = s3d.at(s3d.box("marker_outlet", 32, 32, R.DECK_Z - 2.0 - 3.2), x=32.0, z=3.2)
    return s3d.assembly("ref_wheel_21980", *fixed, collar, rotor, drv, hop, outlet)
