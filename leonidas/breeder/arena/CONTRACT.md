# Candidate contract (LEONIDAS arena 0.1)

A candidate is ONE Python file that the arena imports in a fresh process
(`/home/user/s3dvenv/bin/python`, sand3d 1.8.0 / bpy 5.2.6). It must define:

```python
import sand3d as s3d

META = {...}          # a plain dict, JSON-serialisable (see below)

def build():          # no arguments; returns the sand3d root (s3d.assembly / group / part)
    ...
```

`build()` must finish within the build timeout (default 180 s, `evaluate.py --timeout`). The arena calls
`s3d.export(root, "machine.urdf")` and `s3d.export(root, "machine.glb", trace=True)` itself. Build the
mechanism **at rest** (every joint at 0); do not pose it.

## Frame and units

* Millimetres, Z up (sand3d's default). The floor is the plane z = 0: the machine stands on it.
* Put the underside of the base at z = 0 and the stud grid on x, y = 0 (stud centres at multiples of
  8 mm, or of 4 mm for Technic-hole offsets). The legality score measures against this origin.
* Everything that has no joint is welded to the world (the "base"). There is no free-standing machine:
  the base cannot tip, slide or be pushed.

## Parts and names

* One sand3d part = one physical piece. Name it `<anything>_<LDrawID>` when it is a real LEGO part,
  e.g. `beam15_32278`, `wall3_brick1x8_3008`, `gear24_3648b`. The ID is the token after the last `_`
  (sand3d's dedupe suffixes `_2`, `.001` are tolerated). IDs are checked against
  `/home/user/in-other-worlds/leonidas/forge/facts/parts.csv` and, failing that, the LDraw library via
  `forge/facts/tools/ldraw_bbox.py`; the part's bounding box must match the LDraw one (studs may be
  left out) within 0.25 mm, or the part scores 0 on "dims".
* Non-LEGO pieces: name them `*_custom` (or anything without a trailing ID). They are scored on the
  0.8 mm lattice only. Say in META why they exist.
* Every part's mesh must be closed (watertight). Non-watertight parts get mass from their convex hull and
  a note in the load log.
* Parts are solid for mass (ABS 1.04 g/cm³). Real bricks are hollow; only moving links' inertia is
  affected.

## Joints

* Exactly one joint named **`drive`**, `kind="continuous"` or `"revolute"`: the motor output shaft. The
  arena puts the motor on it (`motor.json`: LEGO Technic Medium Angular Motor 45603 model). The part or
  group on `drive` is the motor's output (axle, gear, wheel...).
* Gear trains: declare the driven joint with `follows="drive", ratio=r` (sand3d writes a URDF `<mimic>`;
  the arena turns it into a MuJoCo joint equality, lossless and kinematic). Example: an 8t on the motor
  meshing a 24t on the wheel = `follows="drive", ratio=-1/3`. Spur centre distance (t1 + t2)/16 studs.
* Any other joint without `follows` is **passive** (free to swing, tiny damping): flaps, gates, agitators
  moved by balls. Prismatic joints are passive sliders with their range.
* Free (floating) joints are refused at load time.
* Machine parts never collide with each other in the arena (only balls collide with parts, balls and the
  floor). Do not rely on part-on-part contact (cams, ratchets, meshing teeth): it is not simulated.

## Regions: hopper and outlet

Give two boxes, either as **marker parts** on the base (preferred) or in META:

* `marker_hopper`: a box (any sand3d solid; its world bounding box is used) filling the free space where
  balls are poured. Balls are spawned on a grid inside it, bottom layer first, and above it if they do not
  fit. It must not overlap machine parts (balls spawned inside parts are moved to the top of the pile and
  counted in `spawn_fixes`).
* `marker_outlet`: the **sensor volume**. A ball is counted the moment its centre enters this box (an
  idealised beam/colour sensor), then removed 0.3 s later. Place it where a dispensed ball arrives (the
  cup or the chute end), not where balls sit while waiting.
* Markers are excluded from physics, mass, rendering and legality; they must be on the fixed base.
* Alternative: `META["regions"] = {"hopper": [[x0,y0,z0],[x1,y1,z1]], "outlet": [[...],[...]]}` in mm,
  world frame. Marker parts win if both are given.

## META

| key | required | meaning |
|---|---|---|
| `ball_diameter_mm` | yes | a number, or `[lo, hi]` (uniform). Default arena balls 15.5–16.5 |
| `hopper_capacity_claim` | yes | balls the designer says the hopper holds (compared with the fill test) |
| `gear_ratio` | yes | motor turns per working-element turn (1.0 = direct drive) |
| `motor_part` | yes | text, e.g. "LEGO SPIKE Medium Angular Motor 45603" |
| `parts` | yes | bill of materials: list of `{"ldraw_id": ..., "count": ...}` or names |
| `run_speed_dps` | no | motor speed for the closed-loop controller, deg/s (default 180; clipped to 95 % of no-load) |
| `open_loop_deg` | no | motor degrees per command for the open-loop controller (default 360·gear_ratio/pockets_per_rev) |
| `pockets_per_rev` | no | pockets (or ejections) per working-element turn (default 1) |
| `drive_direction` | no | +1 / -1: which way the motor turns to dispense (default +1) |
| `regions` | no | see above |
| `name`, `notes` | no | free text |

## What the arena does with it (summary; README.md has the definitions)

Settle N balls (default 60) in the hopper with the motor braked, then K dispense commands (default 20)
in two controllers: **closed** (run at `run_speed_dps` until the outlet sensor sees a ball or 6 s; brake;
reverse 0.3 s on a stall > 0.5 s) and **open** (turn `open_loop_deg`, brake). Each command's arrivals are
counted until 0.6 s after the motor stops: 1 = exactly one, 0 = zero, ≥ 2 = double. Run S seeds (default 3)
with ball size ±3 %, friction 0.3–0.6 and ±0.2 mm part jitter; plus a fill test for capacity.
