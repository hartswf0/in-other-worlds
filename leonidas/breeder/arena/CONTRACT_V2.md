# Candidate contract v2 (LEONIDAS arena 0.2, referee for `breeder/FITNESS.md`)

The v1 contract ([CONTRACT.md](CONTRACT.md)) still holds: one Python file with `META` and `build()`, millimetres,
Z up, base underside at z = 0, one joint named `drive`, followers via `follows="drive", ratio=r`, markers
`marker_hopper` and `marker_outlet`. v2 adds what the FITNESS gates need. Everything here is SIMULATION
(rung R3); nothing was built.

## What a candidate ships

```
my_machine.py            # META + build()  (v1 contract)
my_machine_control.py    # the Pybricks program (G8); or META["control"] = "path/relative/to/candidate.py";
                         # or control.py in the same folder
```

## New and changed META keys

| key | needed for | meaning |
|---|---|---|
| `parts` | G7 | bill of materials. **Every part without an LDraw ID** (name not ending in `_<LDrawID>`) must be listed here by its part name (or in `custom_parts`). Undeclared custom parts fail G7. |
| `custom_parts` | G7 | optional list of custom part names (alternative to listing them in `parts`) |
| `gears` | G5 | list of meshes the drive train has, e.g. `[{"joint": "drive", "teeth": 8}, {"joint": "wheel", "teeth": 24}]`. Tooth force = axle torque ÷ pitch radius (r = 0.5·t mm, `forge/facts/units.md`). Axle torque on a follower = motor torque ÷ \|ratio\|. The tooth force is **added** to that axle's simulated radial force (an upper bound: the arena's gear coupling is a kinematic equality, so the sim itself has no tooth force). |
| `open_loop_deg` | G9 | motor degrees per command for the sensorless run (default 360·gear_ratio/pockets_per_rev). Also the G8 mock's degrees per ball. |
| `run_speed_dps` | all | closed-loop motor speed (default 180 deg/s) |
| `control` | G8 | path of the control program, relative to the candidate file |
| `throat_mm` | traces | optional `[x, y, z]` of the hopper throat; or a marker part `marker_throat` (its box centre is used). Default: the outlet centre's x, y at the hopper box floor z. Failure traces log every ball within 3 diameters of it. |

Do not rely on part-part contact (still not simulated). Torque and load are measured on the joint chain, so
a mechanism whose force path runs through unsimulated part-part contact will look lighter than it is.

## What the referee does (exactly; numbers from FITNESS.md unless marked)

**Conditions per seed:** each ball drawn from 15.5–16.5 mm (or the class range in G10), density 1.2 g/cm³,
ball–part μ drawn from 0.30–0.60, collision geometry jittered ±0.2 mm per part. Motor: 45603, actuator torque
limit = stall = 18 N·cm, no-load 185 rpm (both ASSUMED, FITNESS), armature 3.01e-4 kg m² (Pybricks model,
motor.json). The motor's internal Coulomb term from v1 is **removed**: 18 N·cm is an output-shaft figure, so
the actuator torque is the torque the mechanism receives. MuJoCo 4.2.0, dt 0.5 ms, CG solver.

**Controller (closed loop, the arena's own, not your control.py):** each command runs the drive at
`run_speed_dps` until the outlet sensor box counts one ball or 6 s pass. Stall = torque saturated and speed
< 20 % of target (v1 rule, ASSUMED); a stall longer than 0.5 s → reverse 0.3 s → retry, up to 3 retries;
the 4th stall in a command = **unrecovered jam** (reply JAM). Stalls in commands that end otherwise are
**recovered stalls**, counted separately. Arrivals are counted until 0.6 s after the motor stops:
1 = exactly one (OK), 0 = zero (EMPTY), ≥ 2 = double.

**Open loop (G9):** the same, except the drive turns `open_loop_deg` and stops; the sensor is ignored for stopping.

**Stages:**

| stage | load | commands | seeds (ids) | end of a run |
|---|---|---|---|---|
| S1 | 80 balls, 1.5 s settle | 60 | 2 (0, 1) | 60 commands; aborted after 5 zeros in a row (rest counted as zeros) |
| S2 | full fill = clip(fill-test held, 150, 300) poured, 2.5 s settle | until empty or 300 | 5 (100–104) | empty; or 3 EMPTY replies in a row (**stranded** = balls left); or 3 JAMs in a row (dead); or the cap |
| S3 | full fill | until empty (cap = load + 50) | 10 (200–209) | as S2; with `--clips`, 2 s qpos clips before failures |

Fill test (once, S1): pour max(180, 1.25 × box-volume estimate + 10) balls (≤ 320), settle 3 s, count balls at
rest inside the footprint and not more than ¼ d above the hopper box top ("held level full").
The terminal run of EMPTY replies that ends an S2/S3 run is left out of the G2 count only when ≤ 2 balls are
stranded (a nearly empty machine has to answer EMPTY somehow); otherwise those zeros count.

## Gates as implemented (`contract.py`)

| gate | measured | condition | status rules |
|---|---|---|---|
| G1 | unrecovered jams x in n dispense commands (pooled seeds) | x = 0, n ≥ 1500, 3/n ≤ 0.002 | PASS only at S3; PROVISIONAL at S1/S2 when x = 0; x > 0 → FAIL. Bound: rule of three for x = 0, exact Clopper–Pearson (one-sided 95 %) for x > 0 |
| G2 | exactly-one k of n | Wilson 95 % lower bound (z = 1.96) ≥ 0.99 | PASS at S3; at S1/S2 PROVISIONAL if the bound holds, or if n < 385 and k/n ≥ 0.99 (the bound cannot reach 0.99 below n ≈ 381) |
| G3 | fill test; stranded per seed | held ≥ 150 and every S2/S3 seed ends empty or with ≤ 2 stranded | S1: fill part only (PROVISIONAL) |
| G4 | `MjData.actuator_force` of the drive actuator every 0.5 ms substep | peak ≤ 9 N·cm and RMS (motor-on time) ≤ 4.5 N·cm in every run | also reported: p99, RMS over all command time, seconds at the torque limit, and the stricter loads.md check (13.8 N·cm stall → 6.9 / 3.45) as advisory |
| G5 | `mj_rnePostConstraint` → `cfrc_int` of each driven body (drive + followers), every substep; radial = component ⟂ joint axis | peak radial (+ tooth force) ≤ **14 N**; tooth force ≤ **10 N** | limit from `forage/loads.md` (flat radial cap, DERIVED/ASSUMED overhang; tooth 10 N from the 8t safe point, SNIPPET). "Peak" = max of the 5 ms moving mean; the raw substep peak and p99.9 are reported (single-substep spikes come with the CG solver at its iteration cap). Bending moment about the joint origin reported, not gated |
| G6 | ball–part contact penetration, every 10 ms control tick, all runs + fill test | ≤ 0.5 mm | |
| G7 | `legality.py` | no unknown LDraw IDs, no LDraw bbox mismatch, legality ≥ 0.95, every custom part declared | static: PASS/FAIL at any stage. `full_marks` = pass with 0 custom parts |
| G8 | your control.py in `pbmock/` | replies `OK happy 1, OK sad 2, OK angry 3` (5 balls); `OK calm 1, EMPTY` (1 ball); `JAM` (drive blocked; must have commanded reverse) | static. A 4th scenario (blocked until reversed once → `OK joy 1`) is reported, not gated |
| G9 | open-loop S2, 5 seeds | 0 unrecovered jams and Wilson lb ≥ 0.99 | run with S2 (`--g9`, or automatically in `--auto`) |
| G10 | payload classes P2–P7 at S2 (`--payloads`) + P1 = the main S2 | each class passes G1, G2, G4, G5, G6 at S2 | P4 ellipsoid 14×14×7, P5 capsule 8×20, P6 box 12 (sharp edges: rounded edges not modelled), P7 random hull 8–14 vertices ≈ 14 mm; density 1.2 g/cm³ ASSUMED; change parts not implemented (see README) |

**Stage passed** = G1–G8 all PASS or PROVISIONAL at that stage. `--auto` runs S2 only for S1 passers and S3
only for S2 passers. **Contract met** = S3 reached and all ten gates PASS.

## Ranking (`contract.py rank`)

Rank key, sorted ascending (FITNESS order):
`[-gates_passed, -stage, -G9_passed, -payload_classes_passed, jam_ub, -wilson_lb, -(1 - peak/stall), -throughput, part_count]`.
gates_passed counts PASS + PROVISIONAL over G1–G10. Items 2–6 come from the highest stage reached.
Throughput = exactly-one dispenses per minute of command time. The Pareto front is over items 2–6.

## Your control.py (G8)

* Pybricks-style MicroPython: `from pybricks.pupdevices import Motor, ColorSensor` (also `UltrasonicSensor`,
  `ForceSensor`, `ColorDistanceSensor`), `from pybricks.parameters import Port, Stop, Color`,
  `from pybricks.tools import wait, StopWatch`, `from usys import stdin`, `from uselect import poll`; `input()` and
  `sys.stdin.readline()` work too.
* One stdin line per command (an emotion label). Print exactly one reply line per command:
  `OK <emotion> <n>` (n = balls dispensed since start), `EMPTY`, or `JAM`. Other printed lines are ignored.
* The first `Motor` you create is the drive. The mock's machine ejects one ball per `open_loop_deg` of new
  forward travel (the first at half a step) and the ball crosses the sensor 150 ms later for 60 ms
  (reflection 60 vs 8, distance 40 vs 2000 mm). `stalled()` is true after 200 ms of blocked motion.
* Call `wait()` in loops: the clock is virtual and only advances on API calls (1 ms or less each).
* The mock is a protocol check, not physics. The reference program is `seeds/ref_wheel_control.py`.
