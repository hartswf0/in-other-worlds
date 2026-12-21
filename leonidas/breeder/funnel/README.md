# Funnel evolver: a genetic algorithm over the hopper, funnel, throat and pocket meter

This directory holds a genetic algorithm (GA) over an integer genome on the LEGO lattice. There is no LLM in the loop. The genome covers the hopper footprint, the slope of each funnel wall, the throat, a bridge-breaker bump, the pocket rotor, the strike-off edge, the gear ratio and the motor speed. Each genome is scored in a rigid-sphere (DEM-style) MuJoCo simulation under the closed-loop jam/retry controller from `breeder/FITNESS.md`. The score measures feed failures, unrecovered jams, doubles, motor torque, axle load and physics validity.

Run (R3, simulation only), 2026-12-20/21. Every number below comes from a run in this directory, from LDraw geometry, or from a cited file. Anything else is marked ASSUMED.

**The short answer to "won't these jam?"**

1. **The throat size decides arching, and the naive funnel arches every time.** A 45-degree funnel down to a 24 mm (1.5 d) throat fed **0 balls in 8 of 8 holdout runs**. A stable arch formed with 17–21 balls in the throat region and never touched the rotor. Pooled over all 108 GA evaluations, the mean exactly-one fraction rises with the shorter throat side (confounded with the other genes):

   | Shorter throat side | Exactly-one fraction | Evaluations |
   |---|---|---|
   | 1.25 d | 0.04 | 2 |
   | 1.5 d | 0.04 | 7 |
   | 2 d | 0.67 | 8 |
   | 2.5 d | 0.76 | 12 |
   | 3 d | 0.95 | 12 |
   | 4 d | 0.999 | 53 |

   This matches `forage/granular.md` (throat ≥ 5 d). That file also warns that MuJoCo underclogs, so add margin on a real build.
2. **The GA found the same architecture as the arena reference.** It puts a big opening (64 × 64 mm, 4 d) straight over a 4-pocket wheel. On top of that it added sloped walls for capacity, an 8t:40t reduction, a bump on the trailing edge and low agitator plates.
3. **On fresh holdout seeds the champion and the reference were both perfect.** Each delivered **300/300 exactly-one with 0 jams**. That only bounds the per-dispense jam-or-zero probability at **≤ 1 %** (rule of three, 95 %). G1 needs ≤ 0.2 %, which means ≥ 1,500 clean dispenses. **Neither design has earned G1. The evolved funnel is not shown to clog less than the reference.**
4. **The measured differences are elsewhere: torque, capacity, axle load, speed and penetration.**

   | Measure | Champion | Reference |
   |---|---|---|
   | Peak motor torque | 5.8 N·cm | 7.4 N·cm |
   | RMS motor torque | 2.5 N·cm | 3.1 N·cm |
   | Balls above the rim at a 160-ball fill | 0 | 7 |
   | Balls stranded after draining | 4 | 6 |
   | Smoothed (50 ms) radial axle load | 8.6 N | 4.5 N |
   | Seconds per ball | 2.55 | 0.55 |
   | Ball–part penetration | 1.42 mm (fails G6's 0.5 mm) | 0.56 mm (marginal) |

   - The champion's lower torque comes from the 5:1 gear.
   - Both designs fail G3 (≤ 2 stranded).
   - The champion is 4.7× slower.
5. **The fitness had a resolution problem.** The training evaluation was 2 seeds × 14 commands. It cannot resolve failure rates below about 1/28. From generation 4 on, almost every design scored 14/14. Late selection was therefore driven by tie-breakers and by the binary G6 penetration flag, and that flag turned out to be seed noise (see Sensitivity). This is the main thing to fix next. Recommendations are at the end.

## Files

| File | What |
|---|---|
| `measure_slopes.py`, `slopes_measured.json` | Slope-face angles measured from LDraw polygons (area-weighted face tilt) |
| `geom.py` | Genome definition (`GENES`), decode, repair, genome → machine spec, capacity estimate, baselines (`ref_spec`, `naive_spec`) |
| `fsim.py` | Simulator: MJCF from the spec, the FITNESS.md controller, metrics, `fitness()` |
| `evolve.py` | The GA. Logs every evaluation to `evals.jsonl` (108 genome evaluations + 1 baseline) |
| `holdout.py`, `run_basefid.py`, `run_refdrain.py`, `diag_pen*.py` | Holdout, fidelity re-check, drain, sensitivity and penetration diagnostics, written to `holdout.jsonl` |
| `report.py` → `report.json`, `convergence.png`, `best_genome.json` | Statistics (Wilson, rule of three) and plots |
| `draw.py` → `geometry.png` | Top view and sections of the champion and both baselines |
| `hopper_lib.py` → `export/` | sand3d builder `hopper(genome)`: LDraw-ID parts, `drive` joint, markers, legality check |
| `finalists.json`, `ga.log`, `hold_*.log` | Run logs |

## Genome (25 integer genes, all on the LEGO lattice)

| Gene | Choices | Meaning |
|---|---|---|
| n_pockets | 3, 4, 5, 6, 8 | pockets per rotor turn |
| pocket_w | 17.6, 19.2, 20.0, 22.4, 24.0 mm | 1 stud + 3 SNOT plates; 2 studs + 1 plate; 2.5 studs (jumper); 2 studs + 2 plates; 3 studs (1.1–1.5 d) |
| pocket_l | same set | radial pocket length (open at the rim, closed by the collar) |
| rotor_h | 16.0, 19.2, 22.4 mm | pocket depth = 5, 6 or 7 plates (1.0, 1.2, 1.4 d) |
| rotor_R | 24 … 48 mm in 4 mm steps | rotor radius |
| cover_clear | 0.8, 4.0 mm | rotor top to cover underside (running clearance; + 1 plate) |
| strike | 0, 1, 2 | trailing throat edge: square; 45° ramp on the cover (3040b); inverted-45 chamfer under it (3660a) |
| throat_W, throat_L | 20, 24, 32, 40, 48, 64, 80 mm | radial and tangential throat size |
| throat_dr, throat_dt | −8 … +8 mm in 4 mm steps | throat offset and asymmetry relative to the pocket ring |
| channel | 0, 9.6, 19.2 mm | vertical throat channel above the cover |
| slope_{xm,xp,ym,yp} | 18, 33, 45, 65, 75, vertical | slope family per wall (4 walls) |
| courses_{…} | 1–4 | courses of slope per wall |
| agitator | 0, 4.8, 8.0 mm | pins on the rotor top between pockets (6141 round plate, 4274 half pin) |
| bump | none, −x, +x, −y, +y | 1×1 brick (3005) bridge breaker protruding 4 mm into the throat |
| exit_deg | 90, 135, 180, 225 | exit hole angle from the throat, in the direction of rotation |
| gear | 1, 3, 5 | direct drive; 8t:24t; 8t:40t |
| speed_dps | 180, 360, 540, 720 | motor speed command |

The search space holds about 1.4 × 10¹⁶ genomes.

`repair()` keeps a genome valid:

- pockets must fit the rotor (rib ≥ 4 mm at the inner end);
- the footprint must be ≤ 20 × 20 studs (ASSUMED limit);
- the exit hole must not sit under the throat.

### Slope angles measured from LDraw

Each slope brick has a 1.6 mm (4 LDU) vertical lip, so a stack of courses is a staircase. The simulator models every course as its own prism, lip included.

| Part | Face tilt | Envelope of a stepped stack |
|---|---|---|
| "33" (3298 / 4286) | **26.6°** | 31.0° |
| "45" (3039 / 3040b) | 45.0° | 50.2° |
| "65" (60481) | **65.6°** | 67.4° |
| "75" (4460a / 3684a) | **73.6°** | 74.5° |
| "18" (60477) | **18.4°** | 21.8° |

- The nominal "33" slope is really 26.6°.
- 3660a (inverted 45) measures 45.0°.

## Simulation (fsim.py)

- **Bodies and contacts.**
  - Rigid spheres, d drawn per ball from 15.5–16.5 mm.
  - Density 1.2 g/cm³ (ASSUMED, FITNESS.md).
  - μ drawn per seed from 0.3–0.6 (ASSUMED).
  - ±0.2 mm jitter on every static part.
  - Contacts: timestep 1 ms, solref 2 ms, stiff solimp as in the arena.
- **Evolution model:** condim 3 with the PGS solver, chosen for speed. The holdout re-checks with a **fidelity model**: condim 6 with rolling friction 0.2 mm (ASSUMED), torsional 2 mm, Newton solver. `granular.md` T8 says rolling resistance strengthens arches.
- **Geometry.**
  - Walls are boxes and convex prisms. Each slope course is a prism with the measured face angle and the lip.
  - The rotor is a disc minus N rectangular pockets, decomposed into convex prisms.
  - A collar ring (24 convex sectors) closes the pocket rims. The cover plate has the throat cut out. The deck has the exit hole.
  - The sensor box sits under the hole.
  - The throat and exit are snapped to the 4 mm lattice. This snap was added after the GA (see Limits).
- **Motor.** The arena's SPIKE Medium Angular model (`arena/motor.json`, from the Pybricks motor data):
  - τ = 0.1596 N·m × duty − back-EMF, clipped at ±0.1596 N·m;
  - Coulomb friction 0.0214 N·m and armature, both reflected through the gear ratio;
  - the gear is modelled as an actuator gear, which is lossless (ASSUMED).
- **Controller (FITNESS.md).**
  - Each command runs at the speed command, with a 3000 deg/s² ramp (ASSUMED), until the sensor counts a ball or 6 s pass.
  - A stall (duty ≥ 0.99 and speed < 20 % of target) lasting > 0.5 s triggers a 0.3 s reverse and a retry.
  - The 4th stall in a command is an **unrecovered jam**. A run stops at its first unrecovered jam, and every command not reached counts as failed.
  - A timeout with balls still in the machine is a **zero**. A zero with balls in the throat region is also counted as a throat **arch event**.
  - ≥ 2 balls in one command is a **double**. The count window is 0.3 s after the brake (ASSUMED).
- **Endurance protocol.** Every counted ball is put back on top of the pile, so the head over the throat stays constant. K dispenses therefore need only N = 50 balls.
- **Drain protocol (G3).** 160 balls, no recycling:
  - fill check: balls above the real rim after settling;
  - dispense until empty;
  - stranded = balls left in the machine.
- **Logged per run:**
  - peak and RMS motor torque (10 ms means while the motor is driven);
  - radial reaction at the rotor axle (`cfrc_int` of the rotor body: raw peak and 50 ms moving-mean peak) and thrust;
  - gear tooth force = motor torque ÷ 4 mm (8t pitch radius, `forge/facts/units.md`);
  - maximum ball–part penetration and its body pair;
  - a failure trace per failed command: time, command, top contact pairs, balls in the throat region, and the torque trace for the last 1 s.

**Fitness**, from `fsim.fitness`:

- Per seed: score = 1 − (zeros + jams + commands not reached)/K − 0.5·doubles/K − 0.05·stalls/K.
- F = the **worst seed's** score, then:
  - − 0.5·max(0, peak/18 N·cm − 0.5) (G4 peak);
  - − 0.5·max(0, RMS/18 − 0.25) (G4 RMS);
  - − 0.1·max(0, radial/20 N − 1) (G5, ASSUMED limit);
  - − 0.2 if penetration > 0.5 mm (G6);
  - + 0.02·(1 − peak/stall) (torque margin);
  - + ≤ 0.01 for throughput.
- The order of the terms mirrors the FITNESS.md ranking.

## Algorithm (evolve.py)

- **GA settings:**
  - population 12, elitism 2;
  - tournament selection (size 3);
  - uniform crossover with p = 0.8;
  - mutation per gene with p = 2/25: 75 % one lattice step, 25 % uniform reset;
  - repair after every operator;
  - 8 worker processes on 4 cores.
- **Seeds.** Each generation uses **new seeds**: 1000·(gen+1) + {0, 1}. Elites are **re-evaluated every generation on those new seeds**, and a genome's fitness is the mean over all its evaluations. A lucky seed therefore cannot keep a design on top. This happened: the gen-5 leader fell from 1.016 to 0.966 once re-scored.
- **Evaluation.** 2 seeds × 14 commands × 50 balls.
- **Initial population.** The naive funnel plus 11 random repaired genomes.
- **Run.** 9 generations (0–8), **108 genome evaluations** (85 distinct genomes) plus the reference baseline. That is 2,602 simulated dispense commands in the GA.
- **Stop.** The GA ran from 23:08 to 23:53 wall clock. I stopped it after generation 8: the population had converged and holdout time was needed.
- **Totals over all GA commands:** 2,516 exactly-one, 70 zeros (all of them throat arch events), 13 unrecovered jams (7 evaluations), 3 doubles and 116 recovered stalls. The simulator does produce jams and arches. They come from 3-pocket rotors, deep pockets, tall agitators, small throats and high speed.

Convergence (`convergence.png`):

| Generation | Best (mean over its evaluations) | Median of the generation |
|---|---|---|
| 0 | 0.816 | 0.039 |
| 1 | 0.816 | 0.060 |
| 2 | 1.016 | 0.574 |
| 3 | 1.016 | 0.749 |
| 4 | 0.966 | 0.817 |
| 5 | 1.016 | 0.816 |
| 6 | 0.966 | 0.816 |
| 7 | 0.966 | 0.817 |
| 8 | 0.966 | 0.816 |

- The reference (arena ref_wheel geometry) scored **1.021** on the generation-0 seeds.
- The naive funnel scored **0.016**.
- The GA's best single evaluation was 1.0176. **The GA did not beat the reference on the training fitness.**
- The median rose from 0.04 to 0.82. The population learned to stop clogging: throat ≥ 4 d, 4 pockets, gear 5.

![convergence](convergence.png)
![geometry](geometry.png)

## Champion (best_genome.json; built by hopper_lib)

The holdout, the sensitivity map and `hopper_lib` all use the lattice-snapped, repaired phenotype. That repair changed the evolved throat from 80 × 80 to **64 × 64 mm** and moved the exit from 180° to **225°**. The GA scored the unsnapped 80 × 80 / 180° version; see `genome_as_evolved`.

- **Rotor:** 4 pockets, 24.0 wide × 20.0 long × 16.0 mm deep (1.5 × 1.25 × 1.0 d), R = 36 mm. Cover 4.0 mm above the rotor. Square strike edge.
- **Throat:** 64 × 64 mm, at x −8…56, y −32…32 (rotor axis at 0,0). A 19.2 mm vertical channel above it.
- **Funnel walls:**

  | Wall | Slope | Courses |
  |---|---|---|
  | −x | 65° | 3 |
  | +x | 45° | 1 |
  | −y (leading) | 33° (26.6° face) | 1 |
  | +y (trailing) | 45° | 2 |

- **Other genes:** bump (1×1 brick) on the +y trailing throat wall. Agitator 1×1 round plates (4.8 mm) on the rotor. Exit at 225°.
- **Drive:** 8t:40t (gear 5), motor 180 deg/s, so the rotor turns at 36 deg/s.
- **Size:** footprint 12 × 12 studs. Walls rise to 110.4 mm above the deck for an estimated **172-ball capacity** (packing 0.58, ASSUMED).
- **The drain fill check measured 0 of 160 balls above the rim.** The reference had 7 of 160 above its rim.

The 3 finalists differ only in:

- cover clearance (0.8 vs 4.0 mm);
- the slope family of two walls;
- the throat_dt offset and the bump wall.

## Holdout: fresh seeds never used in evolution

- Endurance: seeds 90001–90004 × 75 commands = 300 dispenses per design.
- Fidelity model: seeds 91001–91002 × 30 commands.
- Drain: seed 92001, 160 balls.
- Every figure in the table is pooled over those seeds.

| Design | Exactly-one | Wilson 95 % lower bound | Jam-or-zero, 95 % upper bound | Unrecovered jams | Peak / RMS torque (N·cm) | Radial axle peak, raw / 50 ms (N) | Tooth force (N) | Max penetration (mm) | s per ball |
|---|---|---|---|---|---|---|---|---|---|
| **champion** (finalist0) | **300/300** | 0.987 | **0.010** (rule of 3) | 0 | 5.77 / 2.54 | 12.7 / 8.6 | 14.4 | **1.42** ✗ | 2.55 |
| finalist1 (cover 0.8) | 298/300 (2 zeros) | 0.976 | 0.024 | 0 | 5.93 / 2.51 | 11.3 / 9.2 | 14.8 | 0.44 ✓ | 2.63 |
| finalist2 | 300/300 | 0.987 | 0.010 | 0 | 5.64 / 2.47 | 14.7 / 12.6 | 14.1 | 2.17 ✗ | 2.61 |
| **ref_wheel baseline** | **300/300** | 0.987 | **0.010** | 0 | 7.36 / 3.07 | 17.4 / 4.5 | n/a (direct) | 0.56 ✗ (marginal) | 0.55 |
| naive funnel baseline | **0/8** (arched at once; run stops after 2 zeros) | 0.0 | 1.0 | 0 | 3.9 / 2.2 | 0 / 0 (no ball reached the rotor) | n/a | 0.26 | n/a |
| champion, fidelity model (condim 6, Newton) | 60/60 | 0.940 | 0.050 | 0 | 6.40 / 2.61 | 31.6 / 12.4 | 16.0 | 1.22 ✗ | 2.66 |
| finalist1, fidelity | 59/60 | 0.911 | 0.089 | 0 | 6.37 / 2.70 | 42.2 / 15.2 | 15.9 | 0.46 | 2.66 |
| finalist2, fidelity | 60/60 | 0.940 | 0.050 | 0 | 5.49 / 2.68 | 17.5 / 8.3 | 13.7 | 1.60 ✗ | 2.86 |
| ref_wheel, fidelity | 60/60 | 0.940 | 0.050 | 0 | 8.43 / 3.26 | 13.8 / 4.5 | n/a | 0.50 | 0.57 |
| naive, fidelity | 0/4 | 0 | 1.0 | 0 | 3.9 / 2.2 | 0 | n/a | 0.28 | n/a |

**Drain (G3), 160 balls, no recycling:**

| Design | Balls above the rim at fill | Delivered | Zeros | Stranded | Where the stranded balls sit |
|---|---|---|---|---|---|
| Champion | 0 | 156 exactly-one | 2 at the end | **4** | on the stationary collar outside the rotor rim (failure trace: top contact pairs are ball–collar, the motor at friction torque only) |
| Reference | 7 | 154 | 2 | **6** | on the collar |

Both designs **fail G3** (≤ 2 stranded). The cause is a design rule the fitness never saw: **the throat or hopper must not overhang the stationary collar outside the rotor rim**, or that collar shelf must slope into the rotor. Recycling hid this during evolution.

**Gate reading (R3, simulation, against FITNESS.md):**

- **G1:** not earned. 300 clean dispenses gives an upper bound of 1 %, not 0.2 %.
- **G2:** not earned. The Wilson lower bound is 0.987, not ≥ 0.99. Reaching 0.99 needs ≥ 380 clean dispenses at 100 %.
- **G3:** failed (4 stranded).
- **G4:** passes for the champion: peak 5.8 ≤ 9 N·cm, RMS 2.5 ≤ 4.5 N·cm. It also passes in the fidelity model (6.4 / 2.6).
- **G5:** smoothed axle load passes (8.6 N ≤ 20 N, ASSUMED limit). The raw 1-tick peak reaches 31.6 N in the fidelity model, so G5 fails on raw peaks.
- **G6:** fails at 1.42 mm.
- **G7:** see below.

## Sensitivity map

Each gene of the champion was moved ±1 lattice step and run with the training protocol on one fresh seed (70001, 14 commands). The centre scored F = 0.816; it carries the −0.2 G6 penetration penalty on this seed.

**Real effects:**

| Change | Result | ΔF |
|---|---|---|
| rotor_h +1 (16 → 19.2 mm deep pockets) | 9/14 delivered, 2 zeros, peak torque at stall (16 N·cm) | **−0.72** |
| agitator +1 (8 mm pins) | 14/14, but peak torque 15.8 N·cm, near stall | **−0.30** |
| throat_dt −1 (4 mm asymmetry) | 1 zero | −0.07 |
| throat_L −1 (64 → 48 mm) | 1 zero, but no penetration flag | +0.13 net |
| speed +1 (360 deg/s) | peak 7.7 N·cm | −0.007 |

- **Penetration-flag flips (seed noise):** rotor_R +1, pocket_l +1, slope_xm −1, slope_xp −1, slope_ym +1, courses_xm −1, throat_dr +1. Each scored +0.20 with 14/14 delivered. The only change is that this run stayed under 0.5 mm penetration.
- **Flat (|ΔF| ≤ 0.002, 14/14):** the other 23 neighbours (38 neighbours in all), among them n_pockets, pocket_w, gear −1, cover_clear, strike, bump, channel and most slope genes.
- **Constraint-bound:** rotor_R −1 and exit_deg ±1 repaired back to the same geometry.

**Reading:** the champion sits on a cliff in pocket depth and agitator height. Deeper pockets let a second ball nest and pinch under the cover. Most funnel-wall genes are flat at this resolution.

## Torque and motor-mount loads (the user's question)

All figures are measured, holdout pooled.

- **Motor torque.** The motor-side peak was 5.8 N·cm (32 % of the 18 N·cm snippet stall) and RMS 2.5 N·cm for the champion. The reference, in direct drive, was 7.4 / 3.1 N·cm. The 5:1 gear multiplies torque at the rotor by 5, which is why the champion's pinch forces are larger.
- **Gear tooth force** at the 8t pinion = peak torque ÷ 4 mm = **14.4 N**, or 16.0 N in the fidelity model. At stall (18 N·cm) it would be 45 N.
- **Radial load at the rotor axle and mount.**
  - Champion: 50 ms peak **8.6 N** (fidelity model 12.4 N); raw 1 ms-tick peaks 12.7–31.6 N, which are impact spikes.
  - Reference: 4.5 N smoothed; 13.8–17.4 N raw.
  - The G5 limit of 20 N is ASSUMED. A measured LEGO axle-bending or pin-pull-out limit is still needed.
- **Penetration diagnostics.** On holdout seed 90004 (75 commands) the deepest penetration, 1.42 mm, was **ball ↔ hopper wall at t = 4.37 s**. On seed 93001 it was 0.45 mm, ball ↔ slope at the spawn impact (`diag_pen*.json`). So in the two runs checked, the G6 failures came from the ball pile itself (recycled balls dropping on it) rather than from a pinch at the meter. Two runs are too few to generalise.

## Buildability (hopper_lib.py)

```
import sys; sys.path.insert(0, "/home/user/in-other-worlds/leonidas/breeder/funnel")
import hopper_lib
root, meta = hopper_lib.hopper()            # best_genome.json; deck top at z0 = 35.2 mm, rotor axis at (0, 0)
```

- **Build check.** The build and export were verified with `/home/user/s3dvenv/bin/python hopper_lib.py` in 0.9–1.9 s. It writes `export/hopper_meter.urdf/.glb/.trace.json/_meta.json`.
- **What the group contains:**
  - **230 LDraw-ID parts**: 60481 ×36, 3039 ×18, 3298 ×6, 3008/3009/3010 wall bricks, 3034/3460/3022/3023 plates, 3005 bump, 6141 ×4 agitators, 3647 8t, 3649 40t, 3705/3706 axles;
  - a continuous `drive` joint on the 8t, and the rotor on `rotor_joint` following it at −1/5;
  - `marker_hopper` and `marker_outlet`.
- **Custom parts (2), declared in META:**
  - `rotor_pocketwheel_custom`: a real build would use plate stacks on a Technic turntable 18938/18939; N = 4 is lattice-true;
  - `collar_custom`: the ring round the rotor.
- **Arena legality rules applied to the trace:**
  - LDraw-ID fraction 0.991;
  - bounding boxes match LDraw for **100 %** of ID'd parts;
  - legality **0.921**. That is below G7's 0.95, mostly because the 0.8 mm running clearances put the cover and rotor z off the 3.2 mm lattice.
- **Not resolved:** slope courses of adjacent walls overlap at the funnel corners (`corner_overlaps_unresolved`). A real build needs corner slopes or cut-backs there. Studs are not modelled.

## Limits and what I could not do

- **Resolution and statistics.**
  - The fitness cannot see failure rates below about 3.5 % (2 seeds × 14 commands).
  - The holdout reached 300 dispenses per design (upper bound 1 %). G1 needs 1,500, and I did not reach it.
  - The machine's CPU was shared with other agents: load average 15–38 on 4 cores, so my processes got about 25 % of a core each. That cost about 4× in evaluations.
- **Physics and model fidelity.**
  - **Lattice snap after the GA:** the GA scored throat edges up to 2 mm off the 4 mm lattice. The snap and repair changed the champion's throat and exit (see Champion). The holdout tested the buildable version, not the one the GA scored.
  - **Evolution physics:** the GA used the cheaper contact model (condim 3, PGS). The fidelity model (rolling friction, Newton) was used only in the holdout. Its results agree in outcome (no jams; finalist1 again had a zero), but it shows higher raw axle peaks.
  - `granular.md` reports that this arena **underclogs** compared with the literature (no clogs at D/d ≥ 3, where the literature critical ratio is about 4.9). Treat the "4 d throat is enough" result as optimistic and build ≥ 5–6 d.
- **Fitness design and process.**
  - **Recycling** (constant head) hid stranding. G3 was measured only in the drain test after evolution.
  - The binary G6 penalty made late selection noisy.
  - The jitter here is part position only; no study of tolerances or warping was made.
  - **No NSGA-II or CMA-ES:** the GA is single-objective with a lexicographic-style scalar. The Pareto view is the scatter in `convergence.png` (right panel).
- **ASSUMED values:** ball density and μ range, rolling friction, the 20 N axle limit, the 18 N·cm stall (FITNESS.md snippet), the ramp, the 0.3 s count window, the 0.58 packing fraction, lossless gears, and a hollow-rotor density of 600 kg/m³.
- **Not modelled:** studs, part-on-part contact, gear backlash and real slope-corner pieces.
- **Not done:** no video was rendered. No sand3d build was run through the full arena loader (`arena/loader.py`); only the legality rules were applied to the trace.

## What to do next (so the fitness can be checked against G1)

1. **Score by sequential testing.** Keep a running dispense count per genome across generations, so elites accumulate evidence. Rank on the rule-of-three or Wilson bound of jam-or-zero over all dispenses. Drop a genome at its first failure, the way a "race" works.
2. **Add stress seeds** (μ = 0.6, d = 16.5 mm, full head) and **a drain episode in every evaluation** so G3 counts.
3. **Judge G6 in the fidelity model only,** as a continuous penalty. Log the pair each time.
4. **Add genes** for a collar shelf that slopes into the rotor and a rotor that covers the whole throat. Then run the champion and the reference to ≥ 1,500 dispenses each (about 1 core-hour each at the measured speed).
