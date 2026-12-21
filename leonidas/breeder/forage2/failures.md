# Forage 2 · Track `failures` · People describing how dispensers jam, and how the field fixes them

Forager: LEONIDAS BREEDER, wave 0 (deep forage). Date 2026-12-20.
Track key: `failures`. Media and excerpts: `breeder/forage2/media/failures/` (excerpts only, 0.1 MB; no video could be fetched).

The earlier shallow forage (`forage/granular.md`, `gbc.md`, `videos.md`, `loads.md`) already gave: arch/clog statistics (snippet), "leaks lead to jams" (GBC, snippet), the 76019 clutch gear as a fuse (snippet), and generic jam tests. This file goes one level down: **which surface pair, which load, which ratio** makes each real-world jam, what the people who fix machines for a living do about it, and a test the arena can run to catch it. Where I opened a source I say so. Snippets are leads and are marked `[snippet]`.

---

## 1. What I could and could not reach

**Reached and read (opened):**

| Host / route | What it gave |
|---|---|
| `archive.org/stream/<id>/<file>_djvu.txt` (served from archive.org itself) | Full OCR text of **two vending service manuals**: Dixie-Narco *Entray* glassfront (spiral + can/bottle gate, 2005) and Automatic Products *Snackshop 113* (spiral pitch table, loading rules). Also *Vending Times* Aug/Sep/Oct 1989 and Dec 1970, *Coin Machine Review* 1940-10, a 1930s *General Catalog of Vending and Amusement Machines*. Those trade magazines gave almost nothing at mechanism level (only ad copy such as "clog-proof, jam-proof"). |
| `archive.org/metadata/<id>` and `advancedsearch` (description field) | The **Thingiverse mirror**: maker descriptions of about 250 dispensers, feeders and marble machines. I searched the description text for jam, clog, stuck, double and humid, and read about 60 of them. Builders write their own failure reports, so this was the richest seam of "people describing failures". |
| `huggingface.co` → `us.aws.cdn.hf.co`, **HUPD** (Harvard USPTO patent applications, full text, 2004–2018) | I streamed the year tarballs and filtered by CPC: G07F11 vending, A01K5 feeders, A01C7 seed meters, B65G47/14 singulating, B65G65 bulk discharge, B65D83/04 tablet dispensers, A61J7 pill, G07D1 coin hoppers. Then I read the **background sections**, which are the field's failure lists. Coverage when I stopped the scan (records read, from the scanner logs): 2005 260k, 2008 260k, 2011 240k, 2014 220k, 2016 200k, 2017 200k. Years 2004, 2006, 2007, 2009, 2010, 2012, 2013, 2015 and 2018 were not scanned. Whether each scanned year was finished is unknown, since the scan was killed before its DONE line. The scan produced 1,646 CPC/keyword hits; I ranked them by failure vocabulary in the background section and read the top ~30. The hit JSONs are in the session scratchpad, not in the repo. The failure sentences I used are saved in `media/failures/excerpts/hupd_patent_background_failure_sentences.txt`. **HUPD has no drawings**, so no patent below counts as "read" under the doctrine. Each is marked *text opened, figures NOT opened*. |
| `pmc.ncbi.nlm.nih.gov` article HTML (text) | FED pellet dispenser (PMC5409291), FED3 protocol (PMC10943958), a 24-feeder rodent drug-delivery pellet system (PMC4363129), a maize seed meter with seed-pile stratification (PMC12594764), a cell-roller meter for urea super-granules (PMC13187291), and a hard-candy stickiness review (PMC11214042). |
| WebSearch | Snippets from vendiscuss.net, gumball.com, candymachines.com, agweb/extension planter guides, acsvalves/designnews (rotary valves), kwsmfg (screw feeders), coin sorter manuals, LUGNET/Eurobricks/bricknerd (GBC). All are marked `[snippet]`. |

**Could not reach (record of refusals):**

- **Blocked by proxy (403 / ENOTFOUND):** vendiscuss.net, gumball.com, candymachines.com, ifixit.com, petlibro.com, eathealthy365.com, fab.cba.mit.edu (it hosts a US6964355 PDF), uspto.report, patents.justia.com, groups.google.com, eurobricks.com, bricknerd.com, news.lugnet.com, web.archive.org, datasets-server.huggingface.co, eutils.ncbi.nlm.nih.gov, image-ppubs.uspto.gov, **cdn.ncbi.nlm.nih.gov (so no PMC figure images)**.
- **archive.org downloads:** every `/download/` redirect went to an `ia8xxxx`/`dn7xxxxx` mirror that the proxy refused. I tried 6 items: Thingiverse zips and sqlite comment databases, and manual PDFs. Text came only through `/stream/`. **No archive.org video, image or Thingiverse photo could be fetched.**
- **Wikimedia (commons API and upload.wikimedia.org): HTTP 429** "too many requests" on every try over about 40 minutes. The limit is probably shared with sibling foragers. I knew the Commons filenames `Coinstar_machine_operating.webm` and `Capping_machine_in_action.webm` from `Category:Videos of machines`, but could not fetch them. openverse also returned 429. openbeelden returned "site busy", then 403.
- **YouTube:** blocked, as briefed.

**Consequence, stated plainly:** **I watched no video** (no frames pulled), and **no patent counts as "read"** under the figure rule. Every card below rests on opened *text* (manuals, PMC papers, patent full text, maker write-ups) plus snippets. The diagrams, videos and patent-drawing foragers should look for figures of the patents listed in §4.

---

## 2. The failure physics in one paragraph (synthesis)

Almost every real jam in the sources is one of five things:
1. **Contact geometry at the metering edge.** The article is pinched between a moving edge and a fixed edge: rotor tip against housing lip, pocket against brush-off, helix end against product, step against hopper head.
2. **Head load from the column above** pressing the article into that pinch, or holding a gate pawl shut with friction.
3. **Ratio of pocket to article** off its window. Too big gives doubles or stacked thin articles; too small gives misses or a wedge.
4. **Surface state.** Sticky (humidity, sugar film), worn (oval holes, worn brushes, grooved bowls) or fouled (fragments, dust).
5. **A controller that never reverses.**

The field cures are equally few:
- a **compliant strike-off** (a spring brush-off or spring blade)
- **starving the pocket** (riser or baffle, mesh-hole stratification, a core inside the auger, fill to 3/4)
- **skewed or ramped shear edges** in place of square ones
- a **change part** per product (tumbler, wheel, spiral pitch, pocket insert)
- **reverse-then-retry** in the controller, with a mechanical fuse (clutch gear, spring coupler, a worm that swings back)

---

## 3. SPECIES CARDS

Format: name + principle · payload envelope (ratios to article size d) · drive/load · failure modes + cures · sensorless? · LEGO translation (LDraw IDs verified in `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`, description line quoted) · evidence · prompt fragments.

LDraw IDs used below, all verified to exist, with the file's first-line description:
`76019` Technic Gear 24 Tooth Clutch with DkGray Center · `3648b` Technic Gear 24 Tooth with Single Axle Hole · `3647` Technic Gear 8 Tooth · `10928` Technic Gear 8 Tooth Reinforced · `3649` Technic Gear 40 Tooth · `4716` Technic Worm Gear 2L · `18938`/`18939` Technic Turntable 60 Tooth Top/Bottom · `99009`/`99010` Technic Turntable 28 Tooth Bottom/Top · `32199` Technic Axle Flexible 11 · `32201` Technic Axle Flexible 14 · `14301` Hose Flexible 11.5L · `76138` Technic Shock Absorber 6.5L Stiff (Complete) · `32524` Technic Beam 7 · `32316` Technic Beam 5 · `32523` Technic Beam 3 · `6632` Technic Beam 3 x 0.5 Liftarm · `32449` Technic Beam 4 x 0.5 Liftarm · `32526` Technic Beam 3 x 5 Bent 90 · `2905` Technic Beam 5 x 3 x 0.5 Liftarm Triangle · `3062b` Brick 1 x 1 Round with Hollow Stud · `6143` Brick 2 x 2 Round Reinforced · `3794b` Plate 1 x 2 with Groove with 1 Centre Stud · `3069b` Tile 1 x 2 with Groove · `2431` Tile 1 x 4 with Groove · `3040b` Slope Brick 45 2 x 1 · `3039` Slope Brick 45 2 x 2 · `85984` Slope Brick 31 1 x 2 x 0.667 · `3700` Technic Brick 1 x 2 with Hole · `3701` Technic Brick 1 x 4 with Holes · `3894` Technic Brick 1 x 6 with Holes · `3705` Technic Axle 4 · `3708` Technic Axle 12 · `2780` Technic Pin with Friction and Slots · `3673` Technic Pin · `3713` Technic Bush with Two Flanges · `6575a` Technic Cam with Narrow Slit and Recessed Axlehole · `2853` Technic Engine Crankshaft · `87761` Technic Gear Rack 1 x 7 with Pegholes and Axleholes · `60474` Plate 4 x 4 Round with Hole and Snapstud · `4032a` Plate 2 x 2 Round with Axlehole · `2654a` Dish 2 x 2 with Rim.

Lattice: 1 stud = 8 mm, plate = 3.2 mm, brick = 9.6 mm (standard LEGO dimensions, not from a source opened today; ASSUMED as common knowledge). **Derived warning:** a pocket built on the stud lattice comes in 8 mm steps. A 16 mm ball gets 16 mm (ratio 1.00, jams at +3% oversize) or 24 mm (ratio 1.5, doubles of small articles). Half-stud offsets (jumper `3794b`) give 4 mm steps, so 20 mm (ratio 1.25) is reachable. Ratio 1.10, the field value, needs a liner such as a tile or liftarm of known thickness inside the pocket.

---

### Card F-1 · Brushed pocket wheel (bulk-vending "candy wheel + brush-off plate")

- **Principle.** A horizontal wheel with N through-pockets turns over a fixed base plate with one exit hole. A **spring-loaded brush-off plate** sits over the wheel just upstream of the exit. It sweeps any article that sticks out of the pocket back into the bin, so only what lies *inside* the pocket volume reaches the hole. One pocket pitch = one portion.
- **Payload envelope (ratios).**
  - Pocket diameter ≈ **1.1 d**: an operator wants 1.1 in of clearance per hole for 1 in gumballs, and "none should be larger than 1.1 inch" `[snippet vendiscuss 13021/22780]`.
  - Gumball wheels are **3-hole**, indexed 120° per vend `[snippet]`. US 6,536,623 (filed 2001) is a thermoplastic wheel that gives **two** 1 in balls per 120° `[snippet]`.
  - Candy wheels are adjustable from ~10 to ~20 pieces (M&M/Skittles/peanuts) by a "wing" with eight settings `[snippet candymachines.com]`.
  - The brush plate is **removed** for large items such as peanut M&Ms `[snippet]`.
- **Drive / load.** Coin-mech handle torque, human-driven (no number found). Operators report that heavy product (1 in gumballs) plus an overtightened top lock stops the coin-mech arm `[snippet vendiscuss]`.
- **Failure modes → field cures:**
  1. **Ball too big for pocket**: it never seats, so zero, or wedges at the lip → jam. Cure: wheel matched to the ball; adjustable wheel opened `[snippet gumball.com]`.
  2. **Ball too small / wheel set too wide**: "two gumballs fit in a slot … getting stuck thus jamming the machine and breaking the teeth" `[snippet vendiscuss 13021]`. The second ball sits half in the pocket and is pinched between pocket wall and brush-off.
  3. **Wheel axial or radial play**: the wheel "slip[s] off the coin mechanism gear, or let[s] a second ball slip under the spring … sometimes two come out and sometimes none". Field fix: the maker **swapped single-spring brush-offs for two-spring versions** `[snippet vendiscuss 33348]`.
  4. **Timing**: "one of the 3 holes should be positioned directly over the chute … even slightly off … failed vend" `[snippet vendiscuss]`.
  5. **Bouncy balls (27 mm, tacky)**: column weight pushes several through, or binds. Cure: **remove the riser**, keep the baffle. Misvends remain `[snippet vendiscuss 32808]`.
  6. **Heavy column load and sticky product**: cure by stirring with a spoon, emptying, fresh gum and silica packs `[snippet]`.
  7. Makers report: "candy would get jammed or **cut off in the tumbler**". A route operator remembers "we had to **change out the professional machine's tumblers** based on the types of candy/toys" (**opened**, archive.org metadata thingiverse-2103924). The same maker cut a Jelly Belly tumbler with "some play" and a larger recess "so you will get 3 beans" because oblong beans stick. Lemon Heads: two per vend. Red Hots: two pockets, ½ turn. V2 of another design ships "**three different sized Dispenser Gears for all sizes of Candy** – **Thinner Hopper Plate to prevent jams**" (**opened**, thingiverse-4977643). A servo gumball wheel uses **TPU flexible fins** (**opened**, thingiverse-3448592).
- **Sensorless?** **Yes.** One pocket pitch = one unit, provided pocket volume holds exactly one article and the brush-off removes the rest. It fails open (doubles) when the article is small enough to stack. See F-3 for the geometry.
- **LEGO translation.**
  - Rotor: `18938` turntable top on `18939` bottom (60T outer teeth are the drive).
  - Pocket walls: `3062b` round bricks or `6143` 2×2 round bricks set around holes in a plate layer on `3794b` jumpers (4 mm steps).
  - Base plate with one exit: tiles `2431`/`3069b`, leaving a 2.5-stud gap (20 mm, ratio 1.25 for 16 mm; liner needed for 1.1).
  - Brush-off: a 0.5-thick liftarm `6632` on a pin, **sprung by `32199` flexible axle** bent as a leaf, or by a `76138` stiff shock absorber pushing the liftarm down. Two of them in series = "two-spring brush-off".
  - Drive: SPIKE motor → `3647` 8T → `76019` 24T clutch (slip fuse) → turntable.
  - Lattice: wheel Ø ≈ 7 studs (56 mm). Three 20 mm pockets fit at 120° on a ~2.2-stud pitch radius (ASSUMED layout; check in arena).
- **Evidence.**
  - Opened: thingiverse-2103924, -4977643, -3448592 (archive.org metadata).
  - Snippets: vendiscuss 13021, 22780, 33348, 32808, 20529 (via WebSearch); gumball.com how-to-fix; candymachines.com wheel adjustment; US 6,536,623 abstract (snippet, figures not opened).
- **Prompt fragments.**
  > Build a horizontal pocket wheel over a fixed base plate with one exit hole, and put a **spring-loaded strike-off** (a 0.5-thick liftarm pressed down by a bent flexible axle 32199) over the wheel just before the exit. Make every pocket **1.10–1.25 × the article diameter** and **no deeper than 1.0 × d**, so a second article cannot lie fully inside it. Give the wheel zero axial play: clamp it between bushes, because a wheel that can lift lets a second ball slide under the strike-off. Index exactly one pocket per command and park the empty pocket over the exit, never half over it.

---

### Card F-2 · Compliant double-stripper (spring blade, two-member outlet gate, seed-double projection)

- **Principle.** A conveyor (disc, belt, pocket wheel) carries articles past **one or two biased members**. A singly seated article passes under them. A second, partly seated one is touched first and is knocked back or slid off. A *flexible* member yields instead of shearing, so a mis-seated piece cannot become a jam.
- **Payload envelope.**
  - Coin hoppers must handle "coins having a variety of diameters, thicknesses, and sometimes even shapes (… hexagonal, heptagonal or octagonal)". The documented failure: a hopper set for thick coins lets **two thin coins stack and "mimic the shape of a single thicker coin"** (US 8,668,559, background; *text opened via HUPD, figures NOT opened*).
  - The cure claimed is **"first and second biased coin stripping members … together comprising a double outlet gate with each member being movable independently of the other by each urged coin"** (claim 1).
  - Seed meters: a **"seed-double projection"** on the metering member next to the aperture knocks one seed of a pair off (US 9,693,498, claim 1). Another variant uses **"flexible extensions … to contact at least one seed of a seed-double pair"** on a slide member mountable at several positions (US 9,332,688). Both *text opened via HUPD, figures NOT opened*.
  - Tablet cassettes replace a hard partition plate with a **"double fall-down prevention member made of readily deformable elastic or flexible material … to deal with irregularly shaped or halved tablets"** (HUPD app. 15/548,234, background; text opened).
  - Aquarium feeder: **"a spring-loaded blade decreases the load when a pellet is on the edge"** ("stuck-free"); "if this thing still gets stuck, remove spring of the blade" (**opened**, thingiverse-5096462, 1.5 mm pellets).
  - Field fix on planters: double-eliminator setting is traded against skips. "Less aggressive setting helps with skips, more aggressive helps with doubles", and worn brushes "increase doubles and triples" `[snippet Iowa State r2r; agweb]`.
- **Drive / load.** Not quantified in any source opened.
- **Failure modes → cures.**
  - Stripper too stiff: it shears or crushes → jam.
  - Stripper too soft or worn: it passes doubles.
  - A *single* stripper passes a pair that is aligned with it. A **second, independent** stripper offset along the path catches it (coin hopper claim).
  - Cure for universality: an **adjustable position** of the stripper (US 9,332,688 mounting locations), i.e. a change part.
- **Sensorless?** **Yes.** It works on geometry plus compliance. The count is still one pocket per pitch.
- **LEGO translation.**
  - Two `6632` half-beams on separate `2780` pins, 1 stud apart along the pocket path.
  - Each is preloaded by its own `32199` flexible axle leaf, or one by `76138`.
  - Height set by `3069b` tile stacks under the pivot. Stripper edge height = 1.0 d above the conveyor floor.
  - Change part = the pivot-block height, one plate (3.2 mm) per payload class.
- **Evidence.**
  - Opened: thingiverse-5096462.
  - HUPD text: US 8,668,559 (app 11/814,627), US 9,693,498 (14/574,782), US 9,332,688 (14/170,207), app 15/548,234.
  - Snippets: r2r.ae.iastate.edu, agweb planter prep.
- **Prompt fragments.**
  > After the pocket wheel and before the exit, place **two independent spring-loaded stripper arms in series**, each a half-liftarm pivoting on its own pin and pressed down by its own flexible-axle spring. Set their lower edge at **1.0 × article height** above the pocket floor, so a fully seated article passes and anything riding on top is pushed back. The arms must yield, not shear: their spring force must be below what crushes the article and below the motor's slip torque at the pocket radius. Make the arm height the declared **change part** for flat payloads (lentils, cubes).

---

### Card F-3 · Pocket-multiplicity check (the universal-hopper problem, derived)

- **Principle.** This is a *geometric rule* to apply to any pocket species, not a mechanism. A pocket sized for the largest article holds **more than one** of a smaller or flatter one. This is the coin-hopper "two thin coins mimic one thick coin" failure (US 8,668,559) and the gumball "two in a slot" failure `[snippet]`, generalised to the FITNESS payload suite.
- **Derived numbers** (DERIVED by me from the FITNESS payload table and a cylindrical pocket Ø 17.6 mm = 1.1 × 16 mm, depth 16 mm; R1, not simulated):
  - **P2 small ball 10 mm**: two can't sit side by side (they need 20 mm > 17.6). A second ball nests on top at max offset 7.6 mm, so its top is at **16.5 mm, sticking out only 0.5 mm**. At the low tolerance (9.7 mm) it sits **0.67 mm below the rim**, fully enclosed. **A guaranteed double that no strike-off can remove.**
  - **P4 lentil 14 × 7 mm**: lying flat, two stacked = 14 mm < 16 mm depth. **Two fully enclosed. Double.**
  - **P5 capsule 8 × 20 mm**: it can't lie flat (20 > 17.6). Upright it sticks out 4 mm. **Two fit upright side by side** (16 < 17.6), both protruding, so a strike-off pushes on two at once (shear/jam risk).
  - **P6 cube 12 mm**: one fits (face diagonal 16.97 < 17.6). A second stacked sticks out 8 mm, so the strike-off removes it.
  - **P3 25 mm ball**: does not enter. Zero, or a lip wedge.
- **Consequence.** The universal machine needs **a pocket-depth or pocket-volume change part** (insert or floor riser), or a pocket shaped to the largest *and* deep enough for only one of the smallest. A single pocket cannot pass P1, P2 and P4.
- **Sensorless?** This rule decides whether any pocket species is sensorless for a given payload.
- **LEGO translation.** Pocket-floor riser = stacked plates or tiles (3.2 mm steps) on a `4032a` round plate dropped into the pocket. Depth for P4 must be ≤ 1.5 × 7 = 10.5 mm, i.e. three plates (9.6 mm) of free depth.
- **Evidence.** US 8,668,559 background (HUPD text); vendiscuss `[snippet]`; FITNESS.md payload table; arithmetic above.
- **Prompt fragments.**
  > For every payload class, check that the pocket's **free depth is less than 2 × the article's smallest dimension** and its **width less than 2 × the article's smallest width**. Otherwise two articles fit wholly inside and the machine double-vends whatever the strike-off does. If one pocket cannot meet this for all classes, declare a **pocket-floor insert** (stacked plates on a 2×2 round plate) as the change part, with its height listed per class.

---

### Card F-4 · Stratified-supply cell wheel ("starve the pocket": mesh holes, riser, core-in-auger, shear protector)

- **Principle.** Doubles, crushing and many jams rise with **how many articles press on the metering element at once**. The cure is to put a **fixed perforated or flow-limiting element between the bulk and the meter**, so the pocket sees a thin, mobile layer and not the column's weight.
- **Evidence and numbers.**
  - **Maize meter, seed-pile stratification** (PMC12594764, **opened**):
    - "To prevent excessive seed accumulation near the type holes, which may result in multiple seeds being filled into a single hole … a pipe structure was incorporated … Mesh holes were arranged in the seed-filling zone."
    - **Mesh hole diameter between 1 × and 2 × the average seed length.** Too big or too many → "overfilling and multiple seeding". Too small → "underfilling … miss seeding".
    - Seeds 7.2–14 mm long. Optimum 14 mm hole, 5 holes, 273 rpm. **Qualified rate 89.24%** (the paper's measured value).
  - **Feed auger "core"** (US 9,532,549, *HUPD text*): "limits and regulates the amount of feed that can enter each boot unloader by occupying space within a center portion of the auger", because feed "flow[s] too quickly … causing the feed path to clog and jam".
  - **Bulk gumball "riser" and "baffle"**: remove the riser for tacky 27 mm balls `[snippet vendiscuss 32808]`.
  - **Rotary valves**: a **shear protector** "restricts the inlet size and uses a wiper blade to keep material away from the rotor tips". Reducing inlet flow "improves pocket fill and reduces … product jams in your housing clearances" `[snippet acsvalves, designnews]`.
  - **Screw feeders**: constant pitch fills from the back of the inlet → rat-holing and bridging. Cure: variable pitch. The shroud must extend "at least 2 pitches beyond the inlet" to prevent flooding `[snippet kwsmfg]`.
  - Pet feeders: "fill only to about three-quarters" `[snippet]`.
  - Thingiverse dog feeder: "food actually jamming the feed screw when there's **more than 10-15 lbs** of food in the hopper" (**opened**, thingiverse-3446846).
- **Drive / load.** Head load on the meter is set by the baffle, not by hopper height. That is the point of the species. No N·cm figures found.
- **Failure modes.** Baffle too tight → starvation and misses (the maize paper's lower bound). Baffle holes < 1 d → arch over the holes.
- **Sensorless?** **Yes**, when combined with a pocket meter. The baffle only conditions supply.
- **LEGO translation.**
  - A fixed false floor of `3894` / `3701` technic bricks above the wheel with one or two openings of **1.25–2 d** (20–32 mm for P1; 2.5–4 studs).
  - The openings sit over the pocket track just upstream of the strike-off.
  - Hopper walls rest on the false floor, not on the wheel.
  - A slowly turning `2853` crankshaft or `6575a` cam on the wheel axle wiggles a `32524` beam lying across the opening as a stirrer. This couples the agitator to the drive with no extra motor.
- **Prompt fragments.**
  > Never let the hopper column rest on the metering wheel. Put a **fixed false floor** between the bulk and the wheel, with feed openings **between 1.25 × and 2 × the largest article** placed over the pocket track just before the strike-off, so the pocket sees a one-layer-deep stream. Measure drive torque at half fill and at full fill; the design passes only if full-fill peak torque is within 20% of half-fill (ASSUMED threshold).

---

### Card F-5 · Cell roller sized to the article (cell area ratio and speed window)

- **Principle.** A roller or disc with cells shaped like the article fills by gravity in the hopper and empties at the bottom. Singulation is set by **cell size relative to the article** and by **peripheral speed** (fill time against ejection by vibration).
- **Numbers** (PMC13187291, **opened**; urea super-granules, ellipsoidal, surface area 1,060 mm², 4-cell roller):
  - Cell area chosen at **75–125% of particle area** "to ensure adequate singulation while minimizing the likelihood of multiple pickup".
  - Cell area 530 → 1060 mm² (ratio 0.5 → 1.0): **miss 18% → 4%** (0.28 m/s, 50% fill).
  - Cell area 530 → 1590 mm² (ratio 0.5 → 1.5): **multiple 2% → 18%**.
  - Speed 0.16 → 0.28 → 0.40 m/s at ratio 1.0: **qualified 71% → 89% → 57%**; miss 2% → 12% as speed rises; multiple 9% → 4% → 6%.
  - "Lower vibration at reduced speeds … could promote multiple pickups."
  - Hopper fill level had **no significant effect** on qualified rate.
  - Optimum 1088 mm², 0.24 m/s, 75% fill → 100% cell fill, 89.18% single, 3.01% miss, 4.84% multiple (model prediction).
- **Lesson for us.** Even a well-sized cell wheel without a strike-off sits near **89% single**, far from the G2 requirement of 0.99. **A cell wheel needs a stripper (F-2) to reach 99%.** The speed window also means "slower is safer" is false. Too slow gives doubles.
- **Sensorless?** Partly. One cell = one article only about 89% of the time without stripping.
- **LEGO translation.** Vertical roller = `32524` beams radially pinned to a `3649` 40T gear hub, cells between beams. Cell width 2.5 studs = 20 mm (ratio 1.25 for P1 by diameter, ≈1.56 by area, i.e. above the 1.25 window: **add a liner tile or use a stripper**). Peripheral speed from SPIKE motor through 8T:40T (1:5).
- **Prompt fragments.**
  > Size each cell so its opening area is **0.9–1.1 × the article's projected area** (1.0 × is the measured optimum; 1.5 × gave 18% doubles in the source). Run the cell rim at a **middle speed**, not the slowest: slow rims double-fill, fast rims miss. A cell wheel alone measured about 89% single in the source, so always pair it with a spring stripper before the exit.

---

### Card F-6 · Two-knuckle gate escapement (vending can/bottle gate)

- **Principle.** Two pawls ("knuckles") on one linkage, phased opposite (Dixie-Narco Entray manual, **opened**):
  - Standby: the **front knuckle blocks** the front product, the rear knuckle lies flat.
  - Actuated (solenoid): "the front knuckle is opened … the **rear knuckle is closed to a blocking position, holding the remaining product out of the gate area**, and the kicker is extended to firmly push the front product off the tray".
  - Then everything returns and "the next product slides into the vend position".
  - A spring pusher keeps the column tight; a slick slide keeps friction low.
- **Payload envelope.** Spacers are set so the package fits "snug (not tight)". The column must not let the product "squeeze past the front knuckle". "Some packages are wider at the base than in the center … **lean forward on the front of the gate assembly and create a jam**" (manual).
- **Failure modes → cures (manual troubleshooting tree):**
  - "**Gate sticking** → move product away from gate (**removing the weight**) and use Test Vend to check gate operation … check for **bent pins**."
  - "Gate rattled or solenoid clicked, but gate did not fully actuate → shuttle bad / bent pins / front knuckle pin not connected."
  - "**Dirty/worn tray insert (slide)** → clean / check for flash / replace."
  - Shelf stabilizers stop packages bouncing, which "can lead to a product jam". They are not used on the bottom tray, where they cause jams.
- **Drive / load.** Solenoid energised ~1–1.5 s (OCR garbled: "^-V2 seconds"). The load that defeats it is **column weight on the front pawl** (friction under load), not article geometry.
- **Sensorless?** **Yes.** One stroke = one article, because the rear pawl closes before the front opens. This is exactly the verge/escapement of BREEDER's species list.
- **LEGO translation.**
  - Two `6632` half-liftarm pawls on one `3708` axle 12, offset 1 article pitch along an inclined chute of `2431` tiles. A `6575a` cam on the drive axle phases them 180°.
  - Kicker: a `87761` rack segment, or a `2853` crankshaft throw.
  - Chute tilt: `3040b` slopes.
  - Column pusher: gravity on the chute slope (no spring needed).
  - Pitch between pawls = 1.05–1.1 d (ASSUMED from "snug, not tight").
- **Prompt fragments.**
  > Make the singulator a **two-pawl escapement** on an inclined single-file chute: the rear pawl must close on the second article **before** the front pawl opens, phased by one cam so they can never both be open. Space the pawls **one article pitch** apart and keep the chute just wider than the article, so it cannot lean or rotate into the gate. Test the gate with the chute **full** as well as empty: in the field, gates that work empty stick under column weight.

---

### Card F-7 · Vending helix (spiral) with pitch change parts

- **Principle.** A wire helix turned one revolution pushes the front article off the shelf edge. One turn = one article. The pitch is the pocket.
- **Payload envelope** (AP Snackshop 113 manual, **opened**):
  - Snack spirals in **6/7/10/12/15/18/30/40-item** versions with depth per item **3-3/32", 2-21/32", 1-7/8", 1-9/16", 1-7/32", 1", 1/2", 5/16"**.
  - Candy spirals 6–40 item (2-7/8" … 3/16").
  - "Spiral of one item capacity can be freely interchanged with any other of the same diameter" (= **change part**).
  - "**Product must not be forced into the spiral spaces but should fit freely. If the product is too tight, use a larger pitch spiral.**"
  - "**The width of the product must be greater than the diameter of the snack spiral. If it is smaller, the product may fall through** when it is in the front, ready to vend position" (= free vend).
  - Spacers "within 1/8" of the product but … not tight".
  - Front end of spiral at ~5 o'clock (candy). A **pusher at ~210°** "prevents these products from hanging on the spiral".
  - Dixie-Narco: bar end at 5–6 o'clock, bag helix 7–8 o'clock (left) or 4–5 o'clock (right). "Candy bars that fit tightly in the helix should be vended from a helix with fewer spaces (17 instead of 20)" (Entray manual, **opened**).
- **Failure modes.**
  - Hang-up at the front end of the coil.
  - Wrong pitch.
  - Spiral end position wrong.
  - Bent spiral.
  - Product narrower than the coil → falls through (free vend).
  - Product too tight → jam.

  Field fixes: index the spiral one position, add a spacer or pusher, change the spiral, move the product to a better lane `[snippet vmfsusa, vending-locator]`. An operator thread reports turning spirals and kickers "gave little improvement" `[snippet vendiscuss 14464]`.
- **Sensorless?** **Yes**, one revolution (with a home switch) = one article. The failure is a hang-up (zero now, double later).
- **LEGO translation.** LEGO has no wire helix. Two routes:
  - (a) A helix approximated by `32201` flexible axle 14 wound and held by `3713` bushes (non-standard use, flag to the path guard).
  - (b) Use a `4716` worm as a tiny-pitch screw for ≤ 10 mm articles. The worm's pitch is fixed, so not universal.
  - Probably a **poor LEGO species** (recorded for completeness and for the "wrapped cube" class).
- **Prompt fragments.**
  > If you use a screw or helix, its **pitch is the pocket**: choose pitch ≥ 1.05 × article length (fits freely) and helix diameter **less than** the article's width, so the article rides on the coil and cannot drop through. Stop the helix with its free end at the 5–6 o'clock position, and add a fixed pusher finger near 210° so wrapped articles cannot hang on the coil end.

---

### Card F-8 · Reverse-on-stall control gene (plus mechanical fuse)

This is a gene to graft onto every species, not a mechanism.

- **Principle.** When the meter stalls, back it off and try again. Jams are often a wedged article that a few degrees of reversal releases. A **mechanical fuse** in the drive (clutch, spring coupler, a worm that swings out) keeps one jam from breaking the machine.
- **Evidence (opened).**
  - 24-feeder rodent pellet system (PMC4363129):
    - "During pellet delivery, **if 125 step cycles occur without the delivery of a pellet, the direction bit is flipped**, reversing the direction of rotation … sufficient to release jammed feeders."
    - Field result: **16,988 meals intended, 16,837 delivered (99.1%)**. The most common fault was software, not mechanical.
    - Detector debounce: **4 step cycles** after a count.
  - Auger fish feeder (thingiverse-2959685): "the cycle first starts by running the auger in reverse a few hundred steps to help clear jams before running it forwards". It jammed "2 or 3 times" per full container, each time "cleared itself the next cycle". Tilting the feeder "solved most of the jamming". A stronger motor and 9 V instead of 5 V "help[ed] eliminate jamming".
  - Triple-auger cat feeder (thingiverse-2137251): "moves the auger in the forward direction to deliver food, then back to un-jam, and repeats".
  - Duck feeder (thingiverse-4639548): "runs the motor in alternating direction each time".
  - Pill canister screw (US 8,590,737, *HUPD text*): one-sided feeding "permits the screw to turn more easily in the reverse direction thereby facilitating the unjamming of pills".
  - Compact coin hopper (US 8,408,979, *HUPD text*): jam detection = "if the dispensing signal of the coin does not exist for the predetermined period … the rotatable disk is not rotated because of coin jamming".
  - Coin sorter manuals: reverse the disc gently by hand. An agitator screw "rotate[s] back and forth to release the jam", wait ~15 s `[snippet kleen-ritecorp, manualslib]`.
  - Fuses:
    - Dog feeder screw "mounted to a **spring coupler** … allows the feed screw to flex" (thingiverse-3446846, opened).
    - Marble lifter: "in case the spiral drive gets stuck, the **worm gear is intended to swing back**" (thingiverse-3294111, opened).
    - LEGO 76019 clutch gear slips at 2.5–5 N·cm (from `forage/loads.md`, snippet there).
- **Sensorless?** The reverse gene needs a stall signal. On LEGO motors that is the **motor's own load or speed**, not a ball sensor, so it is compatible with G9 (the exit sensor is not used to stop). **Warning:** reversing a pocket wheel can **back-feed** an article (a free unit on the next forward stroke). Reverse no more than a fraction of a pitch (ASSUMED ≤ 0.3 pitch) and below the brush-off.
- **LEGO translation.** Pybricks `run_until_stalled()` / `motor.stalled()`, reverse N° then retry. `76019` clutch gear or a `4716` worm in a floating mount as fuse.
- **Prompt fragments.**
  > In `control.py`, every dispense is: forward one pitch; if the motor stalls (speed near 0 at duty limit), **reverse 0.2–0.3 pitch, then retry forward**, at most 3 times, then report JAM. The source dispenser that did this delivered 99.1% of 16,988 commands. Put a **24-tooth clutch gear (76019) in the drive train** as a mechanical fuse, and keep normal running torque well below its 2.5 N·cm slip floor so it only slips on a true jam. Never reverse further than the strike-off, or the reversal itself pushes a second article into the pocket.

---

### Card F-9 · Ramped/skewed shear edge (instead of a square blade)

- **Principle.** Where a moving pocket edge passes a fixed edge, a wedged article is cut, crushed or locked. Making either edge **oblique or ramped** turns the pinch into a sliding contact that pushes the article back into the bin.
- **Evidence (HUPD text; figures NOT opened).**
  - Animal food dispenser (app 15/568,985): prior art "dry animal food tends to become crushed by contact with the walls of the apertures". Cure: "a longitudinally extending edge bordering the aperture … is **oblique** with respect to … the casing upper aperture, thereby **relieving a shear force** that would normally act on a piece of the animal food that is wedged".
  - Compact coin hopper (US 8,408,979):
    - Flat disk surface → "**coin bridging**".
    - Right-angle step → "a coin may get stuck between the step and the wall surface of the hopper head, and coin jamming in which the rotatable disk cannot be rotated may occur".
    - With an **inclined step** the coin "slides on the inclined surface and is prevented from getting stuck". The stated object is "dispensing all coins including the **last coin**".
  - Pill canister (US 8,590,737): "avoids any jamming that could occur were excess pills to encounter a flat surface, such as a singulation blade … The sloped surface of the ramp further prevents crushing … gentle agitation". Dust "may clog the canister as well as coat any sensors".
  - Rotary valves: rotor tips "relieved at a **45-deg angle on their trailing edge** to prevent clipping of the pellets"; an inlet plow keeps solids out of the rotor–housing clearance `[snippet designnews]`.
- **Payload envelope.** Matters most for P6 cubes and P7 irregular pieces, which present flat faces to a square edge, and for fragile coated candy.
- **Sensorless?** Neutral. It changes jam rate, not count.
- **LEGO translation.** Fixed-edge lip = `3040b` 45° slope or `85984` 31° slope facing the oncoming pocket. Pocket leading wall = the curved side of `3062b` round bricks (never a square brick corner). Ramp below the strike-off = `3039` slope.
- **Prompt fragments.**
  > Wherever a moving pocket wall passes a fixed wall, make **at least one of the two edges sloped (31–45°)** in the direction that pushes a half-entered article back into the hopper. Never let a square brick corner meet a square edge. Lead the strike-off with a ramp, not a flat blade: in the source, a ramp replaced the blade precisely to stop jams and crushing.

---

### Card F-10 · Anti-bridge agitator coupled to the meter (tickler, stir, posture roller, kicker-impulse)

- **Principle.** An element **driven by the same stroke** as the meter disturbs the arch at the outlet. Examples: an eccentric rod reaching into the funnel throat; a stir on the disc shaft; a high-friction roller that turns a lodged capsule; a lever that "gives an impulse into the ball supply when triggered".
- **Evidence.**
  - Feeder "tickler" (app 15/089,692, *HUPD text*): feed "gets clogged within the feeding chute or funnel". The tickler is "mounted … for **eccentric rotation** with [the] coupler … a second end … positioned within said funnel aperture" (claim 1).
  - Pet food device (US 7,409,923): "a shaft, a dispensing disc, and **a stir for stirring jammed pet food particles**"; prior art food "can jam or crush … due to … restricted areas".
  - Medicine supplying apparatus (US 7,334,700): long capsules **bridge** in the nozzle. A **roller with increased friction** turns as the shutter opens so "the posture of the medicine is changed, and the bridged state is eliminated".
  - Pill feeder (app 14/907,805): "a mixer … in the center of the rotating disk that **counter-rotates** … to prevent jams … between the center of the rotating disk and the outside wall".
  - Tipp-Kick ball dispenser (thingiverse-3666669, **opened**): "a lever, which gives an impulse into the ball supply when triggered to release the next ball, so that the cornered Tipp-Kick balls do not get stuck".
  - Dog feeder (thingiverse-3446846, **opened**):
    - "Food bridging at the neck of the reducer": cured by "a cone … glued to the motor cap".
    - "Flush surface inside the reducer neck to prevent food from jamming".
    - The screw tapered "-5 degree … to decrease the size of the feed screw flights".
    - Second-order observation: "if you run the feed screw for a very short time **not enough vibration is generated by the stepper to cause the food to collapse the bridge**" (the bridge-breaker was motor vibration, which a short dispense stroke lacks).
  - Granular literature (from `forage/granular.md`, snippet there): vibration breaks arches but does not prevent them. An agitator is an **unclogger** at the outlet.
  - Counter-evidence: "flake food was jammed in hopper sometimes and **mixer did not help**" (thingiverse-1942222, opened). Flakes (high area/mass) defeat stirring.
  - Peanut M&Ms "log jam at the top inside of the jar" while plain M&Ms flow (thingiverse-3001071, opened): an arch at the jar mouth for the larger article.
- **Sensorless?** Yes. Passive coupling, no extra actuator.
- **LEGO translation.**
  - `2853` crankshaft or `6575a` cam on the meter axle drives a `32524` beam or a `32199` flexible-axle "tickler" whose tip sits in the throat.
  - Throat walls flush: tiles `2431`, no stud edges facing the flow.
  - Cone over the axle top: `2654a` dish or `60474` round plate stack.
- **Prompt fragments.**
  > Put the agitator **at the outlet, driven by the meter's own axle**: an eccentric (crankshaft or cam) moving a flexible-axle finger whose tip reaches into the hopper throat, so every dispense stroke also disturbs any arch. Cover the meter axle top with a cone (2×2 dish) so articles cannot bridge on a flat hub. Line the throat with tiles so no stud edge faces the flow. Do not rely on motor vibration to collapse bridges: short single-unit strokes do not vibrate enough.

---

### Card F-11 · Pellet disc with leveler arm (FED) · baseline double rate of a simple disc meter

- **Principle.** A rotating disc with holes under a silo. A **"pellet leveler arm"** over the hole (a strike-off) and a well with an IR beam. The motor turns until a pellet sits in the well (closed loop).
- **Numbers** (PMC5409291, **opened**): 20 mg pellets. "**~5% of the time FED dispenses two pellets instead of one.** While pellet jams have not occurred in our hands with enough frequency to count … we cannot rule them out." "The 3D printed rotating disk should fit snugly onto the stepper motor shaft and … rotate with minimum resistance."
- **FED3** (PMC10943958, **opened**): one pellet jam in 47 days (one mouse). "The occurrence of FED3 jams is typically caused by **broken food pellets** obstructing the passage connecting the pellet hopper and the pellet dispenser". Cure: remove the fragments, clean with pipe brushes.
- **Lesson.** A plain disc plus a rigid leveler gives ~5% doubles: about 20× worse than G2 allows. Fragments, not whole articles, cause the jams.
- **Sensorless?** No as built (FED stops on the IR beam). With a fixed stroke it would double ~5%.
- **LEGO translation.** `18938` turntable top with pocket ring and a `6632` leveler. Upgrade per F-2.
- **Prompt fragments.**
  > A disc with holes and a rigid leveler is the field baseline and doubles about 5% of the time: do not stop there. Add a compliant second stripper (F-2), and keep a **fines gap** (≥ 3 mm, ASSUMED) under the disc so chips and dust fall out instead of packing the passage.

---

### Card F-12 · Rotating-cylinder escapement (marble release) · the maker's "reliable" singulator

- **Principle.** A cylinder with one transverse ball-sized bore turns 120° between a 30° feed tube and a vertical drop. In one position the bore faces the feed and fills. Rotated, it faces the drop, while the cylinder's solid wall blocks the feed tube.
- **Evidence** (thingiverse-2814842, **opened**): "Revisit of marble release problem, my previous '**beam engine' style device that was not reliable enough** at delivering a single ball every time. This is a very reliable mechanism allowing **only one 21 mm diameter ball** to drop at a time, it does not fail!" Details: 25 mm conduit (ratio **1.19 d**), "cylinder rotates through 120 degrees", "glued hard against the face so there is no lateral movement, or the gears may lose mesh".
- **Failure modes.** Lateral play loses gear mesh (same lesson as F-1 wheel play). No numbers beyond the maker's claim (R4 anecdote, unquantified).
- **Sensorless?** **Yes.** The bore volume holds exactly one, and the wall blocks the feed during transfer.
- **LEGO translation.**
  - Cylinder = `6143` 2×2 round bricks stacked on a `3705` axle 4, with a gap left in the stack for a 16–20 mm bore. Alternatively a pair of `3649` 40T gears as end discs with `32524` beams forming the bore.
  - Feed tube: `2431` tiles + `3040b` slopes at 30°.
  - 120° stroke by Pybricks angle command.
- **Prompt fragments.**
  > Use a **rotary escapement**: a drum with one through-bore of 1.15–1.2 × d, turning 120° from "facing the feed chute" to "facing the drop". The drum's solid surface must cover the feed chute mouth throughout the transfer, so the second ball is held by the drum wall and never by an edge. Clamp the drum axially; the source machine lost gear mesh when the drum could slide.

---

### Card F-13 · Oscillating slot receiver with spacer/insert change parts (universal pill dispenser)

- **Principle.** A rotating "receiver" sits under a storage compartment and has a **selection slot** at a radius. Turning the receiver **clockwise and counter-clockwise** (oscillating, not one-way) lets exactly one solid dosage form drop into the slot. An **adjustable sweeper** next to the slot helps separate it. The slot is **customised per product: depth by adding or subtracting spacers, width by adding or subtracting thickness inserts**. Alternatively, a slot carrier holds several slots of different sizes, selected by a selector.
- **Evidence.** US 9,770,391 "Slot Adjustment and Jam Clearance for Pharmaceutical Dispenser" (app 15/369,155; *HUPD text opened, figures NOT opened*).
  - Abstract: "the dimensions of the selection slots … can be customized in depth by adding or subtracting spacers, and in width by adding or subtracting thickness inserts".
  - Claim 1 (method): (b) rotate in a first direction; (c) determine the slot has not separated a single form; (d) rotate in a second direction; (e) optionally repeat; (f) detect separation; (g) dispense.
  - Claim 3: "a sweeper … adjustably positioned proximate to the selection slot".
  - Background (the failure list): "pills … can jam inside the dispensing device. If the jam is not resolved properly, the jammed pills can be damaged … by chipping or crushing … the device can be damaged as it continues to operate, applying force against jammed pills … contaminated with residue from damaged pills".
  - Sister application 15/615,865 has the same background.
- **Payload envelope.** It is designed for "a shape that is independently alike or different", i.e. a universal dispenser whose change parts are **spacers (depth) and inserts (width)**. This is exactly FITNESS G10's "one declared change part per class", split into two orthogonal dimensions. No numeric ratios in the text I read.
- **Failure modes → cures.** Jam → oscillate (claim 1). Crushing → don't keep driving one way against a jam. Shape change → re-shim the slot.
- **Sensorless?** The patent's claim uses a detector to decide when to stop oscillating. A **fixed oscillation stroke** (e.g. ±1 slot-width) would be the sensorless variant (R0, not in the source).
- **LEGO translation.**
  - Receiver: `18938`/`18939` turntable with one slot cut by omitting a tile from a ring of `3069b`.
  - Depth spacers: `3069b` tiles (3.2 mm each) under the slot floor.
  - Width inserts: `6632` half-liftarm (4 mm thick, ASSUMED from the 0.5-module thickness) clipped into the slot side.
  - Sweeper: a `32449` half-beam on a pin, position adjustable in pin holes of a `3894` technic brick.
  - Oscillation: Pybricks `run_angle(+a)` / `run_angle(−a)`.
- **Prompt fragments.**
  > Make the metering element a **turntable with one selection slot at a radius**, under the hopper, with a fixed sweeper arm next to the slot. Dispense by **oscillating** the turntable a fixed ± angle around the fill position before carrying the slot to the exit, instead of turning one way. Make the slot's **depth adjustable with stacked tiles under its floor and its width with half-liftarm inserts on its side wall**: these two shims are the declared change parts, listed per payload class.

---

## 4. FAILURE LIST (mechanism-level) → field fix → arena FITNESS test

Columns: **ID · Mechanism** (surfaces, load path, ratio, environment) · **Field fix** (with source) · **FITNESS test** the arena can run · **Sim?** (MuJoCo rigid spheres/convex: **Y** = representable, **P** = proxy only, **N** = cannot).

| ID | Mechanism | Field fix (source) | FITNESS test | Sim? |
|---|---|---|---|---|
| X1 | **Oversize article** cannot seat in the pocket (d_article ≥ pocket). It rides on the rim and wedges between pocket lip and base-plate exit edge or brush-off → zero, then jam. | Pocket 1.1 d `[snippet vendiscuss]`; adjustable or alternate wheel `[snippet]`; tumbler per candy (opened 2103924). | Ball size **+3%, +6%** (16.5 → 17.0 mm) at fixed geometry; record zero-vends and jams separately. | Y |
| X2 | **Second article half-seated**: an undersize article, or a too-wide pocket, takes two; the top one is pinched between pocket wall and strike-off. Load path: drive torque → pocket wall → article → brush-off → its pivot. Teeth break. | Correct wheel setting; **two-spring brush-off** `[snippet vendiscuss 33348, 13021]`. | Ball size **−3%, −6%**; mixed-size hopper (P1 + 10% P2). Log the body pair at peak force (pocket wall vs strike-off). | Y |
| X3 | **Stacked thin articles** inside one pocket mimic one thick one (coin hopper). Depth ≥ 2 × thinnest dimension. | Double outlet gate, two biased stripping members (US 8,668,559 text); pocket insert (change part). | **Pocket multiplicity check** (Card F-3) per payload class, static, before any run; dynamic P4 lentils in the P1 pocket. | Y |
| X4 | **Index error**: the pocket parks slightly off the chute → zero, or half-dropped ball → jam next stroke. | Wheel timing; "empty portion hole must be aligned over base hole" `[snippet candymachines]`; spiral end at 5–6 o'clock (opened manuals). | Index angle error **±3°, ±6°** (motor positioning noise) and **gear backlash 1 tooth**; check no ball rests across the exit edge. | Y |
| X5 | **Axial or radial play** of the wheel: it lifts, a second ball slips under the strike-off, or the drive slips off the gear. | Make everything tight; two-spring brush-off `[snippet]`; glue the drum "hard against the face" (opened 2814842). | Joint **clearance 0.5 mm axial** on the rotor + part jitter; count doubles. | P (clearance via joint range/jitter) |
| X6 | **Head load from the column**: the weight presses articles into the pinch and loads gate pawls with friction ("gate sticking … removing the weight"), so the handle won't turn. Heavy product (1 in gumballs, bouncy balls, >10–15 lb kibble). | Riser or baffle; fill to 3/4; core inside auger; mesh-hole stratification (opened Entray, PMC12594764, US 9,532,549, 3446846). | **Fill level 25/50/100%** and a **2× density payload**; pass if peak drive torque at 100% ≤ 1.2 × at 50% (ASSUMED) and no gate stall. | Y |
| X7 | **Arch or bridge at the hopper neck** above the meter: peanut M&Ms at the jar mouth; kibble at the reducer neck; long capsules in a nozzle. Neck/article ratio too small; irregular or long shapes. | Cone on the hub; flush neck; tickler or stir coupled to the drive; posture roller (opened 3001071, 3446846; HUPD 15/089,692, US 7,334,700). | **Neck sweep 3d–8d**; payloads P5 and P7; record arch persistence over 6 s; agitator on/off A/B. | Y (arches too fragile in soft contact; see granular.md) |
| X8 | **Pinch at the rotor tip / housing lip** (rotary valve; dry food wedged between dispenser edge and casing aperture → crushed or locked). Square edge meets square edge. | Inlet restrictor + wiper; tip relief 45°; oblique edge; ramp not blade (snippets acsvalves/designnews; HUPD 15/568,985; US 8,590,737). | **P6 cubes, P7 irregular** at full fill; log the peak contact force at the closing edge and the torque spike when a pocket closes. | Y (force) / N (crushing) |
| X9 | **Fragments and fines** from broken or crushed articles pack the passage; dust coats the sensor. | Remove broken pellets, brush the passage (opened FED3); dust-tolerant sensor placement `[snippet tablet counters]`; avoid crushing. | Proxy: spawn **2–4 mm debris spheres at 1% of articles**; require them to leave the machine (a fines gap). | P |
| X10 | **Humidity and stickiness**: sugar shells take up water and soften (above ~5% water the glass transition drops and candy turns sticky; opened PMC11214042). Gumballs "sweat" and fuse; bouncy balls are tacky; fish pellets stick with moisture; powder coffee cakes. | Fresh stock, smaller fills, silica gel, store at 40–50% RH, never above 60–65% `[snippets GCCA, vendiscuss]`; keep the dispenser dry (opened 5474699, 1257953). | **Friction μ = 0.8 and 1.0** seeds; **clumps**: 1% of articles spawned as rigid **doublets** (two spheres welded); 0.5% **triplets**. | P (cohesion and soft adhesion: N) |
| X11 | **Shape**: flat or oblong articles (Skittles "flat" jam; Belly Flops "may get stuck"; matte round pills don't slide; polyhedral Tipp-Kick balls corner; hazelnuts). Orientation-dependent fit; high sliding friction. Bowl feeders: "parts sometimes enter the track inverted or sideways, causing a jam-up of multiple parts" (US 10,017,329, HUPD text). | Shape-specific tumbler with play (opened 2103924); ramp agitation; impulse lever (opened 3666669); keep oblong candy out `[snippet jellybelly]`; sensed jam region + air jet returning parts to the bowl (US 10,017,329); per-shape slot shims + oscillation (US 9,770,391). | Full payload suite P4–P7, with **±10% aspect** variation and μ 0.3–0.6. | Y (convex) |
| X12 | **Stall without recovery**: a wedged article stops the rotor and the controller keeps pushing. | Reverse after N steps (125 steps; a few hundred steps; alternate each cycle) (opened PMC4363129, 2959685, 2137251, 4639548); a fuse (clutch, spring coupler, swinging worm). | FITNESS already has 0.5 s stall → 0.3 s reverse ×3. **Add**: count **free units released by the reversal** (back-feed) and **clutch-slip events**. | Y |
| X13 | **Last-article stall**: the final articles rest on a ramp or flat disk with no head pressure behind them ("waiting for another marble to push it out"; "last ball in the queue occasionally getting stuck"; coin hopper object "including the last coin"). | Steeper or smoother ramp; stepped disk with an inclined step (opened 5233552, 4891112; US 8,408,979). | G3 **stranded count** at the end of the empty-the-hopper run (≤ 2); also log the positions of the stranded bodies. | Y |
| X14 | **Free vend / fall-through**: article smaller than the helix diameter or the pocket gap drops through; a drawer gate "gave a handful". | Product width > spiral diameter (opened Snackshop manual); smaller-pocket change part. | Run P2 (10 mm) in the P1 configuration **with the drive idle** for 60 s: any article leaving = free vend. | Y |
| X15 | **Wear**: holes wear oval; brushes and knock-out wheels wear and wobble; a groove wears into the hopper bowl; a wheel tooth breaks. Doubles and jams rise over life. | Replace plates, brushes, knock-out wheels `[snippets agweb, precisionplanting, carwashforum]`; printable replaceable spring (opened 4510653). | Proxy: **pocket +5% oversize** and **strike-off spring stiffness −50%** seeds; no real wear model. | P |
| X16 | **Wrapper and flap catching**: wrapped articles hang on the spiral end; packages wider at the base lean on the gate. | Pusher at 210°; spacers 1/8"; correct helix end (opened manuals). | Proxy: P6 cubes with a **thin fin** (convex box 12 × 12 × 1 mm attached) on 10% of cubes. | P (flexible wrapper: N) |
| X17 | **Speed window**: too slow → multiple fill; too fast → miss and ejection. | Run at the middle speed (opened PMC13187291: 0.16 / 0.28 / 0.40 m/s → 71 / 89 / 57% single). | **Drive speed ×0.5, ×1, ×2** seeds; Pareto over the speed actually needed for throughput. | Y |
| X18 | **Ballistic exit**: articles fling or bounce out of the tray, or bounce back into the chute ("candy flinging caused by … brute force"; stabilizers stop bouncing). | Tilting slide; shelf stabilizer `[snippet medium Halloween build; opened Entray]`. | Restitution **0.6–0.9** seeds (hard candy); count articles that leave the tray or re-enter the chute. | Y |
| X19 | **Sensor double count or miss**: one pellet counted twice; bunched tablets counted as one. | Debounce 4 step cycles (opened PMC4363129); dark-time adjustment `[snippet tablet counters]`. | Two articles passing 1 mm apart; one article rolling back through the beam. | Y |
| X20 | **Structural creep or looseness**: a loose ring causes output jams; broken bits fall into pumps (GBC). Printed parts warp (PLA broke in summer, opened 5156778). | Tight structure; robust parts `[snippet eurobricks]`. | Part jitter ±0.2 mm already in FITNESS; add **±0.5 mm on the strike-off and pocket ring only**. | P |
| X21 | **Long-run compounding**: 100 balls without a jam "is not good enough"; ~250,000 suggested for GBC `[snippet LUGNET]`. | Test at volume. | G1 already uses ≥ 1,500 dispenses (rule of three). Report the expected jams per 1,000 at the measured upper bound. | Y |

### Failures a rigid-body MuJoCo arena CANNOT represent (need R4 bench tests or explicit proxies)

1. **Cohesion and adhesion** from humidity or sugar film (X10). MuJoCo contacts do not pull. Higher μ and welded doublets are only proxies. "Sweating" gumballs fusing into clumps after hours is a *time-dependent* process no run captures.
2. **Fracture and crushing** (X8, X9): pellets breaking into fines, crushed cereal, chipped shells. Rigid bodies never break, so the arena undercounts the jams that fines cause (FED3's main jam cause).
3. **Creep, cold flow and softening**: soft-shell product flattening toward an oval in storage `[snippet]`; hard candy above Tg (PMC11214042). The payload shape drifts over days.
4. **Wear** (X15): oval holes, worn brushes, grooves. Only static proxies are possible.
5. **Compliant bristles and true leaf springs**: a brush-off is many bristles, and a flexible axle is a continuum. MuJoCo needs a hinge+spring proxy, and the bristle "let-through" of a half-seated ball is not faithful.
6. **Flexible wrappers and flaps** (X16).
7. **Dust on sensors** (X19), and **static charge** on light articles such as flakes and powder (none of my sources quantified this).
8. **Arch strength**: soft contacts make arches fragile, so the arena under-reports bridging (shown in `forage/granular.md`: no clogs at D/d ≥ 3, where the literature has ~4.9). Treat every arena "no-arch" result at D/d < 5 as optimistic.
9. **Motor cogging and vibration as a bridge-breaker** (dog feeder: the stepper's vibration collapsed bridges, short strokes did not). The arena's ideal motor gives no vibration, so it is *pessimistic* here. The two errors (8 and 9) do not cancel predictably.
10. **Human-side load paths**: overtightened lid lock pressing the coin mech, glass globe flex. These are outside our motorized machine, but they are a reminder that housing preload changes rotor friction.

---

## 5. Second-order observations (what the first failure causes next)

- **Doubles lead to tooth breakage, which leads to permanent zeros.** In bulk vending a two-in-a-slot jam "break[s] the teeth", and "when there is even one broken tooth, the coin mech can not grab onto the wheel" `[snippet vendiscuss 13021]`. In our machine the analogue is a gear stripped by a jam. So **X2 must be scored by G5 tooth force, not only by G2**, and a clutch fuse (76019) should sit between motor and rotor.
- **Reversal causes free units.** The reverse-retry gene (F-8) that clears X12 can drag a second article into a pocket on the way back (my inference from the brush-off geometry, R0). Test X12 must count free units released after a reverse.
- **Starving the pocket causes misses.** The maize meter's lower bound (hole < l0 gives misses) means F-4 trades X6 against zeros. Score both sides.
- **The agitator works on the arch it reaches.** Flakes defeated a mixer (1942222) and short strokes defeated vibration (3446846). The agitator must reach *the throat*, and its motion must happen *every* stroke.
- **Fines come from the anti-jam fix.** A stronger motor "crush[es] any food pellet that dares to resist" (thingiverse-5517562, opened). That converts jams into fragments (X9), which cause the next jam. Prefer yielding (F-2) to crushing.

---

## 6. Source table

`opened` = I fetched and read the text. `[snippet]` = WebSearch result text only. HUPD = full text from the Harvard USPTO dataset on huggingface.co; **figures not opened** for any patent.

| # | Source | Route | Status | Used in |
|---|---|---|---|---|
| 1 | Dixie-Narco *Entray* glassfront vender manual, DN59xx/33xx, 2005 | archive.org/stream/Entray/Entray_djvu.txt | opened (OCR) | F-6, F-7, X6, X16, X18 |
| 2 | Automatic Products *Snackshop 113* manual | archive.org/stream/manualzilla-id-6019493 | opened (OCR) | F-7, X14, X16 |
| 3 | FED (Feeding Experimentation Device), JoVE article (PMC5409291) | pmc.ncbi.nlm.nih.gov | opened (text; figures blocked) | F-11 |
| 4 | FED3 circadian protocol (PMC10943958) | pmc | opened | F-11, X9 |
| 5 | Open-source 24-feeder drug-delivery pellet system (PMC4363129) | pmc | opened | F-8, X12, X19 |
| 6 | Maize meter, seed-pile stratification (PMC12594764) | pmc | opened | F-4, X6 |
| 7 | Cell-type USG metering, EDEM-RSM (PMC13187291) | pmc | opened | F-5, X17 |
| 8 | Hard candy production and quality review (PMC11214042) | pmc | opened | X10 |
| 9 | Thingiverse mirrors (archive.org metadata descriptions): 2103924, 4977643, 3448592, 5096462, 2959685, 2137251, 4639548, 3446846, 3001071, 3666669, 2814842, 4891112, 5233552, 3294111, 1942222, 5517562, 1257953, 5474699, 5382973, 15800, 4627735, 4033575, 4405908, 4510653, 5156778 | archive.org/metadata, advancedsearch | opened (text only; photos and STL blocked) | F-1, F-2, F-8, F-10, F-12, X-table |
| 10 | US 8,668,559 "Relating to coin dispensing" (app 11/814,627) | HUPD | text opened, figs NOT | F-2, F-3, X3 |
| 11 | US 9,693,498 / US 9,332,688 seed-double eliminators | HUPD | text opened, figs NOT | F-2 |
| 12 | US 8,408,979 compact coin hopper | HUPD | text opened, figs NOT | F-8, F-9, X13 |
| 13 | US 8,590,737 dispensing canister, solid medication | HUPD | text opened, figs NOT | F-8, F-9 |
| 14 | US 9,532,549 limiting feed volume (core in auger) | HUPD | text opened, figs NOT | F-4 |
| 15 | App 15/568,985 animal food dispensing apparatus (oblique edge) | HUPD | text opened | F-9 |
| 16 | App 15/089,692 clog-preventing feeder element (tickler) | HUPD | text opened | F-10 |
| 17 | US 7,409,923 pet food storage and feeder (stir) | HUPD | text opened | F-10 |
| 18 | US 7,334,700 medicine supplying apparatus (posture roller) | HUPD | text opened | F-10 |
| 19 | App 14/907,805 pill feeder (counter-rotating mixer) | HUPD | text opened | F-10 |
| 20 | App 15/548,234 tablet cassette (elastic double-fall prevention) | HUPD | text opened | F-2 |
| 21 | US 8,714,405 tablet staging (air-jet agitation; tablets jam in chute) | HUPD | text opened | X7 |
| 21a | US 9,770,391 slot adjustment and jam clearance (spacers, inserts, oscillation, sweeper); app 15/615,865 | HUPD | text opened, figs NOT | F-13, X11 |
| 21b | US 10,017,329 unjamming system for product (bowl) feeders | HUPD | text opened (abstract + background) | X11 |
| 21c | US 8,800,489 auger-operated deer feeder ("feed compresses at the bottom … bridging") | HUPD | text opened (background) | X6, X7 |
| 22 | vendiscuss threads 13021, 22780, 33348, 32808, 20529, 37621, 14464 | WebSearch | [snippet] | F-1, X1–X5, X10 |
| 23 | gumball.com "how to fix a gumball machine"; candymachines.com wheel adjustment; Sam's Club / vendnet Northwestern manuals | WebSearch | [snippet] | F-1, X4 |
| 24 | US 6,536,623 gumball dispensing wheel improvement | WebSearch | [snippet], figs NOT | F-1 |
| 25 | Iowa State r2r infield quality; agweb planter prep; Precision Planting; UGA extension | WebSearch | [snippet] | F-2, X15 |
| 26 | acsvalves shear protectors; designnews rotary airlock jamming | WebSearch | [snippet] | F-4, F-9, X8 |
| 27 | kwsmfg screw feeder guide; US 5,333,762; US 4,821,782 | WebSearch | [snippet] | F-4 |
| 28 | Klopp coin sorter troubleshooting; Semacon manual; US 5,746,299 coin dejamming | WebSearch | [snippet] | F-8 |
| 29 | Tablet counter dust and bunching (pharmtech, slideshare white paper) | WebSearch | [snippet] | X9, X19 |
| 30 | LUGNET robotics 26144/26145; Eurobricks GBC threads; bricknerd; brickset SPIKE GBC | WebSearch | [snippet] | X20, X21 |
| 31 | GCCA candy storage manual (RH 40–50%, never > 60–65%) | WebSearch | [snippet] | X10 |
| 32 | Jelly Belly bean machine listings ("Belly Flops … may get stuck") | WebSearch | [snippet] | X11 |
| 33 | ME102B Berkeley; Halloween candy machine (medium); Mindstorms candy machine | WebSearch | [snippet] | X11, X18 |
| 34 | Vending Times 1970-12, 1989-08/09/10; Coin Machine Review 1940-10; General Catalog of Vending and Amusement Machines | archive.org/stream | opened; **no mechanism-level failure content** | (negative result) |
| 35 | Wikimedia Commons `Coinstar_machine_operating.webm`, `Capping_machine_in_action.webm` | upload.wikimedia.org | **429, not fetched** | none |

## 7. Lineage hints for the breeder

- Mutation pressure from this track: every species prompt should carry **(a) a compliant strike-off, (b) a starved pocket, (c) sloped shear edges, (d) the reverse-retry + clutch gene, (e) a declared pocket-depth change part**. Those five recur across gumball wheels, coin hoppers, seed meters, pill canisters and pet feeders. Different fields converged on the same cures, which is the strongest evidence available here.
- The strongest *numbers* (opened):
  - 99.1% delivered over 16,988 with reverse-on-stall (PMC4363129)
  - ~5% doubles for a plain pellet disc (FED)
  - 89% single for a sized cell roller without a stripper (USG and maize)

  None reaches G2 (Wilson LB ≥ 0.99). **Every field machine that gets close does it with a stripper plus closed-loop retry.** So G9 (sensorless) is the hard gate, and F-2 + F-3 are what make it possible.
