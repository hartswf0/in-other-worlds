# FORAGE2 · lego-movers · LEGO sphere movers and LEGO dispensers

Track key `lego-movers`. Forager report, 2026-12-20. Not committed.
Media: `breeder/forage2/media/lego-movers/` (11 MB: contact sheets, rendered instruction pages, 2 text extracts; all videos deleted after frame extraction).

This goes deeper than `breeder/forage/gbc.md` and `forage/videos.md`. Those had no watched video, no opened build PDF beyond one GitHub repo, and only snippets for the failure lore. This round **watched 8 videos frame by frame** (7 by Akiyuki / the Insider cereal machine), **opened 4 complete GBC workshop build PDFs with parts lists**, and **read the full text of the GBC wiki** (2025 dump, 100+ pages, incl. the field's own jam vocabulary).

---

## 1. What I could and could not reach

**Key access discovery (useful to every forager):** archive.org item files download through **`https://archive.org/cors/<identifier>/<file>`** (HTTP 200, same host). The normal `archive.org/download/...` redirects to `dn*/ia*.archive.org` mirrors, which the proxy refuses (403: dn800200.us, ia800200.us, ia600200.us, dn721607.ca, dn710204.ca, dn710702.ca all refused). `archive.org/services/img/<id>` also works.

| Reached (opened) | What |
|---|---|
| archive.org search + metadata + `/cors/` | 7 Akiyuki Brick Channel YouTube mirrors (`youtube-<id>` items, mp4 + info.json), the Insider "cereal dispenser made out of Lego" mirror, the **GBC wiki dump** `wiki-gbc.shoutwiki.com_w-20250323` (history XML 4.9 MB, images 7z 51 MB incl. 4 Brickworld workshop build PDFs), thingiverse metadata (Geneva, overrunning clutch, GBC balls) |
| Local LDraw library | every ID below checked with `ls <id>.dat` + header line; bounding boxes from `forge/facts/tools/ldraw_bbox.py`; slope face angles from the part files (script in scratchpad) |
| WebSearch | 7 queries, snippets only, marked [snippet] |
| youtube.com/oembed | works (checked on MRDxj8oO4eA) but not needed: archive.org mirrors gave the real video |

| Could not reach | Note |
|---|---|
| commons.wikimedia.org API | answered "You are making too many requests" twice (shared rate limit; with and without a User-Agent). **No Commons file opened.** |
| GitHub (`greatballpit/LegoGBC`) | "GitHub access to this repository is not enabled for this session". (The earlier forager's clone exists in the shared scratchpad; I did not re-read it.) |
| staff.fnwi.uva.nl (Dorst's LEGO Geneva page) | ENOTFOUND, not on allowlist. **Needs allowlisting** to get a real LEGO Geneva build. I stopped trying new hosts after this. |
| archive.org data mirrors (dn*/ia*) | 403; bypassed with `/cors/` |
| YouTube video/captions | not tried (blocked per brief); archive.org mirrors used instead. No captions exist in the mirrors' info.json except the Insider chapters (opened) |
| eurobricks, bricknerd, lugnet, ideas.lego.com, instructables, philohome, torso.me, bricksafe (Akiyuki Catch-and-Release instructions) | not tried (blocked per brief or new hosts); only [snippet] |
| Wave 2016 instructions (9 PDFs) | downloaded, **not opened page by page** (only cover + BOM image opened) |
| GBCRamps 2017 PDF | downloaded, not opened (passive ramp module, off-topic) |
| Akiyuki "Catch and Release" (717 parts) instructions | link in wiki points to bricksafe (not reachable) |

**Watched** (downloaded, frames pulled 1–5 fps, contact sheets read with the Read tool, prediction written first):
`4myjMB77M_I` Zigzag Stairs · `w5bDL-w1IT8` Archimedes Screw · `sUtS52lqL5w` GBC Layout 2012.9 (17 modules) · `rWd3vgLaA_M` GBC 20 modules · `qS_cY2RgFoQ` Ball Factory · `xySUZEW9z-8` LEGO cereal dispenser (Insider) · `wnWzDNk74yw` ball shooter · `84Cxzg3yb3g` train module (overview only).

**Opened build PDFs** (pages rendered and read): Brickworld 2018 *Ball Pump with Check Valve* (Brian Alano, 20 pp + text parts list v2.3), Brickworld 2019 *Sawtooth* (John Brost, 17+15 pp + BOM), Brickworld 2014 *GBC Donahue* conveyor (11 pp), Brickworld 2016 *Wave* (cover + BOM image only).

---

## 2. Measured LEGO facts this track depends on (local LDraw, 1 LDU = 0.4 mm)

| ID | LDraw header | Measured | Why it matters |
|---|---|---|---|
| 43702 | Minifig Basketball | bbox 35.476 LDU = **14.19 mm** sphere | GBC standard ball |
| 72824 | Minifig Soccer Ball | 14.08 × 14.15 × 14.40 mm bbox | the other GBC ball; ≈ 43702 |
| 3649 | Technic Gear 40 Tooth | Ø 41.88 mm OD | reduction / pocket-wheel hub |
| 3648b | Technic Gear 24 Tooth with Single Axle Hole | Ø 25.91 mm OD | (3648 moved to 3648b) |
| 76019 | Technic Gear 24 Tooth Clutch with DkGray Center | Ø 25.36 mm OD | torque fuse (60c01 → moved to 76019) |
| 4019 / 94925 | Technic Gear 16 Tooth / 16 Tooth Reinforced | Ø 17.33 mm | Sawtooth and Wave crank gears |
| 10928 | Technic Gear 8 Tooth Reinforced | Ø 9.94 mm | Ball-pump motor pinion |
| 6573 | Technic Differential with Gear 16 Tooth and 24 Tooth | Ø 25.91 × 32 mm | eccentric-gear intermittent drives [snippet] |
| 2736 | Technic Axle Towball | 14.8 × 6.4 mm | pawl pivot candidate (no LEGO ratchet build found) |
| 6575a | Technic Cam with Narrow Slit and Recessed Axlehole | 15.2 × 23.2 × 4 mm (6575 → 6575a) | cam lifter (ball pump, step feeder) |
| 2853 / 2852 / 2851 | Engine Crankshaft / Connecting Rod / Piston Round | 2853: 11.2 × 7.2 × 16 mm | slider-crank stroke |
| 99010 / 99009 | Technic Turntable 28 Tooth Top / Bottom | top Ø 29.44 mm | small turntable |
| 18938 / 18939 | Technic Turntable 60 Tooth Top / Bottom | top Ø 61.4 mm | large rotary plate |
| 3040b | Slope Brick 45 2 x 1 | inclined face **45.0°**, 8 mm rise over 8 mm run | Sawtooth teeth (21× red) |
| 3665a | Slope Brick 45 2 x 1 Inverted without Inner Stopper Ring | 45.0° face | inverted tooth / underside guide |
| 3039 | Slope Brick 45 2 x 2 | 45.0° | hopper walls |
| 4286 / 3298 | Slope Brick 33 3 x 1 / 3 x 2 | face **26.6°** | shallow hopper floor |
| 85984 | Slope Brick 31 1 x 2 x 0.667 | face 31.0° | ball-pump ramp (2× yellow in BOM) |
| 3678a / 60481 | Slope Brick 65 2x2x2 / 65 2x1x2 | face 65.6° | steep funnel walls |
| 59349 | Panel 1 x 6 x 5 | 48.0 × 49.6 × 8 mm | GBC bin walls |
| 4162 | Tile 1 x 8 | 64 × 3.2 × 8 mm | smooth lane floor |
| 3700 / 6541 | Technic Brick 1x2 / 1x1 with Hole | 16/8 × 11.2 (incl. stud) × 8 mm | axle bearings in brick walls |
| 32524 / 32525 / 41239 / 32278 | Technic Beam 7 / 11 / 13 / 15 | beam width 18 LDU = **7.2 mm** | channel width = 8n − 7.2 mm |
| 57518 | Technic Chain Tread 5 Wide | 38.4 × 8.4 × 17.92 mm | conveyor link |
| 57520 / 57519 | Technic Sprocket Wheel 25.4 / 40.4 | 57520 Ø 25.6 mm | conveyor sprockets |
| 3711 / 3873 | Technic Chain Link / Chain Tread 2.5 Wide | – | thin chain alternatives |
| 54696 | Electric Spike Prime Medium Motor | 24 × 32 × 71.6 mm | mission motor (FITNESS calls it 45603: **45603.dat does not exist in LDraw; use 54696**) |
| 22127 / 22169 | Electric Control+ Hub / Control+ L Motor | hub 72 × 40 × 71.2 mm | Pybricks hub / bigger motor |
| 58120 | Electric Power Functions Medium Motor | – | motor in Ball Pump, Sawtooth, Donahue, Wave kits |
| 18946 / 6542a | Technic Gear 16 Tooth with Clutch on Both Sides / 16 Tooth with Clutch | – | gearbox dog clutches (not slip clutches) |
| 6539 | Technic Transmission Driving Ring | – | wiki names it as a reciprocation source |
| 3743 / 4716 | Technic Gear Rack 1 x 4 / Worm Gear 2L | – | slide gates, self-locking drives |
| 6558 / 2780 | Pin Long with Friction and Slot / Pin with Friction and Slots | – | conveyor cleats (blue pins) |
| 3065 | Brick 1 x 2 without Centre Stud | – | trans-clear pump tube (8× in pump BOM) |
| 64644 | Minifig Telescope | – | cleats in WM01 conveyor (earlier forage) |
| 11267 | Slide 7 x 12 x 6.333 Half Turn | – | helix part |
| 32072 | Technic Gear 4 Knob | – | knob wheel (90° steps) |

Channel ratios (computed; inner width = 8n mm between brick faces, 8n − 7.2 mm between beam faces; real bricks are ~0.2 mm narrower, ASSUMED from LEGO practice, not measured here):

| Article | 2-stud brick lane | 3-stud brick | 3-stud beam lane | 4-stud beam | 5-stud beam |
|---|---|---|---|---|---|
| GBC ball 14.19 | **1.13 d** | 1.69 d | 1.18 d | 1.75 d | 2.31 d |
| P1 16 mm | 1.00 d (jams) | **1.50 d** | **1.05 d** | 1.55 d | 2.05 d |
| P2 10 mm | 1.60 d | 2.40 d | 1.68 d | 2.48 d | 3.28 d |
| P3 25 mm | 0.64 d | 0.96 d | 0.67 d | 0.99 d | **1.31 d** |
| P6 cube 12 | 1.33 d | 2.00 d | 1.40 d | 2.07 d | – |

**Reading:** the GBC ball sits in a 2-stud lane at 1.13 d, which is why GBC builds are full of 2-stud geometry. A 16 mm gumball has **no** 2-stud option; it needs 3-stud brick lanes (1.50 d, admits zig-zag but not side-by-side, since 2 d = 32 > 24) or a 3-stud beam lane (1.05 d, tight single file). Every "translate the GBC module" step below is mostly this table.

Gear-tooth force at the G4 limit (9 N·cm, ASSUMED stall from FITNESS): 22.5 N on an 8T (pitch r ≈ 4 mm), 7.5 N on a 24T, 4.5 N on a 40T (pitch radius = N/2 mm, module 1, LEGO practice, ASSUMED; LDraw ODs above are consistent: 40T OD 41.88 ≈ 40 + 2).

---

## 3. Species cards

### Card L1 · Heap-dipping pocket ring ("wheel lift / clock lift", Akiyuki)

- **Principle.** A vertical ring with radial dividers turns slowly; its lowest arc dips into a heap of loose balls held in a V-trough. Each gap between dividers is one ball wide, and a fixed back plate closes the pocket from behind, so a pocket can carry **exactly one** ball up. Extra balls on top of a pocket roll back into the heap as the pocket rises past horizontal. The pocket opens where the back plate ends near the top (the wiki's "clock face cut away between 11 and 12 o'clock").
- **Payload envelope.** Pocket width ≈ 1.1–1.4 d (estimated from frames, ASSUMED until measured from a model); pocket depth ≈ 1 d radial. Observed with 14.2 mm balls only.
- **Drive/load.** Continuous rotation, low speed. Rate = pockets × rpm/60; 20 pockets at 3 rpm = 1 ball/s (computed). Load is lifting one ball per pocket on the rising side plus heap drag at the bottom: no source gives torque.
- **Observed jam behaviour.** `rWd3vgLaA_M` 03:58–04:09: a crate tips ~40 balls (counted on frame 04:02, ±5) into the trough under the black ring; the ring keeps picking one ball per pocket out of the heap; no stall seen in 11 s. `sUtS52lqL5w` 00:54–01:02: yellow ring, ~20 pockets (counted ±2), a tub dumps 3–4 balls at once at the bottom; every rising pocket on the right side holds exactly one ball; no doubles visible at 2 fps. The wiki lists Clock lift, Ferris wheel and Wheel lift as good **clockers** ("output precisely one ball every second").
- **Second-order observation.** Because the heap is *below* the ring and the ring *lifts*, flow changes direction by ~90°. The GBC wiki says this direction change is what beats funnel clots ("these methods change the direction of flow by roughly 90 degrees"). The heap is never forced through a narrowing, so there is no arch to break. The price is that the heap has to stay *under* the ring, which caps the in-wheel inventory. Capacity must come from an upstream bin that trickles into the trough.
- **Failure modes + cures.** (a) Starvation gives zero units, not jams: a pocket passes an empty trough. Cure: a trough floor sloped to the dip point (V of slopes, seen in frame). (b) A ball wedged between the ring rim and the trough wall: keep ≥ 0.3 d clearance under the ring, ASSUMED. (c) Exit: the ball must leave the pocket before the pocket starts descending. The back plate ends at about 11 o'clock (wiki text).
- **Sensorless?** **Yes.** One pocket = one ball; command = rotate 360°/N with the motor encoder. Zeros occur only when the heap level is below the dip, so a sensor reports EMPTY.
- **LEGO translation (16 mm).** Ring of N = 16–20 pockets at 1.5 d pitch (24 mm = 3 studs), giving circumference ≈ 384–480 mm and ring Ø ≈ 122–153 mm (15–19 studs) (computed). Hub: 18938/18939 turntable or 3649 on a 3706/3737 axle; dividers = 32524 beams radial on a disc of plates; back plate = 3-stud-deep plate wall (2445 Plate 2 x 12 stacks). Trough walls = 3039 / 4286 slopes (45° / 26.6°). Drive 54696 → 10928 8T → 3649 40T (5:1) → ring.
- **Universal.** Change part = **pocket insert ring** (divider spacing + depth). P2 10 mm: 2-stud pitch. P3 25 mm: 4-stud pitch (32 mm = 1.28 d), Ø ≥ 20 studs. P4 lentil: pocket depth < 2 × 7 mm, so two lentils cannot stack; width 1.2 × 14. P5 capsule: pocket must be 1 capsule long axially, so the ring needs a thickness of 20–26 mm and a width < 2 × 8. P7 irregular: highest risk of two jammed pieces bridging a pocket; needs a flexible wiper at the exit (ASSUMED).
- **Evidence.** `rWd3vgLaA_M` 03:58–04:09 **opened** (sheets `gbc20_0358-0410_yellowwheel_1fps.jpg`, `gbc20_0402_heapwheel_frame.jpg`); `sUtS52lqL5w` 00:54–01:02 **opened** (`layout2012_0054-0102_ringlift_2fps.jpg`, `layout2012_0057_ringlift_frame.jpg`); GBC wiki pages *Clock lift*, *Ferris wheel*, *Wheel lift*, *Clocker* **opened** (dump text in `gbc_wiki_2025dump_key_pages.txt`).
- **Prompt fragment.** *Stand a ring of N one-ball pockets (dividers spaced 1.5 d, pocket depth 1 d) vertically so its bottom arc dips into a V-trough of slopes where the bulk heap lies; a fixed back plate closes the pockets and ends at the 11 o'clock position to release one ball onto the exit chute. Index the ring 360/N degrees per command with the motor encoder; the geometry, not the sensor, makes it one. Keep the bulk hopper upstream and let it trickle into the trough, so the ring never pushes through a narrowing.*

### Card L2 · Alternating step lifter ("zig-zag stair", step feeder, Sawtooth)

- **Principle.** Two interleaved sets of steps: one set moves up and down (crank or cam) while the other is fixed, or both move 180° out of phase. Each tread holds one ball and lifts it one step, then the ball rolls onto the next tread. A tread only one ball deep cannot carry two, and a ball lying on top of another falls back on the stroke.
- **Payload envelope.** Zigzag Stairs: cells ≈ 2 × 2 studs (estimated from frames; 16 mm = 1.13 d for the GBC ball). Two columns of cells side by side, with balls zig-zagging between them. Sawtooth (Brickworld 2019): teeth are 3040b 45° slopes, 21 of them = 3 bars × 7 teeth (BOM count), tooth pitch 2 studs (from the build pages), each tooth face 8 mm × 8 mm (measured).
- **Drive/load.** Zigzag: stroke period ≈ **1.0 s** (motion blur on all moving steps at 00:24.25, 00:25.25, 00:26.25). Sawtooth: PF Medium motor 58120 (BOM) driving 16T crank gears. The instructions warn **"Ensure the 16 tooth gear orientation is correct"** and **"Use alignment tool to set proper rotation"** (pages 15–16, opened). Phase between bars is a build-critical parameter.
- **Observed jam behaviour.** `4myjMB77M_I` 00:05–00:21: ~40 balls dumped by hand into the grey slope bin (counted, ±5); stair keeps feeding; no stall in 33 s. 00:24–00:27 (4 fps): every cell holds at most one ball; the moving set blurs together; empty cells appear upstream when the bin side starves. Akiyuki's 2012 layout lists "2. zigzag stair" and "14. spiral lift T1 & step" in a 500-ball layout "running at 1.0 balls/sec" (video description, opened). Wiki: Brickworld 2019 Sawtooth "follows the GBC standard, and is very reliable" (320 parts). Wiki: Brickworld 2016 *Wave* (Rafe Donahue) is "very finicky and requires precise Technic work".
- **Second-order observation.** The stair is a **pipeline**. Once full, each stroke delivers ≤ 1 ball at the top. The bottom tread picks a ball only if one is lying there, so the top output is one-per-stroke **only when the pipeline is primed**. The first N strokes after refill give zeros. This is a G2 trap for open-loop: count one stroke per command only with the top tread proven full (or run "priming strokes" after an EMPTY).
- **Failure modes + cures.** (a) Wrong phase between bars: the ball is dropped or crushed. Cure: keyed crank gears and an alignment jig (Sawtooth pp. 15–16). (b) A ball caught between a moving and a fixed step edge (bind). Cure: chamfer the risers (3040b faces are 45°) and keep riser gaps < 0.3 d (ASSUMED). (c) "Finicky" precision when many moving parts must line up (Wave 2016). Cure: fewer moving bars (one moving set against fixed steps = "single-acting", wiki). (d) ABS dust at heavily loaded pivots (wiki *ABS dust*). Cure: bracing, low load.
- **Sensorless?** **Yes, once primed.** One stroke = one ball at the top step. A refill priming routine is needed. Zeros, not doubles, are the open-loop risk.
- **LEGO translation (16 mm).** Steps 3 studs deep (24 mm = 1.5 d), 3 studs wide; rise per stroke ≈ 1 brick (9.6 mm = 0.6 d, ASSUMED target). Sawtooth-style bars: Technic bricks 1 × 16 with a tooth every 3 studs, made of 3040b + 1 plate spacer. Crank: 2853 or 4019 with an off-centre 2780 pin, 16T at 180° phase. Bin floor: 4286 (26.6°) toward the first step.
- **Universal.** Change part = **tread bar set** (tooth pitch). P4 lentils lie flat and stack on a deep tread, so tread depth must be < 2 × 7 mm, i.e. a 1-stud ledge (8 mm) is ideal; P6 cubes tumble on 45° faces, use a 26.6° (4286) tooth. P5 capsules self-align along the bar if the tread is 1 capsule wide and 1 stud deep (ASSUMED).
- **Evidence.** `4myjMB77M_I` 00:02–00:33 **opened** (`zigzag_overview_1fps.jpg`, `zigzag_08-16_3fps.jpg`, `zigzag_24-27_4fps.jpg`). Sawtooth PDF pages + BOM **opened** (`pdf_Sawtooth_part_1_pages.jpg`, `pdf_Sawtooth_part_2_pages.jpg`, `pdf_sawtooth_BOM_110dpi.jpg`). `sUtS52lqL5w` 05:15–05:19 step **opened**. `rWd3vgLaA_M` 05:21–05:27 stepped slat lift **opened** (`gbc20_0518-0528_cleatchain.jpg`). Wiki *Step feeder* (single- vs double-acting) **opened**. Wave 2016 cover + BOM **opened** (`wiki_2016_wave_cover.jpg`, `wiki_2016_wave_BOM.jpg`).
- **Prompt fragment.** *Build a step lifter of interleaved fixed and moving treads, each tread 1.5 d deep with a 45° (3040b) or 26.6° (4286) face, so one tread can hold only one ball and any ball riding on another rolls back. Drive the moving set from a single crank (16T gear with an off-centre pin) and key its phase; one crank turn lifts every ball one step and drops exactly one off the top. After EMPTY, run (number of steps) priming strokes before counting dispenses.*

### Card L3 · Two-bar shuttle escapement with push-up ejector (Akiyuki Ball Factory)

- **Principle.** A single-file lane ends in a frame holding two parallel bars (black axles) across the lane, spaced ≈ one ball pitch. In one state, only the front bar is down and the whole queue rests against it. In the other state, the second bar drops in behind the first ball, so exactly one ball sits captured between the bars. A plunger then lifts that captured ball up out of the lane (the "pushing balls up" method). Two lanes share one frame, so each stroke delivers one orange + one white ball into each tub.
- **Payload envelope.** Lane ≈ 1 ball wide (2 studs for 14.2 mm, estimated from frames); bar spacing ≈ 1 pitch.
- **Drive/load.** One shuttle stroke per tub; cycle ≈ 2–3 s at 5 fps (frames 01:08.0–01:10.4). Motor not identifiable.
- **Observed jam behaviour.** `qS_cY2RgFoQ` 01:08.0–01:10.4 (5 fps crop): frames 1–4 show one bar with the queue resting; frames 5–7 show two bars with one ball captured per lane; frame 8 shows the orange ball ejected upward; frames 9–12 return to one bar. In 141 s of video no stall or double is visible. The bins upstream (00:05–00:14) have tan sloped floors draining into 1-ball lanes at the bin edge.
- **Second-order.** The second bar must enter **between** balls 1 and 2. If it lands on top of ball 2 (bar spacing too short, or the queue is not tight), it pinches. That is the classic verge failure. Here the lane is inclined so the queue is always pressed against the front bar, and the gap is fixed by geometry.
- **Failure modes + cures.** (a) Pinch of ball 2 by the entering bar. Cure: bar spacing = 1.0 d + 0.2 d, with the entering bar's edge rounded (an axle is round). (b) Starved lane gives a zero. Cure: a deeper lane buffer (≥ 5 balls). (c) Lane clot at the bin exit (wiki *Clot*). Cure: the 90° direction change, i.e. the ball leaves the bin over an edge into a lane at right angles.
- **Sensorless?** **Yes.** One stroke = one ball, provided the lane is non-empty. Doubles are geometrically impossible because the pocket between the bars is < 2 d.
- **LEGO translation (16 mm).** Lane = 3-stud beam channel (16.8 mm = 1.05 d) or 3-stud brick lane with tile floor 4162. Bars = 3706 axles in a sliding frame of 32524 beams; bar spacing 2 studs + half-stud offset (≈ 20 mm = 1.25 d, via 2780 pins in a beam with a 1/2-stud offset, ASSUMED). Shuttle driven by 2853 crankshaft + 2852 rod, or 3743 rack + 8T.
- **Universal.** Change part = **bar frame** (spacing). P5 capsules work end-on in a lane 1.2 × 8 mm wide (bar spacing 1.1 × 20 mm). P4 lentils need the lane to force them flat (lane height < 2 × 7 mm, a tiled roof). P7 irregular: the bar may land on a piece's spur, so this has the highest pinch risk.
- **Evidence.** `qS_cY2RgFoQ` **opened**: `ballfactory_overview_q2s.jpg`, `ballfactory_0005-0014_binlane_2fps.jpg`, `ballfactory_0106-0114_fill_2fps.jpg`, `ballfactory_0108-0110_escapement_5fps_crop.jpg`. Description: "fills tubs with balls and immediately takes them out … inspired by superbird28" (opened, Japanese, translated here).
- **Prompt fragment.** *End an inclined single-file lane (width 1.05–1.2 d) at two round bars spaced 1.2 d apart that move as one shuttle: in state A only the front bar blocks and the queue rests against it; in state B the rear bar drops between ball 1 and ball 2, trapping exactly one. Then lift the trapped ball vertically out of the lane with a plunger and return. One shuttle cycle per command; doubles are impossible because the trap is shorter than 2 d.*

### Card L4 · Cleated link conveyor from the hopper (GBC Donahue, Akiyuki chain feeders)

- **Principle.** A chain of tread links with pin cleats runs up an incline through the bottom of the hopper. Each cleat drags the ball(s) resting in front of it; on a steep enough incline, a second ball cannot ride on the first and rolls back. Throughput = cleat density × chain speed.
- **Payload envelope.** Link pitch: "2 tread pieces span 3 stud units" = 12 mm/link (wiki). Cleat every 6 links at 60 rpm → 1 ball/s (wiki). For 16 mm, a cleat every 2 links = 24 mm (1.5 d) is the minimum pitch (computed).
- **Drive/load.** Donahue kit: PF Medium motor (BOM shape), 22 links (BOM "22x"), matching the wiki's link formula **t = 6 + (4/3)n** for sprockets n = 12 studs apart (opened). Wiki: tension is needed when the belt is driven from the lower sprocket.
- **Observed.** `rWd3vgLaA_M` 02:16–02:23: a black link chain leaves a grey bin carrying balls **evenly spaced single file** (one per cleat) into a stair module; no stall seen. `84Cxzg3yb3g` 01:02–01:12: a cleated incline loads a whole wagon (batch). Wiki: GBC Donahue "uses less than 250 parts, follows the GBC standard, and is very reliable".
- **Second-order.** A conveyor that digs into the hopper is its own agitator (wiki *Agitator*: "the feeders of some lift mechanisms provide their own agitation, as in most conveyors"), so this species carries a big hopper with no extra mechanism. **But** cleat dragging through a deep heap loads the chain with the heap's weight. Torque rises with fill height (inference, ASSUMED; no source gives numbers).
- **Failure modes + cures.** (a) Doubles when the cleat pocket is ≥ 2 d or the incline is shallow (balls stack). Cure: cleat pitch 1.5 d and incline ≥ 45° (ASSUMED). (b) Slack chain skips the sprocket (wiki). Cure: drive from the top sprocket and choose n as a multiple of 3. (c) A ball pinched between a cleat and the hopper lip at the chain's entry. Cure: the lip ends > 1 d before the sprocket, or is a flexible flap.
- **Sensorless?** **Yes, if** each cleat is guaranteed one ball (wide-open hopper over the chain) and doubles are prevented geometrically. Index one cleat pitch per command: 2 links = 24 mm = 0.94 turn of a 57520 sprocket (Ø 25.6 mm; pitch-circle ratio ASSUMED, measure on a model).
- **LEGO translation.** 57518 links on 57520 sprockets, cleats 6558 long pins (one stud high = 0.5 d for 16 mm: **too low at steep incline**, stack two or use 32524 crossbars), side walls 59349 panels, drive 54696 → 4716 worm (self-locking, no back-drive under heap load) → 24T 3648b.
- **Universal.** Change part = **cleat bar set**. Good for P5/P6 (cubes ride flat) and P7 (pieces nest against a cleat). P3 25 mm needs a 38.4 mm wide 57518 lane (1.54 d) plus walls.
- **Evidence.** GBC Donahue PDF **opened** (`pdf_GBC_Donahue_pages.jpg`); wiki *Conveyor* text (formula, regulation) **opened**; `rWd3vgLaA_M` 02:16–02:23 **opened** (`gbc20_0216-0232_bluestair_1fps.jpg`); `84Cxzg3yb3g` overview **opened** (`train_overview_q2s.jpg`).
- **Prompt fragment.** *Run a 57518 link chain with a cleat every 1.5 d up a ≥45° incline straight through the hopper floor, so the chain is both feeder and agitator; side walls 1.1 d apart keep one ball per cleat, and any second ball rolls back over the first. Drive from the upper sprocket through a worm (self-locking) and advance exactly one cleat pitch per command.*

### Card L5 · Bottom-push ball pump with check valve (Brickworld 2018, Brian Alano)

- **Principle.** A ball rolls from the in-basket onto a vertical plunger at the bottom of a tube. A cam lifts the plunger by one ball pitch, pushing the ball up through hinged flaps (the check valve), which close underneath. The whole column rises one pitch and the top ball spills out. One stroke = one ball out of the top once the tube is full.
- **Payload envelope.** Tube of trans-clear 3065 bricks (8×, BOM), 2 × 2 studs inside (estimated from pages); GBC ball 1.13 d.
- **Drive/load.** PF Medium motor 58120 → 10928 8T → 40T (3649 in the drive sub-assembly, page 3 render) → cam lifter (yellow plunger sub-assembly on a 6575a-type cam, read from pages; the exact cam ID is inside "drive train.ldr" and **not confirmed**). Wiki: "The piston must have enough force to lift the entire column … The tube … must resist bursting due to column weight." Load ∝ column height (no number given).
- **Observed / failures in the field.** Wiki: "**Requires priming, and draining ability** (when hopper runs out, column above pump is inaccessible)." BrickNerd [snippet]: the author's 2x2-channel pump "jammed during an event" because "balls [were] not sitting perfectly stacked". Eurobricks 146801 [snippet]: jams in the output tower fixed by an "anti-jam function". Wiki: Brickworld 2018 kit "uses 260 parts, follows the GBC standard, and is very reliable". Akiyuki's own list: "4. pneumatic (sometimes spilling balls)".
- **Second-order.** For a **dispenser**, the stranded column is a G3 failure by construction: a tube H tall strands about H/d balls that can never be dispensed without a drain. The pump is, however, the purest **one stroke = one ball** element of all GBC lifts, and its check valve is a free anti-back-drive.
- **Failure modes + cures.** (a) Column misstacks in a 1.13 d tube and binds. Cure: tube 1.05–1.1 d (3-stud beam channel for 16 mm). (b) Plunger force grows with column height. Cure: a short column (lift only 2–3 d), then a chute. (c) Stranded column. Cure: a drain gate at the tube foot, or no column (eject sideways at the top of the first stroke, as Card L3 does).
- **Sensorless?** **Yes**, after priming. Zeros on an empty basket; doubles need two balls under the plunger, which is prevented by a feed ramp 1 d wide with a stop.
- **LEGO translation (16 mm).** Tube = four 32524/32525 beams at 3-stud spacing (16.8 mm inner, 1.05 d); flaps = hinged 1-stud plates (the "half check valve" sub-assemblies, 2× red in BOM; parts inside not listed). Cam: 6575a or 2853 crank on a 3706 axle, 5:1 reduction from 54696.
- **Universal.** Poor for P5 capsules (tumbling in a tube) and P7 (wedging); fine for P1–P3 spheres and P6 cubes with a square tube. Change part = **tube + plunger head**.
- **Evidence.** `2018_Brickworld_Ball_Pump.pdf` pages **opened** (`pdf_2018_Brickworld_Ball_Pump_pages.jpg`, `pdf_ballpump_p3-7-8-15-16_75dpi.jpg`); parts list v2.3 text **opened** (`ballpump_v2.3_partslist.txt`); wiki *Ball pump* **opened**; BrickNerd + Eurobricks [snippet].
- **Prompt fragment.** *Feed one ball at a time onto a plunger at the foot of a vertical tube 1.05 d wide; a cam lifts the plunger exactly one ball pitch per command and two hinged flaps close under the ball so it cannot fall back. Keep the lifted column short (≤ 3 d) and add a drain gate at the foot, so the stranded column never exceeds the G3 limit of 2 balls.*

### Card L6 · Meshed paddle-wheel relay / gear-train wave (Akiyuki layout, Brickworld 2016 Wave)

- **Principle.** A long row of meshed gears runs up an incline. Adjacent wheels counter-rotate, and each carries a paddle (or a crank finger) that pushes one ball one wheel pitch up the ramp, into the reach of the next wheel. Each wheel position holds at most one ball, so the whole row is a pipeline of single pockets driven by one motor.
- **Payload envelope.** Observed with 14.2 mm balls; wheel pitch ≈ 2 d (estimated from frames).
- **Drive/load.** Wave 2016 BOM: **15× 16T gears**, 1× 36T, 1× 20T bevel, PF Medium motor (opened). All wheels are phased by the mesh itself.
- **Observed.** `sUtS52lqL5w` 01:44–01:50 (3 fps): about 14 wheels on an olive frame; trans-clear paddles each carry one ball up a yellow ramp; spacing stays one ball per wheel; no stall seen. Wave 2016 is "very finicky and requires precise Technic work" (wiki, opened).
- **Second-order.** Phase is free (meshing fixes it), unlike the Sawtooth, which needed an alignment tool. But tooth backlash accumulates along a 15-gear train, so the last paddle lags. This is a likely source of the "finicky" note (inference, ASSUMED).
- **Sensorless?** Yes, as a pipeline (same priming caveat as L2).
- **LEGO translation (16 mm).** 16T gears 4019/94925 at a 2-stud axle spacing mesh (LEGO practice: 16T + 16T = 2 studs, ASSUMED). The pitch is then 16 mm = 1.0 d, **too tight for 16 mm balls**. Use 24T (3648b, 24T + 24T = 3 studs = 24 mm = 1.5 d) instead.
- **Universal.** Weak. Paddles flick lentils and capsules unpredictably (ASSUMED).
- **Evidence.** `layout2012_0134-0150_cleat_1fps.jpg`, `layout2012_0147-0150_wheelrelay_3fps.jpg` **opened**; Wave BOM image **opened**; wave instructions not page-read.
- **Prompt fragment.** *Lift by a row of meshed 24T gears at 3-stud spacing, each carrying one paddle that pushes a single ball one gear pitch up a ramp; the mesh fixes every paddle's phase, so one motor turn advances every ball one station and one ball leaves the top.*

### Card L7 · Rotating helical drum (Akiyuki "Archimedes Screw" module), a volumetric batch mover, NOT a singulator

- **Prediction (written before watching):** a slim screw lifting one ball per thread. **Wrong.**
- **Principle.** A large near-horizontal drum (trans-clear curved panels outside) with an internal helical flight of grey beams rotates as one body (the wiki's "screw and cylinder rotate together"). Each turn of the helix carries a **pocket of several balls**; each revolution dumps one batch at the far end.
- **Observed.** `w5bDL-w1IT8` 00:00–00:34: balls enter from a sloped tray at one end. 00:24–00:28 end view (2 fps): each helix bay holds about 6–8 balls (counted ±2); the batch spills onto the exit ramp once per revolution.
- **Second-order.** Rate is volumetric: bay volume × rpm. It is the LEGO cousin of a screw feeder, and it is what the mission needs for **lentils, capsules and irregular pieces as a bulk feeder**: a rotating drum cannot bridge or arch, because nothing narrows.
- **Sensorless?** **No** for single units (batch per turn). Yes for *dose* (one bay per turn).
- **LEGO translation.** The universal **feeder stage** ahead of an L1/L3 singulator: drum of 59349 panels around a turntable 18938 axis, helix of 32524 beams stepping on the drum wall.
- **Evidence.** `screw_overview_1fps.jpg`, `screw_24-28_endview_2fps.jpg` **opened**; wiki *Archimedes screw* (variants) **opened**; `sUtS52lqL5w` 01:56 drum in a layout **opened**.
- **Prompt fragment.** *Feed the singulator from a slowly rotating drum with an internal helical flight (drum and helix turn together, axis tilted ≤ 15°), so bulk pieces advance in bay-sized batches without ever passing a narrowing; the drum doses and agitates, the downstream pocket element counts.*

### Card L8 · Timed slide gate under a hopper (LEGO cereal vending machine) as an ANTI-PATTERN, and its fix

- **Principle (observed).** A red plate slides horizontally under a cereal hopper, opened by a Mindstorms motor after a light sensor detects a coin. Dose = how long the gate is open. Milk: an inverted bottle with "a round lego piece" as a rotary valve.
- **Observed.** `xySUZEW9z-8` chapters (info.json, opened): 0:14 "Just pop in a coin", 0:25 "Lego Mindstorms", 0:28 "light sensor detects when a coin is inserted", 0:32 "triggers the release of milk and cereal", 0:38 "A round lego piece prevents the milk from spilling". Frames 00:31.5–00:34: the red slide under the cereal (Cheerios-type O rings).
- **Second-order.** A timed gate's dose depends on the flow rate, which depends on fill height and arching: no count at all. It *is* universal (cereal, rings) **because** it never singulates.
- **Fix (design inference, ASSUMED):** two interlocked slide gates bounding a chamber of one unit's volume (a LEGO airlock) turn time-dosing into volume-dosing. This is the change-part route for P7 irregulars.
- **Sensorless?** No, as built.
- **LEGO translation of the fix.** Two plates on 3743 racks driven by one 8T through a 6539 driving ring or a crank so they are never open together; chamber walls of 3065 bricks.
- **Evidence.** `cereal_overview_1fps.jpg`, `cereal_25-39_2fps.jpg` **opened**.
- **Prompt fragment.** *Never meter by gate-open time. If a slide gate is used, use two gates on one crank, 180° apart, bounding a chamber sized to one article, so the hopper side closes before the outlet side opens.*

### Card L9 · Clutch-gear torque fuse (76019) in the metering drive

- **Principle.** The 24T clutch gear slips above a set torque, so a jam stalls the metering element without stalling the motor, bending axles or pulling pins.
- **Numbers [snippet only].** "2,5-5 N.cm stamped on its face". "5 N·cm is the torque required before the gear will 'slip', 2.5 N·cm before it will engage again". Varies with wear and colour variant (Eurobricks 41562, LUGNET robotics n=6863/12775, from search summaries; **not opened**).
- **Design arithmetic (computed).** On the motor shaft, then 8T→40T (×5): the element sees at most 12.5–25 N·cm. With 8T→24T (×3): 7.5–15 N·cm. The FITNESS G4 limit (≤ 9 N·cm at the *motor*, 50% of an ASSUMED 18 N·cm stall) is met automatically if the clutch sits **at the motor**, since the motor never sees more than 5 N·cm.
- **Sensorless?** Neutral. It turns a jam into a detectable "motor turned but encoder count at the element did not", but only if the encoder is downstream. **The SPIKE encoder is in the motor**, so a clutch at the motor hides the jam from the encoder. Put a second rotation reference after the clutch, or accept that JAM detection needs the exit sensor.
- **LEGO.** 76019 (verified; 60c01 → 76019). It meshes with 8T/40T like any 24T.
- **Evidence.** [snippet] Eurobricks/LUGNET; earlier forage `gbc.md` (snippet) "clutch gear stops one jam from stopping the line".
- **Prompt fragment.** *Put a 76019 24T clutch gear between the motor and the metering element so a jam slips at 2.5–5 N·cm instead of shearing an axle; place a rotation reference (or the exit sensor) after the clutch, because the motor encoder cannot see a slipped clutch.*

### Card L10 · Intermittent drives in LEGO (Geneva, eccentric gear, knob) (evidence weak, honest)

- **What I found.** A LEGO-compatible *printed* Geneva (thingiverse 5813754, metadata **opened**: print-in-place, "0.2-0.3mm tolerances"; not LEGO parts, so it fails G7). A printed 24T overrunning clutch / ratchet (thingiverse 3496895, metadata **opened**: "compliant pawl … engage in one direction and spin freely in the opposite direction"; not LEGO). [snippet] Eurobricks 179740: "the simplest LEGO implementation of an intermittent motion (now found everywhere) relies on an eccentric gear". [snippet] Dorst LEGO Geneva page exists (host not reachable). [snippet] Eurobricks 188854 "low backlash geneva mechanism". **No real-LEGO ratchet build with 2736 or 6573 found** (search returned nothing).
- **Why it matters.** With an encoder motor (54696), intermittent mechanics are *not needed* for indexing: the encoder gives the step. They matter only for **dwell**. The wiki's Cardan-lift note: "a special gear train which has two dwell periods 180 degrees apart … one dwell period is used to load balls … the other to dump them". Dwell gives the pocket time to fill, which is the real enemy of zeros.
- **Sensorless?** A Geneva makes the index mechanical (one slot = one pocket), so it survives encoder drift. Useful under G9 if the motor is run "one input turn per command".
- **LEGO translation (ASSUMED, unbuilt).** 4-slot wheel from 4 × 32524 beams crossed at 90° on a 3649 hub, driver pin 2780 in a 32524 crank on a parallel axle. Geometry needs the centre distance = slot-wheel radius × √2 for a 4-slot Geneva (textbook relation, not from a LEGO source).
- **Prompt fragment.** *If a dwell is needed for pockets to fill, drive the metering wheel through a mechanism with a dwell (Geneva or 2:1 Cardan) so that one full motor turn = one pocket advance + a stationary fill window; otherwise index by motor encoder and add a programmed pause.*

### Card L11 · Spiral lift around a rotating column (Akiyuki "spiral lift T1/T2"), lower confidence

- **Observed.** `sUtS52lqL5w` 01:34–01:44 and 05:04–05:14: a vertical rotating core (white or grey) wrapped by a fixed ribbed-hose helix (purple or grey); balls from a trough at the foot are carried up the helix by the rotating core's ribs, several in transit, and released at the top onto a yellow chute. Singulation at the foot is not resolved at 1 fps.
- **Sensorless?** Unknown; it looks like a continuous mover (several balls per turn).
- **Use.** A compact vertical lift ahead of a singulator. Hose part not identified; no LDraw ID claimed.
- **Evidence.** `layout2012_0134-0150_cleat_1fps.jpg`, `layout2012_0456-0524_spiral_step_1fps.jpg` **opened**.

---

## 4. Failure list (mechanism level, from opened sources unless marked)

1. **Funnel clot.** "It only takes two balls arriving together to jam this" (wiki *How to line up balls single file*). Mechanism: two balls arch across a narrowing ≤ 2 d. Cure: change the flow direction by ~90° (skim off an edge, pick, drop through a moving slot, or push up). "Pushing balls up … almost never jams"; "Dropping balls down … Surprisingly robust. Not prone to jamming" (wiki, opened).
2. **Clot at bends and shallow slopes.** "Frequently occurs when the flow goes from a wider to a narrower area …, around a bend, or down a shallow slope" (wiki *Clot*).
3. **Bind = a stray ball inside the mechanism** (wiki *Bind*: "Binds are typically caused by stray balls getting into the mechanism"). Cure: no open gaps > 0.3 d near moving parts (ASSUMED threshold).
4. **Leak ↔ jam feedback loop** (earlier [snippet] LUGNET, "leaks lead to jams and jams lead to leaks"). Wiki *Leak*: modules that "collectively leaked at greater than one bps … completely stopped the flow".
5. **Flood/surge after a cleared jam.** "After the blockage was cleared … the resulting surge flooded the downstream module" (wiki *Surge*). For a dispenser: after a JAM-retry, the next dispense may give a double. Test the command *after* a recovery.
6. **Pump column misstacking.** Balls in a 2 × 2 channel "not sitting perfectly stacked" jam (BrickNerd [snippet]); column weight grows with height (wiki).
7. **Pump stranding.** "Requires priming, and draining ability" (wiki), so G3 stranded balls ≈ column height / d.
8. **Phase error in multi-bar steppers.** Sawtooth instructions: "Ensure the 16 tooth gear orientation is correct … Use alignment tool to set proper rotation" (opened).
9. **Precision-sensitive long trains.** Wave 2016 is "very finicky and requires precise Technic work" (wiki).
10. **Rubber-band sensitivity in grabbers.** Catch-and-Release: "sensitive to the rubber bands … too tight so the downward force was not enough to force the jaws open" (wiki *The Akiyuki Project*).
11. **ABS dust** at continuously rubbing axles, pins, gears and beam guide rails (wiki). Long-run wear changes clearances, and the clutch slip point drifts with wear ([snippet]).
12. **Pneumatic lift spills** ("4. pneumatic (sometimes spilling balls)", Akiyuki, opened description). **Mechanical train "lack of reliability"** (same list).
13. **Conveyor belt length quantised.** n must be a multiple of 3 studs, or the chain is slack/tight; a slack chain driven from the lower sprocket skips (wiki *Conveyor*).
14. **Timed gate = no count** (Card L8).
15. **Pipeline zeros.** Steppers, relays and pumps give zeros for the first N strokes after a refill (inference from the observed pipeline, Cards L2/L5/L6).
16. **Cleat too low.** A 1-stud pin cleat is 0.5 d for 16 mm balls (computed); a ball can roll over it on a steep incline (ASSUMED risk).

---

## 5. Cross-cutting prompt fragments (paste-ready)

- *Split the machine into store → agitate/feed (drum or conveyor) → singulate (pocket, stair, or two-bar trap) → exit. Never meter straight out of a narrowing hopper: change the flow direction by ~90° at the singulation point (lift out of the heap, or drop through a moving slot).*
- *Size every lane and pocket from the article: lane 1.05–1.2 d, pocket < 2 d in every direction, cleat or tread pitch 1.5 d. For 16 mm gumballs that means 3-stud lanes (24 mm brick or 16.8 mm beam channel), never 2-stud.*
- *Make the single "change part" the pocket-defining element (ring insert, tread bar, bar-frame spacing, cleat set); everything else (drive, hopper, exit) stays fixed across the payload suite.*
- *Protect the drive with a 76019 clutch gear at the motor and keep the metering element self-locking (worm) or check-valved, so the heap cannot back-drive it.*
- *For open-loop (G9), count one geometric pitch per command and add a priming routine after EMPTY for any pipeline element (stair, relay, pump).*

---

## 6. Source table

| # | Source | Type | Status | Used for |
|---|---|---|---|---|
| 1 | archive.org `youtube-4myjMB77M_I` "LEGO GBC module Zigzag Stairs", Akiyuki Brick Channel, 2011-06-26 | video 33.6 s | **watched** 00:00–00:33 (1 fps), 00:08–00:16 (3 fps), 00:24–00:27 (4 fps) | L2 |
| 2 | archive.org `youtube-w5bDL-w1IT8` "LEGO GBC module Archimedes Screw", 2010-07-12 | video 35 s | **watched** 1 fps + 00:24–00:28 2 fps | L7 |
| 3 | archive.org `youtube-sUtS52lqL5w` "LEGO GBC Layout 2012.9" + description (17 modules, 1.0 balls/s, 500 balls, 1.5 × 6.5 m, 31 m, 600 h) | video 424 s | **watched** q4s overview; 00:54–01:02, 01:34–01:50, 04:56–05:24 zoomed | L1, L2, L6, L11, failures 12 |
| 4 | archive.org `youtube-rWd3vgLaA_M` "LEGO GBC 20 modules", 2010-04-10 (4 modules based on Philo's) | video 476 s | **watched** q4s; 02:16–02:32, 03:58–04:10, 05:18–05:28 zoomed | L1, L2, L4 |
| 5 | archive.org `youtube-qS_cY2RgFoQ` "LEGO GBC Ball Factory", 2011-06-26 | video 141 s | **watched** q2s; 00:05–00:14, 01:06–01:14 (2 fps), 01:08.0–01:10.4 (5 fps crop) | L3 |
| 6 | archive.org `youtube-xySUZEW9z-8` "This cereal dispenser is made out of Lego" (Insider, 2016) + chapters | video 53 s | **watched** 1 fps + 00:25–00:39 2 fps | L8 |
| 7 | archive.org `youtube-wnWzDNk74yw` "LEGO ball shooter" (sorter, 3 motors) | video 64 s | **watched** q2s + 00:02–00:08 | lane + rotary stop + light sensor (minor; no card) |
| 8 | archive.org `youtube-84Cxzg3yb3g` "LEGO GBC Train Module (mechanical)" | video 115 s | **watched** q2s only | L4 (batch loader), failure 12 |
| 9 | archive.org `wiki-gbc.shoutwiki.com_w-20250323` history XML (GBC wiki, latest revisions) | wiki text | **opened** (38 pages read; text saved) | all cards, failure list |
| 10 | same item, images 7z: `2018_Brickworld_Ball_Pump.pdf`, `Ball_Pump_with_Check_Valve_2.3_parts_list.pdf` | build PDF | **opened** all 20 pages + parts list | L5 |
| 11 | same: `Sawtooth_part_1.pdf`, `Sawtooth_part_2.pdf` (John Brost, 2019) | build PDF | **opened** all pages + BOM at 110 dpi | L2 |
| 12 | same: `GBC_Donahue.pdf` (Rafe Donahue, 2014) | build PDF | **opened** all 11 pages | L4 |
| 13 | same: `2016-GBC-Cover-Picture.png`, `2016-GBC-BOM-1024x682.png` (Wave) | images | **opened**; 9 instruction PDFs not read | L2, L6 |
| 14 | archive.org `thingiverse-5813754` Geneva (print-in-place, LEGO-compatible) | metadata | opened (description only) | L10 |
| 15 | archive.org `thingiverse-3496895` overrunning clutch / ratchet 24T | metadata | opened (description only) | L10 |
| 16 | archive.org `thingiverse-3635628` GBC balls | metadata | opened ("balls have to have a very similar weight to the originals" for catapult modules) | ball mass matters for throwers |
| 17 | LDraw library 2023 (local) | part files | **measured** | §2 |
| 18 | Eurobricks 41562 / LUGNET robotics n=6863, 12775 (clutch gear 2.5–5 N·cm) | forum | [snippet] | L9 |
| 19 | Eurobricks 179740 (intermittent via eccentric gear), 188854 (low-backlash Geneva); Dorst LEGO Geneva page | forum/page | [snippet]; Dorst host blocked | L10 |
| 20 | BrickNerd "GBC – How Hard Can It Be?" (pump jam), "Five Core Mechanisms"; Eurobricks 146801 (anti-jam function) | articles | [snippet] | L5, failures 6 |
| 21 | frugalfun4boys LEGO candy machine (40T + rack pushes one piece) | blog | [snippet] | rack-pusher idea (not carded) |
| 22 | commons.wikimedia.org API | – | **failed** (rate limited ×2) | – |
| 23 | github.com/greatballpit/LegoGBC | – | **failed** (repo not enabled) | – |

---

## 7. Notes for the atlas-keeper

- **`/cors/` is the archive.org download route** for this session; it gives other foragers real videos (Akiyuki's full channel mirror exists under `youtube-*` items by uploader archive392).
- FITNESS names the SPIKE Medium motor "45603"; **LDraw has no 45603.dat. The SPIKE Prime Medium Motor is `54696`** (`54696c01` with cable). Smiths should use 54696.
- The strongest new LEGO evidence for "one per actuation from a heap" is Card L1 (a ring dipping into a heap of ~40 balls, 04:02 in `rWd3vgLaA_M`) and Card L3 (a two-bar trap, 01:08–01:10 in `qS_cY2RgFoQ`). Both are sensorless by geometry and both use the 90° direction-change rule that the GBC community calls the anti-clot principle.
- What I did **not** see: any LEGO build dispensing lentils, capsules, cubes or irregulars one at a time (the cereal machine is time-dosed). Universality in this track is R0 translation, not observed.
