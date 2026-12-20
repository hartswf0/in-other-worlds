# Forage 2 · Patents · Universal / bulk dispensers (track `patents-universal`)

Forager, LEONIDAS BREEDER. Date 2026-12-20. Track 1 (patents) aimed at track 6 (universal dispensers).

Covered: rotary airlocks and valves, screw feeders, cereal and dry-food paddle wheels, pet feeders, bulk-vending brush wheels, vending helix coils, vibratory bowls, combination weighers and adjustable-volume cup fillers. For each, the card gives its shape envelope and its change part.

Tags used below:
- **OPENED+DWG**: PDF downloaded; the claims, background or description were read; the drawing sheets were rendered and looked at.
- **TEXT**: text read, drawings not looked at.
- **[snippet]**: search-result text only.
- **ASSUMED**: neither a source nor a measurement.

---

## 1. Reach report

**What worked**
- `patentimages.storage.googleapis.com/pdfs/US<n>.pdf` served 32 of 34 requests (the two failures returned an XML error page). Old OCR'd grants came with a usable text layer.
- `image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/<n>` served the other two (US 11,553,691 and US 10,781,008), plus US 11,219,329. These three modern PDFs are **image-only**, with no text layer.
- WebSearch found the leads. Most of the genealogy came from the "References Cited" blocks of the PDFs I opened.

**What did not work, or was not tried**
- Following the conductor's instructions, I did not touch patents.google.com, espacenet or freepatentsonline.
- `tesseract` is installed but was far too slow here. The image-only pages are 2560×3300 pt, and OCR of one page did not finish in 100 s, so I killed it. For those three PDFs I read the **drawing sheets** and the **first text column** visually, from a low-resolution montage (US 11,553,691 col. 1–2). Their claims and full description are **not read**.
- US 11,219,329 (sugar auger) gives "1 gram of sugar per rotation of the auger". That figure comes from the search snippet only, so it is **[snippet]**.
- The previous attempt left nothing under `media/patents-universal/` (empty directory). Everything here is new.

**Media**
- `media/patents-universal/raw/`: PDFs plus `pdftotext -layout` .txt files (28 MB).
- `media/patents-universal/png/`: the 32 drawing sheets I looked at (unviewed renders deleted).
- Total about 30 MB.

**Totals**
- **22 patents OPENED+DWG.**
- 2 TEXT only: US 4,427,135 (sibling of 4,427,136) and US 5,833,097 (background only).
- Downloaded but **not read**, so they count for nothing: US 6,241,123, 7,066,348, 7,367,471, 3,224,553, 2,654,465, 4,534,429, 6,182,859, 5,630,691 (abstract only: seals), 10,781,008, 4,957,219, US 2010/0237267.

**Could not**
- Track forward citations ("cited by"). I made no forward searches for lack of time, so the genealogy below is backward-only.
- Read the claims of the image-only patents.
- Get any drive torque value from any of these patents: none of them states one.

---

## 2. Patent table

All 22 below are OPENED+DWG. "One-at-a-time principle" means the geometric reason that one dose or one article leaves per actuation.

| # | Patent | Year | Title / assignee | Figures read | One-at-a-time principle (one line) | Jam it claims to fix (from its background) |
|---|---|---|---|---|---|---|
| 1 | US 3,574,411 | 1971 | Side inlet rotary valve / Sprout, Waldron | FIG. 1 (sheet 1) | Vane rotor, 8 vanes (counted, FIG. 1), fed from the side on the rising side through a trough at about 45°. The pocket fills only to the material's angle of repose 94, so its level 96 settles *below* the vane edges 28 before they pass shoulder 98. | "Top inlet-type rotary valve cannot be satisfactorily used with the more fragile granular materials because of the tendency of the materials to shear between the edges of the vanes and the wall of the casing." |
| 2 | US 4,427,136 | 1984 | Rotary valve / Hylsa (MacKay, Garcia) | FIG. 2, FIG. 5 | Drum rotor with 8 pockets (4 closed 44–50 and 4 open 52–58; FIG. 5 variant with lipped pockets 102). The rotor is *undersized*: annular gap 68 is **> 2 × mean particle diameter** (stated). Inlet 28 and outlet 30 are laterally offset from shaft 22. Adjustable baffle shoe 72/75 plus flap 92 close the gap on the up-turning side. | Pellets "squeezed between the radially outward portions of the rotor blades and the inner end of the inlet conduit"; packing at the pocket bottoms near the centre. |
| 3 | US 6,206,247 | 2001 | Rotary valve for particulate materials / Young Industries | FIG. 5, 6, 7, 8, 9 | Pockets 28 sit under inlet 14. Guide passage 30 (wall 31) at the **leading side of the inlet** collects material that would be pinched and leads it sideways into a second pocket set 29. Baffle 48 has its lower edge 49 spaced above the vane tips. | Large particles "drawn by the rotors between ends of the rotor vanes and the cylindrical wall … shearing … or … jamming of the rotor". |
| 4 | US 6,966,466 | 2005 | Rotary airlock valve / ASJ Holding | FIG. 2a, 2b, 3 | Pockets 18 are cut into a solid drum rather than built from vanes. They taper outward (trailing edge 75–100% of cylinder width; side-wall taper > 2°, stated). In FIG. 3 the leading edges 25a, 25b … are **staggered** along the axis. | Wear and gas blow-through; concentrated wear at one edge line. |
| 5 | US 5,655,853 | 1997 | Vertical-shaft airlock / Wormser Systems | FIG. 3A–3C, 13, 14A, 14B | Vertical shaft; axial pockets 17 between blades 39 in an annular rotor, much like a coin plate. At the trailing edge of the inlet, **brush 166 then knife 167** (knife clearance "a few thousandths of an inch", relief angle 168) sweep particles off the blade tops into the pocket before the blade passes under the cap. | "Rotor crunch": solids that fall onto the blades at the inlet are pinched between blade and casing "as the blade leaves the inlet opening". Damp powders wedge into pocket corners. A torque-limiting clutch plus a proximity sensor on sprocket 62 stops the drive on a jam. |
| 6 | US 4,511,067 | 1985 | Particulate material dispensing device / Martin, Barner, Martin | FIG. 1, 2, 3, 4, 7 | Star-wheel rotor R with about 6 webs 41 (counted, FIG. 4) **floats** in an open-top semi-cylindrical chamber C. A ribbon spring S (60–63) presses it down onto the discharge opening O and also agitates the load on each stroke. Blocks 80 (FIG. 7) inserted in the pockets reduce the pocket volume. | Prior dispensers with "fixed working clearances … highly subject to being fouled and jammed by particulate that has degraded and welded together". If the rotor rides up on stuck material, metering is lost. |
| 7 | US 6,964,355 | 2005 | Dry food dispensing system / Landau (Gold, Levy) | FIG. 2 (sheet 2) | Silicone-rubber paddle wheel 32: 6 curved flexible paddles 38 at 60° around hollow core 40. Wheel diameter equals the neck diameter (80 mm for cereal, stated), so the wheel itself is the seal. One compartment 39 per 60° of handle turn. | Bulk food dispensers "cause considerable breakage and crushing of fragile foods"; those suited to cereal "have a tendency to become jammed". |
| 8 | US 6,988,465 | 2006 | Automatic pet food dispensing device / S. H. Park | FIG. 2, 6, 7, 8 | A vertical shaft 40 in a round pipe 30 carries ≥ 2 discs 38. Each disc has a 90° arc recess 44 (α ≈ 90°, stated). The recesses are 180° apart and the discs about 1.5 in apart (stated). This forms a rotary two-gate airlock with no shear edge across the flow. FIG. 9/10 variant: perimeter grooves 46 let crumbs escape. | Prior feeders "subject to either food jams or crush especially in the places where the pet food enters or dispenses due to the use of augers". |
| 9 | US 11,553,691 | 2023 | Anti-stuck pet feeder | FIG. 3, 7, 9, 11, 12 (drawings only; col. 1–2 read visually) | Vertical-axis rotor 300: main body 310 with blades 320 on its side wall. A fixed **anti-stuck comb** 150 (back 151, teeth 152–155) has its teeth close to the blades. The comb "hinder[s] the passage of grain scattered over the blades, flattening the grain between the blades", which controls the dose. A jammed-grain detecting element sits in the outlet channel. | Existing pet feeders "easy to jam … cannot feed quantitatively". |
| 10 | US 8,893,654 | 2014 | Rotary feed dispensing apparatus (game feeder) | FIG. 3a, 3b | Impeller body 52 with **hinged end portions 54**. Centrifugal force holds them extended. An obstruction folds them back, and they re-extend once it clears. | Clumpy feed or foreign objects jam the impellers "which, in turn, may cause the motor to burn up". |
| 11 | US 7,178,697 | 2007 | Agitator assisted bulk product dispenser / Trade Fixtures | FIG. 1, 2A | Gravity bin with a pivoting door 22. Sawtooth agitator 26 (faces 36) slides on sloped floor 28, linked to the door by link 30. Baffle plate 38 is **set in one of 5 indexed heights** (projections 50, numbered 1–5), which sizes opening 24 for each product. Choosing link hole 42 or 44 reverses the agitation direction. | Gravity bins fail on "sticky products, such as dried fruits and gummy candies or bulk materials that tend to bridge over the dispensing area, such as ground foods and wrapped candies". A "logjam" spans the opening. |
| 12 | US 4,561,572 | 1985 | Apparatus for dispensing bulk goods / SIG | FIG. 1, 2, 3 | Not a meter: anti-jam funnel conditioning. A flat 4-blade rotor 20 sits flush with one planar funnel wall 14 (in bay 14′ in FIG. 3), so it never narrows the throat. The outlet is narrowed only "to at least the largest predictable surface extension of pieces". | Large, fragile blocks (compressed cornflakes, 4 × 2.5 × 2 cm, stated) jam in the narrowing funnel. The prior "breaker wing" (helical wire at about 200 rpm) strikes and breaks them. |
| 13 | US 2,990,975 | 1961 | Vending machine / R. H. Sereno | FIG. 3, 5, 6 | Coin-plate wheel 38 with 3 pockets 40, each "sized to accommodate one capsule C" (stated). Brush 60 wipes the wheel top. **Resilient agitators** 44 (coil-spring arms 46 on wire stems 48) rise from the wheel hub into the load. | Large, irregular or non-smooth articles bridge or arch over the pockets. The owner had to "open the machine and agitate or break up the arched or clustered articles by hand". |
| 14 | US 5,191,998 | 1993 | Brush housing for bulk vendor / J. W. Schwarzli | FIG. 2, 3, 5 | Wheel 10 with 3 open-bottom containers 12 over aperture 18. Frustoconical tension-spring brushes 40 are hooked at both ends: housing 42 at the outside, an **adjusting ring 60 on a notched bushing 52/54** at the inside. Moving the ring to another notch changes the brush height for the article size. | Brushes anchored at one end only are pushed down by the load, so extra articles leak ("greater number of articles being dispensed"). A fixed brush height "will not readily dispense larger articles and will tend to over-dispense smaller articles". |
| 15 | US 4,600,119 | 1986 | Helical coil dispensing machine apparatus / W. L. Olson | FIG. 1, 2, 3 | One item is loaded in each coil space of spiral 33 on a removable tray 45. **Cam 17 with notch 19 opens snap switch 23 after exactly one revolution**: one item per vend without sensing the item. | Prior small-item dispensers "mechanically very intricate … subject to frequent failure". |
| 16 | US 4,240,563 | 1980 | Auxiliary dispensing unit for spiral vendor / Gross-Given | FIG. 1, 2, 3 | Replaceable insert trough 62 narrows the channel; a smaller-diameter coil 82 replaces the standard coil 14. Thin gum and mint packs then vend one per full revolution. | An axial divider in the coil (Wittern 3,929,255; Pitel 3,935,966) "could jam or interfere with the rotation of the coil" when the coil sags, and forces a half-revolution vend. |
| 17 | US 4,312,460 | 1982 | Helical vending machine / D.O.V.E. Equipment | FIG. 1–6 | Flat divider 24/41 inside helix 23 is **rotatable from horizontal to vertical**, which sets the width of side compartments A and B. Spring 46 holds the indexed angle. Pin 39 holds the last convolution down; lip 41 of member 40 cams the last package back. | Products driven beneath the helix "thus jamming the vending system". Small packages wedge in the discharge. |
| 18 | US 5,101,961 | 1992 | Feeding screw / Jenike & Johanson | FIG. 1 (prior art), 2, 3 | Constant-pitch flights 70 on a shaft of stepped decreasing diameter (sections 52–68). Each pitch adds an equal volume, so the screw **draws uniformly along the whole hopper slot**. "Smallest practical pitch is one half a screw flight diameter" (stated). | A constant-pitch, constant-diameter screw under a long outlet draws only from the back, leaving dead zones (funnel flow). Pitch fabrication tolerance (0.375 in, stated) scrambles volume-per-pitch. |
| 19 | US 11,219,329 | 2022 | Sugar dispenser with auger / Marmon Foodservice | FIG. 2, 3, 5, 7 (drawings only) | Inclined auger 32 in tube 30. Flight 36 has increasing pitch (43). It lifts from the hopper floor through window 40 to outlet 38 above the pile, so nothing free-falls to the outlet; dose per revolution. "1 g per rotation" is [snippet]. | (background not read: image-only) |
| 20 | US 2,540,259 | 1951 | Volumetric package filling machine / L. M. Haugen | FIG. 1–5 | 4 cylindrical sleeves 16 telescope between sockets 17 on bottom plate 18 and tubes 19 on top plate 20. They slide over a fixed table 14 that is the floor of each cup. A **modified Geneva movement 38** indexes a quarter turn per cycle: one cup fills under hopper 12 while the opposite one empties at spout 15. Cup volume is set by table height: bayonet collar 24/25 for coarse steps, threaded sleeve 29 for fine. | Volume change previously "required laborious and slow running of a threaded collar". |
| 21 | US 3,114,448 | 1963 | Vibratory parts feeding device / U.S. Industries (Boris) | FIG. 1, 2, 3 | Bowl in two parts: a stock base bowl 11, and a bolt-on **orienting section** 19 carrying track segment 18, adjustable-width plate 36, hold-down blade 48, air jet 50 and sloped reject section 53. Only parts that fit the track width stay on; the rest fall back into the bowl. | Every new part shape needed a new machined bowl; scrapping and re-tuning (resonance shifts with bowl mass). |
| 22 | US 4,609,058 | 1986 | Combination weigher / Ishida | FIG. 1 (prior art), FIG. 2 | Vibratory dispersion cone 11 feeds radial troughs 12a, then pool hoppers 12b, then weigh hoppers 12d with load cells 12e. A computer chooses the subset closest to the target (n = 10 heads gives 2ⁿ − 1 = 1023 combinations, stated). **Sensor-based, not geometric.** | A malfunctioning head halted the whole weigher; the patent excludes it and runs on. |

Text-only extras (not counted as read):
- US 4,427,135: MacKay's sibling of #2, same alternating open/closed pockets; abstract read.
- US 5,833,097: background only. It says rotary measuring valves "rely on passive loading of a fixed volume chamber with the impetus of gravity" and cites 4,511,067 (fixed chambers, count of chambers varies the dose) and 5,375,744 (adjustable chamber "at the sacrifice of reliability").

---

## 3. Genealogy (backward citations read off page 1 of each opened PDF)

`A <- B` means B cites A. ✓ = opened here; ✗ = not opened.

```
POCKET ROTOR / AIRLOCK LINE
  Raymond 1,437,863 (1922) ✗ , Hogin 2,663,465 (1953) ✗
      └─<- 4,427,135 ✗(text)  ── sibling ──  4,427,136 ✓ (1984, oversize gap > 2d, offset inlet)
                 └─<- 6,206,247 ✓ (2001, leading-edge relief passage)  [also cites Bliss 5,037,014 ✗, Klunger 5,620,116 ✗]
  Oholm 2,886,216 ✗ ... Vogt 3,399,931 ✗
      └─<- 3,574,411 ✓ (1971, side inlet / angle-of-repose fill)          [no link to the MacKay line found]
  Diez 3,995,777 ✗ ... Gerritsen 5,118,224 ✗
      └─<- 5,655,853 ✓ (1997, vertical shaft, brush + knife)  ──continuation──> 5,997,220 ✗
  Hohne 3,195,241 ✗, Mitchell 5,413,256 ✗ ...
      └─<- 6,966,466 ✓ (2005, solid drum, staggered edges)

HOUSEHOLD MEASURING-ROTOR LINE (one shared root)
  Field 2,920,796 (1960) ✗
      ├─<- 4,511,067 ✓ (1985, floating spring-loaded star rotor, pocket blocks)
      │        ├─<- 5,833,097 ✓(text) (1998, sweep-paddle flour dispenser)
      │        └─<- 6,964,355 ✓ (2005, silicone paddle wheel)        [also cites Robbins 4,957,219 ✗]
      ├─<- 5,833,097
      └─<- 6,964,355

GRAVITY BIN LINE
  Elmore 6,182,864 ✗, 6,241,123 ✗(downloaded, unread), Loew 4,903,866 ✗, Morse 4,802,609 ✗ (auger bin)
      └─<- 7,178,697 ✓ (2007, indexed baffle + reversible agitator)

BULK-VENDING BRUSH WHEEL LINE
  Sereno 2,990,975 ✓ (1961, pocket sized to one capsule + spring agitator)
      ├─<- 5,191,998 ✓ (1993, brush height ring = change part)   [also cites Schwarzli 4,534,492 ✗]
      └─<- 6,182,859 ✗ (2001, brush housing cover)

HELIX-COIL VENDING LINE
  Wittern 3,929,255 ✗ (axial divider) , Lotspeich 4,061,245 ✗ , Pitel 3,935,966 ✗ , Wittern 3,908,858 ✗
      ├─<- 4,240,563 ✓ (1980, insert trough + small coil)
      ├─<- 4,312,460 ✓ (1982, rotatable divider) ──<- 7,367,471 ✗ (2008)  <- also cites 7,066,348 ✗
      └─<- 4,600,119 ✓ (1986, cam switch = one revolution)

SCREW FEEDER LINE
  Laidig 4,015,734 ✗ , Olson 4,386,695 ✗ , May 958,965 ✗
      └─<- 5,101,961 ✓ (1992, stepped shaft, uniform draw-down)

VIBRATORY BOWL LINE
  3,114,448 ✓ (1963, bolt-on orienting section) ──<- 3,224,553 ✗ (1965, swappable tracks)

ISOLATES among the opened (citations not followed or not readable):
  4,561,572 (SIG; cites Holzhauer 3,536,235 ✗), 6,988,465, 11,553,691, 8,893,654,
  11,219,329, 2,540,259, 4,609,058
```

**Reading the lineage as prompts**
- **Airlock line:** the inlet edge is the enemy. Make the gap huge (4,427,136), give the excess a place to go (6,206,247), fill from the side and let the material settle below the tip (3,574,411), or wipe the tips before they pass (5,655,853).
- **Household line:** make the rotor *yield*, either by floating it on a spring (4,511,067) or by making the paddles soft (6,964,355).
- **Vending lines:** make the size adjustment one indexed part (brush ring, divider angle, insert trough).

---

## 4. Species cards

LEGO lattice facts used below:
- stud pitch 8 mm, plate 3.2 mm, brick 9.6 mm, Technic hole pitch 8 mm (as in the earlier forage notes)
- gear centre distance = (t1 + t2)/16 studs

Every LDraw ID below was checked in `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`; the first line of each file is quoted in §4.11. LEGO geometry not taken from a patent is **ASSUMED** and needs an arena run.

### Card U1 · Side-entry pocket rotor ("fill to repose, never to the tip")
- **Principle:** a horizontal-axis pocket rotor. Each pocket is sized to cradle **one** article. The inlet opens onto the *rising* side of the rotor, not the top, so an article rolls into a pocket and settles to the pocket bottom before the vane edge passes the casing shoulder. Anything resting on top falls back down the rising slope instead of meeting a closing edge.
  - Source: US 3,574,411 FIG. 1 (inlet trough 62 at about 45°, repose line 94, level 96 below vane edges 28, shoulder 98).
- **Payload envelope:**
  - Patent: "fragile granular materials", any free-flowing grain. For discrete articles (ASSUMED): pocket depth ≥ 1.0 d_max, so the article centre sits ≥ r below the tip circle; pocket width 1.15–1.4 d_max, so it holds one and never two side by side (cf. the forage/granular.md single-file rule w < 2d).
  - Spheres P1–P3 with one insert per size. Lentils and cubes need a flat-bottomed pocket. Capsules need an axial pocket (rotor length ≥ 1.2 × 20 mm), ASSUMED.
- **Drive/load:** not stated in the patent (gear motor 44 with chain sprocket 50).
- **Failure modes and cures:**
  - Shear at the inlet edge on a top inlet. Cure: side inlet on the rising side (3,574,411).
  - Pinch on the up-turning side. Cures: an adjustable baffle shoe closing the gap there (4,427,136 FIG. 2: 72/75/92), or a relief passage at the inlet's leading edge feeding a second pocket ring (6,206,247 FIG. 8–9: 30/31 to pockets 29).
  - Guillotine edge. Cure: stagger the edge along the axis (6,966,466 FIG. 3: 25a, 25b), so an edge never meets a whole row of articles at once.
- **Sensorless?** **Yes**, one pocket per indexed step (60/N degrees for N pockets), with angle from the motor encoder. The risk is zero dispenses (empty pocket), not doubles, because pocket geometry caps the count at one.
- **Change parts:** a **pocket insert** (a spacer block glued in each pocket: 4,511,067 FIG. 7 blocks 80). Change part = the whole rotor drum for each size class, or one insert set per class.
- **LEGO translation (geometry ASSUMED):**
  - End shrouds: two **3649** "Technic Gear 40 Tooth" (pitch Ø 40 mm) on a **3707** "Technic Axle 8".
  - 4–6 vanes from **32316** "Technic Beam 5", pinned between the shrouds. For a 16 mm ball, the pocket between vanes is 2 studs (16 mm) wide and ≥ 2 studs deep: tip circle Ø ≥ 5 studs.
  - Side inlet: a **3039** "Slope Brick 45 2 x 2" ramp entering at shaft height on the rising side. The casing above top dead centre is a closed wall of **3703** "Technic Brick 1 x 16 with Holes".
  - Drive: **54696** "Electric Spike Prime Medium Motor", **4716** "Technic Worm Gear 2L" to **3648b** "Technic Gear 24 Tooth with Single Axle Hole" (24:1, self-locking, so the rotor cannot be back-driven by the load).
- **Evidence:** US 3,574,411 FIG. 1 · US 4,427,136 FIG. 2, 5 · US 6,206,247 FIG. 5, 7, 8, 9 · US 6,966,466 FIG. 2a, 2b, 3. All OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Build a horizontal-axis pocket rotor whose pockets each cradle exactly one article (pocket width 1.2 d, depth ≥ 1.0 d), and feed it from the SIDE on the rising half of the rotor, never from the top. Make the inlet ramp end at shaft height, so an article must roll down into a pocket and sit below the vane-tip circle before the casing closes over it. Close the casing from 10° before top dead centre to the outlet. Step the rotor exactly 360/N degrees per command with a self-locking worm.

### Card U2 · Oversize-gap undersized rotor (no pinch clearance: either it can't enter or it passes freely)
- **Principle:** the rotor is deliberately *smaller* than the casing. The annular gap is **> 2 × mean particle diameter** (stated, US 4,427,136 col. 2), so an article in the gap is never squeezed: it rolls round with the drum. A baffle shoe on the up-turning side blocks that gap so it is not a free path.
  - Corollary (ASSUMED): every running clearance on the article path must be either < 0.25 d (it cannot enter) or > 2 d (it cannot be squeezed). Never between.
- **Payload envelope:** friable pellets (patent). For the suite, the rule scales directly with d_max of the payload class, ASSUMED.
- **Drive/load:** not stated.
- **Failure modes and cures:**
  - Crush against the inlet wall. Cure: the gap rule.
  - Uncontrolled flow down the gap. Cure: baffle shoe 72 with wear plate 75, adjustable by rods 76/78; pivoted flap 92 at the inlet (FIG. 2).
  - Packing at the pocket bottom. Cure: closed pockets whose floor stays far from the centre (arcuate walls 60–66).
- **Sensorless?** Yes for bulk volume. For discrete units, the leak through the gap can make **free units**, so the gap must be blocked downstream of the inlet (the baffle). Patent: "only a small proportion … flows through the annulus".
- **Change parts:** the baffle shoe position (screw-adjusted). It spans sizes without swapping the rotor.
- **LEGO translation (ASSUMED):**
  - Drum: **2723** "Technic Disc 3 x 3 with Axlehole" stacks as hub. Pockets from **32524** "Technic Beam 7" vanes.
  - Casing radius = rotor tip radius + 2 d (+4 studs for 16 mm balls).
  - Baffle shoe: a **2429**/**2430** "Hinge Plate 1 x 4 Base/Top" pair, hinged against the rotor on the up-turning side.
- **Evidence:** US 4,427,136 FIG. 2 and FIG. 5, OPENED+DWG. Sibling US 4,427,135 is TEXT.
- **PROMPT FRAGMENTS:**
  > Apply the clearance rule to every gap a ball can reach: a gap is either smaller than a quarter ball diameter (the ball cannot enter) or larger than two ball diameters (the ball cannot be squeezed). Never build a gap between those sizes. If a large gap would let balls bypass the pockets, close it on the up-turning side with a hinged shoe that rests lightly on the rotor rim.

### Card U3 · Floating, spring-loaded pocket rotor (yield, don't jam) with pocket-volume blocks
- **Principle:** a star-wheel rotor with about 6 webs (counted, FIG. 4) lies *unbearinged* in an open-top semi-cylindrical cradle. A ribbon spring presses it down onto the discharge slot. A web edge over a trapped article lets the rotor **lift against the spring** instead of stalling. The same spring wiggles on each actuation and agitates the load (US 4,511,067 col. 7–8, FIG. 4: R, 41, C, O, S/60–63).
- **Payload envelope:** patent: powders, granules, "kibbled pet food". For spheres 10–25 mm the spring lift must exceed 1 d_max (ASSUMED).
- **Drive/load:** manual crank in the patent. No torque stated.
- **Failure modes and cures:**
  - Fixed clearances foul with lumps. Cure: float plus spring.
  - Rotor rides up permanently on stuck material. Cure: the spring holds it seated; the web edges 47 scrape the chamber.
- **Sensorless?** Yes: one pocket per 60° step. **Risk:** when the rotor lifts it may pass 2 articles. Mitigation (ASSUMED): a limit stop so lift ≤ 0.5 d, enough to release a pinch but not to pass a second ball.
- **Change parts:** **pocket blocks 80** (FIG. 7), held in each pocket by adhesive or fasteners. This is the textbook pocket insert: one part type per payload class.
- **LEGO translation (ASSUMED):**
  - Rotor axle ends ride in vertical slots: two **3703** "Technic Brick 1 x 16 with Holes" stood upright, giving an 8 mm hole pitch for slot guides.
  - Downforce from a **41355-f1** "Technic Shock Absorber 9L Spring Hard (Extended)" or a rubber band on **41752** "Technic Rubber Band Holder Small with Pinholes".
  - Pocket blocks: **3023** "Plate 1 x 2" stacks, or **3062b** "Brick 1 x 1 Round with Hollow Stud", pinned into the pocket floor.
  - Drive through a **4716** worm on a pivoting gearbox, so the floating axle still meshes (ASSUMED: needs a sliding axle joint).
- **Evidence:** US 4,511,067 FIG. 1, 2, 3, 4, 7, OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Do not bearing the metering rotor rigidly: let its axle ride in vertical slots and press it down onto the outlet with a spring, so a ball trapped under a vane lifts the rotor a few millimetres instead of stalling the motor. Put a hard stop on the lift at half a ball diameter. Make the pocket volume adjustable with snap-in filler blocks, one block set per payload class: this is the single change part.

### Card U4 · Compliant paddle wheel (soft vanes, hinged tips, and a stripper comb)
- **Principle:** the vanes themselves bend. US 6,964,355 (FIG. 2):
  - 6 silicone paddles 38 at 60°; wheel Ø = neck Ø = 80 mm (stated), so the wheel is its own seal.
  - Each 60° of turn hands one compartment 39 from hopper to spout. An article caught at the edge is passed by paddle deflection, not by shear.

  Variants:
  - US 8,893,654 FIG. 3a/3b: **hinged tips 54** fold back when obstructed and re-extend.
  - US 11,553,691 FIG. 7/9: a **fixed comb 150** with teeth close to the rotor blades 320 levels the heap on each blade, so only what lies *between* the blades passes.
- **Payload envelope:**
  - Patent: breakfast cereal at 80 mm wheel. "Increasing or decreasing the angle between adjacent paddles" for coffee, soup, almonds (stated).
  - Suite: compliant vanes are the best candidate for P6 cubes and P7 irregulars, which jam rigid edges (ASSUMED).
- **Drive/load:** handle 22 (manual). 8,893,654: motor 40, no torque stated.
- **Failure modes and cures:**
  - Crushing fragile pieces. Cure: soft vanes.
  - Jams. Cure: vanes yield.
  - Clumps that would burn the motor. Cure: hinged tips (8,893,654).
  - Grain piled on blade tops gives overfeed. Cure: comb (11,553,691).
- **Sensorless?** Yes for one compartment per step. A soft vane can let a **second** article squeeze past (a double), so the vane stiffness must hold one ball against the head of the load. The arena must measure this.
- **Change parts:** the wheel (6 paddles for big pieces, more paddles for small). One part, a wheel swap.
- **LEGO translation (ASSUMED):**
  - Flexible paddles from **32580** "Technic Axle Flexible 7", bent between a hub and the rim; or **73590b** "Hose Flexible 8.5L with Tabs".
  - Hinged tips: **44301a**/**44302a** "Hinge Plate 1 x 2 Locking …" (holds angle under load, yields under a jam). For a spring return, a **2429**/**2430** hinge plus rubber band on **41752**.
  - Stripper comb: a row of **6558** "Technic Pin Long with Friction and Slot" in a **3703** beam, pins pointing at the vanes at 0.25 d clearance.
- **Evidence:** US 6,964,355 FIG. 2 · US 8,893,654 FIG. 3a, 3b · US 11,553,691 FIG. 3, 7, 9, 11, 12. All OPENED+DWG; 11,553,691 claims not read.
- **PROMPT FRAGMENTS:**
  > Make the metering vanes compliant: each vane is a flexible axle or a hinged flap that holds one ball against the weight of the hopper, but folds when a second ball or a hard piece is caught at the casing edge, then springs back. Above the wheel, fix a comb of pins pointing at the vanes, so anything heaped on a vane top is combed back into the hopper and only the ball cradled between two vanes leaves. Swap the whole wheel (fewer, bigger cells or more, smaller cells) as the one change part.

### Card U5 · Coin-plate with brush strike-off and a height-indexed brush ring (bulk vending, vertical shaft)
- **Principle:** a horizontal plate (wheel 10) carries 3 open-bottom pockets 12 (FIG. 5) over a fixed floor with one aperture 18. Spring brushes 40 lie across the plate just before the aperture. An article seated in a pocket passes **under** the brushes. Anything above the pocket is **deflected over** them and back into the bin (US 5,191,998 col. 2–3, FIG. 2, 3, 5).

  Industrial twin: US 5,655,853 FIG. 14A, vertical-shaft airlock, does the same with **brush 166 then knife 167**.

  Ancestor: US 2,990,975 FIG. 3, 3 pockets each "sized to accommodate one capsule", brush 60, plus resilient spring agitators 44/46/48 on the hub that reach into the load against arching.
- **Payload envelope:** patent: gumballs, capsule toys, confections. The brush height is set "to accommodate the specific size of the articles". Pocket = one article (2,990,975). Covers spheres directly; lentils, cubes and capsules if the pocket is shaped to them (ASSUMED).
- **Drive/load:** coin gear, one full revolution per coin (5,191,998 col. 2). No torque stated.
- **Failure modes and cures:**
  - Brushes anchored at one end only are forced down by the load and pass extra articles. Cure: anchor both ends (outer hook 44, inner hook 48 on ring 60).
  - Fixed height starves large articles and over-dispenses small ones. Cure: the adjustable ring.
  - Arching over the pockets. Cure: spring agitators on the wheel hub (2,990,975).
  - Rotor crunch on the blade tops. Cure: brush first, then a stiff knife with a relief angle (5,655,853).
- **Sensorless?** **Yes.** One pocket per 360/3 = 120° (or per full turn if the aperture only meets one pocket per turn). The brush makes "one" robust against load head.
- **Change parts:** **one indexed part, the brush ring notch** (bushing 52 with notches 54). The pocket plate is the second candidate. The patent shows one plate serving several sizes by brush height alone.
- **LEGO translation (ASSUMED geometry):**
  - Plate: **18938**/**18939** "Technic Turntable 60 Tooth Top/Bottom" carrying a **3958** "Plate 6 x 6" deck with pocket holes framed by **3023** plates.
  - Brush: **32580** "Technic Axle Flexible 7" or **73590b** "Hose Flexible 8.5L with Tabs", clamped at both ends. The outer end goes in a **3703** beam hole; the inner end goes in a central hub whose height steps in **3023** "Plate 1 x 2" increments (3.2 mm per step = the indexed ring).
  - Agitator: **2711** "Technic Rotor 2 Blade with 2 Studs" on the plate axle.
  - Drive: **54696** through **3647** "Technic Gear 8 Tooth" to the 60-tooth turntable (7.5:1).
- **Evidence:** US 5,191,998 FIG. 2, 3, 5 · US 2,990,975 FIG. 3, 5, 6 · US 5,655,853 FIG. 3A–C, 13, 14A, 14B. All OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Meter with a horizontal turntable plate whose through-pockets each hold one ball over a fixed floor with a single exit hole. Just before the exit, stretch two flexible strike-off members across the plate, clamped at BOTH ends, at a height of pocket depth + 0.1 d, so a seated ball passes under and any ball riding on top is pushed back into the hopper. Make that strike-off height the one change part: a hub that steps up or down by one plate (3.2 mm) per payload class.

### Card U6 · Helix coil with pitch, divider or insert as the change part, and a one-revolution cam
- **Principle:** each convolution space holds one article, and one coil revolution pushes the front article off the end. The count comes from **cam 17 with notch 19 tripping snap switch 23 after exactly one revolution** (US 4,600,119 FIG. 1). That cam reads the drive, not the product, so G9 still holds.
- **Payload envelope:**
  - Standard coil for snack packs; a smaller coil 82 inside insert trough 62 for thin gum and mint packs (US 4,240,563 FIG. 1, 2).
  - A rotatable divider 24 changes compartment width continuously from horizontal (narrowest) to vertical (widest) (US 4,312,460 FIG. 3, 4, 6).
  - For the suite: articles must be **loaded** one per pitch (4,600,119: "each coil … loaded with one item"). Gravity bulk feed into a helix needs a separate singulator. As a bulk meter (screw-in-trough under a hopper) it becomes Card U7.
- **Drive/load:** a motor rotates one turn per vend. Torque not stated.
- **Failure modes and cures:**
  - Products driven under the coil. Cure: pin 39 holds the last convolution down (4,312,460).
  - Small packages wedge at the discharge. Cure: lip 41 cams them back.
  - An axial divider jams a sagging coil and halves the vend angle. Cure: insert trough plus smaller coil (4,240,563).
  - Rear coil wobble. Cure: clip 200 holding the rearmost convolution off the floor (4,312,460 abstract).
- **Sensorless?** **Yes** (cam on the drive). Pre-loaded, it is exact. Under a hopper it is a screw feeder (zeros and doubles possible).
- **Change parts:** coil pitch and diameter (swap coil plus insert as one tray: 4,600,119's removable tray 45), or **the divider angle** (4,312,460), a single adjustable part spanning widths.
- **LEGO translation:** LEGO has no coil spring of vending scale, so a true helix is **not lattice-legal**. An approximation (R0, ASSUMED): a "stepped helix" of **2711** "Technic Rotor 2 Blade with 2 Studs" or **60483** "Technic Beam 2 Liftarm" fingers on a **3707** axle. Each finger is rotated by the axle's 90° index, giving 4 fingers per pitch and pitch = 4 × finger spacing. The count cam is **6575a** "Technic Cam with Narrow Slit and Recessed Axlehole", which could press a SPIKE force sensor as the drive-side "one revolution" switch; or simply Pybricks `run_angle(360)` on **54696**.
- **Evidence:** US 4,600,119 FIG. 1, 2, 3 · US 4,240,563 FIG. 1, 2, 3 · US 4,312,460 FIG. 1–6. All OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Advance the queue with a rotating helix whose every pitch space holds one ball, and stop after exactly one revolution measured on the drive (a cam or the motor encoder), never by watching the ball. Make the pitch space adjustable with one part: a flat divider plate inside the helix that rotates from horizontal to vertical in indexed steps. Hold the last turn of the helix down with a fixed finger, so no ball can be driven underneath it.

### Card U7 · Variable-volume feed screw (uniform draw-down, dose per pitch)
- **Principle:** a screw under a slot-shaped hopper outlet. Each pitch adds the same volume (constant pitch on a stepped, shrinking shaft, US 5,101,961 FIG. 2: sections 52–68; or growing pitch, FIG. 1 prior art), so the screw **draws from the whole hopper length**, not just the back. The dose is one pitch-volume per revolution.
  - Inclined variant: US 11,219,329 FIG. 3/5. The auger lifts from the hopper floor through window 40 to an outlet 38 *above* the pile, so nothing free-falls past it.
- **Payload envelope:** "smallest practical pitch is one half a screw flight diameter" (stated). For discrete articles (ASSUMED): pitch ≥ 1.3 d_max and flight depth ≥ 1.0 d_max, so an article sits in one pitch without bridging two.
- **Drive/load:** not stated.
- **Failure modes and cures:**
  - Funnel flow and dead zones above the front of the slot. Cure: increasing capacity per pitch.
  - Pitch tolerance (0.375 in) breaks the volume law. Cure: stepped shaft instead of variable pitch.
  - Augers crush and jam kibble at entry and exit (6,988,465 background). Cure: inclined auger with a lift section, or Card U8 instead.
- **Sensorless?** Yes for volume. For discrete count, **no** in general: a pitch can hold 0, 1 or 2 balls. It becomes yes only when pitch and channel are sized so the channel is single-file (w < 2d) and the pitch < 2d (ASSUMED).
- **Change parts:** the screw (pitch) as one part.
- **LEGO translation:** an auger is not native at 10–25 mm scale. Approximate with Card U6's stepped helix inside a channel of **3703** beams, inclined on **3039** slopes (ASSUMED, R0).
- **Evidence:** US 5,101,961 FIG. 1, 2, 3 · US 11,219,329 FIG. 2, 3, 5, 7. OPENED+DWG; 11,219,329 text not read.
- **PROMPT FRAGMENTS:**
  > If you use a screw, incline it and lift balls up out of the hopper to an exit above the pile, so the exit is never under a standing column of balls. Size the screw channel single-file (inner width below 1.4 ball diameters) and the pitch below two ball diameters, so each pitch carries at most one ball. Make the pitch grow toward the exit so the screw draws evenly from the whole hopper floor.

### Card U8 · Stacked notched-disc escapement (vertical-shaft two-gate airlock)
- **Principle:** two or more discs on one vertical shaft inside a round tube, each with an **α ≈ 90° notch**, the notches **180° apart**, discs about 1.5 in apart (stated, US 6,988,465 col. 3–4, FIG. 2, 7, 8).
  - The upper notch admits load into the space between the discs; the lower notch, half a turn later, releases it. **The tube is never open straight through**, and no edge cuts across a falling column (the disc faces are horizontal).
  - Stirring comes for free: the rectangular shaft 40 and its loosely seated end 50 rattle the load.
  - FIG. 9/10: perimeter grooves 46 let crumbs fall through instead of jamming.
- **Payload envelope:** pet kibble (patent). For discrete units (ASSUMED): disc gap = 1.1 d_max, so the inter-disc chamber holds a single layer, and notch chord ≥ 1.3 d_max. Then one article per half-turn *if* the chamber sector under the notch holds one: notch area ≈ one article footprint.
- **Drive/load:** bevel gears 16T:48T = 3:1 (stated). No torque.
- **Failure modes and cures:**
  - Auger jams and crush. Cure: discs instead of a screw.
  - Crumbs wedging at the rim. Cure: grooves 46.
- **Sensorless?** **Yes**: one dose per revolution, set by notch sector × disc gap. To count discrete balls, notch and gap must admit exactly one (arena to test).
- **Change parts:** **the upper disc** (notch angle sets the dose) or the disc spacer. One part.
- **LEGO translation (ASSUMED geometry, IDs verified):**
  - Each disc: **3** × **30565** "Plate 4 x 4 Corner Round" (radius 4 studs = 32 mm) on a **4032a** "Plate 2 x 2 Round with Axlehole". This is a 270° disc with a 90° notch, exactly α = 90°.
  - Discs on a **3707** "Technic Axle 8", spaced by **3713** "Technic Bush with Two Flanges" plus plates to 1.1 d.
  - Drive: **54696** with **6589** "Technic Gear 12 Tooth Bevel" pairs.
  - Tube: walls of **3062b** round bricks or **3941** "Brick 2 x 2 Round without Reinforcement" rings around the 64 mm disc.
- **Evidence:** US 6,988,465 FIG. 2, 6, 7, 8, OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Build a vertical-shaft escapement: two horizontal discs on one axle inside a round tube, each disc a full circle with one 90° notch, the upper notch 180° ahead of the lower. Space the discs 1.1 ball diameters apart, so the chamber between them holds a single layer, and size the notch to admit one ball. Each half turn admits one ball through the top notch; the next half turn drops it through the bottom notch, so the tube is never open straight through.

### Card U9 · Indexed volumetric cup turret (Geneva step, telescoping cup)
- **Principle:** 4 sleeves 16 ride on a turret over a fixed table 14 that forms the cup floor, with the hopper bottom as strike-off above. A **modified Geneva movement 38** steps one quarter turn per cycle: a cup *dwells* under hopper 12 to fill, while the opposite cup empties over spout 15. The cup volume is set by the table height: bayonet collar 24/25 for coarse steps, threaded sleeve 29 for fine (US 2,540,259 FIG. 1–5).
- **Payload envelope:** "loose, fluent material" (patent). For units (ASSUMED): cup = one article (cup Ø 1.2 d_max, height 1.1 d_max), so it is a coin-plate with a dwell (Card U5).
- **Drive/load:** Geneva step; no torque stated.
- **Failure modes and cures:** slow volume change. Cure: bayonet steps.
- **Sensorless?** **Yes**: the Geneva dwell plus one-cup indexing is pure geometry.
- **Change parts:** **cup height via the table step**: one adjustment spans sizes without swapping cups. The patent also allows swapping cups (FIG. 5 shows a series of capacities cut in the sleeve).
- **LEGO translation (ASSUMED):**
  - Turret: **18938**/**18939** turntable with 4 cups from **3941** round bricks (the hole goes through).
  - Floor table on studs, height stepped by **3023** plates (3.2 mm steps = the bayonet).
  - The Geneva can be approximated by a pin on a **2723** disc driving a slotted **32524** beam cross (ASSUMED and untested), or by Pybricks `run_target` at 90° steps on **54696**.
- **Evidence:** US 2,540,259 FIG. 1–5, OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Use a turret of four one-ball cups sliding over a fixed floor, with a Geneva-style dwell: each command moves the turret one quarter turn, then holds it still while the cup under the hopper fills and the opposite cup drops its ball through a hole in the floor. Set the cup depth by raising or lowering the floor in whole-plate steps (3.2 mm per step), which is the one change part between payload classes.

### Card U10 · Bolt-on orienting section on a stock vibratory bowl (and why the combination weigher is excluded)
- **Principle:** a vibrating bowl climbs articles up a spiral shelf. Width plate 36 and sloped reject section 53 drop off anything that is not single and in the right attitude. Hold-down blade 48 plus air jet 50 erect cylinders 30; shelf 51 and rail 52 keep them upright. Only the **orienting section 19** is specific to the part; the base bowl 11 is common (US 3,114,448 FIG. 1–3).
- **Payload envelope:** small manufactured parts; the track width is adjustable by plate 36 for "a wide range of sizes" (stated).
- **Drive/load:** vibratory motor base 21; no amplitude given.
- **Failure modes and cures:** a new bowl per part, plus resonance retuning. Cure: a light bolt-on section, so bowl mass and resonance barely change.
- **Sensorless?** The **singulation** (single file) is geometric. **The count is not**: flow is continuous, so a gate or escapement (U8, U5) is needed at the exit. A LEGO vibratory drive is ASSUMED-weak (an eccentric on **54696**).
- **Change parts:** the orienting section, one part.
- **LEGO translation:** a spiral ramp is not lattice-friendly. Better used as a *prompt idea*: "put all payload-specific geometry in one bolt-on module, and make the rest generic." **3703** beams plus **2780** pins for a bolt-on track insert (ASSUMED).
- **Combination weigher** (US 4,609,058 FIG. 1–2): universal by weight, not geometry. It needs load cells 12e and a computer, so it **fails G9 by construction**. Its useful idea is graceful degradation: exclude a faulty head and keep running.
- **Evidence:** US 3,114,448 FIG. 1, 2, 3 · US 4,609,058 FIG. 1, 2. OPENED+DWG.
- **PROMPT FRAGMENTS:**
  > Put every payload-specific surface (pocket inserts, track width, strike-off height) on a single bolt-on module held by two pins, and keep the hopper, drive and frame identical for all payloads. Before any metering element, guide balls into single file on a narrow ledge (width below 1.4 d) that tips extras back into the hopper.

### Feeder conditioning (not a meter; pair it with any card)
These come from US 4,561,572 (FIG. 1–3) and US 7,178,697 (FIG. 1, 2A). Both OPENED+DWG.
- **Flat rotor flush in a wall bay.** The anti-jam rotor turns *in the plane of one funnel wall*, so it sweeps the wall without narrowing the throat. Throat ≥ the largest dimension of the largest piece.
- **Indexed baffle.** A baffle plate is set in one of 5 heights per product to size the opening, and it doubles as a dam.
- **Reversible agitator.** A sawtooth agitator slides on the sloped floor. It is linked to the gate, so every dispense also agitates. Its direction is chosen by a link hole: toward the door for gummies, away for wrapped or dry.
- **PROMPT FRAGMENT:**
  > Keep the hopper throat at least as wide as the largest dimension of the largest payload, and put any agitator flush in a recess of one wall, so it sweeps that wall without narrowing the opening. Couple the agitator to the same drive as the metering wheel, so every dispense also breaks arches.

### 4.11 LDraw IDs verified (first line of each .dat, quoted)

| ID | First line |
|---|---|
| 54696 | `0 Electric Spike Prime Medium Motor` |
| 3649 | `0 Technic Gear 40 Tooth` |
| 3648b | `0 Technic Gear 24 Tooth with Single Axle Hole` |
| 3647 | `0 Technic Gear  8 Tooth` |
| 4716 | `0 Technic Worm Gear 2L` |
| 6589 | `0 Technic Gear 12 Tooth Bevel` |
| 18938 / 18939 | `0 Technic Turntable 60 Tooth Top` / `0 Technic Turntable 60 Tooth Bottom` |
| 3707 | `0 Technic Axle  8` |
| 3713 | `0 Technic Bush with Two Flanges` |
| 32316 | `0 Technic Beam  5` |
| 32524 | `0 Technic Beam  7` |
| 3703 | `0 Technic Brick  1 x 16 with Holes` |
| 2723 | `0 Technic Disc  3 x  3 with Axlehole` |
| 2711 | `0 Technic Rotor  2 Blade with 2 Studs` |
| 60483 | `0 Technic Beam  2 Liftarm` |
| 6575a | `0 Technic Cam with Narrow Slit and Recessed Axlehole` |
| 32580 | `0 Technic Axle Flexible  7` |
| 73590b | `0 Hose Flexible  8.5L with Tabs` |
| 41752 | `0 Technic Rubber Band Holder Small with Pinholes` |
| 41355-f1 | `0 Technic Shock Absorber  9L Spring Hard (Extended)` |
| 2429 / 2430 | `0 Hinge Plate  1 x  4 Base` / `0 Hinge Plate  1 x  4 Top` |
| 44301a / 44302a | `0 Hinge Plate  1 x  2 Locking with Groove with Single Finger on End Vertical` / `0 Hinge Plate  1 x  2 Locking with Dual Finger on End Vertical with Groove on Short Side` |
| 6558 | `0 Technic Pin Long with Friction and Slot` |
| 2780 | `0 Technic Pin with Friction and Slots` |
| 30565 | `0 Plate  4 x  4 Corner Round` |
| 4032a | `0 Plate  2 x  2 Round with Axlehole` |
| 3941 | `0 Brick  2 x  2 Round without Reinforcement` |
| 3062b | `0 Brick  1 x  1 Round with Hollow Stud` |
| 3958 | `0 Plate  6 x  6` |
| 3023 | `0 Plate  1 x  2` |
| 3039 | `0 Slope Brick 45  2 x  2` |

---

## 5. Failure list (harvested from background sections) and an arena test for each

| # | Failure (as a mechanism) | Source | Arena test that catches it |
|---|---|---|---|
| F1 | **Inlet-edge shear and pinch:** an article lying across a vane tip is pinched between the tip and the casing edge as the vane leaves the inlet ("rotor crunch"). | 3,574,411; 4,427,136; 6,206,247; 5,655,853 | **Phase-binned stall histogram:** bin every torque peak and stall by rotor phase. Fail if peaks cluster within ±10° of the inlet trailing edge. Also log the (vane, casing-edge) body pair force per pass at full hopper head. |
| F2 | **Gap squeeze:** a running clearance between 0.25 d and 2 d traps and crushes articles. | 4,427,136 (gap > 2d rule) | **Clearance audit:** a static geometry check of every rotor–casing gap reachable by a ball. Flag any gap in [0.25 d, 2 d] for each payload class (P2 at 10 mm makes many gaps legal for P3 and illegal for P2). |
| F3 | **Free path / leak:** articles bypass the pockets through the annulus or under the brushes. | 4,427,136; 5,191,998 | **Idle-leak test:** fill the hopper, run no commands for 60 s with chassis vibration from the arena; count exits (must be 0). Then run 50 commands and count doubles at full vs. low head. |
| F4 | **Strike-off lifted by the load** (single-anchored brush or flexible vane) lets a second article through. | 5,191,998; card U4 risk | **Head-sweep doubles:** measure the double rate vs. fill level (10%, 50%, 100%). Fail if the double rate rises with head. |
| F5 | **Fixed strike-off height:** small articles over-dispense, large ones starve. | 5,191,998 | **Cross-class run without the change part**, then with it: P2 through P3 on one setting must show the failure; the indexed change part must fix it (this proves the change part does real work, for G10). |
| F6 | **Arching or bridging over the pocket**, especially with large, irregular or non-smooth articles and wrapped candies. | 2,990,975; 7,178,697; 4,561,572 | **Arch detector at the throat** (FITNESS logs positions within 3 d): count zero-dispense commands where ≥ 3 balls are in mutual contact spanning the throat. Run P6 cubes and P7 irregulars, which bridge first. |
| F7 | **Packing at the pocket bottom / sticking in corners**, so the pocket fails to empty and carries back. | 4,427,136; 5,655,853 | **Carry-back count:** after each pocket passes the outlet, count articles still in it. Fail if > 0 in 1% of passes. Run at friction 0.6. |
| F8 | **Rotor rides up on stuck material** (loss of seal); a floating rotor lifting too far passes extras. | 4,511,067 | Log rotor vertical displacement and axle radial reaction (G5). Fail if lift > 0.5 d or if lift events correlate with doubles. |
| F9 | **Fixed clearances foul with lumps** (welded agglomerates). | 4,511,067; 8,893,654 (clumps burn the motor) | **Lump injection:** add one welded pair (two balls fused as one rigid body) per 50 balls. Count unrecovered jams under the FITNESS retry rule; check the torque margin (G4). |
| F10 | **Product driven under the helix** or wedged at the discharge. | 4,312,460 | For helix and screw phenotypes: count balls whose centre falls below the coil axis minus coil radius (escaped under), and balls in the last pitch for > 2 cycles. |
| F11 | **Axial divider jams a sagging coil**, and forces a half-turn vend. | 4,240,563 | Part jitter ±0.2 mm plus coil droop; check the vend angle per unit is constant across the payload classes. |
| F12 | **Screw draws only from the back** (dead zones, stranded load). | 5,101,961 | **Draw-down profile:** record the hopper fill surface at 25, 50 and 75% emptied; report the stranded count at empty (G3 ≤ 2). |
| F13 | **Pitch or pocket tolerance changes the dose.** | 5,101,961 | Jitter the pocket and pitch geometry ±0.2 mm (FITNESS part jitter). Exactly-one must hold in the worst seed. |
| F14 | **Crushing of fragile pieces** (cereal, cornflake blocks, pellets). | 6,964,355; 4,561,572; 3,574,411 | Log the peak per-article contact force. Fail above a payload limit (ASSUMED until sourced); it doubles as a G6 penetration check. |
| F15 | **Augers jam and crush at entry/exit**; over- and underfeeding. | 6,988,465 | Run the same P-class suite on the screw phenotype and the disc-escapement phenotype; compare zero, double and jam rates. |
| F16 | **Clumped grain heaped on a blade gives a quantity error.** | 11,553,691 | Count the double rate where two balls stack radially in one rotor cell; the comb or strike-off must reduce it to < 1%. |
| F17 | **Machine needs a hand to unjam** ("open the machine and agitate"). | 2,990,975 | Count commands needing ≥ 2 reverse-and-retry cycles. Any unrecovered jam fails G1. |
| F18 | **Sensor dependence:** a failed load cell or detector halts or misleads the machine. | 4,609,058; 5,655,853 (proximity on sprocket) | **G9 open-loop run** with the exit sensor ignored; plus a sensor-dead run where the control program must report JAM or EMPTY from motor angle and current only. |

---

## 6. What I could not see

- No forward citations ("cited by"); the genealogy is backward-only.
- Claims and full text of the three image-only modern patents (11,553,691; 11,219,329; 10,781,008) were not read. OCR was too slow.
- No patent here states a drive torque, a speed, or a pocket/article ratio for *discrete* articles, except:
  - 4,427,136: gap > 2 d
  - 6,964,355: 80 mm wheel, 6 paddles
  - 6,988,465: α ≈ 90°, discs 1.5 in apart, 3:1 drive
  - 5,101,961: pitch ≥ 0.5 flight diameter
  - 4,561,572: 4 × 2.5 × 2 cm blocks
  - 6,966,466: trailing edge 75–100%, taper > 2°

  All discrete-article ratios on the cards are ASSUMED.
- Cut off by time: the vending pitch-angle patent 7,066,348, the anti-rotation helix 7,367,471, the swappable-track bowl 3,224,553, the early bowl 2,654,465, the modern rotary cup filler 10,781,008, and Elmore's gravity bin 6,241,123. All are downloaded in `media/patents-universal/raw/`, unread.
- I searched no CPC class lists directly (ppubs search API not attempted).
