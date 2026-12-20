# Forage 2 · Track `patents-vending` · bulk vending, gumball, candy and capsule dispensers

Forager: patents-vending. Date: 2026-12-20. Every number below is tagged with where it came from:
- **[text]**: quoted or paraphrased from the patent's own description or claims (pdftotext of the full PDF).
- **[drawing]**: read off a figure I opened, by counting or by pixel measurement on the 90 dpi render.
- **[snippet]**: a search-result snippet only. This is a lead, not a source.
- **[LDraw]**: measured from the LDraw `.dat` geometry (1 LDU = 0.4 mm), with the part's first line quoted.
- **ASSUMED**: my own design choice or estimate, with no source.

Media: `/home/user/in-other-worlds/leonidas/breeder/forage2/media/patents-vending/`
- `raw/`: all 29 full PDFs and their pdftotext `.txt`.
- `png/<number>/`: drawing sheets rendered at 90 dpi.
- `sheets/`: the montages I actually looked at, one per patent group. This includes `US5191998_fig4_measure_grid.png`, the grid I used for the pocket and wheel ratio.
- Total size: 62 MB.

---

## 1. Reach report

**Worked**
- `patentimages.storage.googleapis.com/pdfs/US<n>.pdf` answered for every number I tried, 1910 to 2021: 30 numbers fetched, 29 kept (one was a mis-cite, see below).
- The pdftotext layer is present on most pre-2015 grants. It is OCR, noisy but readable ("?" stands for "fi").
- WebSearch gave the starting numbers. Every later number came from the "References Cited" blocks.

**Image-only PDFs.** These have no text layer, so I read their drawings and the parts of the text I could see on rendered pages.
- **9607465**: front page and abstract read on the page image; drawing sheets 1–2 of 10.
- **10380833**: front-page abstract read; sheets 1–4, 6, 8 and 10 of 24.
- **11089894**: front-page abstract read; sheets 1–18 of 27. The paddle-wheel figure (FIG. 5) was seen, but its function is understood only from the abstract.
- **9980463**: all 3 sheets, plus text columns 1–8 read as page images.
- **5685435**: has only an 859-word text layer. I read the abstract and all 27 sheets as a contact sheet, plus FIG. 8A–8I at full size. The volumetric gate is interpreted from the drawing only.

**Failed: OCR with tesseract on those image PDFs.** It timed out at more than 100 s per page because the pages are 2560×3300 pt. I stopped it. Nothing from these patents' detailed descriptions is claimed below beyond what the page images show.

**Mis-cite caught.** The OCR of 5191998's citation list reads "3,894,465 Eckmayr". US3894465 is a guitar chord finder, so I deleted it. 5664698 cites "3,894,657 7/1975 Eckmayr 221/265", which is the probable real number. I did not open it.

**Not tried, per conductor:** patents.google.com, espacenet, freepatentsonline.

**Not opened (snippet leads only).** Each of these is a lead only:
- Bulk-bin dispensing: 11641954 (bulk dispenser with paddle wheel and screw, "resists blocking"), 6182864, 8870024, 9278788 and 10450152 (agitator and expandable gravity bins), 11051636.
- Capsule and vending: 8712585 (parent of 9607465), 10679455 (Masuki sibling), 8025180 (capsule pick-up rotor).
- Candy and controls: 5356035 (M&M figure dispenser), 3998357 (vending control: stop a stalled motor), 5616075 (jam detected when the dispensing member fails to move far enough), 1584395 (1926 motor-driven gum vendor).
- Mechanisms cited by opened patents: 2855128 Cookson, 1785107 Bartholomew, 3604547 Bolen, 2772811 Schaef, 2843985 Ritzenberg, 3804294 Householder, 5322185 Leight, 4109825 Weitzman.

**The 5259532 citation list** is unreadable in the OCR, so its backward links are missing from the genealogy.

**What I could not see.** No service manual, so there are no real Oak or Northwestern wheel dimensions in mm. Every absolute size for real machines below is a patent text number (inches converted) or a drawing ratio.

---

## 2. Patent table (29 opened, drawings read)

"Figs read" names the sheets I actually looked at.

| # | Number | Year | Title (short) | Assignee | Opened | Figs read | One-at-a-time principle, in one line | Jam or failure it claims to fix |
|---|---|---|---|---|---|---|---|---|
| 1 | US964782 | 1910 | Counting machine | — (A. M. Hull) | yes | sheets 1–2 of 4 (FIG. 1–5) | Perforated disk 21 with sets of holes 22 sized to the article. A swinging brush 46 (arc about 60° [text]) works articles into the holes. A revolving brush 31 set "near enough to throw back all articles lying on the disk but far enough to leave articles in perforations undisturbed" [text]. | Unfilled holes; surplus riding on the disk to the discharge slot 54 |
| 2 | US1662472 | 1928 | Vending machine | — (Pulver) | yes | both sheets (FIG. 1–5) | Stacked-package magazine 17 sits over a wheel 5 with two diametric rectangular notches 15/16. The bottom package rests in a notch, and a half turn carries exactly that one out. Spring roller detent 22/23/24/30 snaps the wheel through the rest of the half turn [text]. | Tampering and part-turns; stack feed of flat packages |
| 3 | US2537317 | 1951 | Vending machine | (Probasco; parent of 2664227) | yes | sheets 1–3 | Pocketed dispenser under a fixed cover with a row of closely wound brushes free at their lower ends [text, as described in 2664227] | Measured quantities of nuts and gum (portion, not count) |
| 4 | US2664227 | 1953 | Vending machine | Oak Manufacturing | yes | sheet 1 (FIG. 1–6) | A few resilient detents 31, radially aligned in the pocket path and hung from arms 32 pivoted on pin 33. Each yields **forward and upward** independently (springs 36) [text]. | Prior detents fixed at their upper ends and spread across the whole dispenser "could not yield upwardly", so they passed only articles of one size [text] |
| 5 | US2880906 | 1959 | Agitating dispenser for encapsulated articles | Oak | yes | sheet 1 of 2 (FIG. 1–3) | A rotating frusto-conical collector 50 (wall 18° from vertical [text]) has elongated channels 66 (back wall 7° [text]). The channels stack capsules end-up over each orifice 36, and the lowermost one is fed out [text]. | Elongated capsules "wedge and jam" in conventional ball vendors [text] |
| 6 | US2990975 | 1961 | Vending machine | The Northwestern Corp. | yes | both sheets (FIG. 1–6) | Three open pockets 40 in wheel 38, each sized to one capsule C [text]. Converging brushes 58 sit over the discharge opening 32. Three skewed wire agitators 44 yield in every direction [text]. | Capsules "bridging" or "arching" over the pockets (FIG. 6, prior art) [text, drawing] |
| 7 | US3018148 | 1962 | Dispenser (gum plus coupon) | Oak | yes | sheet 1 of 2 | Auxiliary coupon stack wheel geared to the coin-handle shaft. This is a second product off one actuation. | Not singulation; operator retrofit |
| 8 | US3028049 | 1962 | Coin operated dispensing means | Samuel Eppy & Co. | yes | sheet 1 of 2 (FIG. 1–3) | Rotating cup 22 with recesses 23/24, "easily replaceable with one having a different number and size of recesses" [text]. Fixed springs 39 brush the excess off. A coiled-wire screw agitator 31 runs on the centre tube. Spring knocker into the chute [text]. | Balls and charms "stuck together in the jar"; jamming at the exit [text] |
| 9 | US3783986 | 1974 | Vending machine with counting | Northwestern | yes | sheet 1 of 3 | A mechanical counter driven by the dispensing wheel teeth. This confirms a vend without a sensor in the product path. | Operator audit (not a jam patent) |
| 10 | US3822004 | 1974 | Bulk merchandise machine with sound | Northwestern | yes | sheets 1–3 of 5 (FIG. 1–8) | Six D-shaped pockets 133 in a toothed wheel 130 [drawing]. A plate or springs over aperture 106 stop loose merchandise [text]. Ten handle increments of 36° = one vend; product drops after 216° of handle [text]. | Mid-cycle abandonment; slug jams before battery use |
| 11 | US4534492 | 1985 | Vending machine (secure cashbox, anti-tamper) | — (Schwarzli; Machine-O-Matic) | yes | all 9 sheets (FIG. 1–14) | Wheel 80 with spokes 92, plus a **change-part stack**: pocket plate 98 (openings 100 with retaining cylinders 101) and aperture-reducer plate 87 (opening 88). A shell 135 with spring-filled notches 140 excludes all but the pocketed item [text]. | "Narrow size range" of prior machines; bridging; an item stuck in a container [text] |
| 12 | US5172605 | 1992 | Electric motor gearbox | Molon Motor & Coil | yes | sheets 1 and 4 of 6 (FIG. 1, 2, 7, 9) | Not singulation. The gearbox is built so the minimotor **stalls before the gears fail** when a spiral jams [text]. | Gearbox failure on product jam leaves the buyer unpaid [text] |
| 13 | US5190133 | 1993 | Bulk vending machine apparatus ("Triple Play") | Northwestern | yes (text skim) | sheets 1–2 of 3 | Three hopper bins, each with its own wheel and coin unit, in one housing [drawing] | Housing and serviceability |
| 14 | US5191998 | 1993 | Brush housing for bulk vendor | — (Schwarzli) | yes | all 4 sheets (FIG. 1–7) | Three containers 12 in wheel 10. Five frustoconical tension-spring brushes 40 are anchored at **both** ends: housing hook 44 and adjusting ring 60 on notched bushing 52. Brush height becomes the change setting. Ramps 13 feed the pockets [text, drawing]. | Brushes anchored at one end deflect, so extras slip through; a fixed height won't pass large articles and over-dispenses small ones [text] |
| 15 | US5259532 | 1993 | Bulk vendor with adjustable dispensing wheel | — (Schwarzli) | yes | all 8 sheets (FIG. 1–11) | Wheel 50 with 6 spokes 52 [drawing]. Adjusting wing 70 has barrier walls 72/74 dropping into each compartment. Rotating the wing to one of 7 pin holes 84 [drawing] sets the container volume [text]. | One machine for many merchandise sizes and portion sizes [text] |
| 16 | US5452822 | 1995 | Gumball machine (spiral) | — (Haymond) | yes | sheets 1–4 of 7 | Small two-pocket wheel 28 (pockets 28C) under a fixed sprung cap 27. Funnel 33 above; a dispensed ball runs a spiral ramp 20 [drawing]. | Entertainment and track display |
| 17 | US5603429 | 1997 | Motorized hand-held dispenser of disc-shaped objects one at a time | Cap Toys | yes | all 6 sheets (FIG. 1–8D) | A turntable 40 carries **12** finger compartments 44/46 [drawing; consistent with 7 rpm → 84/min, text] *outside* an inner wall. Objects enter through slot 32, about 2.5 compartment-lengths long. The slot's tapering height cams half-entered extras back in and stands the seated one up [text]. Outward-sloped floors eject at slot 34. Slip clutch 62/64 [text]. | No motorized M&M dispenser existed (stated need); lentil orientation |
| 18 | US5664698 | 1997 | Confection dispenser device | (Nottingham et al.) | yes | sheets 1–3 of 7 | A vertical carriage of two spaced discs with wells 69 scoops pieces from the reservoir at the bottom. Near the top, extras **fall back** before shelf 80 closes the well. Cam wheel 160 sets one cycle [text]. | Visual interest; dispensing one set quantity per cycle |
| 19 | US5685435 | 1997 | Method and apparatus for automatic bulk vending | Mars Inc. | yes (abstract only) | all 27 sheets (contact sheet); FIG. 8A–8I at full size | Volumetric dispenser 400. Motor 401 turns crank 404/405 in a slot, which shuttles plate 402 with a hole across a measuring tube [drawing; my interpretation]. | "Accurate volumetric dispensing"; fines separation [abstract] |
| 20 | US5833117 | 1998 | Dynamic vending machine with track insert | (Kovens et al.) | yes | both sheets (FIG. 1–5) | **Two** wheels on one shaft. Upper wheel 27/25 meters from the globe onto a wire track 16. Insert channel 34 feeds single file into the lower wheel 32, which re-meters into the chute. Advance in 60° increments [text]. | Static display; spiral-only paths |
| 21 | US6008597 | 1999 | DC-motor driven vending machine, simplified controls | (Pardo et al.) | yes | sheets 1–2 of 12 | One vend = one motor-cam revolution to the HOME switch. Motor current sensing reads three states: none = sold-out, normal, too high = jam [text]. | Wiring cost; jam and sold-out detection |
| 22 | US6182859 | 2001 | Brush housing for bulk vending machine | (Northwestern M80 base) | yes | all 4 sheets (FIG. 1–9) | Four containers 52 [drawing]. Lower spring 84, sleeved in free-rolling nylon tubes 92, **presses the seated capsule down** through opening 37. Upper springs 94/100 hold the **rider** capsule above it [text, FIG. 3–6]. | Rigid deflector bars damage or open capsules; spring coils catch items [text] |
| 23 | US6182861 | 2001 | Electronic bulk vending machine system | Parkway Machine Corp. | yes | sheets 4–7 of 7 | Retrofit motor 176 drives a star gear 182 on the merchandise wheel's peripheral teeth 202. A vend-confirmation optical detector at the opening [text]. | Product jam in the wheel stops the motor; detect and report [text] |
| 24 | US6241123 | 2001 | Bulk food dispensing apparatus (gravity bin) | (Elmore; Trade Fixtures family) | yes | sheets 1 and 4 of 17 | Rotating blocking door 28 plus a swinging spring flap 54/55 gate a gravity bin [drawing]. This is flow on/off, not a count. | Ease of cleaning and assembly [text] |
| 25 | US6536623 | 2003 | Gumball machine dispensing wheel improvement | (Coleman et al.) | yes | both sheets (FIG. 1–4) | Three openings per wheel, 120° per vend [text]. Arcuate or "peanut" openings are "just large enough to carry two 1-inch gumballs side-by-side" [text]. Three agitator springs 18. A drop-in replacement wheel [text]. | Extra ball "partially seated" in the aperture or lodged between aperture and parts, so the machine jams [text] |
| 26 | US9607465 | 2017 | Bulk vending apparatus, system and method | Lama Group | yes (front page) | front page, sheets 1–2 of 10 | Many bins 12, each ending in a star wheel 68 above a shared conveyor [drawing, abstract] | Multi-product selection |
| 27 | US9980463 | 2018 | Device and method of dispensing variable shaped items | Petzila | yes (image text) | all 3 sheets plus text columns 1–8 | A bucket 110 in the cylinder wall of wheel 100 takes 25–35% of the circumference and is 50–90% of the radius deep [text]. Torsion-spring agitator 140, reed sweeper 150. Stepper reverses 30–180° on overcurrent; the drop is confirmed by counting forward steps [text]. | Items interlock in the hopper and stop feeding; dislodging must be gentle (no crumbs) [text] |
| 28 | US10380833 | 2019 | Item dispensing device (capsule) | Masuki | yes (abstract) | front page, sheets 1–4, 6, 8, 10 | Circular plate 50 with U-holders 52 **open outward**. At ejection port 21, pantograph fingers 63/63a and pusher 61 (springs 54/64) push the capsule radially out [drawing, abstract]. Motor 35 drives ring gear 33 [drawing]. | Height of the stacked capsule tower [abstract] |
| 29 | US11089894 | 2021 | Dry food dispensing apparatus | Chicago Show | yes (abstract) | front page, sheets 1–18 of 27 | Baffle 18 directs cereal into a chamber. A paddle wheel 13 with protrusions pushes a set volume out of one of two openings [abstract, FIG. 5 seen]. | Crushing or breaking the food, and fines [abstract] |

**Snippet-only, not opened:** see §1.

---

## 3. Genealogy · who cites whom (only patents I opened)

An arrow means "is cited by", so read each tree downward from ancestor to descendant. Links come from a grep of each PDF's References Cited text, plus a visual read of 9607465's page 1.

```
964782 Hull 1910 (counting disc + two brushes)
└── 5191998 Schwarzli 1993 (brush anchored both ends, adjustable height)
    └── 6536623 Coleman 2003 (two-ball peanut pocket)

2537317 Probasco/Oak 1951 (pocket wheel + hanging brushes, portions)
├── 2664227 Probasco/Oak 1953 (few detents, yield fwd + up)
│   ├── 4534492 Schwarzli 1985 (change-part plates 87/98, spring notch shell)
│   │   └── 5191998 Schwarzli 1993 ──► 6536623
│   ├── 5191998 (also cites 2664227 directly)
│   └── 6182859 Northwestern 2001 (sleeved ejector spring + rider holder)
└── 2880906 Probasco/Oak 1959 (capsule-orienting collector)
    ├── 3028049 Eppy 1962 (replaceable recess cup, screw agitator, knocker)
    │   ├── 3822004 Bolen/NW 1974 (6 D-pockets, 10×36° increments)
    │   │   └── 6182861 Parkway 2001 (motor retrofit + vend sensor)
    │   │       └── 9607465 Lama 2017 (multi-bin star wheels + conveyor)
    │   └── 4534492
    ├── 5452822 Haymond 1995 (2-pocket wheel, spiral)
    │   ├── 5833117 Kovens 1998 (two wheels, buffer track)
    │   │   └── 6536623
    │   └── 6536623
    ├── 6182859
    └── 6536623

2990975 Sereno/NW 1961 (3 capsule pockets, skew wire agitators, anti-arching)
├── 4534492
├── 5191998
└── 6182859

3018148 Probasco/Oak 1962 ──► 5452822 ──► 6536623
3783986 Bolen/NW 1974 (wheel-driven counter) ──► 5190133 NW 1993 ──► 6182859
5172605 Molon 1992 (stall-before-fail gearbox) ──► 6182861, 9607465
5685435 Mars 1997 (volumetric shuttle) ──► 6182861, 9607465
```

These have no link to any other patent I opened: 1662472, 5259532 (OCR'd citation list unreadable), 5603429, 5664698, 6008597, 6241123, 9980463, 10380833, 11089894.

Reading the lineage as a lineage of prompts:
- **Oak/Probasco line (2537317 → 2664227 → 2880906):** "the strike-off must yield in two directions, and an elongated article needs an orienting channel."
- **Schwarzli line (4534492 → 5191998 → 5259532):** "make the size a change part: a plate, a brush height, a wing angle."
- **Northwestern line (2990975 → 3822004 → 6182859):** "agitate without hurting, and push the seated item down while holding the rider up."
- **Motor line (5172605, 6182861, 6008597, 9980463):** "one vend = one cam turn to home; current tells you EMPTY or JAM; stall before you break; reverse and retry."

---

## 4. Species cards

Lattice facts used throughout (from BREEDER and literature forage, not re-derived here):
- stud = 8 mm, plate = 3.2 mm, brick = 9.6 mm, Technic hole pitch = 8 mm.
- Gear centre distance = (t1+t2)/16 studs, so pitch radius = t/2 mm.
- The 16 mm gumball (P1) is exactly 2 studs.

LDraw parts verified in `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`. First line quoted; size measured from geometry:

| ID | First line | Measured |
|---|---|---|
| 18938 | `0 Technic Turntable 60 Tooth Top` | OD 153.4 LDU = 61.4 mm, height 40 LDU |
| 18939 | `0 Technic Turntable 60 Tooth Bottom` | OD 134 LDU = 53.6 mm |
| 3649 | `0 Technic Gear 40 Tooth` | OD 104.8 LDU = 41.9 mm |
| 76019 | `0 Technic Gear 24 Tooth Clutch with DkGray Center` | OD 63.4 LDU = 25.4 mm (slip clutch) |
| 2498 | `0 Car Wash Brush` | OD 59.8 LDU = **23.9 mm**, length 46 LDU = 18.4 mm, core OD 20 LDU = 8 mm |
| 2497 | `0 Car Wash Brush Axle` | — |
| 11213 | `0 Plate  6 x  6 Round with Hole and Snapstud` | OD 120 LDU = 48 mm |
| 44375a | `0 Dish  6 x  6 Inverted with Hollow Studs` | OD 48 mm |
| 3960 | `0 Dish  4 x  4 Inverted` | — |
| 4716 | `0 Technic Worm Gear 2L` | — |
| 3647 | `0 Technic Gear  8 Tooth` | — |
| 3648b | `0 Technic Gear 24 Tooth with Single Axle Hole` | — |
| 32063 | `0 Technic Beam  6 x  0.5` | — |
| 6632 | `0 Technic Beam  3 x  0.5 Liftarm` | — |
| 32316 | `0 Technic Beam  5` | — |
| 41838 | `0 Technic Shock Absorber  6.5L Soft (Complete)` | — |
| 15108 | `0 Plate  2 x  2 with Peghole, Axlehole, Hinge and Rubberband Slots` | — |
| 3794b | `0 Plate  1 x  2 with Groove with 1 Centre Stud` | half-stud offset jumper |
| 3069b | `0 Tile  1 x  2 with Groove` | — |
| 2431 | `0 Tile  1 x  4 with Groove` | — |
| 3022 | `0 Plate  2 x  2` | — |
| 3710 | `0 Plate  1 x  4` | — |
| 3958 | `0 Plate  6 x  6` | — |
| 3039 | `0 Slope Brick 45  2 x  2` | — |
| 3040b | `0 Slope Brick 45  2 x  1` | — |
| 60581 | `0 Panel  1 x  4 x  3 Reinforced` | — |
| 54696 | `0 Electric Spike Prime Medium Motor` | — |
| 54675 | `0 Electric Powered Up Large Angular Motor with Medium Azure Back` | — |
| 22127 | `0 Electric Control+ Hub` | — |

`45603.dat` is **not** in the library. LDraw files the SPIKE Medium motor under 54696, so a smith must name 54696.

---

### Card V1 · Bulk-vending pocket plate under a fixed strike-off sector (the classic gumball wheel)

**Principle.** A horizontal wheel turns under the globe. It has N pockets, each sized to one article, over a stationary floor with one aperture. Over the aperture's approach sits a fixed strike-off: brushes, springs or detents. The seated article passes under it; loose articles riding on the wheel are deflected back into the bin. One pitch of rotation registers exactly one pocket over the aperture, so the geometry is the count. Ramps between pockets steer articles into pockets (5191998 ramps 13; 4534492 ramps 150).

**Payload envelope (ratios).**
- Pocket bore: "slightly larger than" the ball for a 1-inch gumball [6536623 text]. The ratio is about 1.05–1.15 (ASSUMED reading of "slightly").
- Pocket diameter / wheel diameter ≈ 0.33. Pocket centre at ≈ 0.59 of wheel radius [5191998 FIG. 4, measured 190 px / 580 px and 170 px / 290 px].
- 3 pockets, 120° per vend [6536623 text]. 6 pockets for small items [4534492 FIG. 7, 3822004 FIG. 5, drawing]. 4 large compartments for capsules [4534492 FIG. 12; 6182859 FIG. 2, drawing].
- Strike-off sector spans about 80° (5 springs) against a 120° pocket pitch [5191998 FIG. 4, drawing]. So at most one pocket is under the strike-off at a time.
- Two-up variant: peanut slot of length ≈ 2d and width ≈ d, "just large enough to carry two side-by-side" [6536623 claims 6, 10]. This is the size limit at which a double becomes possible, so a one-up pocket must stay < 2d along every chord.

**Drive and load.**
- Handle → pinion → teeth on the wheel rim [all]. 3822004: 10 handle increments of 36° per vend; product drops after 216° of handle [text].
- Motor retrofit: a star gear on the rim teeth [6182861 FIG. 14–17].
- Torque: no number in any patent.

**Failure modes and cures.**
- (a) Extra ball partially seated, or lodged between aperture and parts, so the wheel jams [6536623 background]. Cure: pocket < 2d on every chord; agitator springs on the wheel.
- (b) Brushes deflected by the flowing mass, so a double [5191998]. Cure: anchor both ends (V3).
- (c) Bridging or arching above the pockets, so a zero [2990975 FIG. 6]. Cure: yielding agitators on the wheel hub (V9).
- (d) Debris in the drive [4534492 curb 109]. Cure: a curb ring around the wheel.

**Sensorless?** **Yes.** The count is set by pocket volume (one fits, two do not) and the pitch (one pocket per vend). The strike-off guarantees that nothing outside a pocket reaches the aperture. No patent in this line uses a sensor to stop; 6182861's sensor only confirms.

**Change parts → universality.** The wheel itself is the industry's change part: 6536623 is "designed to readily replace" standard wheels [text]. 3028049's cup is "easily replaceable with one having a different number and size of recesses" [text]. One part per payload class.

**LEGO translation (ASSUMED design, verified IDs).**
- **Rotor:** Technic Turntable 60 Tooth Top **18938** (OD 61.4 mm) on bottom **18939**, driven at the rim by an 8T **3647** or a worm **4716** from SPIKE motor **54696**.
- **Pocket plate:** 6 × 6 round plate **11213** (48 mm) on the turntable top, with walls of 1 × 2 plates and tiles giving pockets 2.5 studs = 20 mm across for P1. The ratio 20/16 = 1.25 is still < 2, so no double fits.
- **Pockets per wheel:** 3, at 120°, with pocket centre radius ≈ 0.59 × 30 mm ≈ 18 mm, about 2.25 studs. Use jumper **3794b** for the half-stud offsets.
- **Floor:** stationary plate **3958** (6 × 6) with one 2.5-stud aperture, made with jumpers. Pocket depth = 2 plates + 1 brick = 16 mm (ASSUMED: ball centre at or under the wheel top).
- **Strike-off sector:** 80° (V3), height = wheel top + 0.5 plate.

**Evidence.**
- 5191998 FIG. 1 (prior art: wheel 10, containers 12, teeth 14, aperture 18, brushes 30, housing 32), FIG. 4.
- 6536623 FIG. 1–4 (openings 14, 16; ribs 12; springs 18).
- 3822004 FIG. 5, 8 (pockets 133, teeth 131/132, sprocket 55).
- 4534492 FIG. 7, 12.

**Prompt fragments.**
> Build the metering element as a horizontal pocket wheel on a Technic Turntable 60 Tooth (18938 top on 18939 bottom), driven at its rim by an 8-tooth gear (3647) from the SPIKE motor (54696). Give it exactly 3 pockets at 120°, each 2.5 studs across for a 16 mm ball (never as wide as 2 ball diameters along any chord), with pocket centres at about 0.6 of the wheel radius. One command turns the wheel exactly 120°. Put the single discharge aperture in a stationary floor plate under one pocket position, and cover the 80° of travel before it with a strike-off, so that only what sits inside a pocket reaches the hole.

---

### Card V2 · Change-part pocket stack (plate-in-wheel, aperture reducer, adjustable wing)

**Principle.** The wheel is a carrier, not the pocket. A drop-in pocket plate sets the pocket size and count; a reducer plate under it sets the largest article that can fall through the floor. Removing both turns the wheel spokes themselves into large compartments for capsules.
- 4534492 has three configurations [text]:
  - wheel 80 + plate 98 + plate 87: small items, gumballs;
  - wheel 80 + plate 98: medium;
  - wheel 80 alone, spokes 92 forming containers: capsules.
- 5259532 makes the compartment volume continuous instead: an adjusting wing 70 with barrier walls drops into each spoke gap, and you lock it in one of 7 holes [drawing].

**Payload envelope.**
- Plate 98 openings are "commensurate with the items so that a single item may drop readily into each opening" [4534492 text]. FIG. 7 shows 6 openings [drawing].
- Retaining cylinders 101 hang below plate 98 and leave "a small space" above plate 87 [text]. The pocket is cylinder 101 plus the floor 87.
- Aperture 84 "defines the size of the largest product item which may be dispensed" [text]; plate 87's opening 88 reduces it.
- Large capsules: horizontal springs 141 in the shell notch give "stiffer resistance" [text].

**Drive and load.** The gear ratio is chosen so the wheel advances one container per vend: "a wide degree of choice … to center the variously sized containers" [4534492 text]. So the pitch per command changes with the change part. That is a controller constant, not a part.

**Failure modes and cures.**
- Narrow size range [4534492 background]. Cure: the plate stack.
- Item stuck in a container, which damages or jams the machine. Cure: spring-filled notches 140 on *both* sides of shell 135, so a stuck item can ride out the far side [text].
- Bridging. Cure: ramps 150 on plate 98, fins 173 on the spokes, and an agitator cone 155 with spring arms 158 [text, FIG. 12–14].

**Sensorless?** **Yes**, per configuration. Pocket volume plus pitch still decide the count. The 5259532 wing is a *volume* metering for portions (several small candies), so for one-unit dispensing set it to one article.

**Change parts → universality.** This is the cleanest one-change-part architecture found. Per payload class, swap **one** pocket plate; the reducer plate can be built into it. G10 allows exactly one.

**LEGO translation (ASSUMED).**
- **Carrier:** turntable 18938 with 4 spoke liftarms **32063** (6 × 0.5), making the 4 capsule compartments [the 4534492 FIG. 12 analogue].
- **Change part:** a pre-built "pocket disc" on a 6 × 6 round plate **11213** that drops over the turntable studs, one disc per class:
  - P2 10 mm: 6 pockets of 1.5 studs = 12 mm;
  - P1 16 mm: 3 pockets of 2.5 studs;
  - P3 25 mm: 2 pockets of 3.5 studs = 28 mm;
  - P5 capsule: radial slots 1.25 × 3 studs (10 × 24 mm);
  - P4 lentil: slots 2 × 1 stud, holding one lentil flat;
  - P6 cube: 2 × 2-stud square = 16 mm for a 12 mm cube;
  - P7 irregular: 2.5 studs.
- **Pitch per command:** 360°/N, stored in META alongside the disc.

**Evidence.** 4534492 FIG. 5, 7 (wheel 80, rim 90, teeth 91, spokes 92, plate 98, openings 100, cylinders 101, containers 102, plate 87, opening 88, aperture 84), FIG. 6/6a (shell 135, notch 140, springs 141), FIG. 12, 14. 5259532 FIG. 4–11 (wheel 50, spokes 52, wing 70, walls 72/74, holes 84, pin 80/82).

**Prompt fragments.**
> Make the pocket size a single drop-in change part. A carrier turntable with four spoke liftarms is permanent; on top of it sits one removable "pocket disc" (a 6x6 round plate 11213 with pocket walls) whose pocket count N and pocket size are chosen for the payload, and META records N so each command turns 360/N degrees. With no disc fitted, the four spoke gaps themselves are the pockets for the largest articles. Nothing else may change between payloads.

---

### Card V3 · Strike-off that yields correctly: both-ends-anchored springs, adjustable height, two-axis detents

**Principle.** The strike-off is the second half of one-at-a-time: it decides what *does not* reach the aperture. Three generations of the same idea:
- **(i) Probasco 1953 [2664227]:** a few detents 31 hang from arms 32 pivoted on pin 33. They yield **forward** (the detent's own spring) and **upward** (springs 36 on arms 32), so a seated article of any size can pass. Earlier detents "rigidly anchored at their upper extremities" passed only one size [text].
- **(ii) Schwarzli 1993 [5191998]:** tension springs 40 are anchored at the outer housing (hook 44) **and** at an inner adjusting ring 60. The inner ends can no longer be pushed aside by the flowing mass. The ring clicks into notches 54 of bushing 52, which sets the brush height per article size [text].
- **(iii) Frustoconical springs** almost eliminate the gaps between brushes, so loose articles cannot squeeze between them [text].

**Payload envelope.**
- Height is chosen "to permit articles seated in a container to pass under the brushes", while loose articles riding on the wheel are deflected over them [5191998 text].
- Hull 1910 gave the rule in one sentence: near enough to throw back everything lying on the disk, far enough to leave articles in perforations undisturbed [964782 text].
- So the strike-off gap = pocket top + ≤ (article protrusion). That gap must be less than the size of a second article.

**Failure modes and cures.**
- Brushes deflected by entrained articles → extras. Cure: anchor both ends.
- Fixed height: large articles won't pass, small ones squeeze under. Cure: a height-adjust ring (notches) or an invertible bushing 70 with 2 heights [text, FIG. 6–7].
- Rigid detents across the whole dispenser → single-size only. Cure: few detents, radially aligned, with two-axis yield.

**Sensorless?** Yes. A passive geometric gate.

**Change parts → universality.** The **strike-off height** can be the change part instead of the pocket plate. It is cheaper but covers a narrower range (5191998: number of positions = number of notches; FIG. 2a shows 3 notches 56 [drawing]).

**LEGO translation (ASSUMED).**
- **Option A, real LEGO brush:** **2498** Car Wash Brush, OD 23.9 mm, length 18.4 mm [LDraw], on its axle **2497**, mounted radially over the pocket path and *counter-rotating*, as the revolving brush 31 of Hull. Its bristle flexibility in the sim is ASSUMED.
- **Option B, yielding flap:** 3 thin liftarms **6632** hung on a Technic axle across the pocket path. Each is free to swing up and forward, returned by its own soft shock absorber **41838** or by gravity. Their hanging height sits on a pin through a Technic beam with holes at 1-plate steps: the change part is which hole.
- Gap over the wheel: 1 plate (3.2 mm) above the pocket rim for spheres seated ≥ half-deep (ASSUMED).

**Evidence.**
- 2664227 Fig. 3–6: plate 23, depending portions 26/27, space 28, recess 29, detents 31, arms 32, pin 33, springs 36.
- 5191998 FIG. 2–7: springs 40, hooks 44/48, flange 46, bushing 52, notches 54, ring 60, tab 62, holes 64, bushing 70, flange 72.
- 964782 FIG. 1: brushes 31, swinging brush 46.

**Prompt fragments.**
> Over the last 80° before the aperture, hang a strike-off made of three separate flaps (thin liftarms 6632) on a fixed cross-axle so each can swing both forward and up, independently, and is returned by gravity or a soft shock absorber 41838. Its rest height is one plate above the pocket rim: a ball seated in a pocket lifts a flap and passes, a ball riding on the wheel top is pushed back. Anchor every flap at both ends of its travel range so the moving mass in the hopper cannot shove it aside. Make the hanging height a pin position (the change part), not a rebuild.

---

### Card V4 · Positive ejector over the aperture plus rider holder (anti-zero, anti-double for tall items)

**Principle.** An item taller than its pocket depth can stick, which gives a zero. A second item can ride on top of it, which gives a double. 6182859 splits these with two springs at two heights:
- The lower spring 84, at 0.23 in above the wheel, presses on the **seated** capsule's top as the wheel turns. With gravity, it drives the capsule down through opening 37.
- The upper springs 94/100 catch the **rider** capsule's lower edge and hold it [text, FIG. 3–6].
- Free-rolling nylon sleeves 92 on spring 84 stop it scuffing, catching or opening capsules [text].

Related cures:
- Eppy: "spring loaded means for knocking the articles down the exit chute" [3028049 text].
- Masuki: a pantograph pusher shoves the capsule out of an outward-open holder [10380833 FIG. 7/8].

**Payload envelope.**
- Small capsules 1.375 in dia × 1.875 in high; large 1.938 × 1.938 [6182859 text].
- Spring 84: 5.73 in long, 0.330 in dia, at 18° to the side wall. Upper member 94: 7.20 in long. Eyelets at 0.551 in and 1.270 in [text].
- Sleeves 0.938 in long, OD 0.50 in, ID 0.39 in, 6 of them [text].
- As a ratio: ejector height ≈ 0.23/1.875 ≈ 0.12 of capsule height above the wheel. Rider holder ≈ 0.55–1.27 in, about 0.3–0.7 capsule heights [derived from text].

**Failure modes and cures.**
- Rigid deflector bar damages capsules. Cure: a flexing deflector.
- Spring coils catch items. Cure: rolling sleeves.
- Rider rides into the pocket. Cure: the upper holder spring.

**Sensorless?** Yes. It is still pitch plus pocket. The ejector only removes the zero mode.

**Change parts → universality.** This is the "kicker" a P5 capsule or P6 cube needs when it does not fall freely. It can be a fixed part for every class: it only touches what protrudes above the wheel.

**LEGO translation (ASSUMED).**
- **Kicker:** a stationary inclined Technic axle **3707** (8L) at 18° to the radial line, 1 plate above the wheel top, carrying free-spinning wedge-belt wheels **4185a** or 2L bushes as the rolling sleeves.
- **Rider holder:** a second axle 1.5 bricks higher.
- **For spheres:** omit it. Spheres seat and fall by gravity [5191998 text].

**Evidence.** 6182859 FIG. 2: wheel 42, containers 52, arms 58, brackets 60/77, spring 84, cover 90, sleeves 92, springs 94/100, opening 37. FIG. 3–6 show the sequence. 3028049 FIG. 2.

**Prompt fragments.**
> If the article can stand taller than the pocket is deep (capsules, cubes), mount a stationary angled axle about one plate above the wheel top across the last pocket position, wrapped in free-spinning bushes, so the turning wheel drags the seated article's top under it and is pushed down through the aperture. Mount a second axle higher up that the next article rests on, so a rider can never follow the seated one down. Both are fixed parts: they act only on what sticks up above the wheel.

---

### Card V5 · Peripheral compartment turntable with a tapering entry slot (lentils, M&M-type)

**Principle.** The bulk sits on a central dished platform 42 that slopes outward. The pockets are **outside** an inner wall, in a ring of compartments formed by fingers 44 over floors 46. They are reached only through one entry slot 32 in the wall.
- The slot is about 2.5 compartment lengths long, so two compartments fill at once.
- At its leading end it is taller than the object's minimum dimension, then it **tapers**. The tapering edge cams half-entered objects back to the platform and cams the seated one upright [text].
- Floors 46 slope down and outward, so at the exit slot 34 the object slides out by itself [text].
- One compartment per pitch gives the count. Lead-in notches 48 pre-orient a lentil to lie flat for entry [text].

**Payload envelope.**
- Disc-shaped and ellipsoid candy: M&M, Skittles, Reese's Pieces, "bubble gum balls" [text]. Device about 4 in dia × 1.75 in high [text].
- 12 compartments [drawing, FIG. 2], consistent with 7 rpm × 12 = 84 per min [text].
- Compartment depth "may be less or greater than the greatest dimension" [text].

**Drive and load.**
- 1.5 V AAA motor 50 → worm 54 → compound gears 56, 58 → slip clutch 62/64. Clutch pins 64A are loaded by coil spring 64B and "permit slippage when there is an overload" → ring gear 49 [text, FIG. 3, 6].
- About 7 rpm; 84 objects/min [text].

**Failure modes and cures.**
- Half-entered object sheared or jammed at the slot edge. Cure: the tapering slot cams it back (FIG. 8C).
- Overload. Cure: the slip clutch.

**Sensorless?** **Yes.** One compartment per pitch, and the wall closes the pocket between entry and exit. Can it run continuously? It is designed to, but intermittent one-at-a-time use is stated [text].

**Change parts → universality.** The entry slot height and compartment ring are the change part. "The entry and dispensing slots and turntable may need to be modified if the dimension and sizes of the objects … so dictate" [text]. This is the best-documented lentil (P4) singulator found.

**LEGO translation (ASSUMED).**
- **Platform:** central dish **44375a** (6 × 6 inverted dish, 48 mm), mounted flat-side down so it slopes outward, on turntable **18938**.
- **Compartments:** a ring of 12 outside it, between 1 × 1 round bricks or **3794b** jumpers, at pitch 30°.
- **Wall:** a stationary ring wall of **60581** panels.
- **Entry slot:** a gap 1 plate + 1 brick tall at its leading end (12.8 mm > 7 mm lentil thickness), tapering to 1 brick (9.6 mm) over the next pitch with **3040b** slopes as the cam.
- **Drive:** worm **4716** → 24T clutch gear **76019** as the slip clutch → turntable ring.

**Evidence.** 5603429 FIG. 1–2: housing 20/22, recess 30, entry slot 32, exit slot 34, turntable 40, platform 42, fingers 44, floors 46, notches 48, ribs 49. FIG. 3, 6: motor 50, worm 54, clutch 62/64. FIG. 8A–8D: entry, cam and transport sequence.

**Prompt fragments.**
> Put the bulk on a central dish that slopes outward, inside a fixed circular wall; the pockets are a ring of small compartments outside that wall, carried by the turntable, and the only way in is one entry slot in the wall. Make the slot about two and a half compartments long, taller than the candy's thickness at its leading end and tapering down after it, so a piece that is only half in gets cammed back inside and the seated one is stood up. Drive the ring through a slip clutch (24-tooth clutch gear 76019), and let each compartment's floor slope outward so the piece slides out by itself at the exit slot. One command = one compartment pitch.

---

### Card V6 · Outward-open holder plus radial pusher (capsule tower, Masuki)

**Principle.** A circular plate 50 turns under a stocker of capsules. Its holders 52 are U-notches **open to the outside**, one capsule per notch, with the tower wall closing the open side.
- At the ejection port 21 in the side wall, a capsule-ejection mechanism pushes the capsule radially out: pusher 60/61 with fingers 63/63a on springs 54/64, cam-driven by a fixed profile 70 [drawing FIG. 3, 7, 8].
- No drop-through hole, so the floor never has an aperture for extras to find. Agitator springs 80 sit above [drawing].
- 5-holder variant: plate 151 with holders 152 and a single spring arm 163 [FIG. 12].

**Payload envelope.**
- 4 holders [FIG. 4] or 5 [FIG. 12].
- Notch width ≈ capsule diameter; notch width / plate diameter ≈ 95/380 px ≈ 0.25 [FIG. 4, measured, approximate].
- Holder depth ≈ capsule radius plus the fingers [FIG. 7, drawing].

**Drive.** Motor 35 drives ring gear 33 on the plate's hub [FIG. 3–4]. No torque stated.

**Failure modes.** Not stated in what I could read. The page images give only the abstract: "reduce the height of each device without decreasing the number of items".

**Sensorless?** **Yes.** One holder per pitch, and ejection is cam-forced at one angle.

**Change parts → universality.** A holder plate for each capsule size.

**LEGO translation (ASSUMED).**
- **Plate:** **11213** with 4 notches cut by omission. For a 25 mm P3, each notch is 3.5 studs wide, built from 1 × 2 plates around it.
- **Tower wall:** **60581** panels close the open side.
- **Ejector:** a fixed liftarm cam at the port pushes a spring-returned liftarm pusher **32316** outward through a 3.5-stud side window. The return comes from a shock absorber **41838**.

**Evidence.** 10380833 front page abstract; FIG. 2: holders 52, port 21, chute 4, capsules C. FIG. 3: motor 35, ring gear 33, plate 50, springs 54/64, pusher 60–63, cam 70, agitator 80. FIG. 4, 7, 8, 10, 12.

**Prompt fragments.**
> Make the holders notches that open outward at the plate's rim, one article per notch, with the fixed wall of the hopper closing the open side, so the floor has no hole for loose articles to fall into. At one angle a window in the wall is the exit, and a fixed cam pushes a spring-returned liftarm that shoves the article in that notch radially out through the window. One command = one notch pitch.

---

### Card V7 · Orienting collector cone for elongated capsules (P5)

**Principle.** A frusto-conical collector 50 is bolted onto the dispensing plate and rotates with it.
- Its wall leans 18° from vertical. Elongated channels 66 are cut in it with back walls at about 7°, ending exactly over each plate orifice 36 [text].
- Capsules leaning on the cone fall *into* the channels end-first as the channel edges sweep past. Channels hold them in single file, and the lowermost one in each channel is fed through the orifice [text, FIG. 2, 6].
- Sweeps 69 with protrusions 71 at the base break up clusters and lift ends upright [text].
- It retrofits a ball-vending wheel [text].

**Payload envelope.** "Two-part, substantially elliptical capsules" [text]. Channel width ≈ capsule diameter; channel length > capsule length (FIG. 2, drawing). The ratios are not dimensioned.

**Failure modes and cures.** Capsules "wedge and jam" in conventional machines [text]. Cure: orient them before the pocket.

**Sensorless?** Yes. One orifice per pitch, and the channel stacks one above it.

**Change parts → universality.** The collector is the **P5 change part** on an otherwise unchanged V1/V2 wheel. That is exactly the G10 pattern.

**LEGO translation (ASSUMED).**
- **Cone:** 4 sloped walls (**3039** 45° slopes are too steep; use stacked 1 × 2 plates stepped by 1 plate per course, which gives about 18° against a 9.6 mm brick, ASSUMED) on a turntable hub.
- **Channels:** 4 vertical channels 1.25 studs wide (10 mm for the 8 mm capsule), made by gaps between the stacks, each ending over a pocket.

**Evidence.** 2880906 FIG. 2: plate 32, orifices 36, collector 50, shell 53, base 54, bolts 62, wall 64, channels 66, sweeps 69. FIG. 3.

**Prompt fragments.**
> For capsule-shaped articles, add a rotating cone on top of the pocket wheel whose sides lean about 18° from vertical, with vertical channels cut into its surface, one ending directly above each pocket and just wider than the capsule. As the cone turns through the pile, capsules leaning on it drop end-first into the channels and stack in single file, and only the bottom one can enter the pocket. The cone is the capsule change part; the wheel and drive stay the same.

---

### Card V8 · Stack magazine over a notched wheel, with a snap-over detent (wrapped cubes and bars, P6)

**Principle.** Packages are stacked by hand in a vertical rectangular magazine 17. The bottom one rests in one of two rectangular notches 15/16 cut diametrically opposite in the wheel's twin flanges 6/7. A half turn carries exactly that package out under the magazine's cut-away front, and the next package drops into the following notch [text, FIG. 4].
- A spring-loaded arm 24 with rollers 22/23 forms an **over-centre detent**: once the roller passes dead centre, spring 30 drives the wheel "through the rest of a half turn" [text].
- So the stroke always completes, and the wheel always parks with a notch under the magazine.

**Payload envelope.** Notch depth ≈ one package thickness [drawing, FIG. 4]. Magazine inner section ≈ package footprint [drawing].

**Failure modes and cures.** Abuse, part-turns, tampering [text]. Cure: the snap-over detent and the coin-as-key dog 13.

**Sensorless?** **Yes, strongly.** One notch per half turn; one package fits per notch; the detent makes each actuation exactly one indexed stroke.

**Change parts → universality.** Notched flange pair plus magazine width per package. Self-orienting only if fed pre-stacked. For bulk-poured cubes, put V7-style channels or a V1 pocket above it.

**LEGO translation (ASSUMED).**
- **Magazine:** 2 × 2-stud inner section (16 mm) from bricks, for a 12 mm P6 cube.
- **Notches:** cut in a wheel of two 40T gears **3649** (OD 41.9 mm) spaced 2 studs apart, made by pairs of thin liftarms **32063** fixed between them, 2 notches at 180°.
- **Detent:** a liftarm on a pin with a rubber-band slot plate **15108**, and a 2L axle as the roller (ASSUMED spring).

**Evidence.** 1662472 FIG. 2: rollers 22/23, arm 24, pin 26, slot 27. FIG. 3–5: wheel 5, flanges 6/7, ribs 9/10, coin slots 11, dog 13, notches 15/16, magazine 17, flange 18, back 19 with notches 20/21.

**Prompt fragments.**
> For flat or cubic wrapped pieces, stack them in a vertical square magazine just wider than one piece, standing over a wheel with two notches cut 180° apart, each exactly one piece deep. Add a spring-loaded over-centre detent so every actuation snaps the wheel the full half-turn and parks it with a notch under the magazine. One command = one half turn = one piece.

---

### Card V9 · Yielding agitators on the wheel hub (anti-arching for capsules and irregular pieces)

**Principle.** Bridges of capsules or irregular articles form *above* the pockets. Rigid agitators break the merchandise, or they cannot move a heavy load.
- 2990975: three wire members 44 rotate with the wheel. Each has a horizontal coil-spring arm 46, an upright stem 48, and a bottom leg 50 fixed **skew** to the arm, so the agitator yields in every direction. The hub 42 backs the stem so it cannot permanently bend inward [text, FIG. 4, 5].
- Others: Eppy's screw coil 31 on the centre tube [3028049]; three agitator springs 18 on the wheel [6536623]; a torsion spring 140 in a stepper bucket wheel [9980463].

**Payload envelope.** "Effective for vending virtually any type of relatively small article"; aimed at larger, irregular, non-smooth articles and flanged capsules [text].

**Failure modes and cures.**
- Arching or bridging gives a zero [2990975 FIG. 6]. Cure: agitators that sweep through the region just above the pockets every pitch.
- Prior agitators were "large, expensive, complicated" and cut merchandise [text]. Cure: compliant wire.

**Sensorless?** Not a metering element. It protects G1 (no jam) and G2 (no zero).

**LEGO translation (ASSUMED).** Three **41838** soft shock absorbers, or flexible hose **14301** stubs on Technic pins, standing up from the turntable top at 120°. A 3-stud thin liftarm **6632** arm on each, free to pivot on its pin.

**Evidence.** 2990975 FIG. 2–5: wheel 38, pockets 40, hub 42, agitators 44, arm 46, stem 48, leg 50, ring 54, brushes 58, slope 60. 3028049 FIG. 2: coil 31, springs 39.

**Prompt fragments.**
> Fix three compliant agitators to the pocket wheel at 120°, each a stalk that can bend in any direction with a short arm on top, so every pitch they sweep the zone just above the pockets and break any arch, but they cannot crush a piece or lock the wheel against a heavy load.

---

### Card V10 · Vertical lift wheel with over-the-top spill (irregular pieces, P7)

**Principle.** A carriage of two spaced discs turns in a vertical plane and dips its wells 69 into the reservoir at the bottom.
- As a well rises toward the top, "one or more confectionery pieces may fall from well 69 and drop back into the reservoir" [text]. Gravity removes the extras instead of a brush.
- At the top a shelf 80 closes the well, then the piece slides off ramp 66 into opening 90 [text].
- Cam wheel 160 and a switch end the cycle: one revolution per command [text].
- Cousin: Hull's oscillating brush plus revolving brush (V3) for perforated plates.

**Payload envelope.**
- Partitions 0.5–3.0 in apart (embodiment 1). Carriage radius 0.5–2 in, partitions 0.25–2.5 in apart (FIG. 10–11 embodiment) [text].
- Disc spacing is "preferably less than the thickness of the" piece [text, phrase cut in OCR].

**Failure modes and cures.** None stated beyond the visual purpose. The over-the-top spill *is* the anti-double cure (my reading).

**Sensorless?** Yes. One well per revolution, with the cam switch as home.

**Change parts → universality.** Well width. Shape-agnostic, because the excess falls back under gravity rather than being sheared by a strike-off. That suits P7 irregulars.

**LEGO translation (ASSUMED).** Two 40T gears **3649**, 2.5 studs apart on one axle, with thin liftarm **6632** partitions forming 3 wells. Run it vertically in a box whose bottom is the hopper, and stop it with a **3649**-mounted cam lobe.

**Evidence.** 5664698 FIG. 1–3: housing 22, chamber 30, reservoir 40, carriage 50/52/58, partitions 64, ramps 66, well 69, shelf 80, opening 90, motor 142, gears 150, shaft 154, cam wheel 160.

**Prompt fragments.**
> Lift pieces out of the bottom of the hopper with a vertical wheel whose wells scoop from the pile; tilt each well so that while it rises, any piece not fully seated rolls back into the hopper, and close the well with a fixed shelf over the top before it tips its single piece into the exit. One command = one revolution, stopped by a cam lobe.

---

### Card V11 · Cascade: meter into a single-file buffer, then re-meter (two wheels, one shaft)

**Principle.** Kovens 5833117:
- An upper merchandise wheel 27 meters balls from the globe onto a wire-form track 16 (a single-file queue).
- A channelled insert 34 guides the queue's end into "the receiving sixth segment" of a lower wheel 32. The lower wheel drops one ball per vend into the chute [text].
- Both wheels turn together on one drive shaft (double key), in 60° increments [text].

So the second wheel meters from an already-singulated queue. A double from the bulk becomes two consecutive queue items, and the lower wheel still releases one per pitch.

**Payload envelope.** Spheres (track) [text].

**Failure modes.** Track alignment "criticality" between the wheels [text]. Cure: the insert deflector 33 aligns the track.

**Sensorless?** Yes, twice over. G2 failures of the bulk stage are absorbed by the queue.

**LEGO translation (ASSUMED).** Both V1 wheels on one Technic axle through two turntables, or a gear-linked pair. Between them, a 2-stud-wide rail ramp from **3040b** slopes and **2431** tiles, falling about 1° per stud (ASSUMED), into a 1-pocket entry for the lower wheel.

**Evidence.** 5833117 FIG. 1–5: globe 11, upper hopper 26, wheel 27 (FIG. 2: 25), track 16 with rails 45/46, chamber 14, lower wheel 32, insert 33, channel 34, chute 37, shaft 38.

**Prompt fragments.**
> Split singulation into two stages on one drive shaft: an upper pocket wheel lets balls out of the hopper onto a short single-file ramp, and a lower pocket wheel, turning in step, takes one ball from the end of that ramp per command. Any double from the hopper just becomes the next ball in the queue, so the lower wheel alone sets the count.

---

### Card V12 · Drive and jam protocol harvested from the motor patents (applies to every species)

**Principle.** This is not a singulator. It is the motor-side genome that every species can carry. All parts are from the text:
- **Home cam:** one vend = one motor-cam revolution ending on a HOME switch [6008597]. In LEGO, the absolute encoder of SPIKE motor 54696 can play the HOME switch (ASSUMED capability).
- **Current trichotomy:** zero current = sold-out (switch in series), normal = vending, too high = jam [6008597].
- **Stall before break:** gearing is chosen so the minimotor stalls before teeth or casing fail [5172605]. A slip clutch does the same mechanically [5603429 clutch 62/64; LEGO **76019**].
- **Reverse and retry:** on overcurrent, step back 30–180° and resume [9980463].
- **Count by steps:** "a check is made if the item has been dropped … by counting the number of forward steps the motor has made from a known position" [9980463]. This is sensorless metering stated in a claim-like method.
- **Bucket geometry for irregular treats:** bucket = 25–35% of circumference, depth = 50–90% of radius [9980463].
- **Confirm only:** a vend-confirmation optical detector at the opening reports jams remotely [6182861].
- **Retrofit:** a star gear on the existing wheel's rim teeth [6182861 FIG. 14–17].

**Sensorless?** The protocol keeps the count geometric. The sensor confirms and classifies EMPTY or JAM, as the mission requires.

**LEGO translation.** SPIKE Medium Motor **54696** (stall torque 18 N·cm, ASSUMED per FITNESS.md) → worm **4716** → 24T clutch gear **76019** (slip) → rim of turntable **18938**. Control+ Hub **22127** or a SPIKE hub runs Pybricks.

**Prompt fragments.**
> Drive the metering element through a slip clutch (24-tooth clutch gear 76019) so the motor or clutch gives way before any LEGO part does. In the control program, one command moves exactly one pocket pitch measured by the motor's own encoder from a known home angle, never "until the sensor sees a ball". If the motor current or speed shows a stall, reverse 30 to 180 degrees and retry up to three times, then report JAM. If the motor turns freely but the exit sensor sees nothing for two pitches in a row, report EMPTY.

---

### Partial cards (principle only; evidence weaker)

- **Volumetric shuttle (Mars 5685435 FIG. 8A).** Motor 401 turns crank 404/405 in a slot in plate 402, which shuttles a hole across a measuring tube. This is a cup-and-gate *volume* meter for blends; my interpretation is from the drawing only. It counts portions, not units: not for G2.
- **Horizontal paddle-wheel chamber (11089894).** Baffle 18 feeds a chamber; paddle wheel 13 with protrusions pushes a set volume out [abstract]. It is aimed at not crushing cereal. Volume meter.
- **Multi-bin star wheels on a conveyor (9607465 FIG. 1).** One star wheel 68 per bin above a common conveyor [drawing]. This is the multi-product carousel pattern; the star geometry was not readable at sheet scale.
- **Gravity-bin rotating door (6241123 FIG. 3A).** On/off flow gate; no count.

---

## 5. Failure list (harvested from the background sections) with arena tests

| # | Failure as a mechanism | Source | Field cure | Arena test that would catch it |
|---|---|---|---|---|
| F1 | Loose articles in the moving mass push the free inner ends of the brushes aside, opening a path to the aperture: an over-dispense | 5191998 bkgd | Anchor both ends; frustoconical springs to close gaps | S2 full hopper (≥150), 300 commands: count doubles against fill level. Log the strike-off joint deflection at each double. |
| F2 | Fixed strike-off height: large articles cannot pass under it (stall); small articles squeeze under it (double) | 5191998 bkgd; 2664227 | Adjustable height (notches); detents yielding up and forward | G10 sweep: run P2 (10 mm) and P3 (25 mm) on the same strike-off setting; expect a P3 stall or P2 double if the height is not a change part |
| F3 | An extra ball is partly seated in the aperture or lodged between the pocket edge and the floor or housing: jam | 6536623 bkgd | Pocket < 2d on every chord; agitator springs | Seed sweep at d ±3% and μ 0.3–0.6. Log the body pair carrying the max force at each stall (pocket edge vs floor-aperture edge). |
| F4 | Capsules build on one another and arch over the pockets; the pockets run empty | 2990975 bkgd, FIG. 6 | Yielding agitators on the hub | P5 capsule run, S2: count zeros. Arch detector = balls within 3 diameters of the throat with zero velocity for more than 1 s. |
| F5 | Large, irregular or soft articles are not free-flowing; rigid agitators cut them | 2990975 bkgd | Compliant wire agitators | P7 irregular hulls: zero rate plus peak contact force on payload bodies (damage proxy) |
| F6 | A rigid deflector bar cracks or opens capsules; ejector spring coils snag items | 6182859 bkgd | Flexing deflector with rolling sleeves | Peak contact force on each payload body; flag above a damage threshold (ASSUMED) |
| F7 | A rider item on top of the seated item follows it down: double | 6182859 FIG. 3–6 | Upper holder spring at rider height | P5/P6 run: tag "double where the second unit's centre was above the wheel top at the aperture" |
| F8 | Elongated capsules with protrusions wedge in the pocket or chute | 2880906 bkgd | Orienting collector channels | P5 at random initial orientations: stall count; orientation angle at pocket entry |
| F9 | Machine works only for a narrow size range; adapting means a new machine | 4534492 bkgd | Change-part plate stack | G10 itself: list the parts that differ between payload configs; more than one is a fail |
| F10 | An item stuck in a container is carried past the aperture and crushed against the exclusion shell | 4534492 text | Yielding notches on both sides of the shell | Glue-test: a sticky friction seed (μ = 0.9 on one payload) or an oversize unit; measure torque on the second pass |
| F11 | Debris or broken bits enter the gear train | 4534492 curb 109 | Curb ring | Not simulated (R0); note it as a build rule |
| F12 | Balls and charms stick together in the jar; no feed | 3028049 bkgd | Screw-coil agitator; spring knocker into the chute | High-friction seed (μ 0.6) at full fill: feed rate vs fill level |
| F13 | A product jam stalls the vend motor; the operator does not know | 6182861 | Vend confirmation sensor plus telemetry | G8 mock: scripted jam, so `control.py` must answer JAM, not hang |
| F14 | A jam breaks the gearbox before the motor stalls | 5172605 bkgd | Gear train designed to stall the motor first | G4/G5: peak axle radial force at stall must be below the LEGO limit; the slip clutch torque must be below the stall |
| F15 | Items interlock in the hopper and stop feeding; forceful dislodging makes crumbs | 9980463 bkgd | Torsion-spring agitator, reed sweeper, reverse 30–180° on overcurrent | Open-loop G9 run with the reverse-retry controller: unrecovered jams per 100; payload-crush proxy |
| F16 | A half-entered lentil is sheared at the slot edge | 5603429 FIG. 8C | Tapering slot cams it back | P4 run: contact force at the slot edge during the pitch; doubles of flat-stacked lentils |
| F17 | Track or wheel misalignment between stages | 5833117 | Insert deflector aligns the track | Cascade species only: queue-to-pocket transfer failures |
| F18 | Fines and broken product from paddles and gates | 11089894, 5685435 | Gentle paddles; fines separator | Damage proxy as F5/F6 |

---

## 6. What the breeder should take from this track

1. **The industry already solved universality with one change part.** The pocket plate (4534492 plate 98, 6536623 drop-in wheel, 3028049 replaceable cup) or the strike-off height (5191998 ring 60). G10 should reward species that keep the strike-off, agitator and drive fixed and swap only a pocket disc.
2. **One-at-a-time is always two parts.** A pocket that holds one, plus a strike-off that stops everything else. A unit whose P names only the pocket is half a genome.
3. **Lentils and capsules want an orienting stage before the pocket:** a tapering slot (5603429) or a channelled cone (2880906). A sphere-only wheel will fail P4 and P5 on orientation, not on size.
4. **Use the motor protocol for the phone loop:** encoder home pitch, current trichotomy, reverse 30–180°, stall before break. It is all text-sourced.

## Could not (summary)

- Read the detailed descriptions of image-only 9607465, 10380833, 11089894 and 5685435: tesseract was too slow on huge pages.
- Find dimensioned drawings of real Oak, Northwestern or Beaver wheels (no service manuals in this track).
- See sheets 3–5 of 3822004, sheets 2–3 of 3783986, sheets 5–7 of 5452822, or most sheets of 6008597 and 6241123.
- Open any forward citation newer than 2003 in the classic-wheel line. Forward search on Google Patents is blocked; WebSearch "cited by" returned nothing usable in the time spent.
- Torque or force numbers: no patent in this track states drive torque for a vending wheel.
