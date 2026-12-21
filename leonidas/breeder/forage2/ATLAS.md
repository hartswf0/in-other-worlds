# ATLAS · forage 2 · the merged gene pool for zero-order and crossover

Atlas-keeper (merge of all tracks). Date 2026-12-21. Not committed.

**Merged from:**

| Track file | What it brought | Opened / watched |
|---|---|---|
| `ATLAS-patents.md` (itself a merge of `patents-vending.md`, `patents-singulation.md`, `patents-universal.md`) | PA1–PA13, genes G-a…G-k, PF1–PF29, patent genealogy | **74 patents opened with drawings** |
| `diagrams.md` | D1–D12, bulk-solids ratios B1–B11, failure list F1–F20 | 11 sources opened (Brown, Hiscox, Davidson figures; Jones 1930 text only) |
| `videos.md` | V1–V11, failure list F1–F16, cue windows | 15 videos watched (frames + one ASR transcript) |
| `failures.md` | F-1…F-13, failure table X1–X21, the unrepresentable list | 52 opened (patent full text from HUPD without figures, PMC text, Thingiverse metadata); no video |
| `lego-movers.md` | L1–L11, LEGO lane ratios, failures 1–16 | 17 opened, 13 media watched (6 Akiyuki videos watched independently by two tracks) |
| `forage/*.md` (shallow wave 0) | throat rule D ≥ 5d, arena under-clogs, loads, phone, sand3d, floor, **motor 21980** | mostly snippets; arena runs R3 |

**Tags.**
- `[fig]` = figure opened.
- `[text]` = source text or OCR read, figure not opened.
- `[watched]` = frames pulled and read.
- `[snippet]` = a lead, not a source.
- `[LDraw]` = measured from the `.dat`.
- `[R3]` = an arena run in this repo.
- `DERIVED` = arithmetic from cited numbers.
- **ASSUMED** = no source.

**Rung.** Every species claim here is **R0**. The only R3 facts are:
- the reference pocket wheel (`arena/runs/ref_wheel_v2`, S1, motor 45603);
- the arena clog batch (`forage/granular.md`).

Nothing here has been built (R4).

---

## 0. What changed since `ATLAS-patents.md`: the motor is 21980, and that reorders the pool

`BREEDER.md` now names one **LEGO Powered Up / WeDo 2.0 Medium Motor, LDraw 21980** (`forage/motor-21980.md`, user-specified 2026-12-20).

**It has no rotation sensor.** Pybricks drives it as `DCMotor`: `dc()`, `stop()`, `brake()` and `settings()` only. There is no `run_angle()` and no `stalled()`.

So the patent atlas's sensorless recipe no longer applies. That recipe was "one command = `run_angle(360/N)` by the encoder" (gene G-e; every unit in `seeds-patents.json` uses 54696 and `run_angle`).

**What is left for "one per actuation" without an encoder.** These are the motor-21980 doctrine, with patent backing:

| Index source | How | Arena-representable? |
|---|---|---|
| **Hard end stop through a slip clutch** | A timed pulse longer than one stroke. The stroke ends at the stop whatever the speed, then a return pulse goes to the other stop. | **Yes.** `drive` revolute with `range`, plus META `open_loop_s`, `open_loop_return_s` and `clutch_Ncm`. `sim2._at_end_stop()` treats a stall at a range end as a designed stop, not a jam. |
| Cam to a HOME dwell (US 6,008,597) | One vend = one cam revolution | No: needs a cam and switch (part contact) |
| Geneva / locking arc (Brown 212, 68 `[fig]`) | One input turn = one pitch; ±20° overshoot falls in the 240° dwell | No: part contact; no LDraw Geneva part |
| Check pawl, detent, worm self-lock (Hiscox 1012, Brown 235 `[fig]`) | Holds the index | No: part contact |
| Time pulse on a continuous rotor | Dose = duty × time | Yes, but it is **not an index**. Pitch error accumulates as a random walk over S2's 150–300 commands (DERIVED). |

**Consequence for the ranking.**
- Under G9 with the 21980, the only species whose "one" is **mechanically indexed in the arena** are those whose metering element **oscillates between two hard stops**: species S1, S2, S3 and S4-rocking, plus S8 when its last stage oscillates.
- The patent tracks noted that reciprocation was "not representable" (PA11, PA12). That was for a forward-only encoder drive.
- With a revolute `drive` and a return pulse, **a rack follower reciprocates and a rocker rocks**. So the linear shuttle (US 5,624,054) and the two-gate verge come back into the arena.
- Continuous rotors (pocket plate, compartment ring, airlock rotor, inclined disc, ring lift) keep the strongest field evidence. But under 21980 their open-loop dose is a time pulse. Their real-build G9 cure (Geneva, detent) cannot be scored here.
- They stay in the pool as niches. They are ranked below the oscillators on G9 only, and above them on evidence.

**Three referee blockers found while merging.** These are not sources; they are code facts read in `arena/`.

1. **G8 mock is unidirectional.** `pbmock/world.py` ejects a ball only on *new* forward travel (`max_fwd`). An oscillating control (forward to the stop, then back) is credited with one ball in total, so G8 "normal" (expects 3) fails for every end-stop species. This needs an oscillation mode, e.g. when META `open_loop_return_s > 0`, eject one per forward pulse that reaches `open_loop_s`.
2. **The closed-loop 21980 controller has no return stroke.** `sim2.command_dc` drives forward until the sensor sees a ball or 1.275 s pass. It reverses only 0.3 s after a timeout. An end-stop machine therefore pushes on its stop for 1.275 s on every second command, and must refill in a 0.3 s partial return. The seeds design around this (a fill window covering 40% of the stroke from the lower stop, and `run_duty` 100 with the clutch cap). It is still a referee mismatch.
3. **Change parts are not implemented** (`arena/README.md`: "each class runs the same candidate"). G10 is scored with the P1 build for every class. The seeds make `build()` read `LEONIDAS_PAYLOAD` (default P1), so a referee fix costs nothing.

---

## 1. The tracks agree on five things (each from ≥ 3 tracks that never cite each other)

1. **"One" is a cell sized on one axis plus something that removes every other article before the release.**
   - patents V1/S1–S4/U1/U5;
   - diagrams D1, D4 (Davidson: "a seed cell ... for each kernel", "a spring ... excluding all but one" `[fig]`);
   - videos V1 (only the bottom coin is ejected; "the others will just ride on by", 04:18–04:31 `[watched]`), V2 (Earthway plate and cut-off 00:22–00:35 `[watched]`);
   - failures F-1, F-2;
   - lego L1 (back plate lets extras roll back, `rWd3vgLaA_M` 03:58–04:09 `[watched]`).
2. **Bulk must never meet the meter through a narrowing.**
   - Hafez 2021: clog p = 0.5 at D/d 4.7 (spheres) to **7.2 (cubes)** `[text]`.
   - Kobyłka: free flow at 5.46 d `[text]`.
   - GBC wiki: "change the direction of flow by roughly 90 degrees" `[text]`.
   - Wintergatan and Akiyuki: "every gate faces only a single-file lane" `[watched]`.
   - patents: head relief, W < 2d (US 4,470,519 FIG. 1–5 `[fig]`).
   - **Meter from an open bed, or from a single-file lane fed over an edge.**
3. **No-jam is not geometric in any field machine.** It comes from reverse-on-stall plus a yielding element plus a fuse.
   - Big Clive coin hopper jammed on camera when hot-wired with no controller (19:26–19:38 `[watched]`).
   - PMC4363129: 99.1% over 16,988 commands with reverse-after-125-steps `[text]`.
   - US 5,172,605: stall before break `[fig]`.
   - 76019 clutch, 2.5–5 N·cm `[snippet]`.
4. **Universality is one change part, and every industry already ships it.**
   - Seed plates ("makers usually furnish several plates", Davidson p. 132 `[fig]`).
   - Earthway plates plus tape masks (01:24–02:40 `[watched]`).
   - Drop-in wheel (US 6,536,623 `[fig]`); pocket plate (US 4,534,492 FIG. 7 `[fig]`).
   - Spiral pitch "Teilung 22/14/12/10" (Wittenborg `[text]`); displacement rollers (Väderstad, stills).
   - Channel insert (capsule filler 00:06–00:17 `[watched]`).
5. **Sensorless means drive-side indexing plus a lock or brake between commands, never product watching.**
   - US 6,008,597, US 9,980,463 `[fig]`.
   - Geneva lock, check pawl and detent (Brown, Hiscox `[fig]`).
   - Brake relay against coasting into a second pocket (Big Clive 08:25–08:29 `[watched]`).
   - The AS&E auger uses the scale only to rescale the stroke (00:20–01:40 `[watched]`).
   - **With 21980 this collapses to: hard stop + clutch + brake** (§0).

**Plus one quantitative warning (failures track, opened).** Geometry alone stops well short of G2:
- plain pellet disc ≈ 5% doubles (PMC5409291);
- sized cell roller ≈ 89% single (PMC13187291);
- closed-loop reverse-retry 99.1%.

G2 needs a Wilson lower bound ≥ 0.99. **Every field machine that gets close uses a yielding stripper plus retry.**

---

## 2. Species ranked under FITNESS (G1 jam, G9 sensorless, G10 universal) with the 21980

### 2.1 How the rank is made

It follows the FITNESS lexicographic order as far as R0 evidence allows:
1. predicted G9, given the 21980 and the arena (end stop > time pulse);
2. predicted G1: how many independent shear-edge cures the species has, and whether its count element sees pile load;
3. predicted G10: classes reachable with one change part;
4. evidence strength;
5. whether the arena can represent the "one".

**Evidence-strength scale:**
- **A**: opened patent figures plus a watched video of the same principle.
- **B**: opened figures or watched video, not both.
- **C**: opened text only.
- **D**: snippet or derived only.

### 2.2 Ranking table

| Rank | ID | Species (merged cards) | G9 under 21980 (predicted) | G1 (predicted, with the cure that carries it) | G10 (one change part; classes, R0) | Evidence | Arena |
|---|---|---|---|---|---|---|---|
| 1 | **S1** | **Oscillating single-pocket transfer, rotary** (rotary shuttle drum; oscillating sector pocket plate; oscillating slot receiver) | **Yes, by end stop.** One stroke = one pocket from fill stop to drop stop. Clock error ends at the stop. The pocket waits at the fill stop between commands (free fill dwell). | **Good, thinly evidenced.** One closing edge only, passed once per stroke at low speed. Cures: side or rising-flank inlet (3,574,411 FIG. 1), taper (5,603,429 FIG. 8C), gravity flap (2,664,227), gap rule (4,427,136). Maker report "does not fail" is text only (Thingiverse 2814842). | Pocket insert per class: P1, P2, P3, P6, P7 by size. P4 flat cell < 2 × 7 mm deep. P5 slot along the stroke. | **B−**: US 5,624,054 FIG. 1–14 `[fig]` (linear relative); Ogden US 1,327,058 spec `[text]`; US 9,770,391 `[text]`; F-12 `[text]`; L3 shuttle `[watched]`; no rotary-shuttle figure opened | Yes (revolute `drive` + range + return pulse) |
| 2 | **S2** | **Linear shuttle and interlocked airlock** (slide plate with one counterbore under an open bed; two-gate column on one rocking shaft) | **Yes, by end stop.** One stroke = one counterbore or one column. Never open straight through (6,988,465). | **Mixed.** Slide: one closing edge (cure: ramped edge, F-9; flap, G-a). Column: no edge across a falling column (6,988,465), but a top gate closing on a straddling unit shears it (Jones D6). Column depends on a tube that can arch. | **Best size tolerance.** Gates close on whatever is there. Column length or bore is the one change part; P5 capsules orient end-first in a column (V10). Best sensorless candidate for P7. | **A−**: 5,624,054 FIG. 1–14 `[fig]`; 6,988,465 FIG. 2, 7, 8 `[fig]`; Jones Fig. 3 `[text]`; L8 airlock fix (ASSUMED) | Yes (rack follower on a rocking pinion; notched discs on a rocking shaft) |
| 3 | **S3** | **Two-gate escapement (verge) on an inclined single-file lane**, gates on one rocker, lane fed over an edge from the bed | **Yes, by end stop.** One rock = one article while the lane is not empty. | **Mixed.** A gate entering between two touching spheres is the documented scissoring jam (4,470,519 bkgd `[fig]`). Cure: Jones Fig. 9 "pawl O bears on the top of the following roll" `[text]` (a pressing gravity flap). Lane mouth is a funnel-clot site (GBC wiki) unless agitated (Jones Fig. 7 pushback). | Lane liner or finger-spacing bar. P5 excellent end-on. P4 shingles. P7 worst (spurs). | **A**: Brown 234, 238 `[fig]`; 5,224,659 FIG. 1–7, 8,146,778 FIG. 1–6 `[fig]`; Wintergatan, ball factory `[watched]`; Jones Figs. 7–9 `[text]`; Dixie-Narco gate `[text]` | Yes (rigid fingers on the rocking drive; pressing finger as a gravity flap) |
| 4 | **S4** | **Lift out of the heap** (rocking scoop; continuous heap-dipping pocket ring; tilted-well wheel; shallow-cell steep disc) | **Rocking scoop: yes, by end stop. Ring or wheel: time pulse only** (no index); zeros near empty. | **Strong.** No strike-off edge; extras leave by gravity (5,664,698 FIG. 1–3 `[fig]`). The 90° direction change avoids clots: ring picking one per pocket from a ~40-ball heap, no stall in 11 s (`rWd3vgLaA_M` 03:58–04:09 `[watched]`). | **Shape-agnostic: best P7.** Scoop or well insert per class. | **A**: 5,664,698, 4,450,979, 5,170,909 `[fig]`; two Akiyuki videos `[watched]` by two tracks | Yes (rigid wells; scoop on a rocking arm) |
| 5 | **S5** | **Vertical-axis pocket plate under the bed** (bulk-vending wheel, coin plate, two-plate pocket valve, seed plate, stack-tube disc) | **Time pulse** under 21980. Real-build G9 needs a Geneva or detent (not arena-representable). Becomes S1 if made to oscillate (seed z02). | **Weak at the strike-off edge.** `[R3]` ref wheel: G4 peak 11.34 N·cm, G5 16.3 N (both FAIL). jam_wheel: ball wedged against guard plate ~10 N. Cures exist (G-a, G-c, G-d). Plain disc ≈ 5% doubles (FED). | Drop-in pocket ring (4,534,492 FIG. 7, 6,536,623): P1, P2, P3, P6, P7. P4/P5 need orienting (S9 gene). | **A+**: 14 patents with figures; D1, D4 `[fig]`/`[text]`; V2, V3 `[watched]`; F-1 field threads `[snippet]`; **only species with R3** | Yes |
| 6 | **S6** | **Peripheral compartment ring outside a fixed wall**, tapering entry slot, floor with no hole | Time pulse | **Strong.** Taper cams half-entered pieces back (5,603,429 FIG. 8C); pile on the centre dish (head relief); no floor hole (10,380,833). | **Lentil design case (P4).** Spheres stated. Ring insert for the rest. | **B**: 5,603,429 FIG. 1–3, 6, 8A–8D; 10,380,833 FIG. 2–4 `[fig]`; no video | Yes |
| 7 | **S7** | **Side-fed horizontal-axis pocket rotor** (rotary airlock, fluted roller, cartridge roller) | Time pulse. One pocket caps the count, so the risk is zeros. | **Best-documented shear cures:** side inlet (3,574,411 FIG. 1), gap < 0.25d or > 2d (4,427,136 FIG. 2), relief passage (6,206,247 FIG. 8–9), staggered edges (6,966,466 FIG. 3). | Pocket blocks (4,511,067 FIG. 7). Two flute sizes on one roller (Davidson p. 108 `[text]`). Cartridge roller (Fenix III, stills). | **B**: 8 airlock patents `[fig]`; D11 `[fig]`; V11 stills only | Yes |
| 8 | **S8** | **Two-stage cascade**: loose upper stage to a single-file buffer to an exact lower stage (same shaft) | Lower stage decides. **Yes** if it oscillates. | Good: the lower stage never sees pile load (5,833,117 `[fig]`). Risk is transfer misalignment. | Lower module as the bolt-on change part (3,114,448). | **B**: 5,833,117 FIG. 1–5 `[fig]`; Wintergatan/Akiyuki bulk→lift→lane `[watched]`; Jones D5 `[text]` | Yes |
| 9 | **S10** | **Inclined pocket disc with base-level ejector** (coin hopper, Hurst slot disc, pin disc with knife and antidoubling wiper) | Time pulse; zeros by construction (empty holes `[watched]`) | **Watched jam** (Big Clive 19:26–19:38). Cure: hinged ejector that kicks back (11:04–11:10), reverse on stall, brake relay. | One disc per 6–7% size band (4,111,332 FIG. 10): change part = disc. P4 lentils `[watched]` (Skittles drum). | **A**: V1 `[watched]` + transcript; 4,111,332, 4,589,433 `[fig]` | Yes for the slot disc; no for retracting pins |
| 10 | S9 | **Step feeders, pumps, paddle relays** (pipelines) | By stroke **once primed**: zeros for the first N strokes. Pump strands H/d balls (G3). | Good if the phase is keyed (Sawtooth pp. 15–16 `[fig]`). "Very finicky" long trains (Wave). | Tread bar set. | **B**: L2, L5, L6 build PDFs `[fig]` + `[watched]`; 8,413,795, 10,421,615 `[fig]` | Rocking stair yes; crank-slider no |
| 11 | S11 | **Helix, spiral, screw** (vending spiral, screw-in-tube, rotating cage in a fixed helix, auger) | Yes per turn if pre-loaded; a screw is volume only | Hang-ups, products driven under the coil (4,312,460); screw draws only from its first 1–2 pitches (Ola 2011 `[text]`) | Spiral pitch (Wittenborg `[text]`). A shelf, not a hopper. | **B**: 5 helix patents `[fig]`; V4, V5 `[watched]` | **No legal LEGO helix at 10–25 mm** (custom part) |
| 12 | S12 / S13 | Stack magazine over a notched wheel (1,662,472; V3); finger pickup (3,552,601) | Yes | Good | Needs pre-stacking or fingers and springs | B | Detents and spring fingers: no |
| — | X | **Excluded:** timed slide gate (L8: "dose = open time", `[watched]`); combination weigher (fails G9); vibratory bowl (no LEGO drive); drum or Archimedes screw and bowls (batch, not count: V9/L7 `[watched]` by both tracks, prediction wrong both times); centre-board blade (D8, a feeder: 0..k per stroke) | | | | | |

### 2.3 Where the evidence is thin (read before trusting the top three)

- **S1 has no opened figure of a rotary oscillating pocket.**
  - Its figure evidence is the *linear* Burns shuttle (5,624,054) and the drive-side index patents.
  - The rotary form rests on:
    - a Thingiverse description (2814842: the "beam engine" release was "not reliable enough", the cylinder "does not fail") `[text]`;
    - Ogden's specification `[text]` (the drawing sheet was blocked, 429);
    - a pill-dispenser patent's claims `[text]`, figures not opened.
  - **No field jam rate exists for any single-pocket shuttle under a bulk head.** Its rank comes from G9 logic, not from measured G1.
- **S2's column variant depends on a feed tube**, and the throat rule says a 1.2 d tube arches (Hafez; GBC "funnel clot"). Only the slide-under-open-bed variant (seed z03) avoids it.
- **S3's lane mouth is the arch site.** Jones's fix (a counter-turning lobed wheel at the mouth) is continuous. With one rocking drive, only an oscillating paddle is available (ASSUMED equivalent).
- **G4 for every under-bed species is unproven at the 21980's ASSUMED 12.39 N·cm stall.**
  - The 3 N·cm clutch cap leaves 9 N·cm at the element through 3:1.
  - The R3 reference wheel needed 11.34 N·cm peak.
  - Head relief is not optional. If it is not enough, the head-relieved lane species (S3, S2-column) overtake S1 and S5.
- **The arena under-reports arches** (no clogs at D/d ≥ 3 vs ≈ 4.9 in the literature; `forage/granular.md` `[R3]`). Every "no arch" result below D/d 5 is optimistic.

---

## 3. Species cards (merged)

Each card follows this order:
- principle;
- sensorless (yes, no, and why);
- payload envelope and change part;
- failure modes and cures;
- LEGO translation (IDs spot-checked, §8);
- evidence;
- best prompt fragments (numbered in §5).

### S1 · Oscillating single-pocket transfer, rotary

**Principle.**
- One pocket sized to one article oscillates between two hard stops.
- At the **fill stop** it lies open to the bulk bed. At the **drop stop** it lies over the exit, and its solid back (drum wall or sector plate) closes the feed.
- During the stroke, the pocket mouth passes one fixed closing edge under a roof.
- Members:
  - **rotary shuttle drum**: horizontal axis, one radial bore, 100–140° stroke (F-12: 120° from feed tube to drop; 21 mm ball in a 25 mm conduit = 1.19 d; 30° feed tube `[text]`);
  - **oscillating sector pocket plate**: vertical axis, one pocket, about 60–80° stroke (PA1 geometry; oscillation from US 9,770,391 "oscillated clockwise and counter-clockwise" `[text]`);
  - **Ogden drum**: drum 9 with oblong pocket 10 "held in alinement under the hopper" by spring 11, turned to discharge opening 26, for "objects of any desired size or shape" `[text]`. Here the motor's return stroke replaces spring 11.

**Sensorless.** **Yes.**
- The stroke is set by the two stops, not the clock.
- The pulse is longer than the stroke at the worst load; the clutch caps the stop torque.
- `brake()` holds between commands.
- Zeros come only from an unfilled pocket. The fill dwell is the whole time between commands.

**Envelope and change part.**
- Pocket bore 1.10–1.25 d, depth ≈ 1.0 d_max of the class. Every chord < 2 d_min (6,536,623 two-up slot `[fig]`; F-3 multiplicity rule).
- **Change part = pocket insert** (liner tiles or plates inside the pocket).

| Class | Pocket |
|---|---|
| P1 | 20 mm (2.5 studs via half-stud jumpers 15573) |
| P2 | 12 mm |
| P3 | 28 mm |
| P4 | 16 × 16 × 9 mm flat (two lentils stacked = 14 mm: depth must be < 14) |
| P5 | slot 22 × 10 mm along the stroke direction |
| P6 | 14 × 14 × 14 mm |
| P7 | 17 mm, ramped floor |

**Failures and cures.**
- FT1 closing-edge shear: rising-flank inlet (3,574,411), tapered edge (5,603,429 FIG. 8C), gravity flap (2,664,227).
- FT9 unfilled pocket: fill window covering 40% of the stroke from the fill stop; start-stop shake (Davidson p. 124 `[fig]`).
- FT29 stroke short of the stop: pulse margin ≥ 2× no-load stroke time.
- FT11 coasting: brake.

**LEGO translation.**
- Drum cheeks: two Plate 6 x 6 Round with Hole 11213 (48 mm) or Technic Disc 5 x 5 32439 (36 mm, P2 only).
- Pocket walls: Technic Beam 3 x 0.5 Liftarm 6632.
- Axle: 3706 or 3707 with bushes 3713.
- Sector plate: Technic Turntable 60T 18938/18939, or a plate fan on 3649.
- Roof: Plate 8 x 8 41539; slopes 3039 and 4286.
- Drivetrain: motor 21980 → clutch 76019 → 24T 3648b (1:1) → 8T 3647 → 24T 3648b (3:1).

**Evidence (B−).** 5,624,054 FIG. 1–14 `[fig]`; 6,008,597 sheets 1–2 `[fig]`; 5,172,605 `[fig]`; F-12 `[text]`; Ogden `[text]`; 9,770,391 `[text]`; L3 shuttle 01:08.0–01:10.4 `[watched]`.

**Fragments.** §5 #1, #2, #3, #6, #7, #19, #20.

### S2 · Linear shuttle and interlocked airlock

**Principle.**
- **Slide:** a plate with one counterbore just big enough for one article slides from A (under the feed, where the bore fills) to B (over the exit, where it empties). At B the plate's solid top face closes the feed (Burns 5,624,054 shuttle 32, counterbore 33 `[fig]`).
- **Airlock column:** two gates bound a chamber one article long and are never open together:
  - Jones Ch. XVIII Fig. 3: "so placed that when one is in line with the hopper the other is closed", one pivoted arm G `[text]`;
  - Park 6,988,465: ≥ 2 discs on one shaft in a round pipe, each with a 90° notch, notches 180° apart, about 1.5 in apart, no shear edge across the flow `[fig]`.
  - A 180° oscillation of the shaft replaces continuous rotation.

**Sensorless.** **Yes.** One stroke = one bore or one chamber, by displacement. Jones Ch. XVII Fig. 3 counts 30 tablets by chute length `[text]`.

**Envelope and change part.**
- Size-tolerant: a gate closes on whatever is there.
- **Change part** = the counterbore insert (slide), or the chamber spacer (column length 1.0–1.6 L, bore 1.1–1.3 d).
- P5 capsules orient end-first in a vertical chamber (capsule filler channels 00:06–00:11 `[watched]`).

**Failures and cures.**
- Top gate closes on a straddling article (Jones). Cure: pressing or rounded nose (Jones Fig. 9), ramped edge (US 8,590,737 "ramp instead of a singulation blade" `[text]`; app 15/568,985 oblique aperture edge `[text]`).
- Feed tube arches (FT7).
- Cronan scissoring at the tube edge (4,470,519 bkgd `[fig]`).
- Leakage: harmless for granular, not for counted units (Jones p. 488 `[text]`).

**LEGO translation.**
- Slide plate: Plate 6 x 6 3958 on a Technic Gear Rack 1 x 7 87761, driven by an 8T 3647 pinion on a rocking axle (prismatic follower, ratio π·m·t/360 = 0.0698 mm per pinion degree for 8T module 1, DERIVED from the sand3d gear rule).
- Guides: Technic Bricks 1 x 8 3702.
- Airlock discs: Technic Turntable 28T top 99010 or Plate 4 x 4 Round 60474, with the notch made by plates.
- Column: four Technic Beams 32524 (3-stud beam channel 16.8 mm = 1.05 d for P1, LDraw-measured beam width 7.2 mm).

**Evidence (A−).** 5,624,054 FIG. 1–14 and 6,988,465 FIG. 2, 7, 8 `[fig]`; Jones Figs. 3 (Ch. XVII, XVIII) `[text]`; L8 cereal gate as the anti-pattern `[watched]`.

**Fragments.** §5 #4, #5, #8, #19, #20.

### S3 · Two-gate escapement (verge) on an inclined single-file lane

**Principle.**
- One rocker carries two fingers 180° out of phase. The lower holds the lead article; the upper holds article #2.
  - Brown 234 verge pallets A, A′ `[fig]`.
  - Jones Fig. 8: three-armed lever withdraws fingers L and M alternately `[text]`.
  - Dixie-Narco: rear knuckle closes before the front opens `[text]`.
- **Jones Fig. 9 key:** the hold-back pawl O "bears on the top of the following roll" rather than entering the gap. That tolerates length variation `[text]`.
- **Bulk never meets the gate.** It reaches a 1.05–1.2 d lane over an edge (Wintergatan program wheel 02:54–03:06, queues 03:36–03:39 `[watched]`; ball-factory bins to lanes 00:05–00:14 `[watched]`).

**Sensorless.** **Yes**, one rock = one article while the lane holds ≥ 2. Zeros when the lane is starved.

**Envelope and change part.**
- Lane 1.05–1.2 d; slope 20–60°, steeper for small work (Jones p. 452 `[text]`); finger spacing = one article pitch.
- Change part = lane liner plus finger-spacing bar (one module).
- P5 end-on excellent; P4 must lie flat under a roof < 2 × 7 mm; P7 worst.

**Failures and cures.**
- FT28 scissoring: a pressing finger (gravity flap resting on #2); round bars; spacing 1.2 d (L3).
- FT7 lane-mouth clot: oscillating pushback paddle at the mouth (Jones Fig. 7 wheel D "pushes back some of the shells and prevents jamming" `[text]`; F-10 coupled agitator).
- Column will not start: point contacts, enough incline (Jones p. 504).

**LEGO translation.**
- Lane: two Technic Beams 32524/32278 on edge, 3-stud beam channel (16.8 mm, 1.05 d), floor tiles 2431/3069b.
- Fingers: Technic Axle 3 4519 or 6632 liftarms on one rocking axle 3706.
- Pressing finger: 6632 on a passive revolute joint (range = anchor).
- Bed: slopes 4286 (26.6°) to a 90° edge into the lane.

**Evidence (A).** Brown 234, 238 `[fig]`; 5,224,659 FIG. 3–6; 8,146,778 FIG. 1–6 `[fig]`; Jones Figs. 7, 8, 9 `[text]`; F-6 `[text]`; V7, L3 `[watched]`.

**Fragments.** §5 #9, #10, #11, #17.

### S4 · Lift out of the heap

**Principle.**
- A well or pocket rises out of the pile. Any piece not fully seated rolls back by gravity, because the well is tilted back.
- A fixed shelf or back plate closes the well from just before the release angle; one piece tips into the exit.
- Flow changes direction by about 90°, so nothing passes a narrowing.
- Members:
  - Akiyuki clock or ring lift (back plate ends near 11 o'clock, GBC wiki `[text]`);
  - Bianchi-type tilted-well wheel (5,664,698 FIG. 1–3 `[fig]`);
  - shallow teardrop cells with progressive exposure (5,170,909, 4,450,979 `[fig]`);
  - **rocking scoop**: the oscillating member of this species, new here as a design inference from L1 plus the end-stop doctrine (ASSUMED).

**Sensorless.**
- **Rocking scoop: yes, by end stop.**
- **Ring or wheel:** one pocket per 360/N, but under 21980 that is a time pulse.
- Zeros, not doubles, are the residual error: empty pockets seen at 00:56–00:58 in `sUtS52lqL5w` `[watched]`.

**Envelope and change part.**
- Well width 1.1–1.4 d, depth about 1 d, tilt 10–30° (5,664,698).
- 16 mm ring: 16–20 pockets at a 3-stud pitch, Ø 122–153 mm (DERIVED, L1).
- **Change part = well or scoop insert.** Shape-agnostic, so the best P7 route.

**Failures and cures.**
- Starved trough gives zeros: slope the trough to the dip point.
- Ball wedged between rim and trough wall: clearance ≥ 0.3 d, ASSUMED.
- Late exit: the back plate ends before the pocket descends.
- Heap must stay under the lift: an upstream bin trickles through a wide gap.

**LEGO translation.**
- Ring: 3649 hub or 18938/18939, divider beams 32524, back plate of Plate 2 x 12 2445 stacks.
- Trough: slopes 3039 (45°) and 4286 (26.6°).
- Scoop arm: 32278 or 32524 beams on the element axle; scoop of 6632 and plates.

**Evidence (A).**
- `rWd3vgLaA_M` 03:58–04:09 `[watched]` (one per pocket from ~40 balls).
- `sUtS52lqL5w` 00:54–01:02 `[watched]` (~20 pockets, one each).
- 5,664,698, 4,450,979, 5,170,909 `[fig]`; GBC wiki *Clock lift* `[text]`.

**Fragments.** §5 #12, #13, #14.

### S5 · Vertical-axis pocket plate under the bed (the classic gumball wheel)

**Principle.**
- N pockets rotate over a fixed floor with one drop hole: Jones Fig. 5, "only one opening in plate K" `[text]`; Hull 964,782; Schwarzli 5,191,998 `[fig]`.
- A strike-off over the sector before the hole keeps unseated units off it.
- A hub agitator breaks bridges (2,990,975 FIG. 2–6 `[fig]`).
- Seed-plate form: edge cells hold the kernel on its most uniform dimension, plus a spring cut-off (Davidson Figs. 90–91 `[fig]`).
- Stack-tube form: a 1-d tube over a one-hole disc (V3 candy sorters `[watched]`).

**Sensorless.**
- With an encoder or Geneva: yes.
- **With 21980: time pulse only.** Real-build cure: Geneva n = 6 (lattice-legal: crank 8 mm, centre 16 mm, R 13.86 mm, motion over 33% of the turn, DERIVED in D2) or a detent (D12). Neither is simulated. Or convert to S1 by oscillating.

**Envelope and change part.**
- Pocket 1.05–1.25 d; every chord < 2 d.
- Pocket diameter about 0.33 of the ring diameter, centre at about 0.59 R (5,191,998 FIG. 4, drawing ratio).
- 3 pockets at 120° (6,536,623 `[fig]`).
- Drop-in pocket ring = change part (4,534,492 FIG. 7 `[fig]`).

**Failures.** FT1, FT3, FT4 (field: two-spring brush-off, worn wheel play `[snippet]` vendiscuss), FT5, FT7, FT8, FT9.
- `[R3]` reference: closed loop 120/120 exactly one; open loop's first command zero in every seed; G4 11.34 N·cm, G5 16.3 N.

**LEGO translation.**
- Ring: turntable 18938/18939 or spokes 32063 on 4032a.
- Floor: 41539 with plates 3023 and half-stud jumpers 15573.
- Ramps between pockets: 3040b.
- Strike-off: three 6632 flaps on passive joints.
- Roof: 41539.

**Evidence (A+).** As in `ATLAS-patents.md` PA1, plus D1, D4, D10, V2, V3, F-1.

**Fragments.** §5 #15, #16, #19, #21.

### S6 · Peripheral compartment ring outside a fixed wall

**Principle.**
- The bulk sits on a central dish sloping outward inside a fixed wall. The compartments lie outside the wall.
- One entry slot, about 2.5 compartments long, is taller than the piece at its leading end and tapers after it, so a half-entered piece is cammed back.
- Floors slope outward to the exit slot (5,603,429 FIG. 1–3, 8A–8D `[fig]`).
- Variant: holders open outward at the rim, closed by the wall, so the floor has no hole (10,380,833 `[fig]`).

**Sensorless.** One compartment per pitch; time pulse under 21980.

**Envelope.** Lentils (P4) are the design case; "bubble gum balls" are stated. Change part = compartment ring.

**Failures and cures.** FT1 cured by the taper; FT8 cured by the dish; FT22 (fall-through) cured by the holeless floor.

**LEGO translation.**
- Dish: 3961 (64 mm) or 50990a (80 mm).
- Wall: bricks 3010/3008 in an octagon.
- Compartments: 6632 dividers on a 3649 or 18938 ring.
- Taper: 3040b and 3665a.

**Evidence (B).** **Fragments:** §5 #22.

### S7 · Side-fed horizontal-axis pocket rotor

**Principle.** A rotary airlock. Feed it from the side on the rising half, never from the top. The inlet ramp ends at shaft height, so the unit settles below the vane-tip circle before the casing closes (3,574,411 FIG. 1 `[fig]`).

**Rules.**
- Gaps < 0.25 d or > 2 d (4,427,136 FIG. 2).
- Relief passage (6,206,247 FIG. 8–9).
- Staggered edges (6,966,466 FIG. 3).
- Pocket blocks as the change part (4,511,067 FIG. 7).
- Fluted roller with two flute sizes selected by sliding the roller axially (Davidson Fig. 78, p. 108 `[fig]`/`[text]`).

**Sensorless.** Time pulse under 21980. The pocket caps the count, so the residual error is zeros.

**LEGO translation.**
- Rotor: 32439 discs with 3706 flute walls.
- Housing: Technic bricks 3701/3702, slopes 3040b.

**Evidence (B).** **Fragments:** §5 #7, #8, #23.

### S8 · Two-stage cascade

**Principle.** An upper loose meter delivers 0..k per stroke onto a single-file ramp. A lower exact meter on the same shaft takes one from the ramp's end per pitch, so bulk doubles become queue items (5,833,117 FIG. 1–5 `[fig]`).

**Field pattern.** "Bulk is lifted, spread into single-file lanes, and only the lane foot is metered" (Wintergatan, Akiyuki `[watched]`). Jones Fig. 7: disc, then pushback wheel, then lane, then regular feed wheel, then alternate stops `[text]`.

**Sensorless.** Set by the lower stage; yes if it oscillates.

**Change part.** The lower module as a bolt-on (3,114,448 `[fig]`).

**Evidence (B).** **Fragments:** §5 #17, #18.

### S10 · Inclined pocket disc with base-level ejector

**Principle.**
- A disc with a few through-holes turns on an inclined base at the low end of a sloped bin.
- A fixed tab at base level, about one article high, ejects only the bottom article; stacked articles ride past (V1, 04:18–04:31 `[watched]`).
- Hurst undercut slots: 1.15 d wide, a steep 60° middle section rolls a second article back, the outer section is reversed 10° "to clear jams" (4,111,332 FIG. 10–11 `[fig]`).
- Knife plus antidoubling wiper (4,589,433 FIG. 1–3 `[fig]`).

**Sensorless.** Doubles are blocked by geometry; zeros are not. Time pulse under 21980.

**Failures (watched).**
- Jam when hot-wired (19:26–19:38).
- Tabs kick back (11:04–11:10).
- Coasting overrun, cured by a brake relay (08:25–08:29).
- 24 V, 0.25 A unloaded, about 0.35 A loaded (transcript).

**Change part.** One disc per 6–7% band (Hurst ships 18).

**LEGO translation.**
- Disc: 18938/18939 tilted 45–60° on 32271 bent liftarm frames.
- Ejector: 6632 on a 2780 pin as a gravity flap.
- Spikes: 3673 pin heads.

**Evidence (A).** **Fragments:** §5 #24.

### S9, S11, S12, S13 (gene donors; no seed this round)

**S9 · step lifter, ball pump, paddle relay.**
- One stroke = one ball at the top once primed (Sawtooth teeth 3040b; phase "Use alignment tool" pp. 15–16 `[fig]`).
- A pump strands the column ("requires priming, and draining ability", GBC wiki `[text]`).
- Donor genes: keyed phase; priming routine after EMPTY.

**S11 · helix and screw.**
- Pitch opening = article thickness ("ohne zu klemmen", Wittenborg `[text]`).
- Spheres roll over a turn (ASSUMED).
- No LDraw helix at this scale.
- Donor gene: variable pitch D/2 → D against stagnant zones (Ola 2011 `[text]`).

**S12 · stack magazine over a notched wheel** (1,662,472 `[fig]`). Needs pre-stacking.

**S13 · finger pickup** (3,552,601 `[fig]`). Spring fingers are not representable.

---

## 4. Cross-species genes (paste into any P)

| Gene | What it does | Evidence | Arena form |
|---|---|---|---|
| **E1 End-stop index (new for 21980)** | `drive` is revolute with a range = one stroke. One command = `dc(+duty)` for longer than the stroke into the upper stop, `brake`, `dc(−duty)` back onto the lower stop, `brake`. The stop, not the clock, sets the dose. | motor-21980.md doctrine; US 6,008,597 (one vend = one cam turn to HOME) `[fig]`; US 5,172,605 (stall before break) `[fig]` | META `open_loop_s`, `open_loop_return_s`, `clutch_Ncm`; `sim2._at_end_stop()` |
| **E2 Clutch fuse at the motor** | 76019 on the motor shaft (1:1 to a 24T), so the motor never pushes more than the slip torque. This makes G4 hold by construction at the stops. | loads.md G1 (2.5–5 N·cm stamped) `[snippet]`; L9; 5,603,429 clutch 62/64 `[fig]` | META `clutch_Ncm` = actuator cap. 3.0 ASSUMED: G4 peak ≤ 6.19, RMS ≤ 3.10 N·cm for 21980 |
| **E3 Brake between commands** | Short the motor after every stroke, so it cannot coast into a second pocket | Big Clive 08:25–08:29, 16:08–16:16 `[watched]` | `brake()` |
| G-a Yielding strike-off | Gap = pocket rim plus less than one article. Yields forward and up; both ends anchored; height is the change part | 2,664,227 Fig. 3–6; 5,191,998 FIG. 2–7; Hull 964,782 FIG. 1 `[fig]`; V1 hinged tabs `[watched]`; F-2 double stripper (US 8,668,559 `[text]`) | Gravity flaps on passive revolute joints with range anchors |
| G-b Clearance rule | Every running gap a unit can reach is < 0.25 d or > 2 d | 4,427,136 FIG. 2 `[fig]`; jam_wheel `[R3]`; GBC *Bind* (< 0.3 d) `[text]` | Static audit per class |
| G-c Head relief / starve the pocket | The pile bears on a roof, a wall or a channel (W < 2d, D ≥ 1d), not on the meter. Mesh-hole false floor: hole between 1× and 2× article length. | 4,470,519, 5,749,797, 5,603,429 `[fig]`; PMC12594764 (maize 14 mm holes, 89.24% qualified) `[text]`; Dixie-Narco "removing the weight" `[text]` | A fixed roof one plate above the pocketed units |
| G-d Agitator coupled to the meter, at the arch | Sweeps the throat every stroke; flush in a wall bay | 2,990,975 `[fig]`; Jones Fig. 7 pushback `[text]`; F-10 (US 7,409,923, app 15/089,692 `[text]`); Thingiverse 3666669 impulse lever `[text]` | Rigid paddle on a follower axle (an oscillating drive gives an oscillating paddle) |
| G-e′ Reverse-retry protocol (21980 form) | No unit seen within 0.8 s of a stroke → repeat the whole stroke (it contains a reverse) ×3, then JAM | PMC4363129 (99.1%) `[text]`; Thingiverse 2959685 `[text]`; 9,980,463 `[fig]`; V1 transcript | Referee closed loop (`command_dc`) plus control.py |
| G-f One change part as one module | All payload-specific surfaces on one drop-in insert; hopper, drive, strike-off and frame identical | 4,534,492 FIG. 7; 6,536,623; 3,888,387; 4,111,332 FIG. 10 `[fig]`; Earthway plates plus masks `[watched]`; Davidson p. 132 `[fig]` | `META['change_parts']`; `build()` reads `LEONIDAS_PAYLOAD` |
| G-g Orient before the pocket | Capsules and lentils fail on orientation, not size: a channel 1 diameter wide forces end-first | 2,880,906 FIG. 2–3 `[fig]`; capsule filler 00:06–00:11 `[watched]`; Davidson edge cells `[fig]` | Rigid channel or cone |
| G-i Antidoubling wiper | A stripper just before release, about 1 d above the cell floor | 4,589,433 FIG. 1–3 `[fig]` | Fixed bar or flap |
| G-j Sloped shear edge, relief passage | Never a square edge against a square edge; give the excess a path | 6,206,247, 6,966,466 `[fig]`; US 8,408,979 and 8,590,737 (ramp, not a blade) `[text]`; 45° tip relief `[snippet]` | Slope bricks 3040b/3665a as edges |
| G-l Throat rule | Any opening bulk must pass: D/d ≥ 5 for spheres, ≥ 7.2 for cubes (p = 0.5 already) | Hafez 2021, Kobyłka `[text]`; granular L1 `[snippet]` | Hopper and bed geometry; multiply the arena's clog-free D/d by about 1.6 (`[R3]` under-clog) |
| G-m 90° direction change at singulation | Lift out of the heap, drop through a moving slot, or skim over an edge into a lane at right angles | GBC wiki *How to line up balls single file*, *Clot* `[text]`; L1, L3 `[watched]` | Geometry |
| G-n Fill dwell by start-stop | Intermittent motion shakes units into cells | Davidson p. 124 `[fig]` (text on the figure page); Brown 63 snap `[fig]` | End-stop strokes are start-stop by construction |
| G-o Pocket-multiplicity check | Per class: free depth < 2 × smallest dimension, width < 2 × smallest width, or declare a floor insert | F-3 (DERIVED); US 8,668,559 bkgd `[text]` | Static check before any run |
| G-p Priming after EMPTY (pipelines only) | Run N priming strokes before counting | L2, L5 `[fig]`/`[watched]` | control.py |

---

## 5. Prompt-fragment bank

Each fragment is followed by its sources in brackets. Fragments with an E-gene are new in this merge. The rest are carried from the tracks, edited to the 21980.

1. "Make `drive` a revolute joint whose range is exactly one stroke. Each command drives into the upper stop for longer than the stroke takes at the worst load, brakes, then drives back onto the lower stop. The stop, not the clock, ends the dose." [E1; motor-21980.md; US 6,008,597; US 5,172,605]
2. "One pocket, sized 1.15–1.25 d with every chord under 2 d_min. At the fill stop it lies open under the bulk bed for the whole time between commands. At the drop stop its solid back closes the feed while it empties." [S1; F-12 `[text]`; 5,624,054 FIG. 1–14; Ogden 1,327,058 `[text]`; 6,536,623]
3. "The pocket leaves the bed moving up and away from it (rising flank), so a half-entered unit rolls back down the bed instead of being pinched; the fixed closing edge is a 45° slope, never a square edge." [3,574,411 FIG. 1; 5,603,429 FIG. 8C; US 8,590,737 `[text]`; G-j]
4. "A slide plate with one counterbore just big enough for one unit forms the floor of the bulk bed. One stroke carries it under a ramped wall edge to a drop hole. While it is there, its solid top face closes the bed." [5,624,054 shuttle 32, counterbore 33; Jones Ch. XVIII Fig. 3]
5. "Two gates on one shaft bound a chamber exactly one unit long, so they are never open together (notches 180° apart). A 180° rock is one dispense. The chamber spacer is the change part." [6,988,465 FIG. 2, 7, 8; Jones Ch. XVIII Fig. 3 `[text]`; L8 fix]
6. "Put a 24T clutch gear 76019 on the motor shaft, so the motor never pushes harder than its slip torque against a stop or a jam." [E2; loads.md G1 `[snippet]`; L9]
7. "Every running gap a unit can reach is smaller than a quarter diameter or larger than two diameters." [4,427,136 FIG. 2]
8. "Never meter by gate-open time." [L8 `[watched]`; V F9]
9. "Feed the gate from a single-file lane 1.05–1.2 d wide, sloped 30–45°. Bulk reaches the lane only over an edge at right angles, never through a funnel." [Jones p. 452; GBC wiki; Wintergatan 03:36–03:39; ball factory 00:05–00:14]
10. "One rocker carries both fingers 180° out of phase. The upper finger is a hinged flap that comes to rest ON article #2 instead of stabbing into the gap between #1 and #2." [Jones Fig. 9 pawl O; Brown 234; Dixie-Narco gate]
11. "Put an oscillating pushback paddle at the lane mouth, moving against the flow each stroke, because the mouth is where arches form." [Jones Fig. 7 wheel D; F-10; G-d]
12. "Lift units out of the bottom of the heap in a well tilted back 15–25°, so a unit that is not fully seated rolls back while it rises. A fixed shelf closes the well before it tips its one unit into the exit." [5,664,698 FIG. 1–3]
13. "Keep the heap below the lift and let an upstream bin trickle into it through a gap wider than 5 d. The lift never pushes through a narrowing." [L1; G-m; G-l]
14. "Make the cells shallower than the unit, so a held unit protrudes and a second has nothing to nest in." [5,170,909 FIG. 17–19]
15. "The single discharge aperture is in a stationary floor under one pocket position. The sector before it is covered by gravity flaps that swing only forward and up, resting one plate above the pocket rim." [5,191,998 FIG. 4; 2,664,227 Fig. 3–6; Hull 964,782]
16. "Three rigid stalks on the carrier sweep 1 d above the pocket tops every pitch; a fixed roof one plate above the pocketed units covers the aperture sector." [2,990,975 FIG. 2–6; 5,749,797 FIG. 1–4]
17. "Upper stage meters loosely onto a single-file ramp; lower stage on the same shaft takes one from the ramp's end per stroke; bulk doubles become queue items." [5,833,117 FIG. 1–5]
18. "Bulk never meets the meter directly: it meets a lift or a flooded pickup, and the meter sees a single-file lane or a pocket." [videos rule 1; Wintergatan; Akiyuki 2012]
19. "Make the pocket-defining insert the one change part. Hopper, drive, strike-off, roof and sensor are identical for every class. `build()` reads `LEONIDAS_PAYLOAD`." [G-f; 4,534,492 FIG. 7; Davidson p. 132; Earthway 01:24–02:40]
20. "Before writing geometry, run the pocket-multiplicity check for P1–P7: free depth < 2 × the smallest dimension, every chord < 2 d_min, bore > d_max." [F-3; 6,536,623 claims 6, 10]
21. "Edge cells hold each article on its least-variable dimension: sphere diameter, lentil on edge (cell 1.1 × thickness), capsule lying." [Davidson Fig. 91 `[fig]`]
22. "Bulk on a central dish sloping outward inside a fixed wall; compartments outside the wall; one entry slot 2.5 compartments long, taller than the piece at its leading end and tapering after it." [5,603,429 FIG. 1–3, 8A–8D]
23. "Feed the pocket rotor from the side on the rising half, never from the top; the inlet ramp ends at shaft height." [3,574,411 FIG. 1]
24. "An inclined disc (45–60°) at the low end of a sloped bin; a fixed ejector flap at floor level, about 0.4 d high, deflects only the article touching the floor out of a side exit; anything stacked above rides past; the flap is hinged so a jammed article pushes it back." [V1 04:18–04:31, 11:04–11:10 `[watched]`; 4,589,433]
25. "Use the exit sensor only to confirm, to rescale the stroke over time and to report JAM. It never stops the motor." [V8 AS&E 00:20–01:40 `[watched]`]

---

## 6. Cross-track FAILURE TABLE mapped to arena tests

**Codes:**
- PF = patents (`ATLAS-patents.md` §4).
- X = failures.md.
- Vid = videos.md §3.
- Dia = diagrams.md §4.
- Lego = lego-movers.md §4.

**"Rep."** = representable in the rigid-body arena:
- **Y** = representable;
- **P** = proxy only;
- **N** = cannot.

| # | Failure as a mechanism | Track refs | Field cure (source) | Arena test | Rep. |
|---|---|---|---|---|---|
| FT1 | **Closing-edge shear or pinch**: a unit half in a cell meets a fixed edge ("rotor crunch", scissoring) | PF1, X8, Dia F1 (D1), Vid F1, Lego 3 | Side or rising-flank inlet; taper; ramp, not blade; gravity flap; relief passage (3,574,411; 5,603,429 FIG. 8C; 6,206,247; US 8,590,737) | Phase-binned stall histogram (torque peaks within ±10° of the closing edge = FAIL); body pair at peak force | Y |
| FT2 | **Gap squeeze**: a running gap between 0.25 d and 2 d | PF2, Lego 3 (bind) | Clearance rule (4,427,136) | Static audit per class; `[R3]` jam_wheel reproduces it | Y |
| FT3 | **Rider double**: a second unit rides on a filled pocket into the drop | PF9, X2, Dia F20, Vid F5, Vid F12 | Strike-off or ejector at one-article height; antidoubling wiper (4,589,433; V1; Earthway) | Tag doubles whose 2nd centre was above the pocket top at release | Y (flap proxy) |
| FT4 | **Strike-off pushed aside, or wrong stiffness** (too stiff starves, too soft doubles) | PF3, PF22, F-2 | Both ends anchored; two independent members (US 8,668,559) | Double rate at fill 10/50/100%; flap deflection log; flap mass ×0.5/×2 | P |
| FT5 | **Pocket multiplicity**: a pocket for the large unit fully encloses two small ones (two 9.7 mm balls or two lentils in a 17.6 × 16 mm pocket) | PF5, PF21, X3, F-3, Dia F8 | One change part per class sized to the least-variable dimension (Davidson; 4,111,332 FIG. 10) | Static check G-o per class, then P2 and P4 run in the P1 pocket | Y |
| FT6 | **Size off the window**: oversize rides on the rim and wedges; undersize takes two | X1, X2, PF4, PF15 | Pocket 1.1 d; change part | Ball size ±3% and **±6%** at fixed geometry; zeros and jams counted separately | Y |
| FT7 | **Arch or bridge above the meter, or at a neck or lane mouth** | PF7, X7, Dia F1–F5, Lego 1–2, granular L | Open bed; throat ≥ 5 d (spheres), 7.2 d (cubes); agitator at the arch; 90° direction change | Arch detector (units within 3 d of the throat at rest > 1 s) on P5, P6, P7; neck sweep 3–8 d; agitator A/B | P (arena under-clogs ×1.6) |
| FT8 | **Head load** presses units into the pinch | PF8, X6, F-4 | Roof or channel; riser; fill to 3/4 | Fill 25/50/100%: peak torque at 100% ≤ 1.2 × at 50% | Y |
| FT9 | **Unfilled pocket (zero)**, worst near empty; last-article stall | PF20, X13, Vid F13, V1, Lego 15, `[R3]` ref wheel (first command zero in every seed) | Fill dwell; start-stop; agitator; uphill loading leg; priming | Zero rate in the last 20% of the hopper reported separately; stranded ≤ 2 (G3) | Y |
| FT10 | **Orientation wedge**: elongated or flat units wedge or interlock | PF10, PF11, X11 | Orienting channel or cone (2,880,906); stepped cavity (2,930,509) | P4–P7 with ±10% aspect | Y |
| FT11 | **Index error, coasting, back-drive, time-pulse drift** | X4, Vid F2, Dia F12, new (21980) | Brake; end stop; Geneva, check pawl or worm (not simulated) | Open loop over all of S2: zero and double rate vs command index (drift shows as a trend); pulse ×0.8/×1.2 | Y (Geneva N) |
| FT12 | **Stall without recovery** | X12, Vid F1, PF19 | Reverse-retry; clutch (PMC4363129; 76019) | FITNESS controller; count clutch-cap saturation time | Y (clutch = actuator cap only) |
| FT13 | **Reversal or a cleared jam releases a free unit** (surge) | X12 (2nd order), Lego 5 | — | Count units in the command after any recovered stall | Y |
| FT14 | **Train breaks before the motor stalls** (then teeth break and give permanent zeros) | PF18, X2 (2nd order) | Stall before break (5,172,605); clutch | G5 tooth force ≤ 10 N at the clutch cap | Partial |
| FT15 | **Fragments and fines** pack the passage | X9, PF25, F-11 (FED3: 1 jam in 47 days) | Avoid crushing; fines gap | 2–4 mm debris spheres at 1% of units must leave the machine | P |
| FT16 | **Cohesion, humidity, sweating** | X10 | Dry storage | μ 0.8 and 1.0 seeds; 1% welded doublets | P / N |
| FT17 | **Phase error between moving members** | Lego 8, PF27, L6 backlash | Keyed gears; alignment jig | Followers are exact in the sim; inject ±5° phase offset per seed | P |
| FT18 | **Stranding** (pump column, screw dead zones) | Lego 7, PF24 | Drain gate; variable pitch | Stranded count (G3) | Y |
| FT19 | **Timed gate = no count** | L8, Vid F9, F10 | Displacement metering | Static: reject any P whose dose is gate-open time | Y (rule) |
| FT20 | **Batch, not count** (drum, bowls, wide treads) | Vid F7, F8, L7 | Feeder stage only | Units per stroke histogram | Y |
| FT21 | **Ballistic exit, bounce, sensor double count** | X18, X19, PF12 | Tilting slide; debounce | Restitution 0.6–0.9; two units 1 mm apart; roll-back through the beam | Y |
| FT22 | **Free vend / fall-through** with the drive idle | X14 | Product wider than the gap | P2 in the P1 build, drive braked 60 s: any unit out = FAIL | Y |
| FT23 | **Axial or radial play**; rotor rides up | X5, PF14, PF17 | Tight structure; preload | ±0.5 mm on the pocket ring only | P |
| FT24 | **Wear, creep, looseness, ABS dust** | X15, X20, Lego 11 | Replace parts | Pocket +5%; flap mass −50% | P / N |
| FT25 | **Wrapper or helix hang-up** | X16, PF23, F-7 | Pusher angle; spacers | P6 with a thin fin on 10% of cubes | P |
| FT26 | **Speed window** (urea: 0.16/0.28/0.40 m/s → 71/89/57% single) | X17 | Mid speed | Duty ×0.5/×1/×2 | Y |
| FT27 | **Sensor dependence; error not attributable** | PF28, PF29 | Drive-side count; per-pocket ledger | G9 run plus a sensor-dead G8 scenario; log the stroke index with each error | Y |
| FT28 | **Hold-back finger stabs article #2; a gate lands on a ball** (scissoring) | Dia F13, 4,470,519 bkgd, L3 (2nd order) | Pressing pawl (Jones Fig. 9); round bars; spacing 1.2 d | P1 ±3% and P5 on the verge; finger contact force at the closing instant | Y |
| FT29 | **End-stop species (new, DERIVED):** the stroke stops short of the stop under load (pulse too short), or the return is partial in the referee's closed loop, so zeros; or it presses the stop too long, so G4 RMS fails | §0 | Pulse ≥ 2× no-load stroke time; clutch cap 3 N·cm; fill window 40% of the stroke | `open_loop_s` ×0.7/×1/×1.5 at μ 0.6 and full fill; G4 RMS on the closed-loop run | Y |
| FT30 | **Spring or rubber-band sensitivity** (jaws, pawls) | Lego 10 | Tune | — | N |

---

## 7. What the rigid-body arena cannot represent

From `failures.md` §4, the patent atlas §8 and the code read for this merge.

**Physics the arena does not have:**
1. **Cohesion and adhesion** (humidity, sugar film, sweating gumballs fusing over hours). Contacts do not pull. Higher μ and welded doublets are proxies only.
2. **Fracture and crushing** (fines, chipped shells, crushed cereal), FED3's main jam cause. Rigid bodies never break.
3. **Creep and softening** (soft shells flatten in storage; hard candy above Tg). The payload shape drifts.
4. **Wear** (oval holes, worn brushes, ABS dust, clutch slip drift). Static proxies only.
5. **Springs, bristles and leaf springs.** Passive joints have no stiffness. Gravity flaps with range anchors stand in for every "yielding" part; bristle let-through is not faithful.
6. **Part-on-part contact.** Cams, pawls, ratchets, Geneva wheels, detents, worm self-locking and gear teeth carry no load. Torque through them is invisible.
7. **Clutch slip as a stochastic part.** The 76019 is modelled as a fixed actuator cap (`clutch_Ncm`), not as a 2.5–5 N·cm per-seed slip (loads.md proposes a U(2.5, 5) draw: not implemented).
8. **Flexible wrappers and flaps; dust on sensors; static charge.**
9. **Arch strength.** Soft contacts make arches fragile; the arena under-clogs (no clogs at D/d ≥ 3 vs ≈ 4.9; granular `[R3]`).
10. **Motor cogging and vibration as a bridge-breaker.** The ideal motor is pessimistic here. Items 9 and 10 do not cancel predictably.
11. **The real 21980.** Its torque and speed are a proxy (BOOST Interactive Motor data, `arena/motor_21980.json`).
12. **Rounded cube edges** (P6 runs with sharp edges).

**Referee shortfalls found in this merge (fix these, do not breed around them):**

- G8 mock credits only new forward travel. It fails every oscillating control after the first unit (§0).
- The closed-loop 21980 controller has no return stroke (§0).
- G10 change parts are not implemented. Every class runs the P1 build.

---

## 8. LDraw spot-check (by this keeper, `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`)

68 IDs checked with `head -1`. All IDs used in `seeds.json` are present. Bounding boxes were measured with `forge/facts/tools/ldraw_bbox.py` (LDU × 0.4 = mm).

| ID | First line of the `.dat` | bbox (mm) |
|---|---|---|
| 21980 | `0 Electric Power Functions 2.0 Medium Motor` | 24 × 24 × 48 (incl. top studs) |
| 22127 | `0 Electric Control+ Hub` | 72 × 40 × 71.2 |
| 26912 | `0 Electric Power Functions 2.0 Boost Colour & Distance Sensor` | 16 × 20.8 × 32 |
| 76019 | `0 Technic Gear 24 Tooth Clutch with DkGray Center` | Ø 25.4 × 8 |
| 3648b | `0 Technic Gear 24 Tooth with Single Axle Hole` | Ø 25.9 × 7.7 |
| 3647 | `0 Technic Gear  8 Tooth` | Ø 9.9 × 8 |
| 3649 | `0 Technic Gear 40 Tooth` | Ø 41.9 × 8 |
| 87761 | `0 Technic Gear Rack  1 x  7 with Pegholes and Axleholes` | 56 × 8 × 8 |
| 18938 | `0 Technic Turntable 60 Tooth Top` | Ø 61.4 |
| 6632 | `0 Technic Beam  3 x  0.5 Liftarm` | 7.2 × 4 × 23.2 |
| 32524 | `0 Technic Beam  7` | 7.2 × 8 × 55.2 |
| 11213 | `0 Plate  6 x  6 Round with Hole and Snapstud` | Ø 48 |
| 41539 | `0 Plate  8 x  8` | — |
| 4286 | `0 Slope Brick 33  3 x  1` | — |
| 3040b | `0 Slope Brick 45  2 x  1` | — |
| 15573 | `0 Plate  1 x  2 with Groove with 1 Centre Stud, without Understud` | — |

Also present: 18939, 3707, 3705, 3706, 2780, 3673, 3713, 3958, 3023, 3039, 59349, 3069b, 2431, 32316, 32523, 60483, 3743, 4716, 2853, 6575a, 3961, 50990a, 4032a, 32278, 2445, 3010, 3008, 3004, 3005, 3622, 3700, 3701, 3702, 3894, 6541, 32063 (`Technic Beam 6 x 0.5`), 4274, 10928, 3665a, 60481, 3298, 43702, 4185a, 32072, 2723, 32439, 2712, 54696, 45601.

**Traps.**
- `45603` is **absent** (FITNESS's motor number; it cost the reference wheel G7).
- `54696` exists but is the SPIKE Medium *Angular* motor, which has an encoder. It is **not the mission motor**. Every unit in `seeds-patents.json` names it and uses `run_angle`. Those units are off-mission until mutated to 21980 (§9).
- `3665`, `4265c` are "Moved to" stubs; `6538c` is missing (patent atlas §7).

---

## 9. Seeds and what happened to `seeds-patents.json`

`seeds.json` (this directory) holds **12 zero-order units, 9 species, at most 2 per species**. Each unit is on the 21980 with the E1–E3 genes.

| Unit | Species | Index | Note |
|---|---|---|---|
| z01 | S1 rotary shuttle drum, horizontal axis | end stop | F-12 × 3,574,411 |
| z02 | S1 oscillating sector pocket plate | end stop | PA1 × E1 crossover |
| z03 | S2 slide plate with one counterbore under an open bed | end stop (rack) | 5,624,054 |
| z04 | S2 two-disc airlock column (180° rock) | end stop | 6,988,465 × Jones Fig. 3 |
| z05 | S3 verge on a lane with a pressing flap and pushback paddle | end stop | Jones Figs. 7–9 |
| z06 | S8 cascade: rocking sweep to a ramp, then a one-pocket rocking sector | end stop | 5,833,117 |
| z07 | S4 rocking scoop out of a V-trough heap | end stop | 5,664,698 × L1 |
| z08 | S4 continuous heap-dipping pocket ring | time pulse (declared) | L1 watched |
| z09 | S5 pocket plate, continuous, flaps, roof, stalks | time pulse (declared) | evidence king, `[R3]` |
| z10 | S6 compartment ring outside a wall | time pulse (declared) | lentil-first |
| z11 | S7 side-fed horizontal pocket rotor | time pulse (declared) | airlock rules |
| z12 | S10 inclined disc with base-level ejector flap | time pulse (declared) | V1 watched |

**`seeds-patents.json` (pat-s01…s12) is kept as a donor pool, not merged.**
- Its P blocks are rich in opened-patent fragments, but they name 54696 and `run_angle`, which the 21980 cannot do.
- A first-order mutation "port to 21980 with E1–E3" makes each one legal. z02, z09, z10 and z11 are already that port for PA1, PA1, PA2 and PA3.

---

## 10. Patent genealogy

The full tree is in `ATLAS-patents.md` §5 and is not repeated here. The four lineages that matter for breeding are below, each read as an M-prompt the field itself used:
- **Oak / Schwarzli:** "make size a change part" (2,664,227 → 4,534,492 → 5,191,998 → 6,536,623).
- **Airlock:** "move the inlet, widen the gap, or give the excess a path" (3,574,411; 4,427,136 → 6,206,247; 5,655,853; 6,966,466).
- **Seed meters:** each child names its parent's failure and adds one part (3,888,387 → 3,999,690 → 4,450,979 → 6,273,010 → 6,581,535 → 7,162,963). This is BREEDER's reflective operator, done by industry.
- **Sphere feeders** (4,470,519; 5,224,659; 5,624,054; 5,749,797; 8,146,778): five roots, none citing another. The escapement, the shuttle and the shielded star were invented over and over. This is the crossover niche that z03–z06 occupy.

No track walked forward citations (Google Patents blocked).

---

## 11. Gaps (what the swarm still could not see)

### Blocked or rate-limited hosts (merged)

| Host | Status | Workaround found |
|---|---|---|
| `archive.org/download` → `dn*` / `ia*` mirrors, `iiif.archive.org` | proxy 403 | `archive.org/cors/<id>/<file>` (videos, PDFs) and `/stream/<id>_djvu.txt` (OCR) |
| `upload.wikimedia.org`, Commons API | HTTP 429 | `tile.loc.gov` PDFs (`www.loc.gov/books/?fo=json`) |
| `cdn.ncbi.nlm.nih.gov` | 403 | None: PMC figures unseen, text only |
| `patents.google.com`, `image-ppubs.uspto.gov`, `patents.justia.com`, `uspto.report` | blocked | HUPD full text (no drawings) |
| YouTube direct, `openbeelden.nl`, Openverse | blocked or 429 | — |
| Forums: `vendiscuss.net`, `gumball.com`, `candymachines.com`, iFixit, Eurobricks, BrickNerd, LUGNET, Google Groups, `web.archive.org` | blocked | — |
| `fab.cba.mit.edu`, `staff.fnwi.uva.nl` (Dorst LEGO Geneva), `github.com/greatballpit/LegoGBC` (not enabled) | blocked | — |
| `philohome.com` (motor comparison, the source Pybricks cites for its motor data) | DNS refused | — |
| `gumball-emotion-machine.webflow.io`, `create-x.gatech.edu` (the floor) | blocked | — |
| `docs.pybricks.com`, `arxiv.org` | blocked | Pybricks API read from GitHub source |

### Never seen by any track

- **No measured jam rate for any single-pocket shuttle, drum or airlock under a bulk head.** S1 and S2 rank on G9 logic, not on G1 data.
- **Jones 1930 figures.** The text is rich, but no drawing was seen. D1, D3, D5, D6, D8 and D10 ratios are ASSUMED.
- **Jenike half-angle charts.** Still `[snippet]`.
- **Bulk-vendor service manuals with wheel dimensions** (Northwestern, Oak, Beaver, Carousel, Ford). Gumball repair videos were stills only.
- **Ogden US 1,327,058 drawing sheet** (429).
- **Torque or force numbers** for any field jam, any patent mechanism, or the 21980 itself.
- **Forward patent citations**, and a systematic CPC-class search.
- **Any LEGO build that dispenses lentils, capsules, cubes or irregular pieces one at a time.** All G10 LEGO translations are R0.
- **Whether the Wintergatan and ball-factory gates are two-finger verges** (not resolved in frames).

### The single source that would most change the ranking

**Philo's motor comparison page (`philohome.com/motors/motorcomp.htm`), the row for the 21980 / WeDo 2.0 Medium Motor: its measured stall torque and torque-speed points.**

The ranking puts the end-stop oscillators first on G9 and assumes the 21980 can push one pocket through its closing edge under a full hopper within G4. Today that rests on:
- a proxy stall of 12.39 N·cm, borrowed from the BOOST Interactive Motor (`motor_21980.json`);
- a 3 N·cm clutch cap, so 9 N·cm at the element through 3:1;
- against a measured `[R3]` 11.34 N·cm peak for the reference wheel's shear edge.

**If the real 21980 is weaker** (plausible for a WeDo-class motor, but **no source** says so), every species whose meter element sees the bed would fail G4 at any useful gearing. That covers S1, S5, S6, S7 and S10. Only the head-relieved lane species would survive: the S3 verge and the S2 airlock column, whose element pushes one unit and not the pile. They would move to the top.

**If it is stronger**, the order holds, and the clutch cap can rise toward the 5 N·cm end of the stamped band.

It is one page on one host that was blocked.

**Runner-up source:** the file and comment set of Thingiverse 2814842, the rotating-cylinder escapement. Its maker says the cylinder "does not fail", but only the description was read (archive mirror 403). Any failure count there would confirm or sink S1's G1.

**The single code change (not a source) that most changes the scores:** give `pbmock/world.py` and `sim2.command_dc` an oscillation mode. Without it, every end-stop seed fails G8 and so cannot pass S1, whatever its mechanism does.
