# Forage 2 · Patents · Singulation of discrete articles

Track key: `patents-singulation`. Forager, LEONIDAS BREEDER swarm. Date 2026-12-20.
Media: `breeder/forage2/media/patents-singulation/US<number>/` (drawing sheets at 90 dpi as `s-NN.png`, the montages I actually read as `m*.png`; 32 MB in total).

## 1. Reach report

**Opened with drawings read: 25 US patents** (page images rendered with `pdftoppm -r 90`, every sheet listed in the table looked at, reference numerals named below). Full text read with `pdftotext` for 23 of them; two (9,401,060 and 10,421,615) are image-only PDFs from the USPTO ppubs host, so for those I read the drawings and the abstract printed on the front page image only.

How the numbers were found:
- WebSearch snippets by function ("finger pickup seed meter", "coin hopper ... knife agitator", "tablet counting rotating disc", "ball feeder escapement", "step feeder", "star wheel ball feeder"), then
- walking **backward** through the "References Cited" block and the background text of each PDF (Hansen gave Keeton and Oehler; Deckler 3,999,690 gave 3,888,387), and
- checking every opened PDF's front page for the other opened numbers (section 3).

Hosts that worked: `patentimages.storage.googleapis.com/pdfs/US<n>.pdf` (21 patents), `image-ppubs.uspto.gov/.../downloadPdf/<n>` (2 patents, image-only), WebSearch.

**Could not reach / did not read:**
- `pmc.ncbi.nlm.nih.gov/articles/PMC8831804/` returned a Google reCAPTCHA page; `www.ncbi.nlm.nih.gov` and `www.ebi.ac.uk` are refused by this session's proxy (403). The one seed-meter test paper I found (long-belt finger-clip corn meter) is therefore **[snippet] only**: "At the top speed of 65 r/min, the qualified index increased from 75.75 to 84.70%, the reseeding index decreased from 13.66 to 8.49%, the miss-seeding index decreased from 10.59 to 6.81%."
- EP PDFs (`EP3501346B1.pdf`, `EP3586586A1.pdf`) on patentimages return an XML error, not a PDF. The previous attempt left four EP drawing sheets in `media/patents-singulation/patfig/`. I looked at them (EP 3,501,346 B1 Figs 1-4: a vertical tube 7/8 of spheres standing on a rotating single-pocket member 19/25; EP 3,586,586 A1 Fig 10B: a many-pocket wheel 103/119 fed by a star agitator 115) but have **no text** for either, so they are not counted and get no card.
- OCR of the 9,401,060 text pages (tesseract on 3200x4125 px pages) ran past the time limit and was abandoned. Its background is unread.
- No patent in this set gives measured singulation, double or skip **rates**. Sauder 7,086,269 gives the test method (section 5), not data. Hurst 4,111,332 gives a full dimension table and a rate (300-600 capsules/min), not error rates.
- Not opened, leads only [snippet]: 3,572,548 and 3,670,671 (finger pickup variants); 7,093,548 (air seed meter, three brushes along the disc); 6,997,341 / 6,561,377 / 4,018,358 (vacuum drum and flat-disc pill counters); 2,509,069 (tablet pockets in axially spaced disks); 5,152,716, 7,497,769, EP 1,544,805, 7,144,319 (Asahi Seiko and other coin hopper agitators); 5,392,955 (rotating-rod ball feeder, "avoids heavy impacts ... chip or magnetize"); 6,877,501 (wheel recess sized to take one ball, rejects oversized and oval); 6,460,530 (tumbler sleeve); 9,352,909 and 9,840,372 (parents of 10,421,615); 9,517,890 (retract-to-load log step feeder).
- Two test downloads (2,011,208 "Adjustable yoke end", 7,040,502 sheet dispenser) and 2,528,341 (a bowling-ball cleaner, not a feeder) were opened and discarded as off-track.

## 2. Patent table

"Figs read" = drawing sheets I looked at. Ratios are in section 4 and on the cards.

| # | Number | Year | Title | Assignee | Opened | Figs read | One-at-a-time principle (one line) | Jam / error it claims to fix |
|---|---|---|---|---|---|---|---|---|
| 1 | US 453,873 | 1891 | Pill enumerator and bottling machine | (Upjohn, inventor) | yes | Figs 1-3 | Horizontal disk C with groups of through-pockets over bed plate B; dam across the disk holds the loose pills back; a pocket drops only over spout E | Hand counting; pills running off the disk (dam) |
| 2 | US 2,647,662 | 1953 | Planter constructed to accommodate various types of hoppers | (Oehler) | yes | Figs 1-11 | Horizontal edge-cell seed plate 81/115 under the hopper, cut-off plate 113 above it, discharge aperture 132 | Swapping between corn and cotton plates (cited by Hansen as the plate-meter baseline) |
| 3 | US 2,930,509 | 1960 | Tablet counting machine | Smith Kline & French | yes | Figs 1-12 | Inclined disc 4, stepped openings 6 (cavities 62/64) sized to take exactly two beveled tablets that cannot interlock; brushes 50/52 sweep the surface; stationary disc 22 closes the bottom until opening 24 | Tablets **interlocking** in the openings; a doubled-thickness disc being bulky |
| 4 | US 3,308,774 | 1967 | Seed planter | Deere | yes | Figs 1-10 | Finger 55 at each opening 52 of the rotating disc is cammed (cam 37) to grip one seed against plate 34 and drops it at discharge opening 39 | (origin of finger pickup; cited by Hansen) |
| 5 | US 3,552,601 | 1971 | Seed selecting mechanism | (Hansen et al.; Deere family) | yes | Figs 1-12 | Spring fingers 50 open in the seed pool (cam 138), close at cam end 146 to trap seed in cells 154/156 against wear plate 52; depressions 148a/148b with ramps 150a-d shake excess seed off before aperture 100 | Plate meters need graded seed: "two small seeds ... by a single opening", too-large seed gives misses |
| 6 | US 3,888,387 | 1975 | Metering apparatus for a seed planter | White Farm Equipment | yes | Figs 1-17 | Positive air pressure in chamber 31 pushes seed into pockets 37 that vent through passage 38; a seated seed seals the vent; flexible gate 46 wipes excess and isolates the release zone | Extra seeds in pockets; "individual metering discs ... sized and shaped according to the type of seed" as change parts |
| 7 | US 3,999,690 | 1976 | Metering apparatus for a seed planter | White Farm Equipment | yes | Figs 1-6 | Same air-pocket disc 30, pockets 37 with relief passages 38, baffle 44 to unpressurized release chamber 43; replaceable wear plates 60, spring 70 keeps disc on seal | Wear of the disc-to-housing seal |
| 8 | US 4,111,332 | 1978 | Article counting device | (Hurst, Pearson) | yes | Figs 1-16 incl. Fig 10 table | Rotating hopper on an inclined platform; undercut three-section slots (41 at 20°, 39 at 60°, 38 at 10° reverse) let gravity seat one tablet at the inner end; a second tablet falls back off the sharply angled section | Jamming at slot entrance; two capsules acquired at once; "darters"; one tablet tripping the count switch twice |
| 9 | US 4,450,979 | 1984 | Seed metering means | White Farm Equipment | yes | Figs 1-12 | Ledge 23 exposes each pocket 25 **progressively** to the seed mass; four pencil brushes 43 knock off extra kernels; arcuate brush 45 retains the kept seed until discharge 46; interchangeable discs 22', 22'', 22''' | More than one kernel picked up per pocket |
| 10 | US 4,470,519 | 1984 | Apparatus for feeding balls | (Cronan) | yes | Figs 1-5 | Rotating container 103 with a wall channel 127 of width W < 2d and depth D >= 1d, outlet ports 133 into curved tubes 141 that release only near the top of rotation | Jamming and burring of small high-tolerance balls; "scissoring" holed discs catch a ball halfway |
| 11 | US 4,589,433 | 1986 | Coin dispensing apparatus | Asahi Seiko | yes | Figs 1-3 (sheets 1-3; sheets 4-6 rendered, not inspected) | Inclined rotary disc 6, central disc 9 sized to the coin, pins 8 form one-coin spaces; delivery knife 10 tangent to the central disc lifts the coin into chute 11; elastomer antidoubling wiper 14; spring agitator 15 | Disc "joggling" makes the knife interfere with pins or coins; coins pushed up by agitation passing with the carried coin |
| 12 | US 5,092,817 | 1992 | Coin dispensing apparatus | Asahi Seiko | yes | Figs 1-2 | Transport and agitating pins ride on a carrier 30 that turns in a plane at an acute angle to the rotary disc 1, so pins protrude most at the bottom pick-up and almost zero at the top delivery | A large agitating pin "can carry one or more coins" and causes miscounts |
| 13 | US 5,170,909 | 1992 | Vacuum seed meter | Deere | yes | Figs 11-23 (sheets 7-12) | Vacuum disc 48 with teardrop cells 144 (flat entry wall 180, steep back wall 178, aperture 138) and fins 146; cells shallow so the seed protrudes, and only one seed can sit over the aperture | Doubling; multiple seed eliminators that must be adjusted meter by meter; low vacuum |
| 14 | US 5,224,659 | 1993 | Apparatus for feeding grinding balls | (assignee not read) | yes | Figs 1-7 | Inclined V-chute 12; upper arm 24 (finger 76) clamps ball n+1 while lower arm 28 (gate 78) releases ball n, then the roles swap: a two-pawl verge | Rotating star feeders: pieces wedge between feeder and chute, cannot be freed by reversing, oversized balls lock it and burn the motor |
| 15 | US 5,377,867 | 1995 | Selector pin seed meter | Deere | yes | Figs 1-3 | Cam 22 drives one spring-returned pin 30 per cell 52 into an elastomer-covered cell (membrane 54) to trap a single seed; brush 56 at the exit | Plate meters need cell size matched to the seed |
| 16 | US 5,624,054 | 1997 | Method and apparatus for feeding balls at a uniform rate | (Burns) | yes | Figs 1-14 | Single-file loading tube 2; shuttle 32 with a one-ball counterbore 33 slides from position A (under tube) to B (over distribution tube 4) | Vibratory feeders: contamination, magnetism, need a frame and power |
| 17 | US 5,749,797 | 1998 | Automatic pitching device | (inventor) | yes | Figs 1-4 | Conical receptacle 44/48 over a 4-recess star wheel 56; bracket 52 and bent arm 60 above it keep clearance between the wheel's balls and the column; one ball per index tooth 64 | "Prevent jamming of the star wheel 56" |
| 18 | US 6,273,010 | 2001 | Singulating brush assembly | Deere | yes | Figs 1-5 | Flat carrier 30 with two bristle sets (stiff 54, soft 56) knocks extra seed off finger spoons 18; two mounting positions select the set | Stiff brush good for small seed and high speed but "under populate with larger seeds and slower" |
| 19 | US 6,581,535 | 2003 | Agricultural seed meter | Kinze | yes | Figs 1-6 (sheets 1-4) | Belt 40 with pockets runs up a slightly inclined loading leg under a seed buffer; oblique cut-off brush 55/56 lifts unseated seed back; retainer brush 60/62 holds seeds on the vertical leg; brush swings to a volume-metering position | One meter for singulated large seed and volume-metered small seed without swapping parts |
| 20 | US 7,086,269 | 2006 | Apparatus and method for testing seed singulation of a seed meter | (Sauder et al.) | yes | Figs 1, 5-11 | Test stand: belt 40 with flights 42 forming cells 50 timed to the meter; sensors 81/82 classify each cell as single, skip or multiple; each error assigned to the finger number | Worn parts, speed and seed shape cause skips and multiples |
| 21 | US 7,162,963 | 2007 | Adjustable singulating brush assembly and method | (Sauder et al.) | yes | Figs 1-9 | Brush 12 moved along path 21 by a geared knob 40/54 relative to the fingers 101, so the strip line can be tuned | Brush effect depends on bristle count, length, stiffness and position |
| 22 | US 8,146,778 | 2012 | Ball feeding device | (Shen) | yes | Figs 1-6 (sheets 1-5; prior-art sheets 6-10 rendered, not inspected) | Six vertical tubes 22 on rotary unit 2; each tube has a claw blocking member 4 (lower arm 41, upper arm 42, pivot 43) driven by fixed guide wall 14; at discharge hole 13 the lower arm opens and the upper arm closes on the next ball | (prior art Figs 9-10 not analysed) |
| 23 | US 8,413,795 | 2013 | Variable phase step feeder | (Petryshen) | yes | Figs 1-3 | Moving stairs 24/26 interleave with fixed stairs; each stair lifts what sits on its tread; crank phase between stair levels adjustable (cams 42/44, slots 46) | In-phase stairs: uneven horsepower, weak singulation |
| 24 | US 9,401,060 | 2016 | Device for dispensing coins | Crane Payment Solutions | yes (image PDF) | Figs 1-4 | Inclined rotary disk 12 in container 15; elastic wiper arm 40/42 above the disk turning with it; ejector at discharge 18-30 | Background not read (OCR failed) |
| 25 | US 10,421,615 | 2019 | Workpiece singulator with adjustable stair depth | USNR | yes (image PDF) | Figs 1A, 1B, 2A, 2B, 3 | Each stair split into inner and outer step members 104-114 that move together (deep tread, large logs) or separately (shallow tread, small logs) | Deep stairs let small pieces travel in groups |

## 3. Genealogy (who cites whom, among the opened patents)

Arrows point from the older patent to the one that cites it. Built by searching each PDF's front page and text for every other number in the set (`grep`), plus the background sections.

```
SEED METERS
 Oehler 2,647,662 (1953, edge-cell plate) ──┐ (named in background)
 Keeton 3,308,774 (1967, finger) ───────────┴─> Hansen 3,552,601 (1971, fingers + double-strip dimples)
                                                  ├─> Schick 5,377,867 (1995, selector pin)
                                                  ├─> Sauder 7,086,269 (2006, singulation test stand)
                                                  └─> Sauder 7,162,963 (2007, adjustable brush)
 Deckler 3,888,387 (1975, air-pocket disc)
   ├─> Deckler 3,999,690 (1976, seal and wear plates)
   │     └─> Deckler 4,450,979 (1984, progressive exposure + pencil brushes)
   │           ├─> Luxon 6,273,010 (2001, two-stiffness brush) ─┬─> Barry 6,581,535 (2003, Kinze belt)
   │           │                                                └─> 7,162,963
   │           ├─> 7,086,269
   │           └─> 7,162,963
   └─> Lundie 5,170,909 (1992, vacuum teardrop cells; also cites 3,999,690 and 4,450,979)
         ├─> Barry 6,581,535 ──> 7,162,963
         ├─> 7,086,269
         └─> 7,162,963

COIN HOPPERS (Asahi Seiko line)
 Breitenstein 3,942,544, Abe 4,437,478 (not opened) ─> Abe 4,589,433 (1986, knife + antidoubling wiper)
                                                         └─> Abe 5,092,817 (1992, tilted-carrier retracting pins; also cites Nissmo 3,818,918, not opened)
 Crane 9,401,060 (2016) cites Abe 5,066,262 (not opened): same family of ideas, no opened link.

PILL COUNTERS
 Upjohn 453,873 (1891)          (no citation links to the others found)
 Hall 2,930,509 (1960)  <- names Hull (1910 patent, number not given)
 Hurst 4,111,332 (1978)  cites 3,302,828, 3,349,881 and others, none opened

STEP FEEDERS
 Petryshen 8,413,795 (2013) ─> Saastamo 10,421,615 (2019)

SPHERE FEEDERS / ESCAPEMENTS (no links found among them: five independent roots)
 Cronan 4,470,519 (1984) · grinding-ball verge 5,224,659 (1993) · Burns shuttle 5,624,054 (1997)
 · star wheel 5,749,797 (1998) · Shen tube claws 8,146,778 (2012)
```

Read as prompts: the seed-meter tree is one long reflective-mutation chain. Each child names the parent's failure (graded seed, then doubles, then eliminators that need adjusting, then brushes whose stiffness is wrong for the seed) and adds one part. The sphere feeders never cite each other, so the field re-invented the escapement, the shuttle and the shielded star wheel separately. That is a niche the breeder can cross.

## 4. Species cards

Lattice used below: 1 stud = 8.0 mm, plate = 3.2 mm, brick = 9.6 mm, Technic hole pitch = 8.0 mm. The mission ball is d = 16 mm (FITNESS P1). Every LDraw ID below was checked in `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`. The first line of each `.dat` file is quoted once, here:

`3649` "Technic Gear 40 Tooth" · `3648b` "Technic Gear 24 Tooth with Single Axle Hole" · `3647` "Technic Gear  8 Tooth" · `4716` "Technic Worm Gear 2L" · `18938` "Technic Turntable 60 Tooth Top" · `18939` "Technic Turntable 60 Tooth Bottom" · `99010` "Technic Turntable 28 Tooth Top" · `6575a` "Technic Cam with Narrow Slit and Recessed Axlehole" · `32063` "Technic Beam  6 x  0.5" · `32065` "Technic Beam  7 x  0.5" · `32449` "Technic Beam  4 x  0.5 Liftarm" · `32523` "Technic Beam  3" · `32316` "Technic Beam  5" · `40490` "Technic Beam  9" · `32278` "Technic Beam 15" · `32140` "Technic Beam  2 x  4 Liftarm Bent 90" · `32526` "Technic Beam  3 x  5 Bent 90" · `6629` "Technic Beam  4 x  6 Liftarm Bent 53.13" · `32348` "Technic Beam  4 x  4 Liftarm Bent 53.13" · `2780` "Technic Pin with Friction and Slots" · `32556` "Technic Pin Long" · `6558` "Technic Pin Long with Friction and Slot" · `4519` "Technic Axle  3" · `3706` "Technic Axle  6" · `3707` "Technic Axle  8" · `87083` "Technic Axle  4 with Stop" · `3713` "Technic Bush with Two Flanges" · `3711` "Technic Chain Link" · `3873` "Technic Chain Tread 2.5 Wide" · `57518` "Technic Chain Tread 5 Wide" · `57519` "Technic Sprocket Wheel  40.4" · `3743` "Technic Gear Rack  1 x  4" · `64781` "Technic Gear Rack  1 x 13 with Pegholes and Axleholes" · `3701` "Technic Brick  1 x  4 with Holes" · `3894` "Technic Brick  1 x  6 with Holes" · `3895` "Technic Brick  1 x 12 with Holes" · `74611` "Plate  8 x  8 Round with Hole and Snapstud" · `11213` "Plate  6 x  6 Round with Hole and Snapstud" · `3960` "Dish  4 x  4 Inverted" · `3961` "Dish  8 x  8 Inverted with Solid Studs" · `44375a` "Dish  6 x  6 Inverted with Hollow Studs" · `15573` "Plate  1 x  2 with Groove with 1 Centre Stud, without Understud" · `3023` "Plate  1 x  2" · `3666` "Plate  1 x  6" · `3460` "Plate  1 x  8" · `3005` "Brick  1 x  1" · `3004` "Brick  1 x  2" · `3009` "Brick  1 x  6" · `3039` "Slope Brick 45  2 x  2" · `6636` "Tile  1 x  6" · `2431` "Tile  1 x  4 with Groove" · `32200` "Technic Axle Flexible 12" · `3836` "Minifig Pushbroom" · `54696` "Electric Spike Prime Medium Motor".

Not in the library: `45603` (the FITNESS motor number). The SPIKE medium motor exists as `54696`. No LEGO part is a real bristle brush (`3836` is a rigid minifig broom), so "brush" below always means a compliant stand-in: `32200` flexible axles or rubber-tipped liftarms (rubber elements ASSUMED).

---

### Card S1 · Inclined undercut-slot disc (pill counter)

- **Principle.** The bottom of a rotating hopper is a thick disc. Its underside is undercut with angled slots. The disc sits on an inclined platform, so gravity rolls one article down each slot to the slot's inner end. The slot is exactly one article thick and one article (plus 15%) wide, so a second article cannot sit in the same plane. The middle slot section is steep (60° from the first section), so a second article that does enter "falls away from the section 41" before the drop-out hole (4,111,332). The hopper wall closes the slot's open side until the slot passes over hole 46.
- **Payload envelope (from 4,111,332 Fig 10, read off the rendered table):** slot width = d_max + 0.15·d (e.g. disc 1-A: 0.218 in for 0.178-0.190 in tablets, 1.15×0.190 = 0.2185); slot depth = article thickness ±0.010 in, in four depth classes from 0.40·d to 0.65·d; inner section 41 length = 2·d + 0.010 in; inner section 41 at 20° to the radius, middle section 39 at 60° (55° plus a 5/32 in "guard cut" for the widest discs), outer section 38 at 10° reverse. **One disc covers a diameter band of about 6-7%** (0.178-0.190 in is 6.7%; 0.191-0.204 in is 6.8%), and 18 discs cover 0.178-0.617 in.
- **Drive and load.** 25-40 rpm for tablets; capsules at 25-60 rpm "feeds capsules at a rate of approximately 300 to 600 per minute" (4,111,332, text). Torque not stated. A spring-biased platform presses the disc against the support "to minimize problems with jamming of tablets ... at the entrance to the slots".
- **Failure modes and cures.** (a) Two articles acquired at once jam the outer slot: the outer section 38 is reversed 10° "to clear jams at the outer locations". (b) "Darter": a late article reaches the sensor mid-drop: the 60° middle angle sets the inward speed, and guard section 47 blocks darters. (c) Slot-entrance jam from a gap between disc and platform: spring bias. (d) Interlocking of shaped tablets (2,930,509): stepped cavity 62/64 that admits a fixed number in a fixed pose.
- **Sensorless?** Yes. One slot, one article, one drop-out position. The switch only counts. The geometry sets the count, but only inside the 6-7% diameter band of that disc.
- **Change parts → universality.** The disc is the change part (Hurst: 18 discs; Upjohn 453,873: "different-sized pockets may be employed by detaching" the disk). This matches the mission rule of one change part per payload class exactly. Spheres 10, 16 and 25 mm need three discs. Lentils (14 × 7 mm) want a slot 1.15×14 = 16.1 mm wide and 7 mm deep (= thickness), the Hurst case exactly. Capsules (8 × 20 mm) want the capsule geometry: the 25°-40°-35° arrangement "provides the rapid feed" and gives a "corkscrew effect".
- **LEGO translation.** Disc: `74611` 8×8 round plate on a `18938`/`18939` turntable (outer diameter of the turntable not measured, ASSUMED to fit under the 8×8). Pocket walls: `3005`/`3004` bricks standing on the disc rim. For P1 (16 mm) the Hurst width 18.4 mm is off-lattice. A half-stud offset with `15573` jumpers gives 2.5 studs = 20 mm = 1.25·d. Pocket height: 1 brick + 1 plate = 12.8 mm = 0.8·d, so the held ball protrudes (as in Lundie, card S4). Incline: the whole meter on `6629` 53.13° bent liftarms is a lattice-legal tilt (36.87° from horizontal). The tilt angle for spheres is ASSUMED; Hurst's Fig 11 platform looks about 40° by eye (R0). Drop-out hole: a 2.5-stud gap in a stationary `3460`/`3666` plate floor under the disc at the 3 o'clock position. Drive: `54696` → `4716` worm → `18938` teeth.
- **Evidence.** 4,111,332 Figs 2, 3, 6, 10, 11, 15, 16 (opened; `media/.../US4111332/ma.png`, `mb.png`, `fig10_rot.png`); 2,930,509 Figs 1-12 (opened); 453,873 Figs 1-3 (opened).
- **Prompt fragments.**
  1. "Build the meter as a disc rotating on an incline whose pockets are undercut slots exactly one article thick and 1.15 article diameters wide, so a second article cannot lie in the same slot plane."
  2. "Give each slot a steep middle section (about 60° to its inner section) so that a second article entering the slot rolls back out before the slot reaches the drop hole."
  3. "The disc is the declared change part: one disc per payload class, each covering at most a 7% size band, as pharmacy counting discs do."
  4. "Close the slots' open sides with the stationary hopper wall and open them only over one drop hole, so the count is set by geometry and the exit sensor only confirms."

### Card S2 · Coin-hopper pin disc with knife, antidoubling wiper and retracting agitator pins

- **Principle.** A disc inclined to the horizontal turns in the bottom of the hopper. Its central stage's diameter is chosen for the article, and pins at its periphery form spaces that each hold exactly one article. At the top of the circle a fixed **delivery knife**, whose point is tangent to the central disc, slides under the carried article and peels it off into the chute (4,589,433). A sheet-elastomer **antidoubling wiper 14** stops a second article pushed up by agitation from riding along. In 5,092,817 the pins sit on a **carrier that turns in a plane at an acute angle to the disc**, so they stick out fully at the bottom pick-up and almost zero at the top delivery. The agitator stirs the pile but cannot carry a second coin to the outlet.
- **Payload envelope.** "a central disc of a diameter depending on a diameter of a coin" and spacing "such as to receive one coin between two sequential transporting pins" (5,092,817). No numeric ratio is given in the text I read. Flat discs (coins, tokens). For spheres: the pin spacing must exceed d and stay below 2d (ASSUMED by the same logic as Cronan's W < 2d, card S6).
- **Drive and load.** Not stated. 4,589,433 adds coil springs, an elastomer retainer and balls 22 between disc and plate to stop the disc **joggling**: axial play is itself a failure.
- **Failure modes and cures.** (a) Disc joggle → the knife hits pins or coins: spring-preloaded bearing balls 22 (4,589,433). (b) An agitated coin rides up with the carried one → antidoubling wiper 14. (c) Large agitating pins carry extra coins → miscount, yet small pins agitate poorly: tilted carrier, so pins retract at the top (5,092,817). (d) Bridging in the bowl: an elastic wiper arm 40/42 above the disk, turning with it (9,401,060 abstract and Figs 1-4).
- **Sensorless?** Partly. One coin per pin space is geometric, and the knife sets the release point. Commercial hoppers still count at the exit, so payout is sensor-terminated. For G9, an open-loop "one pin pitch per command" relies on every space being filled. A skip (empty space) is the residual error, so the open-loop G2 rate depends on fill probability.
- **Change parts → universality.** Central stage diameter and pin spacing; in industry the disc is swapped per coin. One change part (the disc with its pins) per class fits the rule. The knife works for any flat article. For spheres the knife needs a ramp, and Cronan/Burns-style single-file tubes may suit better.
- **LEGO translation.** Disc: `18938` turntable top tilted on `6629` bent liftarms (36.87° from horizontal, a lattice angle). Central stage: `11213` 6×6 round plate. Pins: `32556` long pins in the turntable's holes, with pitch set by hole choice (spacing ASSUMED to give > d and < 2d between pins). Knife: `32063` 6×0.5 thin liftarm with its end tangent to the stage at the top. Antidoubling wiper: `32200` flexible axle bowed across the path (ASSUMED stiffness). Retracting pins: `6575a` cams or a fixed `3743` rack below the disc that pushes the pins up only over the bottom 180° (ASSUMED translation of the tilted carrier).
- **Evidence.** 4,589,433 Figs 1-3 (opened, `US4589433/ma.png`); 5,092,817 Figs 1-2 (opened, `US5092817/m.png`); 9,401,060 Figs 1-4 and abstract (opened, image PDF).
- **Prompt fragments.**
  1. "Use an inclined pin disc: pins at the rim make spaces that hold one article each, and a fixed knife whose tip is tangent to the hub at the top peels each article into the chute."
  2. "Add an elastic antidoubling wiper just before the knife, so an article pushed up by agitation cannot ride along with the carried one."
  3. "Make the agitator pins retract as they rise, by mounting them on a member tilted relative to the disc, so they stir at the bottom and are flush at the outlet."
  4. "Preload the disc axially; any disc wobble lets the knife strike a pin, which is the classic hopper jam."

### Card S3 · Finger pickup with cam-closed fingers and a dimpled strip zone

- **Principle.** A ring of spring-loaded fingers turns against a stationary plate. A cam holds each finger **open** while it passes through the seed pool. At the cam's end (146) the spring snaps the finger shut, trapping what lies under its cell against the plate. Before the discharge aperture the plate has **depressions 148a/148b with ramps 150a-d**: the trapped article is dragged over bumps, "excess seeds over one will be dislodged so that only a single seed is carried beyond the final sloping surface" (3,552,601). The spring then "forcibly ejects" the seed through aperture 100. The finger has two cell sizes, small 154 and large 156, so one finger serves varying seed (Hansen). Later Deere patents add a brush at the strip zone (6,273,010) and make it adjustable along the path (7,162,963). The selector pin (5,377,867) is the same idea with a pin pressing into an elastomer-covered cell.
- **Payload envelope.** "seeds of widely varying sizes" (Hansen objective). No numeric cell/seed ratio is given. Luxon: stiff bristles suit "smaller seeds and higher planting speeds", soft ones larger seeds and slower speeds.
- **Drive and load.** Ground-driven chain or hydraulic motor (Hansen). The cam load is not stated.
- **Failure modes and cures.** (a) Doubles → dimpled strip zone (Hansen), then a brush (Luxon), then brush position adjustment (Sauder 7,162,963). (b) A finger hitting the aperture's trailing edge 100t → cam leading ramp 152 lifts the finger's nose. (c) Plate wear → separate hardened wear plate 52. (d) Brush stiffness mismatch → two-set brush with two mounting positions (6,273,010).
- **Sensorless?** Yes. One finger is one cell is one discharge per pitch, and the strip zone removes extras mechanically. Error rates are measured per finger (7,086,269 assigns every skip or multiple to a finger number).
- **Change parts → universality.** Hansen's two-size cell is a no-change-part answer over a seed-size range. Brush stiffness is the change part (6,273,010: same carrier, flipped). This is the species most aimed at *irregular* payloads (P7 nuts), because the finger traps whatever is under it rather than needing a matched pocket.
- **LEGO translation.** Finger: `32449` 4×0.5 thin liftarm pivoting on a `2780` pin on a `18938` turntable, closed by a rubber band (ASSUMED; LDraw has rubber band holders `41752`/`41753` but I did not verify a band part), opened by a stationary cam track made from `3743` racks or curved `6629` liftarms that the finger's tail rides on. Plate: `74611` with `2431` tiles. Dimples: one-plate (3.2 mm) steps under the tiles, i.e. 0.2·d bumps for a 16 mm ball (ASSUMED height). Strip brush: `32200` flexible axles fanned on a `3894` Technic brick.
- **Evidence.** 3,552,601 Figs 3, 4, 4A, 9-12 (opened, `US3552601/m45.png`); 3,308,774 Figs 1-10 (opened); 6,273,010 Figs 1-5 (opened); 7,162,963 Figs 1-9 (opened); 5,377,867 Figs 1-3 (opened); 7,086,269 Figs 1, 5-11 (opened).
- **Prompt fragments.**
  1. "Each metering station is a spring finger that a stationary cam holds open through the pile and releases at the pile's edge, so it clamps whatever single article lies under it."
  2. "Between pick-up and exit, drag the clamped article over two shallow dimples in the plate: a single article stays clamped, a second one is shaken loose and falls back into the pile."
  3. "Give the finger two cell sizes, a small notch and a large one, so one finger handles small and large articles without a change part."
  4. "Score the meter per finger: log every miss and every double against the finger index, as seed-meter test stands do."

### Card S4 · Shallow cell with progressive exposure and a stripper (air and vacuum disc meters, geometric lessons)

- **Principle.** The air or vacuum holds one seed over a small vent. The **first seed seals the vent**, so the pressure difference that would pull a second one in disappears (3,888,387; 4,450,979: "once a single kernel ... is held against the orifice 65 ... the possibility of a second seed ... being held at that orifice is substantially reduced"). Three purely geometric tricks travel without air: (1) **shallow cells**, "relatively shallow depth such that the seed protrudes beyond the first surface of the seed disk. This acts to prevent doubling" (5,170,909); (2) teardrop cell with a **flat entry wall 180 and a steep back wall 178** that agitates the pile (5,170,909 Figs 17-19); (3) a **ledge 23 that exposes each pocket gradually** to the seed mass, which "substantially tends to lessen the tendency for more than one kernel" (4,450,979). Brushes 43 and flexible gate 46 strip extras. Brush 45 retains the kept seed after the air is cut off until the 7 o'clock release.
- **Payload envelope.** Cell depth < article size, so the article protrudes (5,170,909; no number). Pockets "dimensioned to receive a predetermined one or more number" of seeds (4,450,979 claim). Soybean pockets 25' take two at a time by design.
- **Drive and load.** Low vacuum is the point of 5,170,909 (no number read). 4-8 mph ground speed; seed spacing from 0.6 in to 15 in (5,170,909 text).
- **Failure modes and cures.** Doubling → shallow cells, an aperture placed so "only one seed to be positioned directly over the aperture", progressive exposure and pencil brushes. Eliminators "must be adjusted from meter to meter" → design them out with cell geometry (5,170,909). Seal wear → replaceable wear plates 60 and spring 70 (3,999,690).
- **Sensorless?** Yes for the geometry. The air versions need a blower, which LEGO lacks, so only the geometric lessons transfer.
- **Change parts → universality.** **The disc is the user-installed change part** across this whole lineage: "Individual metering discs having pockets sized and shaped according to the type of seed ... may be readily installed by the user" (3,888,387 abstract); discs 22', 22'', 22''' for soybean and sorghum (4,450,979 Figs 7-12).
- **LEGO translation.** Gravity version: a vertical or steep disc (`18938` on its side) whose cells are shallow notches 0.5-0.8·d deep (ASSUMED from "protrudes"), built from `3023` plates and `15573` jumpers on a `74611` face. Entry ramp: `3039` 45° slope ahead of each cell, with a steep `3005` back wall behind it. Progressive exposure: a stationary `6629` curved liftarm ledge that uncovers the cells gradually as they rise into the pile. Stripper: `32200` flexible axle at the top of the rise.
- **Evidence.** 3,888,387 Figs 2, 6-17 (opened); 3,999,690 Figs 1-6 (opened); 4,450,979 Figs 1-12 (opened, `US4450979/m.png`); 5,170,909 Figs 11-23 (opened, `US5170909/ma.png`, `mb.png`).
- **Prompt fragments.**
  1. "Make the metering cells shallower than the article, so a held article protrudes above the disc face and a second one has nothing to nest in."
  2. "Shape each cell as a teardrop: a flat leading wall for easy entry and a steep trailing wall that stirs the pile as it passes."
  3. "Expose the cells to the pile gradually along a ledge, not all at once; sudden full exposure loads two articles into one cell."
  4. "After the stripper, hold the kept article in its cell with a soft retainer until the release point, so release happens at one fixed angle."

### Card S5 · Pocket belt with an oblique cut-off brush and a retainer leg (Kinze belt meter)

- **Principle.** A belt with pockets runs under a buffer of seed along a **slightly upward-inclined loading leg**. Pockets fill under the pile's weight. At the end of the leg an **oblique cut-off brush** sweeps everything not seated in a pocket back up into the buffer: "The motion of the belt cooperates with the inclination of the bristles 56 to urge" loose seed back, and "no seeds can pass beneath the cut-off brush". The belt then turns down a vertical delivery leg, where a **retainer brush 60/62** holds each seed in its pocket until release point 65 at the bottom sprocket. The buffer never presses on the delivery leg.
- **Payload envelope.** Corn and soybean singulated; wheat and milo by volume when the brush is rotated to the volume-metering position. No pocket/seed ratio is stated.
- **Drive and load.** Belt on three sprockets 42/43/44; ground-speed drive. Torque not stated.
- **Failure modes and cures.** Unseated seeds carried past the singulation point → oblique brush plus belt motion lift them back. Seeds trapped between sidewall and belt → beveled sidewalls 87 funnel inward. Seed falling from the buffer into the discharge → the belt bulges into a dynamic seal against the rear wall.
- **Sensorless?** Yes. One pocket per belt pitch; a belt advance of one pitch per command is open-loop metering.
- **Change parts → universality.** **The brush position is the mode change.** "the same meter to plant" large singulated and small volume-metered seed "without swapping parts". The belt (pocket size) is the change part between seed classes. This is the best match in the set to "at most one change part": one belt per payload class, or one brush setting.
- **LEGO translation.** Belt: `57518` 5-wide tread links on `57519` sprockets, or `3873` tread on `32007` sprocket wheels, with pockets made from `3023`/`3004` on tread links (fixing method ASSUMED). Pocket pitch = tread pitch × n (not measured). Loading leg inclined slightly upward (angle ASSUMED; patent: "inclined slightly upwardly relative to the horizontal"). Cut-off brush: a row of `32200` flexible axles at an oblique angle on a `3894` Technic brick. Retainer: `6636` tiles on a `3895` brick, spaced one plate (3.2 mm) from the pocket mouths on the vertical leg. Drive: `54696` → `3647` 8T → `3649` 40T (5:1).
- **Evidence.** 6,581,535 Figs 1-6 (opened, `US6581535/ma.png`; numerals 33, 40, 42-44, 55, 56, 58, 60, 62, 65, 87).
- **Prompt fragments.**
  1. "Carry the articles on a pocketed chain that first runs slightly uphill under the hopper, so pockets fill under the pile's weight."
  2. "End the loading run with an oblique cut-off sweep that pushes every unseated article back upstream into the pile; only articles seated in pockets pass under it."
  3. "Turn the chain down a vertical leg under a stationary retainer face so each article stays in its pocket until a single release point at the bottom sprocket."
  4. "The pocketed chain is the change part; one chain pitch per command is the open-loop dose."

### Card S6 · Relieve the head: wall channel narrower than 2d (Cronan) and a shielded star wheel

- **Principle.** Jams come from the load of the pile bearing on the metering element. Cronan (4,470,519) feeds from a rotating container whose wall channel 127 is **narrower than two balls** ("width (W) ... is preferably less than twice the diameter of balls 117, so that only one ball fits widthwise") and **at least one ball deep** ("axial depth (D) ... at least be equal to one ball diameter, and is preferably several"). The balls in the channel are "not directly supporting the weight of the load of balls ... outside of the channel", and curved tubes 141 release a ball only near the top of rotation, when the tube is no longer under head. The star wheel (5,749,797) puts bracket 52 and bent arm 60 above a 4-recess star wheel 56 to "prevent jamming of the star wheel 56 by maintaining some clearance between the balls" being indexed and the column above.
- **Payload envelope.** W/d < 2; D/d >= 1 (preferably several); outlet ports "at least large enough to permit passage of one ball". Star wheel: 4 recesses, one per index tooth 64 (counted on Fig 2). Spheres only (balls, ballpoint balls, baseballs).
- **Drive and load.** Container on driven rollers 179 (4,470,519). Star wheel indexed one tooth per cam cycle by member 70 on gear 58 (5,749,797). Torque not stated.
- **Failure modes and cures.** Scissoring between a holed disc and its base "may catch a ball halfway ... and either burr the surface of the ball or jam it" (Cronan background) → no shearing edge; release by gravity at the top of a rotating tube. Head load on the star wheel → shield bracket. Fixed compartment size (5,224,659 background: star feeders "limited to the ball sizes ... because the ball compartments have a specific size") → change part, or switch to a verge (card S7).
- **Sensorless?** Star wheel: yes, one recess per index. Cronan: a continuous stream, not metered per command. The channel and shield lessons are anti-jam add-ons for any species.
- **Change parts → universality.** Star wheel recess = change part per size. The shield is size-independent.
- **LEGO translation.** Shield: a `32065` 7×0.5 liftarm or `3666` plate bridge held about one plate (3.2 mm) above the tops of the balls in the star-wheel recesses (gap ASSUMED; the patent gives no number). Star wheel: four 2.5-stud gaps between `3004` bricks on a `11213` round plate under a `44375a` 6×6 dish used as a funnel (dish inner geometry not measured). Cronan channel for 16 mm balls: W = 3 studs = 24 mm = 1.5·d (< 2d), D >= 2 bricks = 19.2 mm = 1.2·d.
- **Evidence.** 4,470,519 Figs 1-5 (opened, `US4470519/m.png`); 5,749,797 Figs 1-4 (opened, `US5749797/m.png`).
- **Prompt fragments.**
  1. "Never let the hopper's weight rest on the metering element: put a fixed roof over the pocket wheel, about one plate above the pocketed articles, so the pile bears on the roof."
  2. "Feed the meter through a channel narrower than two article widths and at least one article deep, so articles arrive single-file and carry no pile load."
  3. "Avoid any shearing edge between a moving hole and a fixed hole; release articles by gravity where nothing closes behind them."

### Card S7 · Two-pawl verge in a chute or tube (grinding-ball feeder, tube claws)

- **Principle.** Two blocking members one article-pitch apart act in alternation. In 5,224,659 the inclined V-chute 12 carries a single file of balls. Lower arm 28 (gate 78) holds ball 34; upper arm 24 (finger 76) presses down on the next ball 36. Sequence (Figs 3-6): finger clamps 36 → gate drops and 34 rolls out → gate returns → finger lifts and the file advances one ball. In 8,146,778 each vertical tube 22 carries a claw blocking member 4 with a lower arm 41 and an upper arm 42 about a pivot 43. A fixed guide wall 14 with a recessed segment 141 at discharge hole 13 rocks the claw: the lower arm lets the bottom ball fall while the upper arm stops the balls above. Six tubes on a rotary unit (counted, Fig 1).
- **Payload envelope.** Pitch between the two blockers = one article (measured from 5,224,659 Figs 3-6: finger 76 rests on the ball directly behind the one at gate 78; 8,146,778 Fig 3: arms 41 and 42 bracket the bottom and second ball). Chute 12 is V-shaped (Fig 7, surfaces 80/96), so balls self-centre. **Size tolerant**: 5,224,659 names compartment-size dependence as the failure of rotating feeders it replaces, and the arms close on whatever ball is there.
- **Drive and load.** 5,224,659: two pneumatic actuators 22/26 timed by computer controller 90, plus a magnetic sensor confirming passage. 8,146,778: a motor turns the rotary unit and the cam does the timing. No torque given.
- **Failure modes and cures.** Wedging of balls or fragments between feeder and chute that reversing cannot clear → linear gates with no rotor; an access plate 30 to clear a jam. Oversized ball locks a star feeder and burns the motor → gates are size tolerant. A double occurs if both gates open together → strict phase interlock. In LEGO, do this with one cam so it cannot happen (ASSUMED improvement over the patent's two timed actuators).
- **Sensorless?** Yes, if the two blockers are interlocked by one cam: each cam revolution passes exactly one ball, whatever the controller does. 5,224,659 uses timed actuators plus a sensor; 8,146,778's fixed cam wall is the sensorless form.
- **Change parts → universality.** Spheres 10-25 mm: the blocker spacing (one pitch) must change with d, so the pawl bracket is the one change part. A V-chute also tolerates lentils lying flat and short capsules end to end (ASSUMED). Irregular pieces may bridge in a single-file chute.
- **LEGO translation.** Chute: two `3009` 1×6 bricks forming a V with `3039` slopes, inclined on `6629` (36.87°). Gate (lower pawl) and finger (upper pawl): `32140` 2×4 L-liftarms on `3706` axles. Both pawls are driven from one `6575a` cam pair on a single axle, 180° apart, so one is always closed (phase ASSUMED). Pawl spacing = 2 studs (16 mm) centre to centre for P1, matching one ball pitch. Drive: `54696` → `3648b` 24T → cam axle. One cam revolution = one command.
- **Evidence.** 5,224,659 Figs 1-7 (opened, `US5224659/ma.png`, `mb.png`; numerals 12, 14, 24, 28, 32-36, 50-52, 68-70, 76, 78, 80-84, 90); 8,146,778 Figs 1-6 (opened, `US8146778/ma.png`; numerals 1, 2, 4, 13, 14, 22, 41-43, 70, 70a, 141-147).
- **Prompt fragments.**
  1. "Meter from a single-file inclined V-chute with two pawls exactly one article pitch apart: the upper pawl clamps the second article before the lower pawl releases the first."
  2. "Drive both pawls from one cam on one axle, 180° out of phase, so the two can never be open together; one cam revolution is one dispense."
  3. "Prefer pawls to a pocket wheel when sizes vary: pawls close on whatever article is there, so an oversize article stalls a pawl, which can be retried, instead of wedging a rotor."

### Card S8 · Reciprocating shuttle with a one-article counterbore

- **Principle.** A single-file loading tube 2 stands over a shuttle 32. The shuttle contains a counterbore 33 just big enough for one ball, with a small passage 35 below it (Fig 7). Piston 30 slides the shuttle from position A (under the loading tube, where the bore fills) to position B (over distribution tube 4, where it empties). While at B the shuttle's solid top face closes the loading tube, so the second ball cannot follow (5,624,054). A rotating sweeper 14 with pins 55/57 in the canister lines balls up into the single-file feed 15/16.
- **Payload envelope.** Counterbore ≈ one ball. Fig 7 shows the ball seated with its top near the shuttle face (bore depth about 1·d by eye, R0). The ratio is not stated in the text.
- **Drive and load.** Pneumatic, no electrical power ("does not require electrical power" is an object). Stroke A→B drawn as one shuttle width (Fig 14).
- **Failure modes and cures.** Vibratory-feeder problems (contamination, magnetism, frame size) → canister plus shuttle. Shuttle-specific risk: a ball half in the bore shears at the tube edge, the "scissoring" failure Cronan names. Cure (ASSUMED): a bore depth of at least 1·d plus a chamfered tube mouth.
- **Sensorless?** Yes, one stroke = one ball, the purest geometric dose in the set.
- **Change parts → universality.** The shuttle plate (bore size) is the change part. Lentils and cubes fit a shaped bore. Capsules need a slot.
- **LEGO translation.** Shuttle: a 2×4 slider made of `3020`-size plates with a 2.5-stud bore made from `15573` jumpers, riding on `2431` tile rails, driven by `64781` 1×13 rack and `3647` 8T pinion (stroke = 3 studs = 24 mm = 1.5·d; ASSUMED). Loading tube: four `3005` columns at 2.5-stud spacing. Shear guard: `3039` slope chamfer at the tube mouth.
- **Evidence.** 5,624,054 Figs 1-14 (opened, `US5624054/m.png`; numerals 1, 2, 4, 13-16, 30-36, 40-43, 55-57).
- **Prompt fragments.**
  1. "Dose with a sliding shuttle under a single-file tube: the shuttle's pocket holds exactly one article; at the far end of its stroke its solid face closes the tube while the pocket empties."
  2. "Make the pocket at least one article deep and chamfer the tube mouth, so an article is never cut between the moving and fixed edges."
  3. "One rack stroke out and back is one dispense, counted by geometry; the shuttle plate is the change part."

### Card S9 · Step feeder with adjustable tread depth

- **Principle.** Moving stairs interleave with fixed stairs. On each upstroke a moving step lifts what sits on its tread to the next fixed step. **One article per tread** if the tread depth is about one article. Saastamo (10,421,615) splits each stair into inner and outer members 104-114: moving together they make a deep tread for large logs (Fig 1A, one per step), moving separately they make a shallow tread for small ones. Fig 1B shows the failure: small logs **two or three per deep step**. Petryshen (8,413,795) varies the phase between stair levels (crank arms, cams 42/44 in slots 46; Fig 5B at 65° out of phase) because in-phase stairs "may not effectively singulate".
- **Payload envelope.** Tread depth ≈ 1 article diameter (measured from 10,421,615 Fig 1A: one log per stair; Fig 1B: smaller logs crowd the same treads). The riser is the lift per stroke.
- **Drive and load.** Crankshaft 40, chain 36, drive motor 30 (8,413,795). Out-of-phase steps spread the horsepower "over more of the drive cycle", so a smaller motor can be used. No numbers.
- **Failure modes and cures.** Groups of small pieces on deep treads → adjustable tread (inner/outer step members). Uneven power and poor singulation in phase → phase variator.
- **Sensorless?** Partly. Each stroke lifts at most one article per tread if tread ≈ d, but a tread can be empty (skip). It is a reliable singulator and, alone, a weak per-command doser. Best as a lift ahead of a pawl or shuttle.
- **Change parts → universality.** Tread depth is the change part (literally adjustable in 10,421,615). Insensitive to shape: lentils, cubes and nuts ride a tread.
- **LEGO translation.** Steps: `3895` 1×12 Technic bricks sliding vertically between fixed `3894` bricks, with tread depth set by `3023` plates (2 studs = 16 mm = 1·d for P1, ASSUMED). Crank: `2853` "Technic Engine Crankshaft" (verified: first line "0 Technic Engine Crankshaft") or a `3649` 40T gear with an offset `2780` pin. Phase between the two moving stair levels: two cranks on one axle, keyed at 90° (ASSUMED value; the patent shows 0° and 65°).
- **Evidence.** 8,413,795 Figs 1-3 (opened, `US8413795/m.png`); 10,421,615 Figs 1A, 1B, 2A, 2B, 3 and front page (opened, image PDF, `US10421615/ma.png`).
- **Prompt fragments.**
  1. "Lift articles out of the hopper on a stair of moving and fixed steps whose tread depth equals one article, so each stroke can carry at most one article per tread."
  2. "Make the tread depth the change part: a deep tread passes small articles in groups."
  3. "Drive alternate moving steps out of phase to spread the motor load, and hand the top step's single article to a pawl gate for the final count."

## 5. Failure list (harvested from background and description sections) with arena tests

Every test uses the referee log fields in FITNESS.md (body pair at peak force, torque trace, ball positions near the throat).

| # | Failure (mechanism) | Source | Arena test that catches it |
|---|---|---|---|
| F1 | A pocket sized for the large article takes **two small** ones; a pocket sized for the small one **misses** large ones (graded-seed problem) | 3,552,601 background; 4,111,332 (one disc per 6-7% band) | Run S2 with ball size drawn from ±3% (FITNESS) **and** a ±7% stress seed; report doubles and zeros separately per payload class. A unit passing at ±3% and failing at ±7% marks its change part's real band. |
| F2 | Two articles acquired at once **jam the slot entrance** or the outer slot | 4,111,332 | Overfill to ≥150 balls, then log any command where two balls are within 1.2·d of the same pocket mouth while drive torque > 50% stall. |
| F3 | A late article ("**darter**") reaches the exit while the counted one is still passing → miscount or double | 4,111,332 | For each command, record exit-plane crossing times; flag two crossings < (d / exit speed) apart as a double, even if the open-loop count is one. |
| F4 | Article counted twice by one switch (bounce) | 4,111,332 | Phone-loop mock: feed a scripted double-pulse for one ball; G8 must still answer `OK n` once. |
| F5 | Shaped articles **interlock** in an opening | 2,930,509 | P6 cube and P7 irregular classes: detect any pair in contact inside one pocket at release; count as a double even if both exit together. |
| F6 | Agitated article **rides up** with the carried one (needs antidoubling) | 4,589,433 | Log the number of balls above the pocket rim within 1·d of the knife at the release angle. Nonzero in more than 1% of commands = fail. |
| F7 | A large **agitator pin carries extra** articles to the outlet | 5,092,817 | Count balls in contact with any agitator body at the outlet angle; a G9 open-loop run must show 0. |
| F8 | **Disc joggle / axial play** lets the knife strike pins or articles | 4,589,433 | Add ±0.2 mm axial jitter (FITNESS part jitter) to the rotor joint only; peak knife-rotor contact force must stay under the G5 limit. |
| F9 | **Scissoring**: a ball caught half in a moving hole and half under a fixed edge → burr or jam | 4,470,519 | Detect any ball whose centre lies within 0.5·d of a closing edge while the edge's relative speed > 0; flag as a shear event. Any shear event with torque > 50% stall = jam. |
| F10 | Head **load on the meter** jams it; balls at the outlet "supporting the weight of the load" | 4,470,519; 5,749,797 | Fill-height sweep: run S1 at 30%, 60% and 100% fill; peak drive torque must not rise more than 25% between 30% and 100% fill (a shield or channel passes this). |
| F11 | Fragments **wedge between rotor and chute** and cannot be freed by reversing | 5,224,659 | Inject one undersize piece (0.5·d) per 50 commands. The reverse-and-retry controller must clear it within 3 retries, or it is an unrecovered jam. |
| F12 | **Oversize** article locks a fixed-pocket feeder and stalls the motor | 5,224,659 | Inject one +10% ball. The machine must reject or stall safely (no G5 overload); log whether it recovers. |
| F13 | Multiple-seed eliminators **need per-meter adjustment** | 5,170,909 | Robustness axis: re-score the champion with each stripper position jittered ±0.5 mm; worst seed / mean seed must stay ≥ 0.95. |
| F14 | Brush **too stiff** under-fills large articles; too soft passes doubles | 6,273,010; 7,162,963 | For units with compliant strippers, sweep stripper stiffness ×0.5 and ×2 across P2 and P3; report zeros vs doubles as a curve. |
| F15 | **Worn parts and speed** raise skips and multiples | 7,086,269 | Throughput sweep: score exactly-one at 1×, 1.5× and 2× actuation speed; report the speed where the Wilson bound drops below 0.99. |
| F16 | Error not attributable to a part (no per-pocket record) | 7,086,269 (assigns each error to finger number) | Referee change: log the pocket or pawl index with every double and zero. A pocket with a rate 3× the mean is a geometry defect, not noise. |
| F17 | Deep step treads pass small pieces **in groups** | 10,421,615 | P2 (10 mm) on a tread sized for P1: count articles per tread per stroke; anything > 1 per tread at the top step = fail for that class. |
| F18 | **In-phase** moving stairs: uneven power, weak singulation | 8,413,795 | RMS / peak torque ratio over one cycle (G4). Compare phase 0° vs 90° variants of the same unit. |
| F19 | Pocket **fills only if** the pile reaches it (empty pocket = skip, the residual error of every sensorless pocket meter) | 4,450,979; 6,581,535 (pockets fill in the forward part of the loading leg); 5,092,817 | G9 open-loop near-empty run: report the zero rate in the last 20% of the hopper separately. A fill-assist (agitator, uphill loading leg) must keep zeros below the G2 limit until the stranded-count limit of G3. |

## 6. Cross-card ratios at a glance (all sourced; spheres d = 16 mm worked in brackets)

| Ratio | Value | Source | For P1 on the LEGO lattice |
|---|---|---|---|
| Slot width / article diameter | 1.15 (d_max + 0.15·d) | 4,111,332 Fig 10 | 18.4 mm; nearest lattice width 2.5 studs = 20 mm = 1.25 |
| Slot depth / article thickness | 1.0 (±0.010 in) | 4,111,332 Fig 10 | sphere: depth ≈ 0.6-1.0·d so it protrudes (combined with 5,170,909) → 12.8 mm (brick + plate) = 0.8 |
| Diameter band covered by one disc | 6-7% | 4,111,332 Fig 10 | ±0.5 mm on 16 mm = ±3.1% fits one disc |
| Inner slot length / diameter | 2.0 (+0.010 in) | 4,111,332 Fig 10 | 32 mm = 4 studs |
| Channel width / ball diameter | < 2 | 4,470,519 | 24 mm = 3 studs = 1.5 |
| Channel depth / ball diameter | ≥ 1, preferably several | 4,470,519 | ≥ 2 bricks = 19.2 mm = 1.2 |
| Pawl spacing / pitch | 1 article | 5,224,659 Figs 3-6; 8,146,778 Fig 3 (measured off drawings) | 2 studs = 16 mm |
| Pin spacing | one article between two pins | 5,092,817 text | > d and < 2d (ASSUMED bound) |
| Tread depth / article | ≈ 1 | 10,421,615 Figs 1A/1B (measured off drawings) | 2 studs |
| Disc rpm (tablets / capsules) | 25-40 / 25-60 | 4,111,332 | — |
| Rate | 300-600 capsules/min | 4,111,332 | — |

## 7. What I could not see (scouts' note)

- No measured singulation statistics from any opened source. The only rate numbers (finger-clip meter, 65 r/min: qualified 75.75 → 84.70%, reseeding 13.66 → 8.49%, miss 10.59 → 6.81%) are a search **[snippet]** of PMC8831804, which I could not open.
- Backgrounds of 9,401,060 and 10,421,615 (image PDFs; OCR abandoned).
- Torque and force values: none of the 25 patents states drive torque. Every load figure in the cards is absent or ASSUMED.
- The EP figures in `patfig/` (previous attempt) have no text; uncited.
- Forward citations ("cited by") were not walked: Google Patents pages are blocked. Only backward links appear in section 3.

## 8. Suggested memory items (for the main session to decide)

- Learned this session (from the conductor's task text and confirmed by use): `patentimages.storage.googleapis.com/pdfs/US<n>.pdf` serves full PDFs for US grants from 1891 to 2013 here; `image-ppubs.uspto.gov/.../downloadPdf/<n>` gives image-only PDFs at 3200×4125 px (downscale to 25% before reading); EP PDFs on patentimages fail; `pmc.ncbi.nlm.nih.gov` answers with a reCAPTCHA page.
- Learned from the LDraw library: the SPIKE Prime medium motor is `54696`; `45603` is not in the library.
