# FORAGE 2 · Track VIDEOS · build videos, inner workings, problems

Forager: videos. Date 2026-12-20. Not committed.
Media (contact sheets, stills, one transcript): `breeder/forage2/media/videos/<video>/` (22 MB in total; source videos were deleted after frames were pulled).

The first video forage (`breeder/forage/videos.md`) watched nothing: it had YouTube stills only. This pass **downloaded 15 real video files and read their frames**. It also made a machine transcript of one narrated teardown.

---

## 1. What I could and could not reach

### Worked
- **archive.org search and metadata**: `advancedsearch.php` and `/metadata/<id>`.
- **archive.org downloads through `https://archive.org/cors/<identifier>/<file>`.** This is the most useful tooling find for the whole swarm.
  - The normal `archive.org/download/...` path redirects to `ia*/dn*` mirrors, and every mirror I hit was proxy-blocked (403). One attempt: dn710206.ca.archive.org.
  - The `/cors/` path serves the bytes from archive.org itself: HTTP 200, full file.
  - Many YouTube uploads are mirrored on archive.org as `youtube-<ID>`, so **this is a legal route to watch YouTube videos here**.
- **ffmpeg frame extraction and contact sheets.** Tool: `scratchpad/tools/sheet.py`, which tiles frames with mm:ss.ss labels. I read every sheet listed in the source table with the Read tool.
- **Speech-to-text.** I `pip install`ed `faster-whisper` into `/home/user/s3dvenv` and downloaded the base.en model from huggingface.co.
  - It transcribed the 20-minute Big Clive teardown on CPU.
  - Transcript: `media/videos/bigclive_hopper/transcript_asr_base_en.txt`. Machine transcription has word errors, e.g. "Pout, Harper" means "payout hopper". **This is how to get captions when YouTube captions are blocked.**
- **YouTube oEmbed and i.ytimg.com stills** for the lead catalogue (section 5). **Stills only.**
- **WebSearch** (snippets only, marked [snippet]).

### Did not work / not reached
- **Wikimedia Commons API**: `cirrussearch-too-busy-error`, then "You are making too many requests" (rate-limited, likely swarm contention). I sent 6 queries over about 30 s and got no results. **No Commons videos watched.**
- **openbeelden.nl**: `/search?q=` and `/search/?q=` both returned an MMBase 404. I did not find the right search path and stopped.
- **YouTube video files**: not attempted directly (403 per brief). The YouTube videos I watched were their archive.org mirrors.
- **Not found on archive.org** (title searches returned 0 or only noise): repair or teardown videos of real gumball or bulk-candy machines; seed-meter animations; vibratory bowl feeders; pill counters; rotary valves.
  - "gumball" on archive.org is almost all the cartoon *The Amazing World of Gumball*.
  - **So I watched no gumball-machine repair video.** The gumball repair and animation leads in section 5 are stills only.
- **No fps-accurate timing.** Rates below come from frame timestamps at 1–3 fps (±0.5 s).

### Predict-first record (honest)
| Video | My prediction | What I saw | Hit? |
|---|---|---|---|
| Earthway 1001-B | Notched plate at the hopper floor; spring cut-off; wheel-driven; plates as change parts | All seen except the drive. **Bonus: the user masks cells with tape to change spacing.** | hit |
| Coin payout hopper | Inclined holed disc, fixed knife ejects at the top, optical count, reverses on stall | Disc and ejector right. The ejector is **hinged red plastic tabs**. Reversal confirmed as needed (jam on camera). **I missed the DC-brake shunt relay.** | mostly |
| Akiyuki "Archimedes screw" | Hose helix on an axle, one ball per pitch | **Wrong.** It is a rotating transparent **drum** with internal flights that carries **several balls per flight**. It moves bulk, it does not meter. | miss |
| Akiyuki zigzag stairs | Alternate fixed/moving steps, one ball per step | Moving steps yes, but **several balls per step**: the treads are many balls wide | half |
| Lego cereal vending | Paddle wheel under the hopper | **Wrong.** A **rack-driven slide gate** that opens for a time | miss |
| Wintergatan | Pin wheel trips gates on marble queues | Yes. The **program wheel is LEGO Technic beams and pins** (visual identification) | hit |

---

## 2. SPECIES CARDS

Conventions:
- d is the article diameter (or the largest dimension).
- Ratios read off frames are approximate and marked (frame).
- Every unmarked dimension is **ASSUMED**.
- LDraw IDs were checked with `ls <id>.dat` in `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`. The description line quoted is the first line of the file.
- **Sizes in mm come from LDraw bounding boxes** (`forge/facts/tools/ldraw_bbox.py`, 1 LDU = 0.4 mm).

### Card V1 · Inclined holed disc with a fixed base-level ejector tab (coin payout hopper)

**Principle**
- A disc with a few large through-holes turns on a steeply inclined base plate at the low end of a sloped bulk bin.
- Articles lie flat on the base inside the holes and are carried up.
- Near the top a **fixed tab at base level** (red, hinged, spring-backed) meets the article lying on the base and "pings" it sideways out of an exit slot, past an optical gate.
- **Only the bottom article in a hole is ejected.** If several coins are stacked in one hole, "it will just ping one out and the others will just ride on by" (transcript 04:18–04:31).
- **Singulation is set by the ejector height (≈ 1 article thickness), not by the hole depth.** That is the key insight.

**Payload envelope**
- Coins: flat discs. The unit is "set for pound coins" (00:12).
- The hole is about 1.1–1.3 × coin diameter (frame, ASSUMED).
- Hopper bin: rectangular, with the disc at its low end (18:25–18:40).
- The same principle carries Skittles (lentils) in a builder's sorter: a large orange pocket disc in a tilted drum, candies piled on the low side (candysorter 01:00–01:09, "Bauer's Lab" credit in frame).
- **Spheres need a different tab profile** (a ramp, not a knife), because a sphere has no "bottom article" stack. ASSUMED.

**Drive and load (transcript)**
- 24 V DC gear motor with heavy sintered gears (12:25–12:43).
- Current about 0.25 A unloaded (18:54–18:57) and about 350 mA "at full tilt" with coins (19:14–19:24).
- Speed: a blur on camera, so no rpm.

**Failure modes and cures**
- **Jam under open-loop drive (watched).** Hot-wired with no controller, it ran at 19:24–19:26 (coins flying), stopped jammed at 19:26.5–19:28.5 with coins in the holes, and was cleared by hand at 19:29–19:30.
  - His words: "it is jamming so it really needs … to wind backwards when it jams" (19:28–19:38).
  - Cure in the product: an H-bridge plus "current sensing resistors … to detect when the motor has stalled" (14:55–15:05), and he expects a brief reverse then retry (11:11–11:20).
- **Jam force on the ejector.** The tabs "kick back like that if the coin doesn't come out of jam" (11:04–11:10). **The ejector is compliant, so a jam does not break it.**
- **Overrun, i.e. pay-out after "stop".**
  - A relay **shorts the motor terminals when not enabled**: DC braking (08:25–08:29, 16:08–16:16).
  - The same relay is a safety against a failed transistor that would "keep turning around and … pay out all the money" (07:01–07:09, 17:21–17:26).
- **Empty detection.** Two metal plates in the bin bridge when about 20 coins lie on them (02:41). He calls it "glitchy at times" (02:46–02:57). This is conductive-only, **not usable for candy**.
- **Counting.** An IR light-guide gate with 3 receivers across a wide slot, so coins with holes still break the beam. "this is a universal mechanism" (10:42–11:00).

**Sensorless?**
- **Partly.** Doubles are blocked by geometry (the ejector takes only the bottom article).
- Zeros are not: a hole can pass empty.
- The real product counts optically and runs "until n counted".
- For G9 the smith must make each hole fill reliably. Remedies:
  - deep bulk over the pickup zone;
  - stirring spikes on the disc ("shuffle and churned with these little spikes", 03:52–03:57);
  - a slow disc.
  - Or accept "advance one hole" ≠ "one unit". Flag: **R0 for G9**.

**LEGO translation**
- Disc: `18938` Technic Turntable 60 Tooth Top (bbox ⌀ 61.4 mm) on `18939` Technic Turntable 60 Tooth Bottom, tilted 45–60° (ASSUMED) with `32271` Technic Beam 3 x 7 Liftarm Bent 53.13 side frames.
- Pockets: walls of `6632` Technic Beam 3 x 0.5 Liftarm pinned on top.
  - For 16 mm balls: 3 pockets on a ⌀ 61 mm ring is tight (circumference 193 mm, about 3 × 1.2 d). ASSUMED.
  - A bigger option is a disc ring built on `3649` Technic Gear 40 Tooth (⌀ 41.9 mm) as hub, with liftarm spokes.
- Base plate: `3958` Plate 6 x 6.
- Ejector: a fixed `6632` liftarm at about 0.4 d above the base, on a `2780` pin so it can swing back. The spring is a rubber band (ASSUMED).
- Stirring spikes: `3673` Technic Pin heads standing proud of the disc.
- Motor: SPIKE Medium Angular Motor. **Its LDraw ID is `54696` "Electric Spike Prime Medium Motor". `45603.dat` does not exist in the library.** FITNESS.md names 45603; the smith must use 54696 in `build()`.

**Evidence**
- Big Clive "Coin payout hopper teardown", archive.org `bigclive_20211030` (= YouTube IeuasdDRXJc). **Watched**: frames plus ASR transcript. Sheets `bigclive_hopper/{overview,disc_0355-0500,tabs_0348-0422,base_1030-1130,run_1825-1955,jam_1922-1946}.jpg`.
- Label read at 19:52: "Serial Compact Hopper MkII, Money Controls".
- Azkoyen U-II hopper (feejGiU5IvM), stills only.
- Skittles pocket disc in candysorter 01:00–01:09, **watched**.

**Prompt fragments**
> Build the meter as an inclined disc (tilt 45–60°) with 3–4 through-pockets turning over a fixed floor plate at the low end of a sloped bin, so bulk always covers the bottom of the disc. At the top of the stroke, put a fixed ejector finger at floor level, about 0.4·d high, that deflects only the article touching the floor out through a side exit; anything stacked above it rides on past. Mount the ejector on a pin with a rubber-band return so a jammed article pushes it back instead of stalling the motor. In the controller, reverse for 0.3 s on stall and hold the motor shorted (brake) between commands so it cannot coast into a second pocket.

### Card V2 · Notched seed plate under the hopper, with a cut-off and plate change parts (Earthway 1001-B)

**Principle**
- A flat plastic plate with **notches cut into its rim** (cells) turns horizontally on the hopper floor.
- Each notch picks one seed. A small **spring cut-off tab** (white, at about 10–11 o'clock on the plate, 00:24–00:25) strips extras, and the cell passes over a **drop hole** in the floor (00:22–00:25, the dark hole at about 3 o'clock).

**Payload envelope**
- One plate per seed size and spacing. **The plate is the change part.** Frames 01:24–02:40 show at least 12 different plates: white, blue-grey, pink. Notch counts look to vary from about 6 to about 12 (frame count, ±2).
- **Second-order observation:** the owner **masks notches with blue tape** to halve or space the drop rate without a new plate (01:38–01:52, 02:30–02:36).
  - The rate per revolution is therefore set by "number of open cells", independent of cell geometry.
  - That is a free second change part.

**Drive**: ground wheel (not seen). Drag chain behind the furrow (00:45–01:05).

**Failure modes and cures**
- Doubles: the cut-off tab.
- Skips: cell too small, or seed bridging over the cell. The cure is the right plate. These are not shown failing.
- [snippet] Seed-meter jargon: "singulation is the percent of correctly placed seeds; no skip, no double, and not misplaced". That is our G2, stated by agriculture.

**Sensorless?** **Yes.** One open cell passing the drop hole is one seed. Count per rev = open cells.

**LEGO translation**
- Plate: `18938` turntable top (⌀ 61.4 mm) carrying a ring of `6632` half-beam dividers. The cells are the gaps.
- Alternatively, `3649` gear 40T with axle-hole spokes.
- Floor: `3958` Plate 6 x 6 with a drop hole made from a gap between plates.
- Cut-off: `6632` thin liftarm on a `2780` pin with a rubber band.
- Cell-mask change part: `3023` Plate 1 x 2 clipped into a cell.

**Evidence**: archive.org `youtube-laO4lwcF2Yc` "Garden of weEDEN Seed Planter Earthway 1001-B". **Watched.** Sheets `earthway/{overview,hopper_0018-0036,plates_0124-0240}.jpg`.

**Prompt fragments**
> Meter with a horizontal plate whose rim has N cells, each sized 1.05–1.15·d wide and about 1·d deep, turning on the hopper floor over a single drop hole. Add a sprung cut-off finger just before the drop hole that sweeps the plate top flush, so a second article cannot ride on a filled cell. Make the plate the change part per payload, and allow a 1 x 2 plate 'cell blank' so the same plate can give one unit per k·(360/N) degrees.

### Card V3 · Stack tube over a one-hole index disc (candy sorters: How To Mechatronics; Mirko Pavleski)

**Principle**
- Lentils stack flat in a vertical tube whose bore is about 1·d (stacks shown: candysorter 00:09–00:12 and 00:55–00:59).
- Under the tube, an index plate or disc with **a hole about 1 article thick** passes. Exactly one lentil drops into the hole.
- The disc rotates it to a station (colour sensor), then over a **drop hole in a fixed base plate**, and it falls to the chute.
- Mirko's build:
  - top plate with 6 holes (00:16–00:18);
  - **disc with 6 pockets** (00:20–00:22, black disc 00:26–00:28);
  - base plate with **2 holes**, one under the sensor and one drop (00:46–00:48);
  - feed tube on the lid (00:36–00:38);
  - a stepper drives the disc and a 9 g servo turns the chute (archive description: "step motor with gear and small 9g servo").

**Payload envelope**
- Lentils (M&M, Skittles). Pocket depth ≈ 1 lentil thickness, so only one fits.
- **Spheres:** a pocket depth of about 0.6–0.8·d gives one (ASSUMED).
- Irregulars will bridge in a 1·d tube (ASSUMED).

**Throughput (frame-measured)**: Mirko's chute moved at 03:21, 03:26, 03:34 and 03:39, so roughly 5–8 s per candy, mean about 6 s. Most of that is the servo and sensing, not the meter.

**Failure modes**
- Capacity is only what the tube holds; an agitated hopper must refill it.
- Two half-filled pockets are not seen failing here.

**Sensorless?** **Yes.** One hole per index step. The disc pitch (60° for 6 holes) is the unit.

**LEGO translation**
- Tube: a stack of `3062b` Brick 1 x 1 Round **cannot** make a 16 mm bore. Use 4 columns of `3005` Brick 1 x 1 around a 2 x 2 stud gap: the bore is 2 studs = 16 mm. That is too tight for 16 mm balls (+3% tolerance), so use a 3-stud (24 mm) gap with ribs (ASSUMED).
- Disc: `18938` turntable with a ring of `6632` dividers.
- Base: `3958` Plate 6 x 6, with a 3 x 3 opening built from plates.
- Drive: `54696` SPIKE Medium Motor through `3647` 8T driving `3649` 40T (5:1), or directly into the turntable teeth.

**Evidence**
- archive.org `youtube-Os7xF-bfjcs` (Insider montage "Candy Sorter Machine Introduces Engineering To Kids"), **watched**: `candysorter/{overview,tube_disc_0004-0016,discs_0044-0110}.jpg`.
- `youtube-_siU2XmSDrc` "Arduino M&M and Skittles color sorter" (Mirko Pavleski), **watched**: `skittlesorter/{overview,build_0008-0056,run_0306-0346}.jpg`.

**Prompt fragments**
> Feed the meter from a vertical single-file tube whose bore is 1.1–1.2·d, standing on a rotating index disc with K pockets. Each pocket is a through-hole about 1.1·d wide with depth equal to one article (lentil thickness, or 0.7·d for spheres), so the stack above can drop only one article in. The disc slides that article sideways off the stack, under a solid roof, to a drop hole in the fixed base plate 180°/K or more away. One command = one pocket pitch.

### Card V4 · Vertical screw inside a tube, fed from a dish (GBC "screw" module, after Philo)

**Principle**
- Balls collect in a large inverted dish whose low point is the foot of a **transparent vertical tube**.
- A rotating **helical screw inside the tube** lifts **one ball per flight**, single file. Orange balls are visible one above another in the tube at 02:47–02:53.
- The dish acts as a bin that keeps the tube's inlet always covered.

**Payload envelope**
- GBC balls (LEGO `43702`, 14.19 mm, LDraw bbox).
- Tube bore about 1.1·d. Flight pitch about 1.2–1.5·d (frame, ASSUMED).

**Drive**: PF-style motor at the base (frame). No torque data.

**Failure modes**
- Not seen failing in about 20 s. The archive description credits 4 modules to Philo's designs ("screw, sweeper, shovel, pump"); per the brief, Philo's pages are blocked here.
- Expected (ASSUMED): a ball half-entered at the inlet shears between flight and tube mouth. The cure is a flared or chamfered inlet and a feed that drops from the dish side, not from above.

**Sensorless?**
- As a lift, no. It gives one ball per pitch only if each flight fills.
- As a **meter**: if the tube is kept full from a dish with head, then one turn = one ball out of the top. That is displacement metering, and the open-loop count is the turn count. **R0** until arena-tested.

**LEGO translation**
- Dish: `50990a` Dish 10 x 10 Inverted with Hollow Studs (bbox 80 mm ⌀). The blue dish seen looks this size (frame).
- Helix: hard in LEGO. Use `71952` Technic Ribbed Hose 4L segments (OD 7.2 mm) chained around a `3708` Technic Axle 12, or the drum-flight style of V9.
- Tube: transparent `3062b`-style round bricks cannot make a bore over 8 mm. Build a square tube of 4 columns of Technic beams (`32524` Technic Beam 7) with 2-stud (16 mm) clearance for 14 mm balls (ASSUMED).

**Evidence**: archive.org `youtube-rWd3vgLaA_M` "LEGO GBC 20 modules" (uploader description: "4 modules (screw, sweeper, shovel, pump) based on Philo's"). **Watched** 02:40–03:05: `gbc20/bowlscrew_0240-0306.jpg`.

**Prompt fragments**
> Store bulk in a wide shallow dish whose lowest point is the inlet of a vertical tube of bore 1.1·d. A screw with pitch 1.3·d inside the tube raises one article per flight, so the tube's top delivers exactly one article per screw turn while the dish keeps every flight's inlet flooded. Chamfer the tube mouth so an article caught half-in is pushed out, not sheared.

### Card V5 · Rotating bar cage inside a fixed helix (Akiyuki spiral lift)

**Principle**
- A fixed helical rail (grey **Technic ribbed hose** wound in a spiral) surrounds a rotating cage of vertical bars (transparent).
- Each gap between bars holds one ball, and the cage pushes it up the helix.
- Balls enter from a trough at the base (05:04–05:10) and exit at the top into a chute (05:12–05:15).
- **Displacement by gap**: one ball per bar gap per turn.

**Payload**: 14.19 mm GBC balls (`43702`). The gap looks about 1.2·d (frame, ASSUMED).

**Drive**: one motor under the cage (frame).

**Failure modes**: none seen in about 10 s. A ball wedged between bar and helix is the obvious risk (ASSUMED). The cure is a helix pitch over 1.5·d and smooth bars.

**Sensorless?** As a lift, it is limited by fill. As a meter, the gap count per turn gives units if every gap fills from a flooded trough. **R0.**

**LEGO translation**
- Helix: `22678` Technic Ribbed Hose 31L or `22900` Technic Ribbed Hose 17L, held by `3713` bushes on fixed axles.
- Cage: `3708` Technic Axle 12 bars between two `3649` 40T gears (⌀ 41.9 mm) used as end plates.
- Drive: `54696`.

**Evidence**: archive.org `youtube-sUtS52lqL5w` "LEGO Great Ball Contraption (GBC) Layout 2012.9". Uploader metadata: "17 modules … 1.0 balls/sec, 500 balls … construction time 600 hours". **Watched** 05:00–05:20: `gbc/screw_0500-0520.jpg`.

**Prompt fragments**
> Lift single-file with a rotating cage of 6–8 vertical axles inside a fixed helical rail made of ribbed hose, helix pitch 1.5·d and gap between axles 1.2·d; each axle gap carries one article up the helix per revolution. Feed the cage foot from a trough that floods the bottom gaps.

### Card V6 · Ring of single-ball pockets (Ferris pocket wheel lift)

**Principle**
- A large vertical ring made of yellow pocket links turns around a hub.
- Each pocket is about 1 ball wide. Pockets dip into a trough at the bottom and pick **one ball each**, then carry them up the rising side and release them at the top (00:54–01:01).
- Some pockets were seen empty on the rising side (00:56–00:58, frame). **Fill is not 100%.**

**Payload**: 14.19 mm balls. The pocket is about 1.1–1.3·d (frame, ASSUMED).

**Sensorless?** One pocket can be at most one ball, by geometry. **Zeros occur (seen).** As a meter this needs a flooded pickup or a "keep turning until one comes" rule, i.e. the sensor.

**LEGO translation**
- Pocket ring: chain of `57518` Technic Chain Tread 5 Wide (width 38.4 mm per the earlier GBC forage) with `6632` half-beam cleats, on `57520` Technic Sprocket Wheel 25.4.
- Or a rigid ring built from `32271` bent liftarms.

**Evidence**: `youtube-sUtS52lqL5w` 00:46–01:02 **watched**: `gbc/ringwheel_0046-0102.jpg`. The blue ring variant appears in `gbc20/overview.jpg` (00:42).

**Prompt fragments**
> Use a vertical ring of pockets, each holding exactly one article (pocket 1.15·d wide, 0.9·d deep), whose lowest pockets are submerged in the bulk; pockets that come up empty are expected, so the control counts articles at the release point rather than pockets.

### Card V7 · Single-file queue plus a pin-triggered escapement gate (Wintergatan program wheel; Akiyuki ball factory)

**Principle**
- Articles wait single-file in a lane (clear tubes, 03:36–03:39; queues 00:20–00:21).
- A **gate at the lane foot** is opened by a lever. A lever is lifted by **one pin on a rotating program wheel**, so one pin releases one marble.
- At Wintergatan the program wheel is built from **black Technic beams with grey pins** (02:54–03:06, visual identification of LEGO).
- Ball factory (Akiyuki):
  - two bins feed sloped single-file lanes, 1 ball wide (00:10–00:13);
  - a lever escapement (yellow/black striped) releases balls into buckets;
  - the buckets were seen holding **one orange + one white** (00:13–00:20, 01:45), i.e. counted kits.

**Payload envelope**
- Wintergatan: steel marbles, about 2000 (title).
- Factory: 14.19 mm balls.
- Lanes must be 1.05–1.2·d (ASSUMED).

**Sensorless?** **Yes, this is the textbook case.** The count is a pin, or an escapement stroke.
- The unknown is the double: whether the gate is a two-finger verge (one finger blocks the next marble while the other releases) or a single gate with a timed release.
- **The frames are not close enough to tell. ASSUMED a verge.**

**Second-order**: the Wintergatan lift (03:30–03:31) is a **wheel with slotted fingers** that picks marbles from a trough one per slot. It dumps onto a sloped distribution tray (03:31–03:33) that fans them into the many queue lanes. Its job is lift → spread → queue → escape: **bulk handling and metering are separate stages.**

**LEGO translation**
- Lane: two rows of `3010` Brick 1 x 4 two studs apart (16 mm), for 14 mm balls.
- Verge: two `6632` liftarms on one `3705` Technic Axle 4 at 90° (ASSUMED geometry).
- Program pins: `3673` Technic Pin in a `32524` beam ring.
- Drive: `54696` turning a cam `6575a` Technic Cam with Narrow Slit and Recessed Axlehole.

**Evidence**
- archive.org `wintergatan-marble-machine-music-instrument-using-2000-marbles`, **watched**: `wintergatan/{overview,gates_0014-0038,progwheel_0250-0310,lift_0324-0342}.jpg`.
- `youtube-qS_cY2RgFoQ` "LEGO GBC Ball Factory" (Akiyuki; description: "fill balls into buckets and take them out at once"), **watched**: `ballfactory/{overview,feed_0000-0014}.jpg`.

**Prompt fragments**
> Separate stages: a bulk lift dumps onto a sloped tray that feeds a 1.1·d-wide single-file lane, and only the lane's foot is metered. Put a two-finger verge at the lane foot: when the exit finger opens, the entry finger, one pitch (d) upstream, closes on the next article. One stroke releases one article whatever the lane pressure. Drive the verge from a cam with one lobe per command, so the count is mechanical.

### Card V8 · Volumetric auger counted in revolutions, recalibrated by an occasional weigh (AS&E servo auger filler)

**Principle**
- A dose is a **number of auger revolutions**: "Setpoint is 50.0g (3.064 revolutions)" at RPM 1200 (00:20–00:25 overlay).
- An operator weighs a sample now and then (49.8 g, 00:50). The controller rescales the revs to 3.076 (01:10–01:15, "was 3.064"), and the next sample weighs 50.0 g (01:35–01:40).
- 3.076/3.064 = 1.0039 ≈ 50.0/49.8 = 1.0040 (computed). The correction is a plain ratio.
- **Second-order: the sensor never stops the motor. It only re-sets the open-loop stroke.** This is the mission's "sensor only confirms" rule, as industry does it.
- AS&E Model 75 features (sibling video, captions):
  - "Standard auger tool holder" (**the auger tooling is the change part**);
  - "Cycloidal agitator gearing" (**the agitator has its own drive**);
  - "Optional level probe for infeed control" (**keep the head constant, so density stays constant**);
  - "Optional scale for weight control".

**Payload envelope**: powders and granules (coffee-like grounds at 00:20–00:25). For discrete candy, a screw only meters by count if pitch > d and the feed is single-file (ASSUMED).

**Sensorless?** **Yes by stroke** (revolutions), with drift. Drift is corrected by rare feedback, never by stopping on a sensor.

**LEGO translation**
- Auger: the LEGO screw is `4716` Technic Worm Gear 2L. Its pitch is far too small for candy; it is only useful as a powder or sugar-bead meter (ASSUMED).
- For candy, use V4/V5 geometry with the same rev-count controller.

**Evidence**
- archive.org `ASEAugerFillerRevolutionsAdjustedForVariationInWeight`, **watched**: `auger_ase/overview.jpg`.
- `SeoexchangeAugerFillerWithManyFeatures`, **watched**: `auger_seo/overview.jpg`.

**Prompt fragments**
> Make dispense = a fixed stroke of the metering element (k pocket pitches or k screw turns) and never 'run until the sensor sees one'. Use the exit sensor only to count and to rescale k over time (k_new = k_old × target / measured) and to report EMPTY/JAM. Give the hopper agitator its own drive so agitation does not change the metering stroke, and keep the head over the meter roughly constant.

### Card V9 · Rotating flight drum (Akiyuki "Archimedes screw" module): a transporter, not a meter

**Principle**
- An inclined transparent drum with internal helical flights rotates. Balls enter at the low end from a trough (00:00–00:07) and come out at the high end into a tray (00:19–00:27).
- **Each flight compartment carries several balls** (00:16–00:18, 00:24–00:26).

**Use**: bulk lift and buffer between storage and a meter. It never jams in 35 s of footage, because nothing is pinched: balls ride loosely in wide compartments.

**Sensorless?** **No** (a batch per flight).

**LEGO**: trans-clear panels form the drum (frame). Specific IDs are not identified.

**Evidence**: `youtube-w5bDL-w1IT8` "LEGO GBC module Archimedes Screw", **watched**: `akiyuki_screw/all_0000-0035.jpg`.

**Prompt fragments**
> If you need high capacity, lift bulk with a wide rotating flight drum that carries several articles per compartment loosely (no pinch points), and meter only after it, at a single-file lane.

### Card V10 · Vertical channel magazine plus release comb plus rectifier (hard-capsule filler): capsule payload P5

**Principle**
- Capsules stand in **vertical single-file channels**, about 10 side by side (00:06–00:11).
- A comb of fingers at the channel feet releases **one capsule per channel per stroke**: white capsule tips sit at the channel bottoms at 00:08–00:09, and one blue capsule has dropped at 00:11.
- The capsule is pushed into a slotted block and drops into **bores in a turntable segment** (00:12–00:17). From the frames this is likely the rectifier that turns every capsule cap-up.
- Output: a bulk tumble of finished capsules (00:22–00:25, 00:32–00:37).

**Payload envelope**: hard capsules. The channel width is just over the capsule diameter. **Length-wise orientation is forced by the channel.**

**Sensorless?** **Yes**: one stroke = one capsule per channel.

**LEGO translation**
- Channel: two `32524` Technic Beam 7 spaced 1 stud for an 8 mm capsule, i.e. a channel of 8 mm. That is too tight for P5 (8 mm ⌀), so use 1.5 studs (12 mm) with `4274` half-pin offsets (ASSUMED).
- Comb: `6632` liftarms on one `3706` axle.

**Evidence**: `youtube-MwklCTTX4gw` "Automatic Hard Gelatin Capsule Filling Machine". **Watched** (39 s, 1 fps; on-screen captions read): `capsule_filler/all_0000-0039.jpg`.

**Prompt fragments**
> For capsules and other elongated articles, orient them by the feed path: a vertical channel only slightly wider than the article's diameter forces them single-file and end-first, and a comb finger at the channel foot releases one per stroke. Make the channel insert the capsule change part.

### Card V11 · Fluted roller with interchangeable displacement rollers (Väderstad Fenix III), stills only

**Principle (from stills)**
- The meter body takes **one of several rollers**. The still labels read "Low Displacement (18)", "Medium Displacement (120)", "High Displacement (400)" and "Ultra High Displacement (500)". The units are not readable (ASSUMED cc/rev).
- Another still caption reads "Offset opposing forces, prevents wear".
- **A cartridge change part is the universality method of an industrial seeder.**

**Sensorless?** Volumetric by revolution, like V8.

**LEGO**: a roller of `3649` 40T or `3648b` Technic Gear 24 Tooth with liftarm flutes. ASSUMED.

**Evidence**: YouTube 8QwXBdSToS4, **stills only** (`yt_stills/8QwXBdSToS4/`). Not watched.

**Prompt fragment**
> Make the metering rotor a cartridge that slides out on its axle; ship one rotor per payload class with flute volume ≈ 1 article, and keep the housing and drive identical.

---

## 3. FAILURE LIST (mechanism level)

| # | Failure | Surfaces / load / geometry | Field fix | Source |
|---|---|---|---|---|
| F1 | Pocket-disc hopper **jams and stalls** when driven open-loop with no reverse | A coin wedged between the disc pocket edge and the exit or ejector while the motor pushes forward | Current-sense stall detect, then reverse and retry (H-bridge) | Big Clive 19:26–19:38 watched + transcript 14:55–15:05 |
| F2 | **Coasting after stop** pays out an extra unit | Rotor inertia carries the next pocket past the ejector | Short the motor terminals when idle (DC brake relay) | transcript 08:25–08:29, 16:08–16:16 |
| F3 | **Runaway on a failed switch** empties the hopper | Motor switch fails closed | Separate enable relay in series with the brake | transcript 07:01–07:09, 17:21–17:26 |
| F4 | Ejector **breaks or jams on a stuck article** | A rigid knife meets a wedged article | Hinged, spring-returned ejector tabs | transcript 11:04–11:10 |
| F5 | **Several articles in one pocket** | Pocket deeper than one article | Ejector height = one article, so extras ride on (a feature) | transcript 04:18–04:31 |
| F6 | **Empty detection glitchy** | Conductive plates bridged by coins | Optical or level sensing for candy | transcript 02:41–02:57 |
| F7 | **Batch, not count**: buckets or bowls get 2–3 | Receptacle larger than 1 article | Meter upstream with an escapement | Akiyuki 2012 bowl carousel 00:20–00:35 watched |
| F8 | **Several per flight** (drum screw), **several per step** (zigzag stairs) | Compartment or tread wider than 1·d | Only use these as lifts; meter at a 1·d lane | `akiyuki_screw`, `akiyuki_zigzag` watched |
| F9 | **Time-metered slide gate** gives variable volume | Rack gate opened for t seconds under bulk head | Replace with a pocket (displacement) | Lego cereal 00:31–00:34 watched |
| F10 | **A "candy machine" gives a handful** | Slot-reel or drawer with no unit pocket | Pocket sized to one article | Lego vending 00:41 (M&Ms in tray) watched; BRIKLE drawer (first forage, still) |
| F11 | **Density drift** changes the dose per stroke | Bulk compaction and level | Hold the head constant (level probe); rescale the stroke from occasional weigh/count | AS&E 00:20–01:40 watched |
| F12 | **Seed doubles** | Second seed riding on a filled cell | Sprung cut-off brushing the plate face | Earthway 00:24 watched |
| F13 | **Empty pockets on a lift** (zeros) | Pocket passes the pickup without filling | Flood the pickup, slow down, or count at the output | Akiyuki ring wheel 00:56–00:58 watched |
| F14 | **Thin products slip through spirals** | Spiral pitch > product thickness | Spacer or insert in the spiral [snippet: "STOP thin products from SLIPPING in a VENDING MACHINE" b1IdR53rJV4] | snippet |
| F15 | **Double vending** in a vending machine | Sensor or programming [snippet j1gPm2CVC3A] | Sensor check | snippet |
| F16 | Bulk candy machine "**canister is jammed**" vs coin mech [snippet XoDowqu4Xeg] | Wheel or canister jam | Replace the coin mechanism | snippet |

---

## 4. Cue windows (watched videos) and second-order notes

| Video (archive id) | Cue windows | Second-order observation |
|---|---|---|
| bigclive_20211030 (20:15) | 01:27–01:48 disc and level plates; 03:48–04:31 ejector tabs ("ping", stacked coins ride by); 07:00–09:10 brake/enable relay; 09:20–11:00 light-guide coin gate; 11:04–11:32 tabs kick back, reverse-on-stall; 18:05–19:24 run, 0.35 A; **19:26–19:38 jam and clear** | Jam clearing and no-overrun are **electrical** in the real product (reverse plus brake). The geometry gives no-double, not no-jam. |
| youtube-laO4lwcF2Yc Earthway (3:01) | 00:22–00:35 plate, cut-off and drop hole in the hopper; 00:40–01:05 drag chain; 01:24–02:40 plate change parts, **tape masking 01:38–01:52** | The rate is changed by **masking cells**, not geometry: a two-level change part (plate + masks). |
| youtube-Os7xF-bfjcs candy sorters (3:07) | 00:04–00:13 tube over a one-hole slider; 00:44–00:54 rotating-pocket ring sorter; 00:55–00:59 lentils stacked flat in a tube; 01:00–01:09 tilted pocket disc in a Skittles drum | **Three builders converged** on "single-file tube or flooded inclined disc → one pocket → station → drop hole". |
| youtube-_siU2XmSDrc Mirko sorter (3:51) | 00:12–00:28 plates and disc build; 00:34–00:50 box, feed tube, base plate with 2 holes; 03:06–03:46 run | The meter idles while the chute servo moves (about 6 s/candy). A meter and a router on one drive would serialise; give them separate drives. |
| youtube-sUtS52lqL5w Akiyuki 2012 (7:04) | 00:20–00:35 bowl carousel; 00:54–01:01 pocket ring; 01:24–01:40 batch tote; 05:00–05:03 comb rake; **05:04–05:15 helix-cage lift** | Of 17 modules running 500 balls at 1.0/s (metadata), the **single-ball** ones are ring, helix and lane. The batch ones (bowls, totes) sit between them as buffers. |
| youtube-rWd3vgLaA_M GBC 20 modules (7:55) | **02:40–02:58 screw-in-tube from a dish**; 04:31–04:40 radial 6-arm cradle carousel (one ball per cradle) | The dish is both storage and inlet guard: no separate hopper or funnel. |
| youtube-w5bDL-w1IT8 drum screw (0:35) | 00:00–00:27 | No jams, because nothing pinches; the price is no count. |
| youtube-4myjMB77M_I zigzag stairs (0:33) | 00:05–00:20 | The staggered treads distribute load. Multi-ball. |
| youtube-qS_cY2RgFoQ ball factory (2:21) | 00:02–00:13 bins → 1-wide lanes → lever → bucket; 01:45 kit buckets | **Counting kits by escapement**: two lanes, one release each. |
| Wintergatan (4:32) | 00:20–00:21 queues; **02:54–03:06 Technic program wheel lifting levers**; 03:30–03:33 slotted lift wheel and tray fan-out; 03:36–03:39 tube queues | Thousands of balls are handled without a meter jam, because **every gate faces only a single-file lane**, never bulk. |
| ASE auger (2:28) | 00:20–00:25 setpoint = 3.064 rev; 00:50 49.8 g; 01:10–01:15 3.076 rev; 01:35–01:40 50.0 g | Open-loop stroke, closed-loop calibration. |
| Seo auger (2:17) | 00:40–01:05 tool holder; 01:15–01:20 agitator gearing; 01:50–01:55 level probe | The agitator is decoupled from the meter. |
| Capsule filler (0:39) | 00:06–00:11 channels and release; 00:12–00:17 rectifier into bores | Orientation comes free from channel geometry. |
| Lego cereal (0:53) | 00:28–00:30 coin width guide + light sensor; **00:31–00:34 rack slide gate**; 00:34–00:35 bottle valve | An NXT-era LEGO build chose a time gate for cereal: unit metering of irregular flakes is hard. |
| Lego vending (1:30) | 00:40–00:54 slot-reel candy machine; 01:03–01:06 light sensor at the coin slot | Not a meter. |

---

## 5. YouTube lead catalogue (stills only, not watched)

Titles come from oEmbed. Stills are hq1/hq2/hq3/hqdefault from i.ytimg.com, tiled in `yt_stills/sheetA.jpg` and `sheetB.jpg`.

| ID | Kind | Title / channel (oEmbed) | What the stills show |
|---|---|---|---|
| Nc3vX0mOal4 | animation | "gumball machine animation" / TheXypris | CAD rocket-shaped machine; translucent globe; red rotor under it; ball exiting |
| D9z_zjB0Jqs | CAD | "SolidWorks Gumball Machine – Coin Mechanism Features (Part 5)" / TriMech | Coin wheel with **saw-tooth ratchet ring** (one-way index), spring |
| yYIzFSXBvPQ | build | "Fully 3d Printed Gumball Machine" / Filamentum03 | Pink **6-vane curved pocket wheel**; printed body |
| IWuvwcfnGFE | build/test | "3D Printed Gumball Machine – Coin Rejection Mechanism Test" | Black printed drum and coin path |
| MGEKBiBduV0 | explainer | "How a Gumball Machine Works" / Gumball Machine Warehouse | Coin mech, globe, base, wheel removed |
| h_Mdy0jaBDU | repair | "How to Adjust a Carousel Gumball Machine Dispensing Wheel?" / gumballs.com | Several **interchangeable wheels** on the table (change parts) |
| MF4wcAINDZA | repair | "Complete Break Down and Reassembly of Rhino Classic … Identify your Wheel" / CandyMachines.com | Teardown |
| 8WQBfUGudQs | repair | "How to fix/adjust a Gumball Machine" / ThingsTomLike | Blue/pink wheel assembly held up |
| Wr2G4Krmgu0 | problem | "Can I Fix My Gumball Machine? It Stole My Gumballs!" / Avery Shoaf | Large spiral machine; the "stole" in the title implies a jam or zero |
| 9kcea7UJGmU | repair | "… Disassemble, Repair, Adjust … Vendstar 3000" | Person at a bench |
| g0FwKGDBcGo | repair | "How to replace the gear wheel on your gumball machine" / thegumballman | Gear wheel in hand |
| U1muU6e8A4M, XoDowqu4Xeg | — | oEmbed failed; placeholder stills | — |
| 8QwXBdSToS4 | animation | "Fenix III Seed Meter – How it Works" / Väderstad | Exploded meter; **4 displacement rollers** (Card V11) |
| nv5BRIsKrOY | explainer | "Kinze Finger Meter Explanation" / Kinze | Clear finger-meter housing |
| feejGiU5IvM | product | "Coin Hopper" / Coin Mechanisms Inc | Azkoyen U-II hopper, tilted body |
| elV2P2JllrQ | repair | "HOW TO FIX A COIN PUSHER HOPPER" | Hopper repair |
| MFBPD_EOkJE, pAm0PcdDKok | LEGO build | mini LEGO gumball machines | Hand-turned rotor, minifig scale |
| IeuasdDRXJc | teardown | Big Clive hopper | = archive `bigclive_20211030`, **watched** |

**Top three to watch next** (only if a mirror appears on archive.org: search `youtube-<ID>`):
1. D9z_zjB0Jqs, for the ratchet-ring index.
2. 8QwXBdSToS4, for the roller change-part animation.
3. h_Mdy0jaBDU, for wheel adjustment, the jam cure on real gumball machines.

None of these had an archive mirror in my searches (I searched titles, not IDs; ID search is untried).

---

## 6. Rules the breeder should take from this track
1. **Bulk never meets the meter directly. Bulk meets a lift or a flooded pickup; the meter sees a single-file lane or a pocket.** Evidence: Wintergatan, Akiyuki 2012, the coin hopper's sloped bin.
2. **No-double is geometric.** Use an ejector or cut-off at 1-article height, or a pocket 1 article deep (V1, V2, V3).
3. **No-jam is not geometric in any commercial unit I watched.** It is reverse-on-stall plus a compliant ejector (V1, F1, F4). The arena controller already models the reverse; the smith must add the compliance.
4. **No-overrun needs a brake.** Hold the motor shorted between commands (F2). In Pybricks, `motor.brake()` or `hold()` after the stroke (ASSUMED API mapping).
5. **One command = one fixed stroke.** The sensor rescales the stroke and reports EMPTY or JAM (V8).
6. **Universality = cartridge change parts plus masks**: the plate (V2), roller (V11), channel insert (V10), auger tooling (V8). The housing and drive stay the same.

---

## 7. Source table

| # | Source | Host / id | Status | Files |
|---|---|---|---|---|
| 1 | Big Clive, Coin payout hopper teardown (2021-10-30) | archive.org bigclive_20211030 | **watched** + ASR transcript | bigclive_hopper/* |
| 2 | Earthway 1001-B seed planter with disk | archive.org youtube-laO4lwcF2Yc | **watched** | earthway/* |
| 3 | Insider, Candy Sorter Machine Introduces Engineering To Kids | archive.org youtube-Os7xF-bfjcs | **watched** | candysorter/* |
| 4 | Mirko Pavleski, Arduino M&M and Skittles color sorter | archive.org youtube-_siU2XmSDrc | **watched** | skittlesorter/* |
| 5 | Akiyuki, LEGO GBC Layout 2012.9 | archive.org youtube-sUtS52lqL5w | **watched** | gbc/* |
| 6 | LEGO GBC 20 modules | archive.org youtube-rWd3vgLaA_M | **watched** (windows) | gbc20/* |
| 7 | Akiyuki, GBC module Archimedes Screw | archive.org youtube-w5bDL-w1IT8 | **watched** | akiyuki_screw/* |
| 8 | Akiyuki, GBC module Zigzag Stairs | archive.org youtube-4myjMB77M_I | **watched** | akiyuki_zigzag/* |
| 9 | Akiyuki, LEGO GBC Ball Factory | archive.org youtube-qS_cY2RgFoQ | **watched** | ballfactory/* |
| 10 | Wintergatan, Marble Machine | archive.org wintergatan-marble-machine-music-instrument-using-2000-marbles | **watched** | wintergatan/* |
| 11 | AS&E, Auger Filler with Automatic Adjustment | archive.org ASEAugerFillerRevolutionsAdjustedForVariationInWeight | **watched** | auger_ase/* |
| 12 | AS&E, Model 75 Servo Auger Filler | archive.org SeoexchangeAugerFillerWithManyFeatures | **watched** | auger_seo/* |
| 13 | Automatic Hard Gelatin Capsule Filling Machine | archive.org youtube-MwklCTTX4gw | **watched** | capsule_filler/* |
| 14 | Insider, 16-year-old LEGO cereal vending machine | archive.org youtube-xySUZEW9z-8 | **watched** | legocereal/* |
| 15 | Insider, YouTuber builds vending machines out of Lego | archive.org youtube-bgRjy0hRC78 | **watched** | legovend/* |
| 16–33 | YouTube leads in section 5 | youtube oEmbed + i.ytimg | **stills only** | yt_stills/* |
| — | WebSearch result lists (gumball animation, repair, coin hopper, seed meter, bulk-vending double-vend) | various | **[snippet]** | — |
| — | LDraw library part headers + bbox | local | opened | — |

**Not watched but found on archive.org** (next forager):
- `68824-the-rowe-candy-merchant-vwr` (1954 Rowe candy-machine sales film, 115 MB)
- `nwctc-Unique_Candy_Machine_restored_at_Golden_Valley_Historical_Society` (14 MB)
- `youtube-84Cxzg3yb3g` (Akiyuki mechanical GBC train)
- `youtube-M1-YeqGynlw` (20 mechanical principles in a LEGO machine)
- `54-row-john-deere-corn-planter` (240 MB)
- `hugedubblebubblelightupspiralgumballmachinewithmusicandgumballbank`
- `vending-machine-animation`
