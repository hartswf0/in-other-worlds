# LEONIDAS breeder arena: the fitness harness for gumball machines

A deterministic MuJoCo harness that builds a candidate sand3d program, turns it into a physics model the
harness controls, pours gumballs into it, sends it "dispense" commands like a phone + Pybricks program
would, and reports how often exactly one ball came out, with failure traces and a video.

Everything here is **SIMULATION**. Nothing was built or run on real LEGO. The candidate contract is in
[CONTRACT.md](CONTRACT.md).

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
