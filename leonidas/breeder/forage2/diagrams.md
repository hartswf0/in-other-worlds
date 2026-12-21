# Forage 2 · Track: ENGINEERING DIAGRAMS

Forager: diagrams. Date: 2026-12-20. No git commit.
Media: `breeder/forage2/media/diagrams/` (11 PNG plates + 1 patent spec JPG, ~5.3 MB). Downloaded files were treated as data and never executed.

Tags used below:
- **OPENED-FIG**: I rendered the page image and read the figure with my own eyes.
- **OPENED-TEXT**: I read the source's own text (OCR or text layer), but not its figure.
- **[snippet]**: search-engine snippet only.
- **DERIVED**: my arithmetic from opened numbers or standard kinematics.
- **ASSUMED**: no source.

The earlier shallow forage (`forage/granular.md`) had only snippets for Beverloo and Jenike, and no mechanism sourcebook. This track adds three things:
- Real plates from Brown and Hiscox, plus seed-plate figures from a 1908 farm-machinery text.
- The full text of Jones's 1930 feeding and hopper chapters (Vol. I is now public domain in the US: 1930 + 95 years).
- Two opened open-access clogging papers, which give orifice-to-article ratios by shape.

---

## 1. What I could and could not reach

### Reached

| Source | Route | What I got |
|---|---|---|
| Brown, *507 Mechanical Movements* (scan IA `fivehundredseven01brow`; LOC dates this printing 1903) | **tile.loc.gov** full PDF (`gdcmassbookdig/fivehundredseven01brow`, 140 pp, 40 MB). Also the same scan on Commons: 2 pages fetched before rate-limiting. | OPENED-FIG plates for movements 50–76, 198–215 and 234–242. Text from archive.org `/stream/` OCR. |
| Hiscox, *Mechanical Movements, Powers and Devices* (1907 ed., IA `mechanicalmoveme01hisc`) | tile.loc.gov PDF (428 pp). The 1905 OCR came from archive.org `/stream/`. | OPENED-FIG for figs 157–161, 997–1002, 1009–1014 and 1056–1061. Fig list grepped for all intermittent devices. |
| Barber, *Engineer's Sketch-Book of Mechanical Movements* (1902) | tile.loc.gov PDF + text | Text grepped. Little on article feeding, so no card from it. |
| Davidson, *Farm Machinery and Farm Motors* (1908, LOC 08005844) | tile.loc.gov PDF | OPENED-FIG: Fig. 78 (fluted force feed) and Figs. 90–91 (round-hole and edge-selection seed plates). Text pp. 107–132. |
| Jones, *Ingenious Mechanisms for Designers and Inventors* Vol. I (1930), IA `ingeniousmechani0000fran` | archive.org `/stream/` OCR text only | OPENED-TEXT of Ch. XVI Automatic Feeding Mechanisms (p. 447), XVII Design of Automatic Feeding Mechanisms (p. 471), XVIII Hopper Design (p. 483) and XIX Magazine Feeding (p. 495). **Figures NOT opened.** |
| Wittenborg SM 1200 confectionery vendor manual + SM1235 parts list (IA `manual_sm1235`) | archive.org `/stream/` OCR | OPENED-TEXT: spiral pitch change-part rule. |
| Polyvend 491 vendor manual (IA `Polyvend491SC8`) | archive.org `/stream/` OCR | OPENED-TEXT: parts list only (spiral, tray, gum & mint column). |
| US 1,327,058 (C. N. Ogden, "Vending-Machine", 6 Jan 1920) | Commons DPLA file, page 2 (960 px thumbnail) | OPENED: specification page (text plus reference numerals). The drawing sheet (page 1) failed with 429 (see below). |
| Kobyłka et al., "Converging orifice ... spherical particles from a flat floor silo" (PMC9837167) | pmc.ncbi.nlm.nih.gov HTML | OPENED-TEXT (numbers below). Figures are on cdn.ncbi, which is blocked. |
| Hafez et al. 2021, "The effect of particle shape on discharge and clogging" (Sci. Rep. 11:3309, PMC7870973) | pmc.ncbi.nlm.nih.gov HTML (one captcha, then a retry worked) | OPENED-TEXT. Figures are on cdn.ncbi, blocked. |
| Ola, Fuerll & Gaceu 2011, screw feeder geometry (IA `indexing_theides_246`) | archive.org `/stream/` | OPENED-TEXT: screw pitch rules. |
| LDraw library | local | Every LDraw ID below was checked with `ls` + `head -1`. Sizes come from `forge/facts/tools/ldraw_bbox.py` (1 LDU = 0.4 mm). |

### Could not reach

- **archive.org downloads and page images.** `archive.org/download/...` redirects to `dn*.ca.archive.org` / `ia*.us.archive.org`, and `iiif.archive.org` is refused too: proxy 403 on every one. Only `archive.org/stream/<id>/<id>_djvu.txt` (OCR text) and `/metadata`, `/advancedsearch` work. **This is why the Jones figures, the Polyvend and Wittenborg exploded views, and the 1903 Mills Novelty vending catalogue were not seen.**
- **Wikimedia rate limit.** `upload.wikimedia.org` and the Commons API returned HTTP 429 ("Too many requests ... use thumbnail images in sizes listed") on most requests. The egress IP is probably shared with the other foragers. I fetched 3 of about 14 attempted page thumbnails; the rest failed after 5 back-off retries each.
  - The fix that worked was **LOC tile.loc.gov**, which carries the *same* IA scans of Brown and Hiscox as full PDFs with a text layer.
  - The patents track should use `www.loc.gov/books/?q=...&fo=json` → `resources[0].pdf`.
- **cdn.ncbi.nlm.nih.gov** (PMC figure images): 403. So the Hafez Fig. 1 particle dimensions and the Kobyłka plots were not seen.
- **Jenike.** I found **no** open copy of Jenike's Bulletin 123 or of any half-angle chart:
  - archive.org search for "jenike" gave nothing relevant.
  - Hopper-design hits were a Siemens catalogue (`manualzilla-id-5668419`, useless).
  - The Jenike half-angle limits remain **[snippet]** from `forage/granular.md` L16.
- **Gumball machine service manuals.** No Northwestern, Oak, Beaver, Carousel or Ford Gum service manual or exploded view exists in archive.org search results (queries: gumball, "gum ball", northwestern vending, bulk vending, vending + service/parts/manual).
  - candymachines.com is blocked (`ENOTFOUND`).
  - Everything on real bulk-vendor wheels below is **[snippet]**.
- **Hosts the proxy refused while I worked:** ia*/dn* archive mirrors, iiif.archive.org, candymachines.com, cdn.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov. I did not probe further.
- **No video in this track.**

---

## 2. Bulk-solids numbers that bound every species (opened)

These set the **throat** above any metering element. Ratios are orifice diameter D to article size d.

| # | Fact | Source | Tag |
|---|---|---|---|
| B1 | **Dry flat-bottom hopper, clog within 4000 particles, p = 0.5** at D/d: **spheres 4.7, 2D crosses 5.5, 3D crosses 6.7, cubes 7.2**. Setup: 20 trials per point, 360 runs in total, logistic fit. | Hafez 2021 PMC7870973 | OPENED-TEXT |
| B2 | Cubes reach initial solidity 0.83 (other shapes 0.45–0.68). They "align with the hopper walls, form ordered columnar structures", which effectively shrinks the hopper. Cube–cube faces resist torque, so cubes clog by "column-beam" bridges. | same | OPENED-TEXT |
| B3 | Spheres: discharge before a clog is exponential/Poisson (memoryless). **Non-spherical shapes are history-dependent** (Weibull): unstable bridges form and collapse, local solidity creeps up, and then a stable bridge forms. | same | OPENED-TEXT |
| B4 | Angle of repose, sphericity and initial solidity "cannot fully predict" clogging by shape. Test each payload class. | same | OPENED-TEXT |
| B5 | 5.95 mm PLA spheres (DEM, 14,000 particles): flat orifice **32.5 mm gave undisturbed flow**. That is D/d = **5.46** (DERIVED). | Kobyłka et al. PMC9837167 | OPENED-TEXT |
| B6 | Beverloo fit for those spheres: **k = 1.65**, with C = 0.319 (text) or 0.54 (Fig. 3 caption). The paper states both. | same | OPENED-TEXT |
| B7 | A converging insert (half-angle α ≤ α_crit) can raise the discharge rate above the flat orifice: >3× at α_crit = 4°, h = 100 mm. Above α_crit, MDR falls back toward the flat value. | same | OPENED-TEXT |
| B8 | "Cylindrical or conical pieces are very likely to clog in a hopper, and must be stirred up continually or agitated to prevent lodging. In some cases it is not even possible to use a regular form of hopper, and the pieces must be spread out on a large inclined plane." | Jones 1930 Vol. I p. 485 | OPENED-TEXT |
| B9 | Chute inclination for magazine attachments: **20–60°**, "greater angle for small work than for large work". Flat pieces go in vertical chutes. | Jones p. 452 | OPENED-TEXT |
| B10 | Screw feeders: constant pitch "will fill with material only the first one or two pitches", leaving a stagnant region over the rest. Pitch rules: feed section ≈ **2/3 D**, conveying section ≈ **D**. Variable pitch from **≥ D/2 up to ≈ D**. | Ola et al. 2011 | OPENED-TEXT |
| B11 | Gumball forage L1 (Zuriguel: 3D spheres R_c ≈ 4.94) agrees with B1 (4.7) and B5 (5.46). | consistency check | DERIVED |

**Design consequence (DERIVED):**
- For the payload suite, the hopper throat feeding the metering element must be sized for the **worst shape, not the gumball**.
- The worst shape is cubes, at D/d ≥ 7.2 just for p = 0.5. Over 1,500 dispenses (G1), the throat must be clearly above that.
- In the arena's own units: P6 cube 12 mm × 7.2 = **86 mm**; P3 25 mm ball × 4.7 = **118 mm**.
- So the metering element must not sit under a narrow throat. It must **draw from an open bed**: a pocket wheel or disc whose whole face is exposed to the hopper floor, as in the gumball wheel, seed plate and rotary-disc feeders below.

---

## 3. Species cards

### Card D1 · Two-plate pocket valve (rotating pocket plate over a one-hole floor plate)

**Name and principle.**
- Jones Ch. XVIII Fig. 5, "Rotating Hopper Valve Mechanism":
  - Six chambers H are arranged radially about the valve's centre.
  - Valve plate F "fits closely against the under side of the hopper", with a hole per compartment into the throat.
  - Plate G has matching holes, but **"there is only one opening in plate K from which the chute L leads"**.
  - Each index discharges exactly one compartment.
- Fig. 2 Q is the same idea as a rotary cell valve:
  - "A rotating valve T having six openings of equal size", with guard U extending "down around the valve".
  - The guard keeps "the previously filled compartment from emptying until it is nearly upside down".
- **Drive (Figs. 4–5):**
  - A ratchet R driven by pawl S on arm T, from a crank disc X with an adjustable block V in a slot.
  - The stroke, and so the index, is set by the crank radius.
  - "When two separate units are to be timed accurately, a chain drive or gearing should always be used." (Jones p. 488)
- This is the bulk-vendor "coin plate" architecture, drawn as general machine design in 1930.

**Payload envelope (ratios).**
- One article per compartment needs a compartment bore of about 1.05–1.15 d and depth of about 1.0–1.2 d (ASSUMED; to be tuned in the arena).
- Plate thickness t ≈ 1.0 d makes the plate itself the strike-off (ASSUMED).

**Drive and load.** Jones gives no torque. Shear load is set by articles caught at the hole edge (see failures).

**Failure modes and cures.**
1. An article half in a compartment is sheared or wedged at the edge of the one-hole plate K. Cures:
   - Jones's guard U, which keeps the filled cell closed until it is nearly inverted.
   - A brush or flexible wiper over the drop hole [snippet: bulk-vendor brush housings, CA 2090746, US 5,191,998].
2. Leakage between plates. Jones p. 488: for granular material "a small amount of leakage around the valve is not serious". For discrete articles, set the gap below 0.2 d (ASSUMED).
3. Pocket not filled. Cure: intermittent motion. Davidson: "the starting and stopping will shake the corn into the cells" (see D4).

**Sensorless?** **Yes.** Each index of 1/N turn presents exactly one compartment to the single hole. Count = index count.

**LEGO translation.**
- Pocket plate: Plate 6 x 6 Round with Hole and Snapstud **11213** (48 mm dia), with 1-stud-high tiles/bricks forming cells. Or Technic Turntable 60 Tooth Top/Bottom **18938/18939** (61.4 mm OD) as a bearing-supported plate.
- Floor plate: Tile 2 x 2 with Groove **3068b** and Tile 1 x 2 with Groove **3069b** tiled smooth, leaving one opening of 2–3 studs (16–24 mm).
- Ratchet drive in Jones's style: Technic Gear 24 Tooth **3648b** as the ratchet, Technic Beam 3 **32523** as the pawl on a Technic Pin **3673**, and a Technic Shock Absorber 6.5L Stiff (Complete) **76138** as the pawl spring.
- Lattice: for N = 6 on the 60T turntable, cell pitch circle radius ≈ 20 mm. Cells of 17.6 mm (1.1 × 16) with 2 mm webs give 6 × 19.6 = 117.6 mm ≤ 2π·20 = 125.7 mm (DERIVED). This **fits for P1 only**. P3 (25 mm) needs an 8 × 8 dish base or a change plate.

**Evidence.**
- Jones Vol. I pp. 486–489, Figs. 2, 4, 5: OPENED-TEXT (figures not opened).
- Bulk-vendor brush and wiper patents: [snippet].

**Prompt fragment.**
> Meter with two stacked plates. The upper plate rotates and carries N equal cells (bore 1.1×article, depth 1.0×article), open to the hopper above. The lower plate is fixed and has exactly ONE drop hole, so each 1/N turn releases exactly one cell. Extend a fixed guard skirt around the cells from the hopper edge to the drop hole, so a filled cell cannot spill early, and put a soft wiper on the trailing edge of the drop hole so a half-seated article is pushed back, not sheared. Index the plate by a fixed angle per command (Pybricks `run_angle(360/N)`), never "until the sensor sees one".

---

### Card D2 · Geneva / locked single-tooth indexer (positive stop between moves)

**Name and principle.**
- **Brown 212, "Geneva-stop"** (OPENED-FIG p. 54):
  - Wheel B has four slots and a convex rim; driver A has one tooth and a circular locking face.
  - "The convex curved part, a, b, of the wheel, B, serving as the stop" (Brown text).
  - Figs. 214–215 are variants. 215 shows an external Geneva: a single-pin driver disc with a cut-out, against a 5-lobe concave-locked wheel.
- **Brown 68** (OPENED-FIG p. 20): "The single tooth, A, of the driving-wheel, B, acts in the notches of the wheel, C, and turns the latter the distance of one notch in every revolution ... No stop is necessary in this movement, as the driving-wheel, B, serves as a lock by fitting into the hollows cut in the circumference of the wheel, C."
- **Brown 70/71** (OPENED-FIG p. 22): a tappet plus studs, with a **guard rim on the driver**. Its "opening in this rim serves to allow one stud to pass in and another to pass out". The rim is the lock.
- **Hiscox 1057–1060** (OPENED-FIG p. 264): segmental-toothed wheel driven by a segmental barrel or ring, pin-tooth wheel by an indented tooth, "pinion with a single recessed tooth", and the rocking escapement.
- Common principle: **continuous drive in, exactly one pitch out per driver revolution, and the output is mechanically locked during the dwell.**

**Payload envelope.** The indexer carries no payload; it drives a pocket element. The pocket count per output turn is n (the slot count).

**Kinematics (DERIVED, standard external Geneva).**
- With centre distance C and n slots: crank r = C·sin(π/n), driven radius R = C·cos(π/n).
- The output moves during (n−2)/(2n) of each driver turn: n = 4 gives 25 %, n = 6 gives 33 %.
- **n = 6 is LEGO-lattice-legal:** r = 8 mm (1 stud), C = 16 mm (2 studs), R = 13.86 mm, slot depth r + R − C = 5.86 mm.
- **n = 4 is not lattice-legal:** C = r·√2 = 11.3 mm for r = 8 mm.

**Drive and load.** No numbers in the sources. Geneva peak angular acceleration is at engagement for small n (standard result, not sourced here): prefer n ≥ 6.

**Failure modes and cures.**
1. Without the locking arc, the pocket wheel is pushed back by the hopper load: overshoot, half-pocket, shear. Cure: the locking disc or rim (Brown 212's a–b, Brown 68's hollow, Brown 71's guard rim).
2. Impact at pin entry. Cure: the pin must enter tangent to the slot (this is what r = C·sin(π/n) guarantees).

**Sensorless?** **Yes, and stronger than an encoder count.** One driver revolution = one pocket, and a mechanical lock holds it between commands. The phone loop can run the motor "one turn". Even a ±20° motor overshoot lands in the dwell and changes nothing (DERIVED: the dwell is 240° of 360° for n = 6).

**LEGO translation.**
- Driver crank: Technic Beam 2 Liftarm **60483**. Its axle hole and pin hole are 20 LDU = 8 mm apart (bbox tool), so r = 1 stud. Pin: Technic Pin **3673**.
- Shafts: Technic Axle 4 **3705**, held with Technic Bush with Two Flanges **3713**.
- Driven 6-slot wheel and locking disc: **no Geneva part exists in the LDraw library** (title grep for "geneva" found nothing). Declare it as **1 custom part (G7 penalty)**.
- LEGO-only fallback, Brown 68 style: drive Technic Gear 4 Knob **32072** (24 mm across, 4 lobes) from a pin on a Beam 2 at r = 8 mm. Lock it with a Technic Disc 3x3 **2723** (24 mm) on the driver shaft, rubbing a lobe between moves. ASSUMED geometry, unproven: the smith must test the knob-lobe clearance in the arena.

**Evidence.**
- Brown 63–68, 69–76, 207–215: OPENED-FIG. Media: `brown507-...p20_...png`, `...p22_...png`, `...p54_mov207-215_geneva-stop.png`.
- Hiscox 1056–1061: OPENED-FIG. Media: `hiscox1907_p264_...png`.

**Prompt fragment.**
> Drive the pocket wheel through a 6-slot Geneva: crank pin radius 1 stud (Beam 2 liftarm 60483 + pin 3673), centre distance 2 studs, driven slot wheel radius ≈ 13.9 mm, with a locking arc on the crank hub that fills the slot wheel's concave flank during the 240° dwell. One motor revolution = exactly one pocket. The command is "run 360°", and overshoot falls inside the dwell. Declare the slot wheel as a custom part if no LDraw part fits.

---

### Card D3 · Two-finger escapement on a single-file chute (verge, translated to a chute)

**Name and principle.**
- **Brown 234 verge** (OPENED-FIG p. 60): the crown wheel's teeth are released one at a time by pallets A, A′ on spindle S. As one pallet enters, the other leaves.
- **Brown 238** (OPENED-FIG): "An escapement. D is the escape-wheel"; pallet piece B with arm C.
- **Jones Ch. XVI Fig. 8** (OPENED-TEXT): a three-armed lever G pivoted at H, rocked by cam K through rod J, "withdraws, alternately, two fingers L and M which project into the passage-way". The upper one "catches the cartridge shells by the rim", the lower "extends beneath the open end". When the upper is withdrawn, a shell drops onto the lower; when the lower is withdrawn, that shell leaves "and, at the same time, the upper finger moves in and prevents the next successive shell from dropping".
- **Jones Ch. XVI Fig. 7** (OPENED-TEXT): "a pair of stops that act alternately to allow one shell to issue at a time": fingers G rise through the floor, and gate H moves down in front of the foremost shell. Both are carried on a pivoted frame J rocked by cam L.
- **Jones Ch. XVI Fig. 9** (OPENED-TEXT, taper rolls): escapement pawls N and O. **"The remaining rolls in the line are retained in the feed-chute by pawl O, which bears on the top of the following roll."**
  - The hold-back pawl **presses on the second article** instead of slipping in front of it.
  - So it tolerates length variation: the key to universality.

**Payload envelope (ratios).**
- Chute width about 1.1–1.3 d. The upper bound is from the earlier forage (ASSUMED there); Jones only says "only slightly wider than the shell diameter".
- Finger spacing = one article pitch along the chute (1.0 d for spheres; the length L for capsules or cubes on end) plus clearance.
- With a Fig. 9 style **pressing** upper pawl, the spacing tolerance becomes "anywhere on article #2" instead of "in the gap between #1 and #2".

**Drive and load.** One cam per rock (Jones). The load is the chute column's weight on the lower finger. For a vertical chute of k spheres it is about k·m·g. For an inclined chute it is less, by the slope (DERIVED). This is not a hopper load, because the chute isolates the hopper.

**Failure modes and cures.**
1. The upper finger lands on an article and pinches or lifts it (pitch mismatch, lentils shingling). Cure: Fig. 9's pressing pawl O, or a tapered finger tip.
2. The column fails to advance on an incline (friction). Cure: Jones p. 504, Fig. 6: "line or point contacts with the work are to be preferred". Long rolling pieces in contact can be stopped by "a grain of sand or small chip"; give enough incline.
3. Double release if both fingers are momentarily out. Cure: one rigid lever carries both fingers 180° out of phase (Jones's three-armed lever, the verge's single spindle).

**Sensorless?** **Yes.** One rock = one article, provided the chute is full. EMPTY shows as zero, so the sensor only confirms.

**LEGO translation.**
- Rocker: Technic Beam 5 **32316** on a Technic Pin **3673** pivot. Two fingers made from Technic Axle 3 **4519** pushed through Technic Brick 1 x 4 with Holes **3701** chute walls at a spacing of 2 studs (16 mm = 1.0 d for P1).
- Cam: Technic Cam **6575a** (15.2 × 23.2 mm; axle holes at 0 and ±8 mm, plus one at 4 mm offset), giving a 4 mm or 8 mm throw. Or Technic Engine Crankshaft **2853**.
- Return spring: Technic Shock Absorber 6.5L Stiff **76138**.
- Chute floor: Tile 1 x 2 with Groove **3069b**. Chute walls 2 studs apart = 16 mm for P1. The change part for P2 (10 mm) is an insert wall 1 plate thick.

**Evidence.**
- Brown 234, 238: OPENED-FIG (`...p60_mov234-242_verge...png`).
- Jones Figs. 7, 8, 9: OPENED-TEXT pp. 458–463 (figures not opened).

**Prompt fragment.**
> Below the hopper, feed a single-file chute (inner width 1.15×article, slope ≥ 30°) into a two-finger escapement. One rocker carries both fingers 180° out of phase: the lower finger holds the lead article, and the upper finger is spaced one article pitch above. Make the upper finger PRESS DOWN on article #2 (a spring-loaded pad, as in Jones's taper-roll pawl O) instead of stabbing into the gap, so length variation between payloads does not pinch. One rocker cycle per command releases exactly one article.

---

### Card D4 · Seed plate with cells, cut-off and change plates (the original "universal" singulator)

**Name and principle.**
- Davidson 1908 (OPENED-FIG Figs. 90–91, p. 123; text pp. 122–132):
  - The **cumulative drop** has "a seed cell being provided in the seed plate for each kernel". Its accuracy comes from "less chance for one less or more kernels when the cell is nearly the size of each kernel, while in the larger cell three small kernels could easily make room for the fourth".
  - The **edge-selection** plate has "deep narrow cells arranged on its outer edge, in which the corn kernel is received on its edge ... the corn kernel is more uniform in thickness than any other dimension, and owing to the depth of the cells is not so apt to be dislodged by the so-called cut-off".
  - "The outside edge of the cell is made open, into which a spring fits, excluding all but one kernel."
  - Cell depth is adjustable "by substituting grooved bottoms to the seed box".
- **Filling:**
  - "The intermittent plate movement ... the starting and stopping will shake the corn into the cells".
  - "the kernels are prearranged by the corrugations and the slope of the seed-box bottom".
  - Continuous plates: "the cells are more apt to be filled, for they are in continuous motion and travel a greater distance under the corn".
- **Change parts (p. 132):** "Types of corn vary much in size of kernel, and one plate will not suit all ... Makers usually furnish several plates with their machines". Calibrate before use.

**Payload envelope.**
- Cell sized to the article's **least-variable dimension** in a forced orientation: spheres, the diameter; lentils on edge, the thickness 7 mm; capsules on side, the 8 mm diameter.
- Fig. 91 shows roughly 10 cells on the rim (my count from the figure). Cell depth looks about 0.3 of the plate radius (measured by eye: OPENED-FIG, rough).

**Drive and load.** Field draft only (212–237 lb for the whole planter, p. 132). The plate torque is not given.

**Failure modes and cures.**
1. Two small articles in one big cell. Cure: cell ≈ one article (the cumulative-drop argument).
2. Article dislodged by the cut-off. Cure: deep edge cells.
3. Cells not filling. Cures: intermittent motion; corrugated, sloped box floor; longer travel under the bed.
4. Wrong plate for the batch. Cure: change plate plus calibration.

**Sensorless?** **Yes.** Count = cells passed.

**LEGO translation.**
- Plate: Technic Turntable 60 Tooth **18938/18939** (61.4 mm OD; driven on its own 60 teeth by Technic Gear 8 Tooth **3647**, 7.5:1 DERIVED) with cells built of Slope 45 2x1 **3040b** fences. Or Plate 6 x 6 Round with Hole **11213** as the change plate on a Technic Axle 4 **3705**.
- Cut-off: a sprung Technic Beam 3 **32523** on Technic Pin with Friction **2780**, with a Plate 2 x 2 with Rubberband Slots **15108** anchor.
- Change part per payload: one 11213 cell plate per class. G10 allows exactly one.

**Evidence.** Davidson pp. 107, 122–125, 132, Figs. 78, 90, 91: OPENED-FIG. Media: `davidson1908_p123_fig90-91_seed-plates.png`.

**Prompt fragment.**
> Singulate on a horizontal cell plate whose edge cells hold each article in its most uniform dimension (sphere: diameter; lentil: on edge, cell width 1.1×thickness; capsule: lying, cell 1.1×diameter by 1.1×length). Put a sprung cut-off finger over the cells just before the drop point, so it sweeps off any second article. Corrugate and slope the hopper floor toward the cell ring, and step the plate in jerks (start-stop), not continuously, so the shock seats articles into cells. The plate is the declared change part: one plate per payload class.

---

### Card D5 · Rotating disc feeder + anti-jam pushback wheel + regular feed wheel (Jones Fig. 7)

**Name and principle (OPENED-TEXT, Jones pp. 458–459).**
- Shells slide down an inclined table A onto "a horizontal disk B which is rotated constantly".
- At "the funnel-shaped mouth of a guideway C" sits "a wheel D having teeth of irregular form ... revolved in the same direction as disk B so that it continually pushes back some of the shells and prevents jamming".
- Shells too near the centre meet "an inclined fence E ... arched near the periphery so that shells can pass under it", which moves them outward for the next lap.
- Then "a feed-wheel F which has teeth of regular form that fit between the cartridge cases ... so as to feed the shells forward at a definite rate".
- The guideway is "only slightly wider than the shell diameter, so that all the shells in it form a continuous and orderly row".
- At the end, "a pair of stops that act alternately to allow one shell to issue at a time" (D3).

**Second-order note.** The mouth is the arch site (B1). Jones puts an *active, irregular, counter-acting* element exactly there, so arches are broken where they form. This matches the earlier finding (granular L7) that agitation must act at the arch, not at the hopper top.

**Payload envelope.**
- Guideway ≈ 1.1 d (ASSUMED value for "slightly wider").
- Feed-wheel tooth pitch = article pitch, and is the change part.
- The disc works for any shape that can slide flat: cubes, lentils, capsules lying down, irregular pieces.

**Failure modes and cures.**
1. Jamming at the mouth. Cure: pushback wheel D.
2. Articles circulating at the centre forever. Cure: arched fence E.
3. Uneven spacing. Cure: regular feed wheel F.

**Sensorless?** The disc alone does not meter. Wheel F gives a rate, and the end escapement gives "one". With F stepped one tooth per command, the system is sensorless (DERIVED).

**LEGO translation.**
- Disc: Dish 8 x 8 Inverted **3961** (64 mm), or Turntable 60T **18938/18939**, tilted 10–20° (ASSUMED).
- Pushback wheel D: Technic Gear 4 Knob **32072** (irregular lobes, 24 mm) on a vertical axle at the mouth, geared to run the same direction as the disc.
- Feed wheel F: Technic Gear 24 Tooth **3648b**. Its teeth are too fine for 16 mm articles; use a Technic Rotor 3 Blade **2712** or Technic Disc 5 x 5 **32439** (36 mm) with pins as teeth. ASSUMED fit.
- Fence: Technic Beam 15 **32278** arched on Technic Angle Connector #3 (157.5°) **32016**.

**Evidence.** Jones Vol. I Fig. 7: OPENED-TEXT (figure not opened).

**Prompt fragment.**
> Spread the bulk on a slowly rotating tilted disc. At the mouth of the exit lane, mount a small lobed wheel turning the SAME way as the disc to push back the second and third articles, because the mouth is where arches form. Add a fixed fence over the inner half of the disc, arched near the rim, to sweep circulating articles outward. The lane is 1.1×article wide and ends in a toothed feed wheel stepped one tooth per command.

---

### Card D6 · Double slide gate (interlocked airlock whose column holds exactly one article)

**Name and principle (OPENED-TEXT, Jones p. 487, Fig. 3).**
- "The usual form of hopper A carries the material B in the pyramidal portion, but the lower part is rectangular and quite long, being so proportioned that its contents will fill one of the buckets."
- "The valves C and D lie in guides at the top and bottom of the rectangular portion ... the two openings being so placed that **when one is in line with the hopper the other is closed**."
- Arm G is pivoted at K and connects both valves "by sliding joints at H"; it is driven by lever L, rod M and a block in a slotted disc P.
- Jones Ch. XVII Fig. 3 (the counting disc) uses the same idea for batches. A chute holds exactly 30 tablets ("From point K to L there is just room enough for thirty pieces to lie"), and valves M and N alternate ("as it opens, another valve at N closes"). That is a **count by chute length**: displacement metering.

**Payload envelope.**
- Column length between gates = 1 article + clearance. The gap must be < 2 articles, so it is 1.0–1.6 L (DERIVED).
- Column bore about 1.1–1.3 d.

**Failure modes and cures.**
1. Top gate closes on an article straddling the line: shear or jam. Cures: make the top gate a pressing pad (D3's Fig. 9 idea), or taper its leading edge so it pushes the article back up.
2. Leakage. Jones p. 488: "a small amount of leakage around the valve is not serious" for granular material, and "careful fitting is not usually required" with long guides (p. 488).

**Sensorless?** **Yes.** One stroke = one column = one article.

**LEGO translation.**
- Gates: two Technic Gear Rack 1 x 4 **3743** slides (or Technic Beam 7 **32524**) in Technic Brick 1 x 8 with Holes **3702** guides.
- Interlock: one Technic Beam 7 **32524** lever on a Technic Pin **3673** at mid-span, so the gates move in opposite directions.
- Drive: Technic Cam **6575a**, or Technic Engine Crankshaft **2853** with Technic Engine Connecting Rod **2852**.
- Column: Technic Bricks 1 x 4 **3701**. For P1 the bore is 2 x 2 studs (16 mm square ≈ 1.0 d), so add 1-plate spacing for 1.1 d (ASSUMED).

**Evidence.** Jones pp. 477–478, 487: OPENED-TEXT.

**Prompt fragment.**
> Make the throat a vertical column exactly one article tall, with a slide gate at each end. A single pivoted lever ties the gates together so that whenever the top gate is open the bottom gate is closed (Jones's interlocked hopper valves). One crank revolution = one article, by displacement, not by sensing. Give the top gate a rounded, spring-backed nose so an article straddling the gate line is pushed back up rather than sheared.

---

### Card D7 · Ratchet + pawl (+ check pawl) as the indexer, and double-pawl for continuous rocking

**Name and principle.**
- **Brown 75** (OPENED-FIG p. 22): "Reciprocating rectilinear motion of the rod, C, transmits an intermittent circular motion to the wheel, A, by means of the pawl, B, at the end of the vibrating-bar, D."
- **Brown 69** (OPENED-FIG): one-tooth wheel B on a spring, under a strong spring C, "serves as a lock or stop while the tooth of the small wheel is out of operation".
- **Hiscox 1012** (OPENED-FIG p. 256): "Intermittent circular motion of a ratchet wheel with a **check pawl** by the continuous circular motion of a pawl wheel."
- **Hiscox 999 / Brown 236** (OPENED-FIG): double-pawl ratchet; "the vibration of the lever a, with its pawls b, c, imparts a nearly continuous motion".
- **Hiscox 1011** (OPENED-FIG): "knuckled joint tappet arm. The spring keeps the tappet extended on the forward stroke, and allows it to run over the tooth of the ratchet on its return."
- **Jones Figs. 4–5:** the rotary hopper valve is indexed by exactly this ratchet, with the stroke set by an adjustable block V in slotted disc X.

**Payload envelope.** It drives a pocket element. One tooth per stroke, and teeth = pockets × k.

**Failure modes and cures.**
1. Back-drive of the pocket wheel by the hopper load between strokes. Cure: the **check pawl** (Hiscox 1012), or the worm's self-locking (see LEGO).
2. Pawl skips a tooth under a jam: a "silent" zero. That is good, because it is a torque limiter.
3. Overtravel. Cure: stroke slightly more than one tooth, with the check pawl defining the stop.

**Sensorless?** **Yes:** one stroke = one tooth.

**LEGO translation.**
- Ratchet: Technic Gear 40 Tooth **3649** (41.9 mm) or 24 Tooth **3648b**.
- Pawl: Technic Beam 3 **32523** on Technic Pin **3673**, pulled in by a Shock Absorber **76138** or a rubber band anchored on Plate 2x2 with Rubberband Slots **15108**.
- Check pawl: a second Beam 3.
- Self-locking alternative: Technic Worm Gear 2L **4716** (10.2 mm OD) driving the 24T **3648b**. The worm does not back-drive (standard worm property; ASSUMED for LEGO friction). It indexes by motor angle, which keeps the controller open-loop.
- Torque limiter: Technic Gear 24 Tooth Clutch **76019**. Its slip of 2.5–5 N·cm is [snippet] from `forage/loads.md` G1.

**Evidence.** Brown 69, 75, 236: OPENED-FIG. Hiscox 997–1002 and 1009–1014: OPENED-FIG (`hiscox1907_p254_...png`, `hiscox1907_p256_...png`). Jones Figs. 4–5: OPENED-TEXT.

**Prompt fragment.**
> Index the metering wheel with a ratchet and a CHECK PAWL: the drive pawl advances exactly one tooth per stroke, and a second pawl stops the hopper's weight from turning the wheel back between commands. Put a slip clutch (24T clutch gear 76019) between motor and ratchet, so a hard jam slips instead of bending axles. The phone sees "no count → JAM", not a broken machine.

---

### Card D8 · Center-board (blade) hopper (raises a single file of articles out of a heap)

**Name and principle (OPENED-TEXT, Jones p. 453, Fig. 4).**
- Hopper A has "a plate or center-board C which passes through a slot in the bottom of the hopper and is given a reciprocating motion by a gear-driven cam".
- The board "has a vertical slot extending along the upper edge which is a little wider than the diameter of the screw blank bodies. As the center-board moves up through the mass ... one or more of these blanks are liable to drop into the slot."
- "If a blank does not happen to be caught for any one stroke of the center-board, the mass of blanks is disturbed and it is likely that one or more blanks will fall into the slot on the next successive stroke."
- Mis-oriented blanks are knocked back by "three revolving wheels at D which have teeth like ratchet wheels".
- For taper rolls (Fig. 9): "The center board is arranged with a **V-groove** in place of the usual slot". A V groove is the natural sphere or capsule carrier.

**Second-order note.** The blade is its own agitator. Every stroke both feeds and stirs the heap. This is Jones's cure for B8 ("must be stirred up continually").

**Payload envelope.**
- V groove depth about 0.3–0.5 d (ASSUMED).
- The blade tilts to feed a chute at its top end. Jones gives 20–60° chute slopes (B9).
- Delivers 0..k articles per stroke, so it is a **feeder**, not a meter. It must be followed by D3 or D1.

**Failure modes and cures.**
1. Mis-oriented article rides up. Cure: rejector wheels.
2. Zero per stroke. Cure: the next stroke's disturbance. A buffer chute hides it.
3. Capsules lie across the groove. Cure: rejector wheels, plus a groove width under the capsule length.

**Sensorless?** **No** on its own. **Yes** combined with a downstream escapement.

**LEGO translation.**
- Blade: Technic Beam 15 **32278** with a second Beam 15 alongside, offset to form a 1-stud V gap. Or Slope 45 2x1 **3040b** rows mounted on the blade to make a V.
- Drive: Technic Cam **6575a** or Crankshaft **2853** with Connecting Rod **2852**.
- Rejector: Technic Gear 4 Knob **32072** above the blade.
- Guides: Technic Bricks 1 x 12 with Holes **3895**.

**Evidence.** Jones Ch. XVI Figs. 4, 9: OPENED-TEXT.

**Prompt fragment.**
> For irregular, cylindrical or cube payloads that bridge, do not drain the hopper through a hole. Push a reciprocating blade with a V-groove top edge up through the heap; the articles that land in the groove roll down its tilted top edge into a buffer chute, and every stroke also stirs the heap. Put a lobed rejector wheel over the blade to knock off articles lying across the groove. Meter downstream with a two-finger escapement.

---

### Card D9 · Spiral (helix) vend: one turn = one article; the spiral is the change part

**Name and principle (OPENED-TEXT, Wittenborg SM 1200 manual, IA `manual_sm1235`).**
- "Es gibt unterschiedliche Spiralgrößen. Um einwandfreies Funktionieren und maximale Kapazität zu gewährleisten, sollte die Packungsstärke den Öffnungen zwischen den Spiralwindungen möglichst genau entsprechen. Der Artikel sollte die Öffnung möglichst ausfüllen, ohne zu klemmen."
  - Translation: package thickness should match the opening between turns as exactly as possible; the article should fill the opening without clamping.
- Candy spiral sizes: "Teilung 22, 14, 12, 10". Each spiral can be removed for "Auswechslung durch eine Spirale einer anderen Größe", i.e. swapped for another size.
- Polyvend 491 parts list (OPENED-TEXT): "Spiral Module Assembly", "Spiral Options", "Retainer – Spiral – Wall", plus a separate "Gum & Mint Column" (a column dispenser for small items).

**Payload envelope.**
- Pitch opening ≈ article thickness + small clearance (Wittenborg rule).
- Article must be stable standing in one pitch: good for wrapped cubes (P6) and capsules lying across (P5). Poor for spheres, which roll over a turn (ASSUMED).

**Failure modes and cures.**
1. Article rotates or hangs on the last turn. Cure: match pitch to article.
2. Clamped article (spiral too tight).
3. **Not a bulk hopper:** each article is loaded into a pitch by hand, so capacity = turns × lanes. Fails G3 unless the spiral is fed from a hopper (ASSUMED hybrid).

**Sensorless?** **Yes:** one spiral revolution = one article.

**LEGO translation.**
- Spiral: Technic Axle Flexible 19 **32235** wound on a former? It cannot hold a helix by itself, so **it is a custom part**.
- LEGO-legal alternative: Technic Worm Gear 2L **4716** stacks, but their pitch is about 3.2 mm (ASSUMED, from module 1), far too fine for articles.
- So a helix needs a declared custom part.

**Evidence.** Wittenborg manual text and Polyvend parts text: OPENED-TEXT. Exploded views were not reachable.

**Prompt fragment.**
> Only for packaged, flat-sided payloads (wrapped cubes): a helical coil whose clear opening between turns equals the article thickness plus 10%. One coil revolution pushes exactly one article off the end. The coil is the change part for each package size. Note that this is a shelf, not a hopper: pair it with a hopper-fed loader or accept the capacity limit.

---

### Card D10 · Peripheral-slot magazine wheel / drum pocket (the gumball wheel, in machine-design form)

**Name and principle.**
- **Jones Ch. XVI Fig. 10** (OPENED-TEXT): "The magazine wheel B is recessed ... to form a pocket for the blanks, and it is provided with slots around the edge in which the blanks fit". The wheel is driven continuously at camshaft speed by belt, and "the blanks, as they are carried around by the wheel, drop into slide H".
- **Jones Ch. XVII Fig. 1** (OPENED-TEXT): a selector with six equidistant slots that "revolves intermittently ... takes one piece at a time from the chute", with "a guard plate" over its face.
- **US 1,327,058, Ogden, 1920** (OPENED: specification page; drawing sheet NOT opened, 429):
  - "the cylindric drum 9, which has the oblong peripheral pocket 10, therein, which is normally held in alinement under the hopper 2, through the action of the pull spring 11".
  - Shaft 7 with handle 8 turns the drum, "carrying the article in the pocket 10 around opposite the discharge opening 26".
  - Coin latch 21 with finger 24 locks the shaft until a coin is present.
  - The stated object: "a device ... which is adapted for the purpose of vending objects, and may be constructed to vend objects of any desired size or shape".
- **Bulk vendors** [snippet]:
  - US 6,536,623 ("Gumball machine dispensing wheel improvement"): a ribbed wheel with "at least one agitator spring 20" on the upper surface to agitate the gumballs; openings carry one gumball each.
  - CA 2090746: resilient spring "brushes" 30 anchored to an exterior brush housing 32 adjacent to the periphery of dispensing wheel 10, and an agitator on the hub.
  - US 5,259,532 / CA 2089706C: "Coin operated vending machine with adjustable dispensing wheel".
  - Supplier guides: a "wing" in the candy wheel is lifted and reinserted at another setting, under a brush plate. Typical bulk-vendor product limit: "smaller than .76 inches"; one manual says max 1" for its gumball wheel.
  - US 2,990,975: agitator "to prevent articles from bridging over the dispensing pockets".

**Payload envelope.**
- Single-pocket drum: pocket = 1 article (Ogden's "oblong" pocket accepts elongated items).
- Gumball wheel: pocket ≈ 1.0–1.1 d [snippet that wheels are size-specific]. Adjustable wing = change-free resizing [snippet].

**Failure modes and cures.**
1. Bridging over pockets. Cure: hub agitator or agitator spring [snippet].
2. Second article riding on a filled pocket into the drop. Cure: brush or spring brushes at the periphery [snippet].
3. Drum not returned to fill position. Cure: Ogden's pull spring 11 (OPENED-TEXT).

**Sensorless?** **Yes:** one pocket per turn or index.

**LEGO translation.**
- Drum: Technic Wedge Belt Wheel **4185a** pair (24 mm) on a Technic Axle 6 **3706** with a 1 x 2 brick pocket. Or Brick 2 x 2 Round **3941** stack as drum core.
- Spring return: Shock Absorber **76138**.
- Wheel with agitator spring: Technic Rotor 3 Blade **2712** on the wheel hub as agitator.
- Brush: no LDraw brush part. Use rubber-band fingers (non-LDraw: declare) or a flexible Technic Axle Flexible 19 **32235** as a wiper (ASSUMED stiffness).

**Evidence.**
- Jones Ch. XVI Fig. 10 and Ch. XVII Fig. 1: OPENED-TEXT.
- US 1,327,058 p. 2: OPENED (text with numerals).
- Bulk-vendor patents and guides: [snippet].

**Prompt fragment.**
> Use a pocket wheel whose pockets are edge slots, each holding one article (bore 1.05×d for spheres; oblong 1.1×L by 1.1×d for capsules). Mount a small spring or rotor agitator on the hub above the wheel to break bridges over the pockets, and a flexible wiper over the drop point so a second article riding on top is swept back. Make the pocket insert the declared change part.

---

### Card D11 · Fluted force-feed roller (volumetric, horizontal axis, adjustable exposure)

**Name and principle (OPENED-FIG Davidson Fig. 78, p. 107).** "A force-feed device. The feed is varied by exposing more or less of the fluted feed shell." Force-feed drills "carry the seed from the seed box in cavities". Some feed shells have "two flanges with seed cells of different sizes in each" (p. 108).

**Payload envelope.** Built for granular seed: it delivers a volume per revolution, not a count. Sized so **one flute = one article**, it becomes a horizontal pocket roller (a rotary airlock): DERIVED.

**Failure modes and cures.** Cracking articles at the flute edge (ASSUMED). The cure in the "two flanges, different cells" design is to choose the cell for the article.

**Sensorless?** For granular, **volumetric** only. For one-article flutes, **yes**.

**LEGO translation.** Technic Gear 8 Tooth **3647** is far too small. Use a roller built of Technic Disc 5 x 5 **32439** (36 mm) end plates with Technic Axle 6 **3706** spacers as flute walls. Assumed geometry.

**Evidence.** Davidson Fig. 78: OPENED-FIG. Media: `davidson1908_p107_fig78_fluted-force-feed.png`.

**Prompt fragment.**
> A horizontal fluted roller under a slot in the hopper floor, with one article per flute (flute width 1.1×d, depth 1.0×d). One flute pitch of rotation drops one article; offering two flute sizes on one roller (left/right halves, selected by sliding the roller axially) gives two payload classes without swapping parts.

---

### Card D12 · Star-wheel spring detent (positional centring for any open-loop indexer)

**Name and principle.**
- **Brown 235** (OPENED-FIG p. 60): a star wheel held by a spring-loaded pawl or detent.
- **Brown 63** (OPENED-FIG p. 20): "Jumping or intermittent rotary motion, used for meters and revolution-counters. The drop and attached pawl, carried by a spring ... spring throws down suddenly the drop ... rapidly gives it a portion of a revolution."
- **Hiscox 1153** "Star-wheel escapement" (fig list).
- **Snap action:** the spring stores energy and then *flicks* the wheel through the last part of its index. Brown 64, 66 and 67 are spring, weight and tumbler variants: "falls down suddenly, independently of worm-wheel".

**Second-order note.**
- A snap index delivers an **impulse** to the pocket wheel, which works as an arch-breaker at the throat.
- A detent also re-centres the pocket under the drop hole even when the motor stops early or late.
- So the sensorless metering becomes tolerant of the motor's ±angle error (DERIVED).

**Failure modes and cures.**
1. Detent too strong: the motor stalls at index (G4 torque margin). Cure: the detent roller works on a shallow V.
2. Snap throws articles (ASSUMED).

**Sensorless?** It helps sensorless metering: position comes from geometry.

**LEGO translation.** Detent: Technic Beam 3 **32523** pivoted on Technic Pin **3673**, carrying a Technic Bush **3713** "roller", sprung by Shock Absorber **76138**, riding on the gaps of a Technic Gear 4 Knob **32072** or on the pocket plate's cell webs.

**Evidence.** Brown 63–67, 235: OPENED-FIG.

**Prompt fragment.**
> Add a spring detent (a pivoted beam with a roller, pressed by a shock-absorber spring) that drops into a notch for every pocket. The motor turns approximately one pocket pitch, and the detent pulls the wheel exactly onto the pocket and snaps it home. The snap also jolts the articles above the pocket, breaking a forming arch.

---

## 4. Failure list (mechanism level, from the opened sources)

| # | Failure | Mechanism (surfaces, load, geometry) | Field cure | Source |
|---|---|---|---|---|
| F1 | Arch or dome over a small outlet | Articles reach the orifice together and form a bridge. Probability rises steeply as D/d falls: p = 0.5 at D/d 4.7 (spheres) to 7.2 (cubes). | Meter from an open bed (plate, disc, blade), not a hole. If a hole, D/d well above the shape's (D/d)₅₀. | Hafez 2021 (OPENED-TEXT) |
| F2 | Cubes stack into columns | Face-to-face contacts resist torque, align with walls, pack to 0.83 | Avoid long parallel walls near the throat. Disturb by rotation. | Hafez 2021 |
| F3 | Non-spheres clog "historically" | Unstable bridges collapse, local solidity creeps up, then a stable bridge | Periodic active disturbance (Jones's blade, D8). A timeout is not enough. | Hafez 2021 |
| F4 | Cylinders and cones lodge in hopper | Elongated pieces span the hopper | "must be stirred up continually or agitated", or "spread out on a large inclined plane" | Jones p. 485 |
| F5 | Jam at a guideway mouth | Several articles try to enter a single-file lane at once | Counter-acting irregular wheel at the mouth that pushes some back | Jones Fig. 7 |
| F6 | Articles circulate on a disc and never enter | Centrifugal and friction equilibrium near the centre | Arched inclined fence, deflecting outward | Jones Fig. 7 |
| F7 | Column will not start rolling | Line contacts between long rolling pieces, plus a chip or grain in front | Point or line contact with walls, enough incline, smooth walls (countersunk rivets) | Jones p. 504, Fig. 6 |
| F8 | Two small pieces in one big cell | Cell volume allows extra articles | Cell ≈ one article (cumulative drop) | Davidson p. 123 |
| F9 | Article dislodged by the cut-off, or extra kept | Shallow cell, cut-off brushes the article out | Deep edge cell oriented on the least-variable dimension; spring cut-off on the open side | Davidson p. 123–124 |
| F10 | Cells do not fill | Short dwell under the bed; no shaking | Intermittent (start-stop) motion; corrugated, sloped box floor; longer path under the bed | Davidson p. 124–125 |
| F11 | Filled compartment empties early | Cell opens before the drop point | Guard skirt U around the valve until nearly inverted | Jones Fig. 2 Q |
| F12 | Back-drive of the index wheel | Hopper weight torque on the pocket wheel between strokes | Check pawl, Geneva lock, or worm | Hiscox 1012; Brown 212, 68, 71 |
| F13 | Hold-back finger stabs an article | Finger enters at a fixed point; the article's length varies | Pawl that **bears on top of** the following article | Jones Fig. 9 |
| F14 | Oversize article wedges in a gauge or stop | Gauge too small; push-down spring overcome | Spring-loaded push with a "retry on next stroke" before a machine stop | Jones Fig. 8 (gage N, plunger R) |
| F15 | Wrong cell for the batch | Article size varies by lot | Change plate, then calibrate before use | Davidson p. 132 |
| F16 | Vacuum pick-up takes two | Suction passes through porous or adjacent pieces | Avoid suction for porous or stacked payloads | Jones p. 482 |
| F17 | Constant-pitch screw draws only from its first 1–2 pitches | Stagnant zone over the rest; high shear torque there | Variable pitch (D/2 → D) or tapered flight | Ola et al. 2011 |
| F18 | Spiral clamps or drops two | Pitch opening ≠ article thickness | Spiral change part matched to the article | Wittenborg manual |
| F19 | Bridging over the gumball wheel pockets | Bulk weight forms an arch over the pocket ring | Hub agitator or agitator spring on the wheel | [snippet] US 2,990,975; US 6,536,623 |
| F20 | Second ball rides into the drop | Ball on top of a filled pocket | Brush or spring brushes at the wheel periphery | [snippet] CA 2090746; US 5,191,998 |

Jones's meta-rule (p. 471, OPENED-TEXT): "When experimenting with a model, if it is found that it works properly without a slip or failure under every test, it may be considered satisfactory, but when it fails to function just once, the trouble must either be overcome or a different scheme tried ... Take nothing for granted, until it has been proved."

The same chapter says (p. 478, counting disc): "A slight change in the angle of the guard plates, chutes, and the speed of the rotating disk make a great difference in the operation". This is the Game-of-Life point from BREEDER.md, stated in 1930.

---

## 5. Cross-cutting prompt fragments (for zero-order and crossover)

1. **Throat rule.** Size every opening that bulk material must pass by the WORST payload shape. Clogging reaches p = 0.5 at D/d = 4.7 for spheres but 7.2 for cubes (Hafez 2021). Where a smaller opening is unavoidable, put a moving element (wheel, blade, disc) under the whole bed instead of a hole.
2. **Lock between commands.** The metering element must be mechanically locked between commands (Geneva locking arc, check pawl, detent or worm), so the hopper's weight cannot move it and a motor overshoot cannot add a half-pocket.
3. **One change part.** Express universality as a single swappable cell plate or insert, sized to each payload's least-variable dimension in a forced orientation, as seed-planter makers did with "several plates".
4. **Disturb where the arch forms.** Agitation goes at the mouth or the pocket ring and moves *against* the flow: Jones's pushback wheel, the gumball-wheel hub agitator, the snap of a detent.

---

## 6. Source table

| ID | Source | Route | Opened? | Used for |
|---|---|---|---|---|
| S1 | H. T. Brown, *507 Mechanical Movements*, scan IA `fivehundredseven01brow` (LOC item 35033244) | https://tile.loc.gov/storage-services/public/gdcmassbookdig/fivehundredseven01brow/fivehundredseven01brow.pdf ; OCR via https://archive.org/stream/Mechanical_Movements_507/Mechanical_Movements_507_djvu.txt | **OPENED-FIG**: pp. 18, 20, 22, 52 (Commons), 54, 60; others rendered | D2, D3, D7, D12 |
| S2 | G. D. Hiscox, *Mechanical Movements, Powers and Devices*, 1907 (IA `mechanicalmoveme01hisc`, LOC 38020721) | https://tile.loc.gov/storage-services/public/gdcmassbookdig/mechanicalmoveme01hisc/mechanicalmoveme01hisc.pdf ; 1905 OCR https://archive.org/stream/mechanicalmoveme00hiscuoft | **OPENED-FIG**: pp. 52, 254, 256, 264 | D2, D7, D12 |
| S3 | F. D. Jones, *Ingenious Mechanisms for Designers and Inventors* Vol. I, Industrial Press 1930 (IA `ingeniousmechani0000fran`) | https://archive.org/stream/ingeniousmechani0000fran/ingeniousmechani0000fran_djvu.txt | **OPENED-TEXT** Ch. XVI–XIX; figures NOT opened (IA image hosts blocked) | D1, D3, D5, D6, D8, D10, failure list |
| S4 | J. B. Davidson & L. W. Chase, *Farm Machinery and Farm Motors*, 1908 (LOC 08005844) | https://tile.loc.gov/storage-services/public/gdcmassbookdig/farmmachineryfar00davi/farmmachineryfar00davi.pdf | **OPENED-FIG** Figs. 78, 90, 91; text pp. 107–132 | D4, D11 |
| S5 | Barber, *Engineer's Sketch-Book of Mechanical Movements*, 1902 (LOC 03007840) | tile.loc.gov PDF + text | text grepped; no card | — |
| S6 | Hafez, Liu, Finkbeiner, Alouhali, Moellendick, Santamarina, "The effect of particle shape on discharge and clogging", Sci. Rep. 11:3309 (2021) | https://pmc.ncbi.nlm.nih.gov/articles/PMC7870973/ | OPENED-TEXT (figures blocked) | B1–B4, F1–F3 |
| S7 | Kobyłka et al., "Converging orifice used to control the discharge rate of spherical particles from a flat floor silo" (Sci. Rep.) | https://pmc.ncbi.nlm.nih.gov/articles/PMC9837167/ | OPENED-TEXT | B5–B7 |
| S8 | Ola, Fuerll, Gaceu, "Experimental Educational Stand ... Screw Feeders", ACEE Int. J. Transp. Urban Dev. 1(2), 2011 | https://archive.org/stream/indexing_theides_246/246_djvu.txt | OPENED-TEXT | B10, F17 |
| S9 | Wittenborg SM 1200 Bedienungsanleitung + SM1235 Ersatzteilliste | https://archive.org/stream/manual_sm1235/combined_ocr_djvu.txt | OPENED-TEXT (figures not reachable) | D9 |
| S10 | Polyvend 491 manual | https://archive.org/stream/Polyvend491SC8/Polyvend491SC8_djvu.txt | OPENED-TEXT (parts list) | D9 |
| S11 | US 1,327,058, C. N. Ogden, "Vending-Machine", 6 Jan 1920 | Commons `File:Vending-Machine. - DPLA - 54d7ec1d1035283e8f601de651902627 (page 2).jpg` (960 px) | OPENED (spec text with numerals); drawing sheet p. 1 → 429 | D10 |
| S12 | US 6,536,623; CA 2090746; US 5,191,998; US 5,259,532 / CA 2089706C; US 2,990,975; US 1,038,178 (H. S. Mills 1912, nut vendor with brush on wheel) | WebSearch | **[snippet]** | D10, F19, F20 |
| S13 | Bulk-vendor adjustment guides (candymachines.com; Sam's Club manuals) | WebSearch | **[snippet]** (candymachines.com ENOTFOUND) | D10 |
| S14 | LDraw library 2023 parts | local `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/` | OPENED | all LEGO translations |

### LDraw IDs used (all verified to exist; description = line 1 of the .dat)

| ID | Description | Size (from bbox tool, 1 LDU = 0.4 mm) |
|---|---|---|
| 11213 | Plate 6 x 6 Round with Hole and Snapstud | 48 mm dia |
| 18938 / 18939 | Technic Turntable 60 Tooth Top / Bottom | 61.4 mm OD |
| 3961 | Dish 8 x 8 Inverted with Solid Studs | 64 mm |
| 2723 | Technic Disc 3 x 3 with Axlehole | 24 mm |
| 32439 | Technic Disc 5 x 5 | 36 mm |
| 4185a | Technic Wedge Belt Wheel - Not Reinforced | 24 mm |
| 32072 | Technic Gear 4 Knob | 24 mm |
| 3647 | Technic Gear 8 Tooth | — |
| 3648b | Technic Gear 24 Tooth with Single Axle Hole | 25.9 mm |
| 3649 | Technic Gear 40 Tooth | 41.9 mm |
| 4716 | Technic Worm Gear 2L | 10.2 mm OD, 16 mm long |
| 76019 | Technic Gear 24 Tooth Clutch with DkGray Center | — |
| 6575a | Technic Cam with Narrow Slit and Recessed Axlehole | 15.2 × 23.2 mm; holes at 0, ±8, −4 mm |
| 2853 | Technic Engine Crankshaft | — |
| 2852 | Technic Engine Connecting Rod | — |
| 60483 | Technic Beam 2 Liftarm | axle hole to pin hole 8 mm |
| 32523 | Technic Beam 3 | — |
| 32316 | Technic Beam 5 | — |
| 32524 | Technic Beam 7 | — |
| 32278 | Technic Beam 15 | — |
| 3673 | Technic Pin | — |
| 2780 | Technic Pin with Friction and Slots | — |
| 3705 / 3706 / 4519 | Technic Axle 4 / 6 / 3 | — |
| 3713 | Technic Bush with Two Flanges | — |
| 32235 | Technic Axle Flexible 19 | — |
| 76138 | Technic Shock Absorber 6.5L Stiff (Complete) | — |
| 15108 | Plate 2 x 2 with Peghole, Axlehole, Hinge and Rubberband Slots | — |
| 3743 | Technic Gear Rack 1 x 4 | — |
| 3701 / 3702 / 3895 | Technic Brick 1 x 4 / 1 x 8 / 1 x 12 with Holes | — |
| 3068b / 3069b | Tile 2 x 2 / 1 x 2 with Groove | — |
| 3040b | Slope Brick 45 2 x 1 | — |
| 60481 | Slope Brick 65 2 x 1 x 2 | 25° from vertical |
| 4460b | Slope Brick 75 2 x 1 x 3 with Hollow Stud | 15° from vertical |
| 3941 | Brick 2 x 2 Round without Reinforcement | — |
| 2712 | Technic Rotor 3 Blade | — |
| 32016 | Technic Angle Connector #3 (157.5 degree) | — |
| 22169 | Electric Control+ L Motor | — |
| 54675 | Electric Powered Up Large Angular Motor with Medium Azure Back | — |
| 22127 | Electric Control+ Hub | — |

**Not in this LDraw library:**
- SPIKE Medium Angular Motor **45603** (MISSING), SPIKE Large **45602** (MISSING), Technic L/XL motors **88013 / 88014** (MISSING). FITNESS.md names 45603, so the sand3d forager must map it to a present ID or declare it.
- No Geneva wheel, ratchet pawl, brush or helix part exists.

### Media saved (`breeder/forage2/media/diagrams/`)

- `brown507-scanIA-fivehundredseven01brow_p18_mov50-59_mov54-mangle-star.png`
- `brown507-scanIA-fivehundredseven01brow_p20_mov60-68_star-wheel_tappet_single-tooth.png`
- `brown507-scanIA-fivehundredseven01brow_p22_mov69-76_guard-rim-lock_ratchets.png`
- `brown507-scanIA-fivehundredseven01brow_p54_mov207-215_geneva-stop.png`
- `brown507-scanIA-fivehundredseven01brow_p60_mov234-242_verge_star-detent_double-pawl.png`
- `hiscox1907_p52_fig157-161_tipping-scale.png`
- `hiscox1907_p254_fig997-1002_ratchets.png`
- `hiscox1907_p256_fig1009-1014_pawl-wheel-check-pawl.png`
- `hiscox1907_p264_fig1056-1061_locked-segment-gears.png`
- `davidson1908_p107_fig78_fluted-force-feed.png`
- `davidson1908_p123_fig90-91_seed-plates.png`
- `US1327058_Ogden1920_spec_p2.jpg` (specification page with reference numerals; the drawing sheet was not obtained)

## 7. What remains R0 / for the next forager

- **Jones's figures.** The text is rich, but no drawing was seen. Get them via an allowed IA image host, or a LOC/Hathi copy. D1, D3, D5, D6, D8 and D10 depend on them for ratios.
- **Jenike chart.** No open source was reached; the half-angles are still [snippet].
- **Real bulk-vendor wheel dimensions** (Northwestern, Oak, Beaver, Carousel, Ford): no manual or exploded view was reachable. Only snippets.
- **US 1,327,058 drawing sheet** (Commons page 1): blocked by 429. Retry with a slow schedule.
- **Every LEGO dimension in the cards that is marked ASSUMED** (knob-gear Geneva fallback, worm mesh distance, V-groove depth) needs an arena check.
