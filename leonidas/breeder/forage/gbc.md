# Forage: Great Ball Contraption (GBC) escapements, lifts, metering

Track: GBC escapements, lifts and metering. Forager report, 2026-12-20.

## 0. What I could and could not see (read first)

- **Most GBC hosts are blocked from this container.** The proxy refused: en.wikipedia.org, bricknerd.com, greatballcontraption.com, teamhassenplug.org, news.lugnet.com, docs.google.com, handwiki.org (and per the brief, eurobricks is likely blocked too). I stopped trying new hosts after that.
- **Opened (primary):** the GitHub repo `greatballpit/LegoGBC` (Matt Norman's instructions, commit 81a37f2, 2020-06-10). I rendered pages of 30-ball-bin.pdf, bbb.pdf, wm01.pdf, whirligig.pdf and inspected EV3/gbp_counter.ev3. Also the GitHub wiki `snhack/snhack.github.io/wiki/Ball-Contraption`. These instructions are for personal use only; I made no copies outside the scratchpad.
- **Measured locally:** LDraw 2023-01-30 bounding boxes, with forge/facts/tools/ldraw_bbox.py.
- **Search snippets only (NOT opened):** everything else listed in section 5. I mark these [snippet]. Treat them as leads, not as sources.
- **No videos watched.** I found no YouTube IDs for GBC module videos, so I took no thumbnail stills either.

## 1. The GBC standard (the interface a dispenser should copy)

| Item | Value | Status |
|---|---|---|
| Ball | LEGO 43702 "basketball/soccer ball", same size | LDraw bbox 35.476 LDU, which is **14.19 mm** (measured). Brick Owl gives 1.75 x 1.75 x 1.75 studs = 14 mm [snippet]. |
| Rate | at least 1 ball/s, average | [snippet] Make magazine and greatballcontraption.com. Opened source: snhack wiki "average rate of 1 ball per second" |
| Batch | at most 30 balls | opened (snhack wiki). Also a LUGNET 2006 thread [snippet] |
| In-basket | 10x10 studs outside, 8x8 opening, 10 bricks tall, on the left; front no more than 32 studs from back of module | [snippet] greatballcontraption.com/wiki/standard |
| Out-chute | at least 11 bricks high (so it clears the next in-basket), at most 8x8 outside | [snippet], sources disagree |
| Flooding | a module slower than 1 ball/s "would eventually flood" | [snippet] |
| Bin practice | Matt Norman "30 Ball Bin": 48 pcs, 8x8 plate base, 4x Panel 1x6x5 (59349), 1x8 Technic bricks, 9L/7L beams | opened (render + parts page) |

Derived numbers (computed here, run in python):
- 8x8 opening (64 mm) = **4.5 d**. Basket height 96 mm = **6.8 d**.
- Ball pitch = **1.774 studs**. This does not fit the 8 mm grid, so gates need half-stud or angled offsets.
- 30 balls = 44.9 cm^3. A 48 mm cube interior (6-stud panel) gives a **0.41 fill fraction**. The bin interior size is estimated from the LDraw panel size and the render, not measured.
- Pocket wheel rpm for 1 ball/s = 60/N pockets: N=8 gives **7.5 rpm**, N=12 gives 5 rpm.

## 2. Mechanism catalogue to gumball species

Reliability column: **R** means a source says it is reliable, **J** means a source reports jams, **?** means unsourced.

1. **Pocket wheel / rotary metering (species: `rotary-pocket-wheel`)**
   - How it works: a wheel or turntable with ball-sized cells turns under the hopper floor. Each cell picks up one ball and drops it at an exit hole. This is the classic gumball-machine coin wheel.
   - Single ball? Yes, if the cell is 1 ball deep and a fixed wiper sweeps the cell top.
   - LEGO parts: 3649 40T gear (104.7 LDU dia) with liftarm or bush dividers, 99009/99010 28T turntable, 18938/18939 60T turntable, 6632 thin liftarm vanes.
   - Status: **?** The GBC-specific source was not opened. A Eurobricks post [snippet] says to "load and unload one ball at a time, rotate 90° not 180°".

2. **Step / staircase lift (species: `step-lift-singulator`)**
   - How it works: fixed steps alternate with moving steps driven by a crankshaft. Each tread holds one ball and lifts it out of the bin ("a first step lifts a part out of the bin" [snippet, teamhassenplug contraptionideas]).
   - Single ball? Yes, by geometry, when tread depth is about 1 d.
   - LEGO parts: plates or tiles on beams, 2853 crankshaft or liftarm cranks.
   - Status: **?** "Conveyor and Stepper" LEGO Ideas pair: 5 to 6 modules on one motor [snippet].

3. **Cleated tread conveyor / paternoster (species: `cleated-belt-lift`)**
   - Opened source, WM01 v1.2. Parts list: 24x 57518 Chain Tread 5 Wide, 8x 64644 Minifig Telescope used as cleats (one every 3 links), 2x 57520 Sprocket 25.4, 1x 58120c01 PF Medium motor, 1x 3649 40T, 194 pcs.
   - High capacity, because the belt digs directly into the hopper.
   - Measured: 57518 is 96 LDU (38.4 mm) wide. Link pitch is about 32 LDU, read from the bbox span (ASSUMED, hinge not resolved).
   - Status: **?** Paternoster with buckets: Eurobricks 151731 [snippet].

4. **Archimedes screw (species: `screw-auger-lift`)**
   - How it works: delivers one ball per thread pitch per revolution. Continuous and gentle.
   - LEGO parts: 11267 Slide 7x12x6.333 Half Turn (bbox 240x200x139 LDU), or ribbed hoses as Akiyuki used [snippet]. A steep angle matters [snippet, designboom].
   - Sim risk: helical meshes are non-convex, so they need decomposition.

5. **Piston "ball pump" with one-way valve (species: `plunger-pump`)**
   - How it works: a piston lifts one ball over a wall, and a second piston pushes it up through a one-way valve.
   - Status: **J**. "During our event it still managed to inexplicably jam a number of times" [snippet, bricknerd "How hard can it be"]. The same post says channel shape and height matter.
   - LEGO parts: 2851/2852/2853 piston, conrod and crank; 61927 linear actuator.

6. **Two-pawl escapement / gate (species: `verge-gate-escapement`)**
   - How it works: two stops on a rocker, about 1 ball pitch apart (1.77 studs). Whenever one opens, the other closes, so each cycle releases exactly one ball.
   - LEGO parts: axles through a liftarm rocker, cam from 2853 or an eccentric pin.
   - Status: **?** No GBC source was found. A search noted a 3D-printed ratchet/pallet ball timer (non-LEGO, makerworld) [snippet].
   - Why it matters: this is the most direct "one phone tap = one ball" actuator.

7. **Hopper agitator / sweeper (species: `paddle-agitator`)**
   - Opened source, Whirligig v1.4: 173 pcs, 12x 6L axles as sweeping arms, 40T/24T/8T gears, motor.
   - Its own note says the external gear pair is "decorative and not required".
   - Role: prevent bridging in a deep hopper. On its own it does not singulate.

8. **Batch dump / tipping bucket (species: `batch-tipper`)**
   - "Quite reliable when … triggered by 13 balls, even more reliable [at] 12 or 13" [snippet, Eurobricks 181206].
   - Anti-pattern for single-ball dispensing. Fine as a capacity buffer.

9. **Counter (species add-on `count-verify`)**
   - Opened source: gbp_counter.ev3 uses TouchCompare, TimerValue and Arithmetic_Divide blocks, i.e. it counts balls with a touch-sensor flap and computes balls/s.
   - Mechanical counters drift from gear backlash [snippet, Eurobricks 176859].

Other lifts named [snippet only]: spiral lift with "banana" gears, friction lift, 40T-gear plus liftarm arm lift, Hailfire-wheel lift, elevator cabin (3 balls per trip), and the Akiyuki "Invisible Lift".

## 3. What singulates and what jams (synthesis)

- **Singulates:** cells or treads exactly 1 d deep, plus a wiper (pocket wheel, step lift, cleat spacing larger than 1 d), and alternating gates.
- **Jams:** reported failure modes are channel and wall geometry (pump) and leak-jam feedback ("leaks lead to jams and jams lead to leaks", LUGNET 2006 [snippet]).
- **Compounding risk:** a small per-cycle jam rate compounds over long runs [snippet]. Test at volume.
- **Drive protection:** a 24T clutch gear (LDraw 76019) in the drive stops one jam from stopping the line [snippet].

## 4. Proposed rules and arena tests

Rules ("ASSUMED" marks a heuristic with no source):
1. Split the machine into store, agitate, singulate, lift and gate stages. Never meter straight out of bulk.
2. Size the metering cell between 1.0 d and 1.5 d in every direction. The 1.5 d upper bound is ASSUMED (it is the threshold below which a second ball cannot seat).
3. Put a fixed wiper or strike-off at the cell's exit from the hopper (ASSUMED, by analogy with gumball coin wheels).
4. Make the hopper mouth at least 4.5 d (the GBC basket ratio) and slope the floor toward the metering element.
5. Put a slip clutch (76019) between motor and singulator.
6. Gate stops sit 1 ball pitch (14.2 mm) apart, which needs half-stud offsets.
7. Close the loop: put a sensor at the exit so the phone app can confirm "1 dispensed" and count rate.
8. Simulation: decompose every pocket, cleat cup and helix into convex primitives. Add collision and inertial data to the URDF.

## 5. Sources

Opened:
- https://github.com/snhack/snhack.github.io/wiki/Ball-Contraption : a hackspace variant of the GBC rules. 16 mm metal or glass balls ±1 mm, 1 ball/s, batch ≤30. Not the LEGO standard.
- https://github.com/greatballpit/LegoGBC (cloned; PDFs rendered, EV3 file parsed)
- Local: LDraw parts 43702, 57518, 57520, 64644, 3649, 59349, 11267, 3711, 3873, 76019, 99009/99010 (bboxes)

Search snippets only, not opened:
- greatballcontraption.com/wiki/standard
- bricknerd.com: the five-core-mechanisms article and "GBC how hard can it be"
- news.lugnet.com/robotics/?n=23285, 26144, 26145
- eurobricks topics 181206, 151731, 176859, 188904, 88296 p27, 212690
- designboom.com/design/lego-great-ball-contraption-modules/
- teamhassenplug.org/GBC/contraptionideas.htm
- makezine.com/article/craft/the-great-ball-contraptio
- brickowl.com/catalog/lego-red-basketball-43702
- ideas.lego.com (Conveyor and Stepper, ball pump projects)
- greatballpit.com/p/the-gbc-standard.html

Blocked: wikipedia, bricknerd, greatballcontraption.com, teamhassenplug, lugnet, docs.google, handwiki.
