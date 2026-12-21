# Fitness contract · the condition every machine is checked against

The **referee** checks this contract. The referee is code, not a model. A machine either **passes every gate** or it is ranked only by how far it got. All numbers are measured in the MuJoCo arena (rung R3, simulation). Inputs marked ASSUMED must be replaced by measured values before anyone claims R4 (built).

## Fixed test conditions

- **Gumballs:** 16.0 mm nominal. Each ball is drawn from 15.5–16.5 mm. Density 1.2 g/cm³ (ASSUMED).
- **Friction:** ball–ABS μ drawn per seed from 0.30–0.60 (ASSUMED range).
- **Part jitter:** ±0.2 mm on collision geometry, per seed.
- **Motor:** LEGO SPIKE Medium Angular Motor 45603.
  - Stall torque 18 N·cm and 185 rpm no-load at 7.2 V. These are search snippets only, so ASSUMED.
  - Arena torque limit = stall.
- **Controller:** closed loop, as a phone-commanded Pybricks program would run it.
  - Each command advances the metering element until the exit sensor counts one ball, or 6 s pass.
  - On a stall longer than 0.5 s it reverses for 0.3 s and retries, up to 3 times.
  - After 3 failed retries the command counts as an **unrecovered jam**.

## Staged evaluation

Expensive tests only run on machines that earn them.

| Stage | Load | Commands | Seeds | Who gets it |
|---|---|---|---|---|
| **S1 Screen** | 80 balls | 60 | 2 | every phenotype |
| **S2 Empty-the-hopper** | full fill (≥ 150 balls) | until empty or 300 | 5 | S1 passers |
| **S3 Gate run** | full fill | until empty | 10 | finalists and the champion |

## Gates (all must pass at S3)

| Gate | Condition | Why |
|---|---|---|
| **G1 No unrecovered jam** | 0 unrecovered jams over every S3 dispense (≥ 1,500 dispenses in total). By the rule of three, the 95% upper bound on the jam probability is then ≤ 3/1500 = 0.002 per dispense. | Granular flow has no clog-free outlet; only a long run can measure the rate. |
| **G2 Exactly one** | The Wilson 95% lower bound on the exactly-one rate is ≥ 0.99. Doubles and zeros are counted separately. | One payout per emotion event. |
| **G3 Capacity** | The fill test holds ≥ 150 balls, and S2/S3 empties them all (or reports the stranded count, which must be ≤ 2). | "Holds a lot", and every ball held is a ball delivered. |
| **G4 Torque margin** | Peak drive torque ≤ 50% of stall (≤ 9 N·cm), and RMS ≤ 25% of stall, over every S3 run. | Motor life, and room to break an arch. |
| **G5 Mount and axle load** | Peak radial reaction force at the drive axle and motor mount ≤ the stated limit (ASSUMED 20 N until measured), with gear tooth force = torque ÷ pitch radius reported. | LEGO axles bend and pins pull out before the motor stalls. |
| **G6 No penetration** | Ball–part penetration ≤ 0.5 mm throughout. | Otherwise the physics is lying. |
| **G7 Buildable and self-contained** | Every part is a real LDraw library part; **0 custom parts**. Each part matches its LDraw bounding box and sits on the LEGO lattice (legality ≥ 0.95). The exported real-LDraw model (`arena/to_ldraw.py`) forms **one connected structure** by studs and Technic pins/axles (`arena/connect.py`: 1 component), with the 21980 motor, the Pybricks hub and a **real sensor** on the ball path all mounted on it. Hopper, meter, drive, electronics and tray share one footprint. | The machine must be fully built: no weird external shapes or parts, nothing floating (user requirement, 2026-12-21). connect.py is a geometric check, not a physical build. |
| **G9 Sensorless** | The open-loop controller is run separately: it gives a fixed actuation per command, such as one pitch, one stroke or one pocket, and the exit sensor is ignored for stopping. That run must pass G1 and G2 at S2. | The geometry, not the sensor, must make it "one". |
| **G10 Universal** | Each class in the payload suite below passes G1–G6 at S2. A machine may use at most one declared **change part** per class (for example a pocket insert, plate or strike-off), and its LDraw IDs are counted under G7. A machine that passes spheres only is ranked as a gumball machine, not a universal one. | Dispense anything that pours. |
| **G8 Phone loop** | `control.py`, run in the referee's Pybricks mock with scripted stdin (emotion labels, empty and jam cases), answers `OK <emotion> n`, `EMPTY` and `JAM` correctly. | Phone-commanded, closed loop. |

## Payload suite (G10)

All densities and friction values below are ASSUMED until sourced.

| Class | Shape in the sim | Size | Stands for |
|---|---|---|---|
| P1 gumball | sphere | 16 mm ±0.5 | the mission |
| P2 small ball | sphere | 10 mm ±0.3 | jawbreaker minis, beads |
| P3 large ball | sphere | 25 mm ±0.5 | 1-inch gumballs, capsules toys |
| P4 lentil | oblate ellipsoid (convex mesh) | 14 × 7 mm | M&M-type candy |
| P5 capsule | capsule | 8 mm diameter × 20 mm | pills, jelly beans |
| P6 cube | box with rounded edges | 12 mm | wrapped cubes |
| P7 irregular | random convex hull, 8–14 vertices | about 14 mm | nuts, pieces |

## Ranking (lexicographic, so the contract cannot be gamed by averaging)

1. Number of gates passed, highest stage reached. Within that: G9 passed before failed, then the number of payload classes passed under G10.
2. **Clog robustness:** the rule-of-three upper bound on the unrecovered-jam probability, lower is better.
3. **Exactly-one:** the Wilson lower bound.
4. **Torque margin:** 1 − peak/stall.
5. **Throughput:** dispenses per minute.
6. **Part count:** fewer is better.

**The Pareto front** is reported over items 2–6 alongside the ranking.

## What the referee must log for every failure

For each failure it logs the time, the command index, the body pair carrying the largest contact force, the drive torque trace for the 1 s before, the positions of the balls within 3 diameters of the throat (for arch detection), and a 2 s video clip in S3. These traces feed the breeders' reflective and Lamarckian operators.
