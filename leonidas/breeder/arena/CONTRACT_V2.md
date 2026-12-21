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
| G7 | `legality.py` + `selfcontained.py` (to_ldraw.py → connect.py) | no unknown LDraw IDs, no LDraw bbox mismatch, legality ≥ 0.95, every custom part declared; **and (2026-12-21) self-contained: 0 custom parts, connect.py `self_contained` (1 component; motor, hub, sensor connected), a real sensor at the outlet; every G10 change-part class build legal and self-contained; a declared `META["clutch"]` part present** | static: PASS/FAIL at any stage. A report without the self-contained check fails ("report predates the 2026-12-21 rule"). `full_marks` = pass with 0 custom parts. See "Strokes, index models, change parts" |
| G8 | your control.py in `pbmock/` (index model from `META["index"]`: `rotary` default, or `endstop_cycle`) | replies `OK happy 1, OK sad 2, OK angry 3` (5 balls); `OK calm 1, EMPTY` (1 ball); `JAM` (drive blocked; must have commanded reverse) | static. A 4th scenario (blocked until reversed once → `OK joy 1`) is reported, not gated |
| G9 | open-loop S2, 5 seeds | 0 unrecovered jams and Wilson lb ≥ 0.99 | run with S2 (`--g9`, or automatically in `--auto`) |
| G10 | payload classes P2–P7 at S2 (`--payloads`) + P1 = the main S2 | each class passes G1, G2, G4, G5, G6 at S2 | P4 ellipsoid 14×14×7, P5 capsule 8×20, P6 box 12 (sharp edges: rounded edges not modelled), P7 random hull 8–14 vertices ≈ 14 mm; density 1.2 g/cm³ ASSUMED. Change parts (2026-12-21): at most one per class, `META["change_parts"]`; a class whose change-part build fails is FAIL (`failed: ["change_part"]`) even without runs |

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

## Motor 21980

Added 2026-12-21. The user's drive motor is the **LEGO Powered Up / WeDo 2.0 Medium Motor, LDraw `21980.dat`**
(retail 45303; identity: `forage/motor-21980.md`). It has **no rotation sensor**: on a real hub it is a Pybricks
`DCMotor` (`dc()`, `stop()`, `brake()`, `settings()` only). Everything below is **opt-in**: a candidate without
`META["motor"]` (or with `"45603"`) is refereed exactly as before.

### META keys

| key | default | meaning |
|---|---|---|
| `motor` | none (= 45603) | `"21980"` selects the 21980 model and the sensorless controller below |
| `open_loop_s` | required for G9 | seconds of `dc(open_loop_duty)` per command in the open-loop run (G9); also the G8 mock's seconds per ball |
| `open_loop_duty` | 100 | duty in % (Pybricks `dc()` units, −100..100; `drive_direction` −1 flips it) |
| `run_duty` | `open_loop_duty` | duty in % of the closed-loop controller |
| `attempt_s` | 1.275 | seconds per closed-loop attempt; default = (6 s − 3 × 0.3 s) / 4, so 4 attempts and 3 reverse pulses fill the FITNESS 6 s |
| `open_loop_return_s` | 0 | optional reverse pulse (−duty) after each open-loop pulse: a shuttle between two stops |
| `clutch_Ncm` | none | slip clutch: the actuator force limit becomes min(clutch, stall) (any motor). Technic clutch gear: LDraw `76019` ("Gear 24 Tooth Clutch with DkGray Center"; `60c01` is only a "~Moved to 76019" alias). Its slip torque was not looked up or measured here, so the value is yours (ASSUMED unless you cite one). Prefer `META["clutch"]` (per-seed slip from the part, see "Strokes, index models, change parts") |
| `joint_ranges_deg` | none | `{"joint": [lo, hi]}` in degrees: a MuJoCo joint range (end stops) on the drive or a follower (sand3d followers take no range). A drive built as `kind="revolute", range=(lo, hi)` gets its range from the URDF as before |

### Motor model (`motor_21980.json`) — ASSUMED

Same linear DC model as the v2 default: torque = stall × (duty − ω/ω0), clipped to ±stall (or ±clutch), no extra
friction term. **stall 12.39 N cm, no-load 255 rpm (26.70 rad/s), armature 2.37e-4 kg m², 9 V.** These are NOT
21980 measurements: they are the Pybricks model of a sibling Powered Up motor, the BOOST Interactive Motor
(`interactive` in pybricks-micropython `lib/pbio/doc/control/motor_data.py`, 9 V: 4.08 N cm at 171 rpm, 255 rpm
no-load; local copy `sources/pybricks/`), stall taken as the straight line through those two points (= the file's
own Kt V/R − friction). No 21980 torque or speed was found in four web searches; philohome.com (Philo's motor
comparison, which the Pybricks comment cites) cannot be reached from this machine. Measure the real motor before
trusting any 21980 result.

### Controller (the referee's, not your control.py)

* **Closed loop:** `dc(run_duty)` until the outlet sensor box counts a ball (then brake, duty 0) or `attempt_s`
  passes; then `dc(−run_duty)` for 0.3 s and retry, up to 3 retries; then the reply is **JAM**. No motor angle,
  speed, torque or stall is used for control. The reply is OK or JAM, never EMPTY: a sensorless controller cannot
  tell an empty hopper from a blocked drive. The phone must read JAM from a 21980 machine as "no ball: empty or
  jammed". Arrivals are counted until 0.6 s after the motor stops, as before.
* **Outcome label for the statistics (G1/G2, run ends):** the simulation's ground truth, which the hub cannot see.
  A command with no ball is an **unrecovered jam** if the drive was blocked in its last attempt: |ω| below 20 % of
  the free speed at that duty for more than 0.5 s, and not at a joint-range end stop. Otherwise it is a **zero**
  (EMPTY). Runs end as in v2 (3 zeros in a row = stranded, 3 jams in a row = dead). Reports add `replies`,
  `jam_replies_with_free_drive` (JAM replies whose truth was empty) and `retried_commands`.
* **Open loop (G9):** `dc(open_loop_duty)` for `open_loop_s`, then (optionally) `dc(−open_loop_duty)` for
  `open_loop_return_s`, then brake. The sensor is ignored. The outcome is the number of arrivals: one, zero or
  double. A timed pulse has **no jam outcome**: a blocked drive shows up as zeros.
* **Braking:** duty 0 is the model's back-EMF brake (−stall × ω/ω0), i.e. Pybricks `brake()`, not `stop()` (coast).

### Gates

* **G4:** stall = 12.39 N cm from `motor_21980.json` (ASSUMED), so peak ≤ 6.19 N cm and RMS (motor on) ≤ 3.10 N cm.
  The loads.md 45603 advisory is not printed. Consequence: a DC motor starting from rest gives duty × stall, so
  **any duty above 50 % fails the G4 peak at the first start** unless a clutch at or below 6.19 N cm limits it.
* **G7:** `*_21980` must have the LDraw bbox of `21980.dat` (case `u9327c01` + hub `47157`): 60 × 60 × 120 LDU
  = 24 × 24 × 48 mm with studs, or 24 × 22.4 × 48 mm without them (measured; `forge/facts/tools/ldraw_bbox.py` now
  accepts bare IDs and `parts/...` paths). The output (hub `47157`, LDraw position X 0, Y 26, Z −20) is centred across the width on
  the front face (Z = −20 LDU, the bbox minimum), 12.0 mm above the motor's underside. `*_22127` (Control+ Hub) = 72 × 40 × 71.2 mm. Both resolve as known LDraw IDs.
* **G8:** on a 21980 machine the mock's drive port holds a `DCMotor`. **`Motor()` raises OSError (ENODEV), so a
  control.py that uses `Motor()` fails G8.** `DCMotor` has `dc`, `stop`, `brake` and `settings` only; `angle`,
  `run_angle`, `stalled` and the rest raise AttributeError, as on a real hub. The machine ejects one ball per
  `open_loop_s` of forward `dc(open_loop_duty)`, faster or slower in proportion to the duty, the first at half a
  pulse. In the `empty` scenario, `OK calm 1, JAM` is accepted as well as `OK calm 1, EMPTY`. `jam` still needs JAM
  and a reverse command. The reference program is `seeds/ref_wheel_21980_control.py`.
  (Changed for every machine: the mock's `DCMotor` used to be an alias of `Motor`. It is now the real-API class.)
* **G9:** the open-loop run above (5 seeds at S2). Same condition: 0 unrecovered jams (always 0 here) and Wilson
  lb ≥ 0.99.

### End stops and clutches (self-indexing mechanisms)

"Pulse into a hard stop through a slip clutch" is represented as a MuJoCo joint range (on the drive, or on a
follower via `joint_ranges_deg`) plus `clutch_Ncm` as the actuator force limit. For opted-in machines (21980,
`clutch_Ncm` or `joint_ranges_deg`), joint ranges and the gear-coupling equalities get the contact stiffness
(`solref` 0.001 1, `solimp` 0.99 0.999 0.001). With MuJoCo's soft defaults a follower's stop on a light link was
overrun by about 10 degrees. Checked by `tests/test_motor_21980.py` (lever on a 21980, clutch 2.5 N cm, follower stop at
20° = drive 60°):
* at the end of the pulse the drive is at 61.1° and the arm at 20.07°;
* the peak overshoot is drive 65.7° and arm 20.4°;
* |torque| stays at or below 2.5 N cm;
* the return pulse ends on the drive's own 0° stop (0.00°).

**Limits:**
* After the pulse the braked gear train springs back about 4° (drive 56.3°): there is no static friction or
  backlash model. Put a stop on the drive joint where you can.
* The stop is a joint limit, not a part. Part–part contact is still not simulated, so the stop's own load, flex and
  wear are invisible.
* The clutch is an ideal torque cap at the motor output. It has no slip-stick, no heating and no variation between
  units.

### Strokes, index models, change parts

Added 2026-12-21 (referee fixes for shuttle / end-stop machines and for "self-contained, fully built, no weird
external shapes or parts"). All opt-in except the self-contained rule in G7, which applies to every candidate.
Simulation only (rung R3); nothing was built.

#### META keys

| key | default | meaning |
|---|---|---|
| `index` | `"rotary"` | G8 mock index model. `rotary` = the behaviour above (one ball per `open_loop_deg` / `open_loop_s` of forward travel). `endstop_cycle` = the drive is a shuttle between two hard stops, home 0 and drop `stroke_deg` (90 virtual degrees by default): one ball when the drive reaches the drop stop with a loaded pocket, the pocket reloads only back at home. Forward past the drop stop and reverse past home do not move (`stalled()` after 200 ms, as on a hub). Stop-to-stop time `travel_s` = `META["stroke"]["travel_s"]` or 0.75 × `fwd_s` (ASSUMED), scaled by duty; with no `stroke`, `fwd_s` and the duty come from `open_loop_s` / `open_loop_duty` (the older `open_loop_return_s` shuttle keys). The transient-jam scenario releases after ≥ 0.1 s of commanded reverse. A forward-only program (e.g. `ref_wheel_21980_control.py`) therefore fails G8 under `endstop_cycle`, and a shuttle program fails under `rotary` |
| `stroke` | none | `{"fwd_s", "ret_s", "duty_fwd", "duty_ret", "dwell_s"}`: one dispense cycle = `dc(duty_fwd)` for `fwd_s`, brake `dwell_s`, `dc(−duty_ret)` for `ret_s`. `duty_fwd` defaults to `open_loop_duty`, `duty_ret` to `duty_fwd`, `dwell_s` to 0; fwd_s, ret_s > 0, 0 < duty ≤ 100, else the run refuses. No `stroke` = `command_dc` exactly as before |
| `clutch` | none | a real clutch gear: `"76019"` (or `"60c01"`, the LDraw alias of 76019), or `{"part": "76019", "joint": "<drive or follower>"}`. The slip torque is drawn **per seed** from U(2.5, 5) N·cm (source: `forage/loads.md` G1, 2.5–5 N·cm stamped on the part, SNIPPET), from its own RNG stream (seed 7000 + seed, so no other draw changes). On a follower the slip is reflected to the motor as slip × \|ratio\| (as `ratio` = follower/drive, a 1/3 follower gives slip/3 at the motor). The actuator force limit is min(that, stall). The part must be in the build (G7). Other part IDs are refused |
| `clutch_Ncm` | none | still accepted as a fixed override (no per-seed draw). The report lists it under `nonstandard_overrides` |
| `change_parts` | none | `{"P2": ["name_<LDrawID>"], ...}`: at most **one** change part per payload class (G10). `build()` reads `os.environ["LEONIDAS_PAYLOAD"]` (`P1`..`P7`; the main build is P1) and builds the class variant |

#### Stroke controller (21980 machines with `META["stroke"]`)

* **Closed loop:** cycles are repeated until the outlet sensor box has counted a ball by the end of a cycle, or
  the cycles are spent: n_max = min(max_retries + 1, max(1, floor(6 s / cycle_s))), i.e. 4 cycles when a cycle is
  ≤ 1.5 s. No ball after n_max cycles = reply **JAM** (sensorless: empty and blocked look the same, as before).
  The return stroke of each cycle is the FITNESS back-off. Ground-truth label: no ball and the drive blocked in the
  **last** cycle (|ω| < 20 % of the free speed at that duty for > 0.5 s), and **not at a joint-range end stop**,
  = unrecovered jam; otherwise zero. Resting on an end stop is the mechanism working, not a jam.
* **Open loop (G9):** exactly one cycle per command, then brake; sensor ignored; outcome = arrivals.
* Joint ranges and the clutch get the stiff contact parameters (see "End stops and clutches") whenever
  `META["clutch"]` is set, as for `clutch_Ncm`.

#### G7: self-contained (every candidate)

After the build the referee runs `to_ldraw.py` (→ `OUT/model.mpd`, `OUT/ldraw_report.json`) and `connect.py`
(→ `OUT/connect.json`) on the trace, in `selfcontained.py`. G7 now also needs:
* **0 custom parts** (a declared custom part no longer passes G7; before, it only lost `full_marks`);
* connect.py **`self_contained: true`**: one connected component, with the motor 21980, the Pybricks hub and the
  sensor all in it (stud-plane + coaxial Technic heuristic on real LDraw geometry; not a physical build);
* a **real sensor** (26912, 37308 or 37316) whose world bbox lies within 16 mm (one ball diameter, ASSUMED) of the
  outlet marker box: the arena's ideal counting box stands for that sensor, so the part must be on the ball path.

The connect summary (components, floating parts, links, electronics, sensor gap) is in `report.static.self_contained`
and in the G7 value. Old reports without it are re-graded G7 FAIL ("report predates the 2026-12-21 rule").
Do not add parts only to bridge connect.py's graph: it is a heuristic, and a part that touches nothing real is still
a floating part on the bench.

**to_ldraw.py fix (same day):** a part that is also a joint frame (e.g. the base plate a revolute hangs on) is a
trace node with children, and its trace bbox is the union with them, so it was silently dropped from `model.mpd`
(ref_wheel's base plate was missing). `to_ldraw.all_parts()` now adds such parts with their own bbox from the GLB.
Unresolvable ones count as custom and are listed in `joint_parents_unresolved`.

#### G10: change parts

With `--payloads`, each class listed in `META["change_parts"]` (and only those; a class without one reuses the P1
build) is rebuilt with `LEONIDAS_PAYLOAD=<class>` into `OUT/payload_<class>/`. `selfcontained.change_diff` compares
it with the P1 build part by part (name and world bbox, 0.05 mm). It must differ **only** by the declared part
(and P1's own declared change part, if any), the declared part must exist with a known LDraw ID, at most one part
per class. The class build must also pass legality and the self-contained check. Then the class's S2 runs use that
build. Results: `report.static.change_parts[<class>]` and `report.g10[<class>].change`. A failing class build =
G10 FAIL for that class (`failed: ["change_part"]`) and G7 FAIL. The rank item `part_count` adds the number of
declared change parts.

#### Validation (2026-12-21, rung R3, commands in `tests/`)

Test machine `tests/shuttle_21980.py` (+ `tests/shuttle_21980_control.py`): a real-LDraw harness, not a breeding
seed. A 21980 (`drive_21980`) → Axle 3 + 8t pinion → 24t crown (1:3) → Axle 6 → a plate/brick/plate sector
rotor (reach 52 mm) with one 16 mm pocket, swinging 90° between the drive's 0° and 270° range stops on a closed deck; hopper
tube (14 courses, about 8 balls), exit hole, 26912 sensor at the cup, hub 22127 hung on two Axle 12 through brick
columns. 247 parts at P1, 0 custom. Stroke fwd 0.9 s / dwell 0.1 s / ret 0.9 s at 35 % duty (ASSUMED, chosen by
smoke test). Change parts: P1 `pocketwall_3622` (1×3 brick, pocket 16 mm), P2 `pocketwallP2_3002` (2×3 brick, pocket
one stud shorter).

| check | result |
|---|---|
| G8, shuttle control, `--index endstop_cycle` | PASS (normal `OK 1/2/3`, empty `OK, JAM`, jam `JAM`, transient OK) |
| same control, `--index rotary` (old mock) | FAIL (normal `OK happy 1, JAM, JAM`): the blocker, reproduced |
| `ref_wheel_21980_control.py` (forward only) under `endstop_cycle` | FAIL (as it should) |
| shuttle control with return 0.3 s, or forward 0.4 s, under `endstop_cycle` | FAIL (stroke too short to reach the stop) |
| clutch 76019, seeds 0–9 | slip 3.677, 4.429, 3.796, 3.783, 4.261, 2.959, 3.349, 2.788, 4.691, 3.668 N·cm; `60c01` → 76019; on the 1/3 rotor joint the motor limit is slip/3 (MJCF forcerange ±0.0378 at seed 3); `clutch_Ncm` skips the draw; part 3648 refused; no `clutch` = the same cfg object |
| change_diff unit cases | nothing declared but different → FAIL; 2 declared → FAIL; declared but absent → FAIL |
| P2 class build of the shuttle | ok: "change part pocketwallP2_3002 only; class build legal and self-contained" (1 component, sensor gap 0.5 mm). P3 (none declared): identical build, ok |
| synthetic reports | a failing change build → G7 FAIL and G10 class FAIL [change_part]; clutch declared but absent → G7 FAIL |
| `ref_wheel_21980` self-contained (old reference seed) | FAIL: 2 custom parts (`rotor_disc_custom`, `collar_custom`), 5 components, no hub/sensor connected, no real sensor. Re-graded, its old report gets G7 FAIL. Correct under the new rule: it is not a fully built machine |
| shuttle S1 quick (2 seeds, 8 balls, 12 commands; `runs/shuttle_21980_v2_final`) | G7 PASS (legality 0.9973, 0 custom, 1 component of 246 LDraw parts, sensor 0.5 mm from the outlet), G8 PASS; G1 FAIL 3 jams/12, G2 FAIL 9/12, G3 FAIL held 13, G4 FAIL peak 5.34 / RMS 3.62 N·cm (> 3.10), G5 FAIL rotor radial 44.6 N, tooth 13.4 N, G6 FAIL 1.644 mm |
| G10 plumbing: `--stages S1,S2 --force --payloads P2 --seeds-override 1 --full-fill-override 10` (`runs/shuttle_21980_v2_g10`) | "[S2] change part for P2: ok=True"; the P2 S2 job ran on `payload_P2/machine.json` (its balls touch `pocketwallP2_3002`); G7 PASS "change parts 2 declared over 2 class build(s)"; G10 FAIL on the mechanism (P1 S2 dead after 3 jams), P3–P7 not run |
| ref_wheel / ref_wheel_21980 regressions (`tests/regress_quick.py --compare`) | identical to the pre-change baseline (G8 both, v2 closed and open both) |
| `tests/test_strokes_21980.py` (17 checks, about 10 s) | all PASS: the G8 matrix above again; `endstop_cycle` timing from `open_loop_s` when there is no `stroke` (PASS); unknown `index` refused; `stroke_spec` defaults and refusals; clutch draws (same 10 values as above), alias, follower ratio (seed 3: motor limit 0.01261 N m = 3.783 / 3), override, refusal; **G9 open loop on the shuttle, seed 0, 8 balls, 8 commands: 8 × `one`, 1 cycle each, 2.50–2.54 s per command** |
| `tests/test_motor_21980.py` after these changes | 19/19 PASS (unchanged) |
| standalone `to_ldraw.py` + `connect.py` on `runs/shuttle_21980_v2_final/export` | 246 real, 0 custom, 0 unmatched, max fit error 0.06 LDU; connect: 1 component (246/246), 359 stud + 12 Technic links, motor/hub/sensor connected, `self_contained: true` |

The shuttle's mechanism results are the referee working, not a dispenser: its jams are ball 2 caught between the
pocket wall and the cover edge, and a 2-ball arch in the 24 mm tube. The plumbing (index model, stroke loop, JAM
labelling, change-part builds, self-contained G7) is what was validated.

**Limits:** connect.py is a heuristic (no clutch power, no friction fit); 16 mm sensor gap, 0.75·fwd_s travel time
and the 0.1 s transient-jam release are ASSUMED; the clutch is still an ideal torque cap, now with a per-seed slip
value; change parts are compared by name and bbox, so a part renamed between builds counts as a difference.
