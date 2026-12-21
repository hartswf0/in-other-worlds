# LEONIDAS breeder arena: the fitness harness for gumball machines

A deterministic MuJoCo harness that builds a candidate sand3d program, turns it into a physics model the
harness controls, pours gumballs into it, sends it "dispense" commands like a phone + Pybricks program
would, and reports how often exactly one ball came out, with failure traces and a video.

Everything here is **SIMULATION**. Nothing was built or run on real LEGO. The candidate contract is in
[CONTRACT.md](CONTRACT.md).

## v2 referee (FITNESS.md) -- added 2026-12-20

v1 (below) screened 20 commands x 3 seeds with 60 balls. That cannot see a realistic jam rate: with 60
dispenses and 0 jams, the 95 % upper bound on the jam probability is still 3/60 = 5 %. v2 implements
`breeder/FITNESS.md` as code. Candidate rules: [CONTRACT_V2.md](CONTRACT_V2.md).

| file | role |
|---|---|
| `evaluate_v2.py` | CLI: build, static gates (G7 legality, G8 phone loop), fill test, staged runs S1/S2/S3 (+ G9 open loop, G10 payload classes), parallel seeds, `report.json` with the verdict; partial results per finished seed in `partial_<stage>.jsonl` |
| `sim2.py` | v2 episode: the FITNESS controller (stall > 0.5 s, reverse 0.3 s, 3 retries, unrecovered jam), screen and empty-the-hopper runs, torque and axle-load logging every 0.5 ms substep, failure traces, payload shapes |
| `contract.py` | the verdict: per-gate PASS / PROVISIONAL / FAIL / NOT_RUN per stage, Wilson and rule-of-three bounds, lexicographic rank key, Pareto front (`contract.py rank`) |
| `g8.py`, `pbmock/` | G8: a fake `pybricks` package (Motor, ColorSensor, UltrasonicSensor, ForceSensor, hubs, wait, StopWatch) + `usys`/`uselect` stdin with a virtual clock and a scripted machine stub |
| `seeds/ref_wheel_control.py` | reference Pybricks control program (protocol `OK <emotion> n` / `EMPTY` / `JAM`) |
| `runs/ref_wheel_v2/` | validation run of `seeds/ref_wheel.py`: `report.json`, `traces/*.json`, `partial_*.jsonl` |

```bash
cd /home/user/in-other-worlds/leonidas/breeder/arena; PY=/home/user/s3dvenv/bin/python
$PY evaluate_v2.py CANDIDATE.py --upto S1              # the screen every phenotype gets
$PY evaluate_v2.py CANDIDATE.py                        # --auto: S1 -> S2 (+G9) if passed -> S3 if passed
$PY evaluate_v2.py CANDIDATE.py --stages S2 --force --g9 --reuse-machine --jobs 10
$PY evaluate_v2.py CANDIDATE.py --stages S2 --force --payloads P2,P3,P4,P5,P6,P7 --reuse-machine
$PY contract.py runs/CANDIDATE_v2/report.json           # verdict table
$PY contract.py rank runs/*_v2/report.json              # ranking + Pareto front
$PY g8.py my_control.py --deg-per-ball 90               # G8 alone (0.3 s)
```

How each FITNESS item is measured (details and limits in CONTRACT_V2.md):

* **Jams (G1):** a command is an unrecovered jam after the 4th stall (3 retries failed). Recovered stalls are
  counted separately. Bound: rule of three (3/n) at 0 jams, exact Clopper-Pearson otherwise.
* **Exactly one (G2):** Wilson 95 % lower bound. Zeros, doubles, jams counted separately.
* **Capacity (G3):** fill test + S2/S3 runs until the hopper is empty; a run ends after 3 EMPTY replies in a
  row and the balls left are **stranded**.
* **Torque (G4):** `MjData.actuator_force` of the drive every substep: peak, p99, RMS (motor-on), time at the
  limit. The motor is the FITNESS 45603: 18 N cm stall = actuator limit, 185 rpm (ASSUMED, search snippets).
* **Axle / mount load (G5):** `mj_rnePostConstraint` -> `cfrc_int` of every driven body (drive + gear
  followers) every substep -> force perpendicular to the joint axis. Peak = max of the 5 ms moving mean (raw
  substep peak and p99.9 also reported). Gear tooth force = torque / (0.5 t mm) from `META["gears"]`, added to
  that axle's radial force. Limit 14 N radial, 10 N tooth from `forage/loads.md` (DERIVED / SNIPPET;
  FITNESS said 20 N ASSUMED until loads.md existed).
* **Failure traces:** per run `traces/<stage>_<ctrl>_<payload>_seed<k>.json`: time, command, the top 3
  contact pairs by normal force, a 1 s trace (100 control ticks: |torque| max, torque mean, speed, radial
  force, duty), every ball within 3 diameters of the throat (position, speed, size) and how many are at rest
  (arch detection). Kinds: unrecovered_jam, zero, double, recovered_stall, lost, plus one `torque_peak` and
  one `load_peak` snapshot per run (the worst moment, so G4/G5 failures have a cause too). `--clips` saves
  2 s of poses before failures (S3) as npz for `render.py`.

### v2 validation on `seeds/ref_wheel.py` (SIMULATION, 2026-12-20/21)

Run: `evaluate_v2.py seeds/ref_wheel.py --stages S1` then `--stages S2 --force --g9 --reuse-machine --jobs 10`.
Report: `runs/ref_wheel_v2/report.json`. S3 was **not run** (wall time, below).

| | S1 (80 balls, 60 cmds, 2 seeds) | S2 (full fill, until empty, 5 seeds) | G9 open loop at S2 (5 seeds) |
|---|---|---|---|
| loaded per seed | 80 | 144-147 poured as 150 (3-6 spilled during the pour) | 145-147 |
| dispense commands | 120 | 711 | 714 |
| exactly one / zero / double / unrecovered jam | 120 / 0 / 0 / 0 | 692 / 19 / 0 / 0 | 612 / 66 / 36 / 0 |
| Wilson 95 % lower bound | 0.969 | **0.959** | 0.830 |
| jam upper bound (rule of three) | 0.025 | 0.0042 | 0.0042 |
| recovered stalls | 0 | 1 | 0 |
| balls lost outside the outlet ("free balls"), during commands | 0 | 5 (plus 20 spilled during the pour) | 3 (plus 20 spilled during the pour) |
| stranded per seed (balls left when 3 EMPTY replies in a row) | n/a | 15, 1, 13, 1, 3 | 16, 4, 5, 13, 5 |
| drive torque peak / p99 / RMS motor-on (N cm) | 11.34 / 6.32 / 1.91 | **18.00** (= stall) / 9.06 / 2.48; 0.38 s at the limit | 18.00 / 9.76 / 2.72; 0.71 s at the limit |
| drive-axle radial force, 5 ms peak / raw substep peak / p99 (N) | 16.3 / 61.3 / 3.6 | **21.2** / 98.1 / 4.3 | |
| max ball-part penetration (mm) | 0.34 | 0.36 | |
| throughput (exactly-one per minute of command time) | 53.6 | 43.0 | |
| wall time on this machine | 467 s | 2524 s (S2 + G9 together, 10 processes) | |

Fill test: 180 poured, **141 held** level full, 19 heaped above the rim, 20 fell out.
Static: legality 0.994; `motor_body_45603` carries an ID LDraw does not know (the LDraw number of the motor is 54696 per
`forage/phone.md`), 2 custom parts (rotor disc, collar), declared. G8: the reference control program answers all three
gated scenarios and the jam-recovery scenario (0.3 s wall).

Verdict at S2 (`contract.py runs/ref_wheel_v2/report.json`): **3 of 10 gates** (G1 PROVISIONAL, G6 PROVISIONAL, G8 PASS).
G2 FAIL (19 zeros, every one within the last 10 commands of its run: the last balls rest in the hopper's corners and
on the collar where no pocket reaches them), G3 FAIL (holds 141 < 150; 13-15 balls stranded in 2 seeds), G4 FAIL (the drive hit the 18 N cm
limit for 0.38 s in total without a 0.5 s stall, so the controller never reversed), G5 FAIL (21.2 N > 14 N),
G7 FAIL (unknown ID 45603), G9 FAIL (open loop: 66 zeros, 36 doubles), G10 FAIL (only P1 run).
Rank key `[-3, -2, 0, 0, 0.004219, -0.95864, -0.0, -42.961, 111]`.
The v1 arena scored the same machine 1.0 (60/60 exactly one over 3 seeds); S1 alone also looks perfect (120/120).
S1 already fails G4 (11.3 N cm peak) and G5 (16.3 N); only the empty-the-hopper stage shows the stranding,
the end-of-hopper zeros, the free balls and the drive reaching the 18 N cm limit.

Jam path check (`tests/jam_wheel.py`, S1 dev run, 1 seed, 5 commands; `runs/jam_wheel_v2_dev/`): 3 unrecovered
jams in 3 commands, run ended "dead" (3 in a row), G1 FAIL, 3.8 s at the torque limit, radial p99 31.6 N.
Before the "timeout inside a retry cycle = jam" rule the same machine was reported as 5 zeros (EMPTY):
the PI speed loop takes about 1 s to re-saturate after each reverse, so only 3 stalls fit in 6 s.

Speed (this container, 4 cores, shared with other agents' jobs; load average 15-30 during the runs):
the instrumentation (`mj_rnePostConstraint` every substep) costs about 3 % (1.78 vs 1.83 CPU s per 1000 steps
with 150 balls). An S2 seed of ref_wheel is about 180-220 s of simulated time and about 650 CPU s; with the
machine to itself S2 (5 seeds) should take about 15-20 min on 4 cores and S3 (10 seeds) about 30-40 min
(estimates from CPU time, not measured). Here S2 + G9 took 42 min of wall time.

### v2 limits (what this referee does not do yet)

* **S3 not run** for ref_wheel; G10 payload classes P2-P7 were only smoke-tested (10 objects, 1 seed:
  P4 lentils and P7 hulls load, settle, dispense and are counted). Change parts for G10 are not implemented
  (each class runs the same candidate).
* Part-part contact is still not simulated: gear teeth, cams and a rotor sitting on the deck do not carry load
  in the sim, so the axle force includes only what the joint carries. The bending moment is about the sand3d
  joint origin, not the real bearing face, so it is reported, not gated.
* G5 "peak" is the max of a 5 ms moving mean; single-substep spikes up to 98 N appear when the CG solver hits its
  100-iteration cap with a ball pinched between the rotor and the collar (seen at 18.16 s in a dev run: 38 N on
  one ball-rotor contact with 0.026 mm penetration). Whether such pinches are real loads is not settled.
* G6 penetration is sampled every 10 ms control tick, not every substep.
* The S1/S2 runs above were made before two fixes: failure traces for zeros now capture the 1 s window at the
  timeout (the S2 zero traces show the motor-off window after the command), and per-run `torque_peak`/`load_peak`
  snapshots now exist (absent from this report). Neither changes the counts.
* All motor, ball, friction and load numbers are ASSUMED or SNIPPET-sourced as marked in FITNESS.md, motor.json
  and forage/loads.md. Nothing was built.

## Files

| file | role |
|---|---|
| `CONTRACT.md` | what a candidate program must define |
| `evaluate.py` | CLI: load, legality, parallel runs (seeds x modes + fill test), aggregate, `metrics.json`, optional video |
| `build_candidate.py` | stage 1, run in a subprocess with a timeout: import the candidate, `build()`, export URDF + GLB + trace |
| `loader.py` | stage 2: parse sand3d's URDF (visual meshes only), collision by convex decomposition, mass/inertia, markers, drive, mimic |
| `mjcf.py` | machine + per-seed randomisation -> MJCF string (balls, floor, motor actuator, equality couplings) |
| `sim.py` | one episode: settle, K commands (closed or open loop), metrics, traces; fill test; capacity estimate |
| `legality.py` | LEGO-grid legality score |
| `render.py` | recorded run -> 960x720 H.264 MP4 + PNG still (MuJoCo offscreen, EGL then OSMesa) |
| `motor.json` | motor model (cited, see below) |
| `seeds/ref_wheel.py` | REFERENCE SEED: a plain motorized pocket-wheel dispenser |
| `tests/gear_wheel.py` | harness test: same machine through an 8t->24t gear pair (URDF mimic -> MJCF equality) |
| `tests/jam_wheel.py` | harness test: rotor too thin, balls wedge under the guard (must report jams + traces) |
| `runs/ref_wheel/` | reference result: `metrics.json`, `run.mp4`, `still.png`, `machine.json`, `model_*.xml`, `rec_closed_seed0.npz`, `export/` |
| `runs/gear_wheel_quick/`, `runs/jam_wheel_quick/` | the two harness tests, `--quick` |
| `cache/decomp/` | convex decompositions keyed by mesh hash (re-used across candidates) |

## Setup (done in this container on 2026-12-20)

```bash
/home/user/s3dvenv/bin/pip install coacd trimesh rtree vhacdx imageio imageio-ffmpeg   # coacd 1.0.14, trimesh 5.2.5
apt-get install -y --no-install-recommends libegl1 libegl-mesa0 libgl1-mesa-dri libosmesa6   # offscreen GL
```
Before the apt step neither `MUJOCO_GL=egl` nor `osmesa` worked ("PyOpenGL found no EGL library";
"OSMesaCreateContextExt ... not found"). After it, EGL works (renderer string: `llvmpipe (LLVM 20.1.2)`,
Mesa 25.2.8, i.e. software GL); OSMesa still fails inside PyOpenGL 4.0.0
(`'NoneType' object has no attribute 'OSMesaGetCurrentContext'`). The three.js / headless-Chromium
fallback was therefore **not built**.

## How to run

```bash
cd /home/user/in-other-worlds/leonidas/breeder/arena
PY=/home/user/s3dvenv/bin/python
$PY evaluate.py seeds/ref_wheel.py              # full: 3 seeds x 20 commands x {closed, open} + fill test
$PY evaluate.py seeds/ref_wheel.py --video      # + runs/ref_wheel/run.mp4 and still.png
$PY evaluate.py CANDIDATE.py --quick            # 1 seed, 8 commands, closed loop + fill test
$PY evaluate.py CANDIDATE.py --seeds 5 --commands 30 --balls 80 --modes closed --no-fill --out DIR
$PY render.py runs/ref_wheel/rec_closed_seed0.npz out.mp4 --still out.png
$PY loader.py CANDIDATE.py WORKDIR              # load only (prints decomposition stats)
$PY legality.py WORKDIR/machine.json            # legality only
```
Output: `runs/<candidate stem>[_quick]/metrics.json`. The process prints a short summary JSON.
Seeds run in parallel (`--jobs 4`, one process per (mode, seed) and one for the fill test).

### Measured speed (this container: 4 cores, 15 GiB)

| run | wall seconds (`seconds_per_eval`) |
|---|---|
| full eval of `ref_wheel` (load + legality + 3 closed + 3 open runs of 20 commands + fill test) | **70.7** (sim part 69.0) |
| same, plus `--video` (render 721 frames, software GL) | 157 in total (`time`) |
| `--quick` `ref_wheel` (1 seed x 8 commands closed + fill test) | 19.3 |
| `--quick` `ref_wheel` without fill test | 17.0 |
| `--quick` `gear_wheel` (with fill test) | 17.6 |
| `--quick` `jam_wheel` (a jammed machine: every command runs to its 6 s timeout, then the run aborts) | 45.5 |

One 20-command run of `ref_wheel` simulates about 24–32 s of machine time in 29–40 s of wall time
(timestep 0.5 ms, 60 balls). A jammed machine is the slow case: each failed command costs 6.6 s of
simulated time, so the run is aborted after 3 consecutive stuck jams (see `aborted_after_cmd`).
First load of a new non-convex part costs extra: CoACD took 72 s for the rotor disc + collar of
`ref_wheel` (cached afterwards).

## Pipeline

1. **Build** (`build_candidate.py`, subprocess, timeout 180 s): import the file, require `build()` and
   `META`, export `machine.urdf` (+ `machine_meshes/*.obj`), `machine.glb` and its trace.
2. **Convert** (`loader.py`): parse the URDF ourselves. sand3d writes visual meshes in link frames, one
   link per moving part/group, joints with origin/axis, `<mimic>` for `follows`. Per part:
   * **collision**: if the part's convex hull sticks out of the mesh by ≤ 0.5 mm, one hull; else CoACD with
     thresholds 0.05, 0.02, 0.01 until the pieces stick out by ≤ 0.5 mm (best kept otherwise); else V-HACD
     (trimesh + vhacdx); else boxes from a voxelisation. "Sticks out" = max over 300 surface samples +
     vertices of each piece of the distance outside the original mesh (trimesh signed distance). The method
     and the measured protrusion are recorded per part (`collision_method`, `collision_protrusion_mm`) and
     the maximum in `load.stats.max_protrusion_mm`. MuJoCo collides each piece as a convex mesh.
   * **mass**: mesh volume x 1040 kg/m³ (ABS, solid); inertia from the mesh; summed per link with the
     parallel-axis rule and written as `fullinertia`.
   * parts named `marker_*` become regions (hopper, outlet) and leave the model.
3. **MJCF** (`mjcf.py`): base link welded to the world; one body per moving link with a hinge/slide;
   collision pieces inlined as mesh vertices (so per-seed part jitter is baked in); the visual OBJ meshes as
   non-colliding geoms; floor plane; outlet sensor site; balls as free spheres; mimic -> `<equality><joint
   polycoef="offset multiplier ...">`; the motor as a `general` actuator on `drive`.
4. **Episodes** (`sim.py`) and **aggregation** (`evaluate.py`).

### Physics settings

| setting | value | why |
|---|---|---|
| timestep | 0.5 ms, `implicitfast`, Newton solver | sweep below |
| contact `solref` / `solimp` | 0.001 s (= 2 x timestep, the MuJoCo minimum), damping ratio 1 / `0.99 0.999 0.001 0.5 2` | stiffest stable contacts |
| fill test solver | PGS, 30 iterations | Newton took 46.8 s vs 12.1 s for 177 balls x 3 s (measured, 1 ms step) |
| collision filter | machine geoms `contype 1 conaffinity 0`, balls `1 1` | balls touch parts, balls and floor; parts never touch parts |
| friction | one sliding coefficient per seed for every geom, torsional 0.002 | `condim 3` (no rolling resistance) |
| ball restitution | none (critically damped contacts) | MuJoCo soft contacts; real gumballs bounce |

Contact sweep on `ref_wheel` (8 closed commands, seed 0; run **before** the motor back-EMF bug below was
fixed, so only the penetration column is meaningful): timestep / solref -> max ball-part penetration:
1 ms / 4 ms -> 0.611 mm; 1 ms / 2 ms -> 0.365–0.372 mm; 2 ms / 4 ms -> 0.913 mm; 0.5 ms / 1 ms -> 0.175 mm.
With the final settings the reference's worst penetration over 6 runs is 0.389 mm, all at initial impacts.

## Controllers (what a "dispense" command does)

Motor model (`motor.json`): linear DC motor on the `drive` joint,
`torque = 0.1596 N·m x duty - 0.00833 N·m/(rad/s) x speed`, clipped to ±0.1596 N·m, plus a Coulomb
friction loss of 0.0214 N·m and a reflected rotor inertia (armature) of 3.01e-4 kg·m². Net: stall
0.138 N·m, no-load 16.6 rad/s (951 deg/s). Duty is updated every 10 ms (`control_dt`).

* **closed** (like a Pybricks `run(speed)` loop watching a sensor): speed PI with feed-forward
  (`duty = speed/omega0 + friction/tau + 0.5(err)/omega0 + 5∫err/omega0`, clipped to ±1); run at
  `META.run_speed_dps` (default 180) until the outlet sensor counts a ball, then brake (duty 0, i.e.
  back-EMF braking like `motor.brake()`); if nothing in 6 s (`cmd_timeout`) the command ends as a timeout.
  **Stall/jam**: duty saturated (|duty| ≥ 0.99) while speed < 20 % of target for more than 0.5 s
  (`jam_s`, the "X" of the task) = one jam event; the closed controller then reverses for 0.3 s and goes
  on (an unjam attempt), the open one just keeps pushing.
* **open** (no sensor in the loop): turn `META.open_loop_deg` motor degrees (default
  `360 x gear_ratio / pockets_per_rev`) with a speed-limited P controller (8 /s, same speed cap), stop
  within 1.5°, brake.

For both, balls are counted from the command's start until 0.6 s (`settle_after`) after the motor stops.
Before the first command the balls settle 1.5 s with the motor braked; balls that reach the outlet then
are `leaked_before_start`.

## Metrics (per run, in `metrics.json` -> `runs[]`; mean/worst over seeds in `summary`)

| metric | definition |
|---|---|
| `exactly_one_rate` | fraction of the K commands during which exactly 1 ball was counted |
| `zero_rate` | fraction with 0 balls (includes timeouts and aborted commands) |
| `double_rate` | fraction with ≥ 2 balls |
| `jams` | number of stall events (see above); `commands_with_jam` = commands with ≥ 1 |
| `aborted_after_cmd` | if 3 consecutive commands were jammed zeros with < 30° of motor travel, the run stops there and the rest count as zero |
| `mean_seconds_per_dispense` | mean, over commands that delivered ≥ 1 ball, of time from command start to the first ball counted |
| `seconds_per_ball_overall` | total command time (incl. timeouts and the 0.6 s windows) / balls dispensed |
| `balls_dispensed`, `balls_remaining`, `balls_lost` | counted at the outlet / still in the machine / left the machine elsewhere (centre outside the machine's x-y bounding box + 2 mm, or below z = -10 mm) |
| `max_penetration_mm` (+ pair, time) | deepest ball-part contact penetration seen at any 10 ms tick; `physics_failure` = it exceeded **0.5 mm**; `penetration_fail_ticks` counts ticks above 0.5 mm; first 10 events listed |
| `max_ball_ball_penetration_mm` | same between balls (reported, not scored) |
| `parts_count` | parts in the machine (markers excluded) |
| `legality` | LEGO-grid legality score (below) |
| `capacity.from_volume` | hopper box volume x 0.58 / mean ball volume (packing fraction ASSUMED: random packing of spheres is about 0.55–0.64; walls lower it) |
| `capacity.fill_test` | pour 1.25 x the volume estimate + 10 balls (cap 260) on a grid in and above the hopper, settle 3 s, count balls at rest inside the machine's x-y box, above z = d, and no higher than the hopper box top + d/4 (`held_level_full`); also `heaped_above_rim`, `fell_out` |
| `fitness` | a suggested scalar, not a requirement: `0.5(mean + worst exactly_one_rate, closed) - 0.1 min(1, jams per command) - 0.2 [any physics failure] - 0.2 lost fraction` |

**Failure traces** (`runs[].traces`): one entry for every command that was not exactly one ball, had a jam
or lost a ball: command index, start time, outcome, ball count, each jam (time, motor degrees so far, the
three labelled contact pairs with the largest summed normal force at that moment), the *decisive* moment
(second ball counted, or timeout) with the same pair list, and a one-line text, e.g.
`no ball at the outlet within 6.0 s; motor turned 81 deg; 3 jam(s): stalled at the torque limit > 0.5 s
(first at t=3.2 s, hardest contact [('ball6', 'guard_plate4x4_3031', 10.0864)]); ...` (from `jam_wheel`).
`runs[].per_command` has every command's outcome, time to first ball, motor degrees and jams.

### Legality score (`legality.py`)

Per part (markers excluded), from its bounding box in its own link frame at rest (the base's frame is the
world; a moving link's frame is its joint origin), with "on a lattice" meaning within 0.05 mm:

* **dims**: a part whose name carries an LDraw ID known to `parts.csv` or to `ldraw_bbox.py` scores 1 if its
  sorted extents equal the LDraw bounding box (LDU x 0.4 mm; or with the 4-LDU stud height removed)
  within 0.25 mm, else 0. Parts without an ID: fraction of the 3 extents on the 0.8 mm lattice.
* **xy**: each of the bbox centre's x and y on the 4 mm half-stud lattice = 1, on 0.8 mm = 0.5, else 0.
* **z**: bbox bottom on the 3.2 mm plate lattice = 1, 1.6 mm = 0.75, 0.8 mm = 0.5, else 0.

Part score = mean of the three; `legality` = mean over parts. Also reported: `ldraw_id_fraction`,
`ldraw_dims_match_fraction_of_ided`, mismatches, unknown IDs, joint origins on the lattice, the 10 worst
parts. It is a geometric heuristic: it does not check that parts connect, are supported or hold together
(the reference's guard plate floats 0.8 mm above the rotor and scores fine).

### Robustness

Each seed s draws (generator seeded `1000 + s`): one ball-size factor in [0.97, 1.03] applied to every
diameter (diameters themselves uniform in META's range), one friction coefficient in [0.3, 0.6] for all
geoms, and a rigid offset in [-0.2, 0.2] mm per axis per part applied to that part's collision pieces
(visual meshes are not moved). The same seed gives the same draws in closed and open mode. `summary.<mode>`
gives `mean`, `worst` (min for `exactly_one_rate`, max for the bad-is-high ones) and `per_seed`.
Determinism: two runs of `--quick --no-fill` gave identical per-command results and penetration
(checked), and the quick run's 8 commands equal the first 8 of the full run's seed 0.

## Reference seed `seeds/ref_wheel.py`

A horizontal pocket wheel under a square brick hopper: base of four Plate 8x8 (41539); three courses of
2x2 brick columns (3003); a deck of stock plates with a 4x4-stud exit hole; a rotor disc D80 x 19.2 mm
(custom) with 4 pockets D19.2 on r = 28 mm on an Axle 4 (3705), directly on the motor (`drive`, +Z); a
custom collar plate round the rotor; a Plate 4x4 (3031) shear guard 0.8 mm above the rotor over the exit;
8 courses of 1xN bricks as hopper walls (inner 96 x 96 mm); markers for the hopper and for an outlet cup
under the exit hole between two 1x4 brick walls (3010). Studs are not modelled. Motor body
"motor_body_45603" is a 24 x 40 x 24 mm box: those dimensions are ASSUMED (phone.md gives the SPIKE
Medium motor's LDraw envelope as 24 x 32 x 71.6 mm; the box was not updated).

Result (`runs/ref_wheel/metrics.json`, full eval, 3 seeds, friction drawn 0.456 / 0.484 / 0.414, size
factor 1.006 / 0.971 / 0.991):

| | closed loop (mean / worst) | open loop, 90° per command (mean / worst) |
|---|---|---|
| exactly_one_rate | 1.00 / 1.00 | 0.95 / 0.95 |
| zero_rate | 0 / 0 | 0.05 / 0.05 (command 0 in every seed: the first pocket passing the exit was empty) |
| double_rate | 0 / 0 | 0 / 0 |
| jams | 0 / 0 | 0 / 0 |
| mean_seconds_per_dispense | 0.541 / 0.562 | 0.325 / 0.397 |
| balls lost | 0 | 0 |
| max penetration mm | 0.303 / 0.389 (no physics failure) | 0.239 / 0.306 |

Capacity: volume estimate 119 balls (hopper box 440 cm³), fill test 138 held level-full of 159 poured
(11 heaped above the rim, 10 fell out); META claim 100. Parts 111 (109 single hulls, 2 CoACD: collar 31
pieces at threshold 0.01, 0.351 mm; rotor 143 pieces, 0.178 mm). Legality 0.994 (`ldraw_id_fraction`
0.982; the only unknown ID is 45603, the motor, which is not in the 2023-01-30 LDraw snapshot under that
number). Video: `runs/ref_wheel/run.mp4` (24.0 s, 721 frames, h264 yuv420p 960x720, moov atom before
mdat = faststart), closed loop seed 0; still `runs/ref_wheel/still.png`. The reference is easy on purpose;
its perfect closed-loop score means the harness can say "works", not that the design is good.

Harness tests (`--quick`, seed 0, 8 commands):
* `tests/gear_wheel.py` (8t on the motor, rotor follows with ratio -1/3): exactly_one 1.0, motor turned
  ~270° per ball (rotor 90°), so the mimic coupling and torque transmission work.
* `tests/jam_wheel.py` (rotor 9.6 mm thick): exactly_one 0.0, zero 1.0, 12 jams in 4 commands, aborted
  after command 4; every trace names `ball6` wedged between `guard_plate4x4_3031` (~10 N) and
  `rotor_disc_custom`.

## Numbers and where they come from

| number | status |
|---|---|
| ball diameters 15.5–16.5 mm, ±3 %, friction 0.3–0.6, ±0.2 mm jitter, 60 balls, 20 commands, 3 seeds, 0.5 mm penetration limit | task specification |
| ball density 1.2 g/cm³ | ASSUMED (task) |
| ABS density 1.04 g/cm³, solid parts | task / ASSUMED solid |
| LEGO unit facts (stud 8 mm, plate 3.2, brick 9.6, LDU 0.4 mm), part bounding boxes | `forge/facts/units.md`, `parts.csv`, `tools/ldraw_bbox.py` (VERIFIED geometry of the LDraw library, per those files) |
| motor: stall 0.138 N·m net, no-load 16.6 rad/s, friction 0.0214 N·m, inertia 3.01e-4 kg·m² at 7.2 V | CITED (derived): Pybricks `technic_m_angular` model data in `pybricks-micropython/lib/pbio/doc/control/motor_data.py` + the formulas of `motor_model.py` `make_model()`, read in the local clone at commit 922d142 (2026-11-26) made by the phone forager (`forage/phone.md`, source S3); I ran the formulas myself. Linear DC model and 7.2 V battery: ASSUMED |
| control period 10 ms, PI gains, jam threshold 0.5 s, reverse 0.3 s, timeout 6 s, 0.6 s count window, 1.5 s settle | ASSUMED (harness design) |
| packing fraction 0.58 | ASSUMED |
| contact parameters | chosen by the measured sweep above |
| motor body box 24 x 40 x 24 mm in the reference | ASSUMED |
| all metrics, timings, protrusions | MEASURED in this container (runs listed above) |

## What the simulation cannot represent (limits)

* **Clutch power and assembly**: every link is one rigid body; studs do not hold, slip or pop; a machine
  that would fall apart, flex or creep is scored as if glued. Floating parts are allowed.
* **LEGO tolerances**: parts are nominal LDraw boxes (bodies only in the reference); real bricks have about
  0.1 mm play and mould variation. The ±0.2 mm jitter moves whole parts rigidly, collision only.
* **Part-on-part contact**: machine parts never collide with each other. Gear teeth, cams, ratchets,
  clutches, a rotor rubbing its housing, axle friction in holes: none is simulated. Gear trains are lossless
  kinematic couplings (mimic -> joint equality) with no backlash.
* **Motor**: linear DC curve at a fixed 7.2 V with Coulomb friction; no battery sag, current or thermal
  limit, gearbox backlash or compliance, encoder quantisation; the controller is a PI imitation of a
  Pybricks loop, not Pybricks' observer-based controller. LEGO's own sheet (18 N·cm stall, 185 rpm, seen
  only as a search snippet by the phone forager) differs from the Pybricks model.
* **Gumballs**: rigid spheres of uniform density, no bounce (critically damped contacts), no rolling
  resistance, no stickiness, humidity, wear, deformation or breakage; soft-contact penetration of up to
  ~0.4 mm on impacts is a solver artefact.
* **Geometry**: collisions use convex pieces that may stick out of the visual mesh by up to the reported
  protrusion (≤ 0.5 mm target, checked by sampling, not proved); visual and collision meshes can differ
  slightly; studs are not modelled unless the candidate models them.
* **Sensor**: idealised: a ball counts when its centre enters the outlet box; no reflection edge, latency,
  noise, or missed fast balls; the counted ball is removed 0.3 s later (the cup never fills up).
* **Phone link**: commands are instantaneous; no Bluetooth latency or dropped messages.
* **Environment**: base welded to the world (no tipping, vibration or a hand shaking the machine).
* **Video**: rendered from the same simulation with software GL; translucency of the hopper walls is a
  rendering choice.

## Bugs found while building this (fixed, recorded for honesty)

* The motor's back-EMF term was silently ignored at first: a MuJoCo `general` actuator needs
  `biastype="affine"`. The motor then accelerated without a speed limit and the speed loop oscillated
  (±600 deg/s); the reference showed 23–35 % doubles. Fixed; a step test now settles at duty x no-load
  speed.
* CoACD at threshold 0.05 alone gave pieces sticking out by 1.6 mm (rotor) and 2.2 mm (collar); a ball
  was held at 11 N against the rotor in one run. Hence the adaptive thresholds and the protrusion check.
* Contact softness at 1 ms / solref 4 ms gave up to 0.6 mm penetration; hence 0.5 ms / 1 ms.

## Sources opened for this work

* sand3d docs on disk: `/home/user/Sandflow-ai/sand3d/docs/api.md`, `AGENTS.md`, `llms.txt`,
  `programs/washing_machine.py`.
* LEONIDAS facts: `/home/user/in-other-worlds/leonidas/forge/facts/units.md`, `parts.csv`,
  `tools/ldraw_bbox.py`.
* `/home/user/in-other-worlds/leonidas/breeder/forage/phone.md` (absent when this work started; read once
  it existed, re-checked at the end: unchanged, mtime 2026-12-20 21:39 UTC) and the Pybricks clone it
  refers to: `/tmp/claude-0/s/647365824121/scratchpad/src/pybricks-micropython/lib/pbio/doc/control/`
  `motor_data.py` and `motor_model.py` (commit 922d142; a temporary scratch clone that may be cleared;
  upstream repository github.com/pybricks/pybricks-micropython, not opened in a browser by me). Copies
  with the repository LICENSE are kept in `sources/pybricks/`.
  No web page was opened by the arena builder; no video was watched.

## Motor 21980

Added 2026-12-21 (arena integrator). The user's drive motor is the **LEGO Powered Up / WeDo 2.0 Medium Motor,
LDraw `21980.dat`**. Its identity is in `forage/motor-21980.md`. The rules are in [CONTRACT_V2.md](CONTRACT_V2.md),
section "Motor 21980". All of it is **opt-in through `META["motor"] = "21980"`**: without that key the referee
behaves as before. There is one deliberate exception, noted under G8 below.

### What changed

| file | change |
|---|---|
| `motor_21980.json` | new: the 21980 motor model and its source status (ASSUMED proxy, see below) |
| `sim2.py` | `motor_for(cfg, META)` selects the motor and the clutch; `Episode2.command_dc` is the sensorless controller; `_at_end_stop`; dc fields in the run metrics (`replies`, `jam_replies_with_free_drive`, `retried_commands`, `duty`, `open_loop_s`, `attempt_s`, `force_limit_Ncm`, per-command `attempts` and `motor_deg`) |
| `mjcf.py` | actuator `forcerange` = clutch if `clutch_Ncm` is set; `META["joint_ranges_deg"]` ranges on the drive and on followers; for opted-in machines, contact stiffness on joint ranges and on gear equalities |
| `evaluate_v2.py` | applies `motor_for`; runs G8 with the DCMotor mock for 21980 machines |
| `contract.py` | `motor_id()`; G4 uses the 21980 stall for 21980 machines; the G9 text notes timed pulses |
| `g8.py`, `pbmock/world.py`, `pbmock/pybricks/pupdevices.py` | dc machine; `DCMotor` with the real API; `Motor()` raises on a 21980 port; `--dc PULSE_S` on the command line |
| `forge/facts/tools/ldraw_bbox.py` | `Library.find` accepts bare IDs (`21980`), `parts/...` and `p/...` paths and absolute paths. Before, it raised FileNotFoundError for anything but the exact `21980.dat` form |
| `seeds/ref_wheel_21980.py`, `seeds/ref_wheel_21980_control.py` | reference seed and its DCMotor program |
| `tests/endstop_21980.py`, `tests/test_motor_21980.py` | end-stop and clutch harness test, plus 19 checks (all pass; about 1 min) |

Referee fixes for end-stop machines and the self-contained rule (2026-12-21; full text: `CONTRACT_V2.md`,
"Strokes, index models, change parts"):

| file | change |
|---|---|
| `pbmock/world.py`, `g8.py` | G8 index model `META["index"]`: `rotary` (default, unchanged) or `endstop_cycle` (one ball per forward-to-stop + return-to-stop cycle; stop timing from `META["stroke"]`, else from `open_loop_s`) |
| `sim2.py` | `META["stroke"]` cycle controller `command_stroke` (closed loop repeats cycles until the sensor counts or the 6 s budget is spent → JAM; open loop G9 = one cycle); `META["clutch"]` = 76019 / 60c01 → per-seed slip U(2.5, 5) N·cm (`clutch_for_seed`) |
| `mjcf.py` | stiff joint ranges also when `META["clutch"]` is set |
| `selfcontained.py` (new), `evaluate_v2.py`, `contract.py` | G7 runs `to_ldraw.py` + `connect.py` and needs 0 custom parts, `self_contained: true` and a real sensor at the outlet box; G10 change parts (`LEONIDAS_PAYLOAD`, `META["change_parts"]`, at most one per class) |
| `to_ldraw.py` | joint-parent parts (e.g. a base plate a joint hangs on) are exported too |
| `tests/shuttle_21980.py`, `tests/shuttle_21980_control.py` | reciprocating harness machine (247 real LDraw parts) and its DCMotor stroke program |
| `tests/test_strokes_21980.py` | 17 checks: G8 index models, stroke spec, clutch draws, G9 one cycle per command (all pass; about 10 s) |
| `tests/regress_quick.py` | snapshot of ref_wheel / ref_wheel_21980 G8 and short closed/open episodes; `--compare BASE.json` (identical to the pre-change baseline) |

**G8 change for every machine.** In the mock, `DCMotor` used to be an alias of `Motor`, so it had `angle()`. It is
now the real-API class (`dc`, `stop`, `brake`, `settings`). On the default machine `dc(duty)` still moves the
mock at `duty × 10` deg/s, as before. `seeds/ref_wheel_control.py` uses `Motor` and gives the same G8 result as
before (virtual times 12.732 / 17.314 / 13.693 / 12.307 s).

### Motor model: ASSUMED (proxy), not measured

`motor_21980.json` gives **stall 12.39 N cm, no-load 255 rpm, armature 2.37e-4 kg m² at 9 V**, using the same
linear DC model as v2.

* **Source.** These are the Pybricks model numbers of a sibling Powered Up motor, the BOOST Interactive Motor
  (`interactive` in `sources/pybricks/motor_data.py`: 4.08 N cm at 171 rpm and 255 rpm no-load at 9 V; stall =
  the straight line through those points = the file's Kt V/R − friction).
* **What was searched.** The local pybricks-micropython copy has no model for the 21980, because Pybricks has no
  observer for sensorless motors. Four web searches (two on 2026-12-20, two on 2026-12-21) found only product
  pages and other motors' sheets. philohome.com (Philo's motor comparison) is blocked from this machine, so its
  table was not read.
* **Range check.** The result is in the range of the other LEGO medium motors used here (45603: 18 N cm / 185 rpm
  ASSUMED; Pybricks technic_m_angular: 13.8 N cm).
* **G4.** It is gated on 50 % / 25 % of this stall: 6.19 / 3.10 N cm.

### Validation: `seeds/ref_wheel_21980.py` (SIMULATION, 2026-12-21)

**The seed.**
* ref_wheel with the 45603 body replaced by `motor_21980`: 48 × 24 × 22.4 mm, the measured LDraw bbox without
  studs. It lies under the deck, output toward +X, axle 15.2 mm above z = 0.
* An 8t gear (`3647`) on the motor (joint `drive`, axis +X) drives a 24t crown gear (`3650c`) on the rotor
  (joint `wheel`, follows at 1/3). The rotor axle is now an Axle 5 (`32073`).
* A Control+ Hub `hub_22127` (72 × 71.2 × 40 mm) lies beside the base on the −X side.
* Duty is 60 % for both loops (ASSUMED design choice).
* `open_loop_s = 0.305` s, calibrated in the sim (seed 0, 25 pulses: 267.0 ± 5.2 motor deg against the 270 deg
  target; 0.33 s gave 287 ± 31 deg with doubles). The reduction is needed because direct drive at 255 rpm would
  spin the wheel at 1530 deg/s.

**How it was run.** Contract-standard settings, `--jobs 2`:
```
$PY evaluate_v2.py seeds/ref_wheel_21980.py --stages S1 --jobs 2
$PY evaluate_v2.py seeds/ref_wheel_21980.py --stages S2 --g9-only --force --reuse-machine --jobs 2
```
Report: `runs/ref_wheel_21980_v2/report.json`. Wall time: S1 88 s, open-loop S2 927 s.

| gate | status | evidence |
|---|---|---|
| G1 | PROVISIONAL | 0 unrecovered jams in 120 (S1) |
| G2 | PROVISIONAL | 120/120 exactly one (S1; Wilson lb 0.969, n too small for 0.99) |
| G3 | FAIL | fill test held 139 balls (< 150); the ref_wheel hopper, unchanged |
| G4 | FAIL | peak 7.52 N cm > 6.19, p99 6.77; RMS (motor on) 2.29 ≤ 3.10. The peak is the start torque: a DC motor at duty d starts with d × stall = 0.6 × 12.39 = 7.43 N cm. **So with the 21980, the G4 peak rule caps the duty at 50 %, or needs a clutch ≤ 6.19 N cm** |
| G5 | FAIL | tooth force 18.8 N on the 8t (7.52 N cm / 4 mm) > 10 N. Wheel-axle radial peak 74.9 N (5 ms mean) from balls pinched between rotor and guard (27–60 N contacts). The 1:3 reduction reflects 9 × the motor armature into the wheel, so pinch impacts are harder |
| G6 | PROVISIONAL | max penetration 0.339 mm |
| G7 | PASS | legality 0.992; `21980`, `22127`, `3647`, `3650c`, `32073` all known LDraw IDs with matching bboxes; 2 declared custom parts |
| G8 | PASS | `ref_wheel_21980_control.py` (DCMotor): `OK happy 1, OK sad 2, OK angry 3` / `OK calm 1, JAM` / `JAM` (+ transient `OK joy 1`). `ref_wheel_control.py` (Motor) on the same machine: FAIL (OSError ENODEV at `Motor(Port.A)`) |
| G9 | FAIL | open loop, 5 seeds at S2: 669/737 exactly one (0.908, Wilson lb 0.885), 56 zeros, 12 doubles, 0 jams. Stranded per seed 12 / 3 / 5 / 3 / 7. The plain pocket wheel does not self-index, so timed pulses drift. For comparison, ref_wheel with 45603 and open_loop_deg gave 612/714 |
| G10 | NOT_RUN | |

Closed-loop S2/S3 were not run, as the task asked only for S1 + G9. S1 closed loop: 60 OK replies per seed, no
retries, throughput 65.7 balls/min. On the S2 pour, 4–7 balls spill and are counted lost before the first command,
as in ref_wheel.

### Limits

* **The 21980 numbers are a proxy** (see above). The real motor's torque and speed are not known. Every G4/G5
  figure and the open_loop_s calibration scale with them.
* **Outcome labels use simulation ground truth.** The labels (zero vs jam) come from drive speed, which the real
  hub cannot see; the referee's reply is OK or JAM only. A phone talking to a 21980 machine gets JAM for an empty
  hopper too.
* **Spill accounting.** The hub beside the base widens the machine AABB to x = −136 mm. Balls that spill onto that
  area during the pour stay "in the machine" instead of being counted lost. In these runs the spills were still
  counted lost (4–7 per S2 seed).
* **End stops.** End stops are MuJoCo joint limits and the clutch is an ideal torque cap. There is no
  part–part contact, static friction, backlash or slip-stick. A follower stop held to about 1° under a 2.5 N cm
  clutch, then sprang back about 4° once braked (`tests/test_motor_21980.py`).
* **Not exercised.** `open_loop_return_s` and `joint_ranges_deg` are exercised only by the harness test, not by
  a dispensing seed.
