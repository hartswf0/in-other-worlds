"""FORGE first fight (rev A) as a referee candidate: leonidas/forge/model/first-fight.mpd, unchanged.

One dispensing cycle: a 4-arm brick rotor (submodel rotor.ldr) on a Technic axle, a capped single-file
feed tube above the top-right pocket, and an open chute out to the right over the base plate.
Hand-written LDraw from the FORGE run (before BREEDER). This file does NOT redesign it:

  * PARTS below has one row per type-1 line of first-fight.mpd (78 lines, rotor.ldr flattened), with
    the real LDraw ID, at the same place and orientation. Each box is the part's LDraw body bbox
    (studs dropped, as FORGE and the other seeds do), generated with forge/tools/mpd.py world_box.
  * Mapping: sand3d mm (x, y, z) = (Lx, Lz, -Ly) * 0.4 + (0, 0, 40.8). The +40.8 mm lifts the base
    underside (LDraw y = 102) onto the referee floor (z = 0); it is the only change of placement.
  * Moving group 'drive' = the rotor.ldr parts + axle 3707 + the two 3713 bushes (they turn with the
    axle), about the model's axle line (LDraw x 0, y 0 -> z 40.8 mm), axis +Y (= LDraw +Z). +1 turns
    the top of the rotor toward +x: a pocket goes from under the feed (top right) to the chute
    (bottom right), as in FORGE's own sim (hinge "0 1 0", cycle = +90 deg).
  * The model has no motor, hub or sensor: none is added. META has no 'motor' key, so the referee
    uses its default motor model (45603 with rotation sensor, closed loop). The self-contained gate
    is therefore expected to fail: the build as drawn cannot run by itself.
  * Markers (not parts): hopper = the feed-tube interior from the pocket floor to the cap; throat =
    the bottom of the feed; outlet = the chute region right of the right wall, over the base
    (FORGE counted a ball out at LDraw x > 100).
"""
import sand3d as s3d

ZSHIFT = 40.8          # mm: base underside LDraw y = 102 -> z = 0
AXLE = (0.0, 6.0, ZSHIFT)   # LDraw (0, 0, 15) -> mm

PARTS = [   # (name, w, d, h, cx, cy, z0 mm, colour, in_rotor)  -- generated from first-fight.mpd, one row per type-1 line
    ('p001_3027', 128.0, 48.0, 3.2, 24.0, 12.0, -0.0, '#A0A5A9', False),   # 1 71 60 94 30 1 0 0 0 1 0 0 0 1 3027.dat
    ('p002_4477', 80.0, 8.0, 3.2, 0.0, -8.0, 3.2, '#A0A5A9', False),   # 1 71 0 86 -20 1 0 0 0 1 0 0 0 1 4477.dat
    ('p003_3794b', 8.0, 16.0, 3.2, -36.0, 20.0, 3.2, '#A0A5A9', False),   # 1 71 -90 86 50 0 0 1 0 1 0 -1 0 0 3794b.dat
    ('p004_3794b', 8.0, 16.0, 3.2, -20.0, 20.0, 3.2, '#A0A5A9', False),   # 1 71 -50 86 50 0 0 1 0 1 0 -1 0 0 3794b.dat
    ('p005_3794b', 8.0, 16.0, 3.2, -4.0, 20.0, 3.2, '#A0A5A9', False),   # 1 71 -10 86 50 0 0 1 0 1 0 -1 0 0 3794b.dat
    ('p006_3794b', 8.0, 16.0, 3.2, 12.0, 20.0, 3.2, '#A0A5A9', False),   # 1 71 30 86 50 0 0 1 0 1 0 -1 0 0 3794b.dat
    ('p007_3794b', 8.0, 16.0, 3.2, 28.0, 20.0, 3.2, '#A0A5A9', False),   # 1 71 70 86 50 0 0 1 0 1 0 -1 0 0 3794b.dat
    ('p008_3007', 64.0, 16.0, 9.6, 0.0, 4.0, 3.2, '#A0A5A9', False),   # 1 71 0 70 10 1 0 0 0 1 0 0 0 1 3007.dat
    ('p009_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 6.4, '#A0A5A9', False),   # 1 71 0 62 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p010_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 16.0, '#A0A5A9', False),   # 1 71 0 38 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p011_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 25.6, '#A0A5A9', False),   # 1 71 0 14 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p012_2730', 80.0, 8.0, 9.6, 0.0, -8.0, 35.2, '#6C6E68', False),   # 1 72 0 -10 -20 1 0 0 0 1 0 0 0 1 2730.dat
    ('p013_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 6.4, '#A0A5A9', False),   # 1 71 0 62 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p014_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 16.0, '#A0A5A9', False),   # 1 71 0 38 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p015_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 25.6, '#A0A5A9', False),   # 1 71 0 14 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p016_2730', 80.0, 8.0, 9.6, 0.0, 20.0, 35.2, '#6C6E68', False),   # 1 72 0 -10 50 1 0 0 0 1 0 0 0 1 2730.dat
    ('p017_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 3.2, '#A0A5A9', False),   # 1 71 -90 70 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p018_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 12.8, '#A0A5A9', False),   # 1 71 -90 46 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p019_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 22.4, '#A0A5A9', False),   # 1 71 -90 22 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p020_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 32.0, '#A0A5A9', False),   # 1 71 -90 -2 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p021_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 41.6, '#A0A5A9', False),   # 1 71 -90 -26 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p022_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 51.2, '#A0A5A9', False),   # 1 71 -90 -50 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p023_3004', 8.0, 16.0, 9.6, -36.0, 4.0, 60.8, '#A0A5A9', False),   # 1 71 -90 -74 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p024_32064b', 16.0, 8.0, 9.6, 0.0, 2.0, 35.2, '#6C6E68', True),   # 1 72 0 -10 -10 1 0 0 0 1 0 0 0 1 32064b.dat
    ('p025_32064b', 16.0, 8.0, 9.6, 0.0, 10.0, 35.2, '#6C6E68', True),   # 1 72 0 -10 10 1 0 0 0 1 0 0 0 1 32064b.dat
    ('p026_3003', 16.0, 16.0, 9.6, -16.0, 6.0, 35.2, '#C91A09', True),   # 1 4 -40 -10 0 1 0 0 0 1 0 0 0 1 3003.dat
    ('p027_3003', 16.0, 16.0, 9.6, 16.0, 6.0, 35.2, '#C91A09', True),   # 1 4 40 -10 0 1 0 0 0 1 0 0 0 1 3003.dat
    ('p028_3795', 48.0, 16.0, 3.2, 0.0, 6.0, 44.8, '#C91A09', True),   # 1 4 0 -18 0 1 0 0 0 1 0 0 0 1 3795.dat
    ('p029_3795', 48.0, 16.0, 3.2, 0.0, 6.0, 32.0, '#C91A09', True),   # 1 4 0 14 0 1 0 0 0 1 0 0 0 1 3795.dat
    ('p030_3003', 16.0, 16.0, 9.6, 0.0, 6.0, 48.0, '#C91A09', True),   # 1 4 0 -42 0 1 0 0 0 1 0 0 0 1 3003.dat
    ('p031_3022', 16.0, 16.0, 3.2, 0.0, 6.0, 57.6, '#C91A09', True),   # 1 4 0 -50 0 1 0 0 0 1 0 0 0 1 3022.dat
    ('p032_3022', 16.0, 16.0, 3.2, 0.0, 6.0, 60.8, '#C91A09', True),   # 1 4 0 -58 0 1 0 0 0 1 0 0 0 1 3022.dat
    ('p033_3003', 16.0, 16.0, 9.6, 0.0, 6.0, 22.4, '#C91A09', True),   # 1 4 0 22 0 1 0 0 0 1 0 0 0 1 3003.dat
    ('p034_3022', 16.0, 16.0, 3.2, 0.0, 6.0, 19.2, '#C91A09', True),   # 1 4 0 46 0 1 0 0 0 1 0 0 0 1 3022.dat
    ('p035_3022', 16.0, 16.0, 3.2, 0.0, 6.0, 16.0, '#C91A09', True),   # 1 4 0 54 0 1 0 0 0 1 0 0 0 1 3022.dat
    ('p036_3707', 4.8, 64.0, 4.8, 0.0, 6.0, 38.4, '#05131D', True),   # 1 0 0 0 15 0 0 1 0 1 0 -1 0 0 3707.dat
    ('p037_3713', 7.2, 8.0, 7.2, 0.0, -16.0, 37.2, '#05131D', True),   # 1 0 0 0 -40 1 0 0 0 1 0 0 0 1 3713.dat
    ('p038_3713', 7.2, 8.0, 7.2, 0.0, 28.0, 37.2, '#05131D', True),   # 1 0 0 0 70 1 0 0 0 1 0 0 0 1 3713.dat
    ('p039_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 44.8, '#A0A5A9', False),   # 1 71 0 -34 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p040_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 54.4, '#A0A5A9', False),   # 1 71 0 -58 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p041_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 64.0, '#A0A5A9', False),   # 1 71 0 -82 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p042_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 73.6, '#A0A5A9', False),   # 1 71 0 -106 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p043_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 83.2, '#A0A5A9', False),   # 1 71 0 -130 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p044_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 92.8, '#A0A5A9', False),   # 1 71 0 -154 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p045_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 102.4, '#A0A5A9', False),   # 1 71 0 -178 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p046_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 112.0, '#A0A5A9', False),   # 1 71 0 -202 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p047_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 121.6, '#A0A5A9', False),   # 1 71 0 -226 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p048_6111', 80.0, 8.0, 9.6, 0.0, -8.0, 131.2, '#A0A5A9', False),   # 1 71 0 -250 -20 1 0 0 0 1 0 0 0 1 6111.dat
    ('p049_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 44.8, '#A0A5A9', False),   # 1 71 0 -34 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p050_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 54.4, '#A0A5A9', False),   # 1 71 0 -58 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p051_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 64.0, '#A0A5A9', False),   # 1 71 0 -82 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p052_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 73.6, '#A0A5A9', False),   # 1 71 0 -106 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p053_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 83.2, '#A0A5A9', False),   # 1 71 0 -130 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p054_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 92.8, '#A0A5A9', False),   # 1 71 0 -154 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p055_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 102.4, '#A0A5A9', False),   # 1 71 0 -178 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p056_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 112.0, '#A0A5A9', False),   # 1 71 0 -202 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p057_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 121.6, '#A0A5A9', False),   # 1 71 0 -226 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p058_6111', 80.0, 8.0, 9.6, 0.0, 20.0, 131.2, '#A0A5A9', False),   # 1 71 0 -250 50 1 0 0 0 1 0 0 0 1 6111.dat
    ('p059_3795', 48.0, 16.0, 3.2, -16.0, 4.0, 70.4, '#A0A5A9', False),   # 1 71 -40 -82 10 1 0 0 0 1 0 0 0 1 3795.dat
    ('p060_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 73.6, '#A0A5A9', False),   # 1 71 10 -106 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p061_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 83.2, '#A0A5A9', False),   # 1 71 10 -130 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p062_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 92.8, '#A0A5A9', False),   # 1 71 10 -154 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p063_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 102.4, '#A0A5A9', False),   # 1 71 10 -178 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p064_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 112.0, '#A0A5A9', False),   # 1 71 10 -202 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p065_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 121.6, '#A0A5A9', False),   # 1 71 10 -226 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p066_3004', 8.0, 16.0, 9.6, 4.0, 4.0, 131.2, '#A0A5A9', False),   # 1 71 10 -250 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p067_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 35.2, '#A0A5A9', False),   # 1 71 90 -10 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p068_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 44.8, '#A0A5A9', False),   # 1 71 90 -34 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p069_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 54.4, '#A0A5A9', False),   # 1 71 90 -58 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p070_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 64.0, '#A0A5A9', False),   # 1 71 90 -82 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p071_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 73.6, '#A0A5A9', False),   # 1 71 90 -106 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p072_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 83.2, '#A0A5A9', False),   # 1 71 90 -130 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p073_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 92.8, '#A0A5A9', False),   # 1 71 90 -154 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p074_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 102.4, '#A0A5A9', False),   # 1 71 90 -178 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p075_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 112.0, '#A0A5A9', False),   # 1 71 90 -202 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p076_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 121.6, '#A0A5A9', False),   # 1 71 90 -226 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p077_3004', 8.0, 16.0, 9.6, 36.0, 4.0, 131.2, '#A0A5A9', False),   # 1 71 90 -250 10 0 0 1 0 1 0 -1 0 0 3004.dat
    ('p078_3795', 48.0, 16.0, 3.2, 16.0, 4.0, 140.8, '#A0A5A9', False),   # 1 71 40 -258 10 1 0 0 0 1 0 0 0 1 3795.dat
]


META = {
    "name": "first_fight",
    "ball_diameter_mm": [14.0, 16.0],   # FORGE R0 design range (LEDGER rows 5-17), not measured
    "hopper_capacity_claim": 5,          # FORGE ran a column of 5; the capped tube holds 5 at spawn spacing
    "gear_ratio": 1.0,                   # no gearing in the model; the referee motor drives the axle directly
    "pockets_per_rev": 4,
    "open_loop_deg": 90.0,               # FORGE cycle = +90 deg
    "run_speed_dps": 90.0,               # FORGE cycle speed 90 deg/s
    "drive_direction": 1,
    "parts": None,                       # filled below: [{"ldraw_id", "count"}] from PARTS
    "notes": ("FORGE first-fight rev A, unchanged; studs not modelled; no motor/hub/sensor in the model "
              "(META motor unset -> referee default motor); markers placed on the model's own feed and chute"),
}

_bom = {}
for _r in PARTS:
    _pid = _r[0].split("_", 1)[1]
    _bom[_pid] = _bom.get(_pid, 0) + 1
META["parts"] = [{"ldraw_id": k, "count": v} for k, v in sorted(_bom.items())]


def build():
    s3d.empty_scene()
    fixed, rot = [], []
    for name, w, d, h, cx, cy, z0, col, in_rotor in PARTS:
        ob = s3d.at(s3d.box(name, w, d, h), x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=col)
        (rot if in_rotor else fixed).append(ob)
    base = fixed[0]                       # p001_3027 at (24, 12) mm, bottom z 0
    rotor = s3d.group("rotor", *rot)
    s3d.joint("drive", rotor, s3d.local(base, AXLE[0] - 24.0, AXLE[1] - 12.0, AXLE[2]),
              kind="continuous", axis="+Y")
    # feed-tube interior: LDraw x 20..80, z -10..40, y -18 (top of the rotor arm plate) .. -250 (cap)
    hop = s3d.at(s3d.box("marker_hopper", 24.0, 20.0, 140.8 - 48.0), x=20.0, y=6.0, z=48.0)
    throat = s3d.at(s3d.box("marker_throat", 24.0, 20.0, 4.8), x=20.0, y=6.0, z=48.0)
    # chute: right of the right wall (LDraw x 100..220 = base end), full base width, base top up to
    # just under the right wall's bottom (LDraw y 94 .. -8)
    outlet = s3d.at(s3d.box("marker_outlet", 48.0, 48.0, 44.0 - 3.2), x=64.0, y=12.0, z=3.2)
    return s3d.assembly("first_fight", *fixed, rotor, hop, throat, outlet)
