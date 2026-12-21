"""HARNESS TEST (not a design): a 'pulse into an end stop through a slip clutch' on a 21980 drive.

A lever (custom) on the drive joint, a revolute joint with a range of 0..90 deg (the end stops are the MuJoCo joint
limit: part-part contact is NOT simulated, so a real stop has to be represented this way), and a follower arm at
ratio 1/3 whose own range comes from META['joint_ranges_deg'] (sand3d followers take no range). The drive is the
21980 (META['motor']) behind a clutch of 2.5 N cm (META['clutch_Ncm'], below the 12.39 N cm ASSUMED stall).
tests/test_motor_21980.py pulses it forward for 0.5 s (the arm range end, 20 deg = drive 60 deg, binds first) and back
for 0.5 s and checks that the drive rests on the
stops and that the actuator torque never exceeds the clutch.
"""
import sand3d as s3d

META = {
    "name": "endstop_21980",
    "motor": "21980",
    "clutch_Ncm": 2.5,
    "open_loop_s": 0.5,
    "open_loop_duty": 100.0,
    "open_loop_return_s": 0.5,
    "joint_ranges_deg": {"arm": [-5.0, 20.0]},   # binds before the drive's own 90 deg stop (arm = drive / 3)
    "custom_parts": ["lever_custom", "arm_custom"],
    "notes": "harness test for the end-stop / clutch representation; no hopper function",
}


def build():
    s3d.empty_scene()
    base = s3d.at(s3d.box("base_plate8x8_41539", 64, 64, 3.2), x=0, y=0, z=0)
    lever = s3d.at(s3d.box("lever_custom", 24, 8, 3.2), x=12, y=0, z=8)
    arm = s3d.at(s3d.box("arm_custom", 16, 8, 3.2), x=-16, y=16, z=8)
    s3d.joint("drive", lever, s3d.local(base, 0, 0, 8), kind="revolute", axis="+Z", range=(0, 90))
    s3d.joint("arm", arm, s3d.local(base, -8, 16, 8), kind="continuous", axis="+Z", follows="drive", ratio=1.0 / 3.0)
    hop = s3d.at(s3d.box("marker_hopper", 24, 24, 24), x=16, y=-16, z=30)
    outlet = s3d.at(s3d.box("marker_outlet", 16, 16, 8), x=-24, y=-24, z=3.2)
    return s3d.assembly("endstop_21980", base, lever, arm, hop, outlet)
