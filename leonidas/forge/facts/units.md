# Unit facts (Observer, FORGE pass 1)

Source library: `/home/user/ldraw/ldraw-parts-library/complete/ldraw/` (GitHub mirror
gkjohnson/ldraw-parts-library @ 1f24cac1; its README says official library downloaded 2023-01-30;
`LDConfig.ldr` header `!LDRAW_ORG Configuration UPDATE 2022-03-31`).
Every number below was computed by `tools/ldraw_bbox.py` (recursive expansion of type-1
references through `parts/`, `parts/s/`, `p/`, `p/48/`; bounding box over all type 2/3/4 points and
the two real points of type-5 lines) or `tools/gears.py` / `tools/gear_rule.py`, unless marked **R0**.
Raw outputs: `resolver_test_output.txt`, `gears_output.txt`, `gear_rule_output.txt`.

Verdicts: **VERIFIED (geometry)** = the number is in the library's own geometry as stated.
That is evidence about the *model*, not about physical bricks (physical = R3/R4, not reached).

| Fact | Verdict | Evidence |
|---|---|---|
| Stud pitch = 20 LDU | VERIFIED (geometry) | `3001.dat` (Brick 2 x 4): 8 `stud.dat` at x ∈ {−30, −10, 10, 30}, z ∈ {−10, 10}; steps of 20. Bbox x −40..40 (80 = 4×20), z −20..20 (40 = 2×20). `3005.dat` 1×1: 20 × 20 footprint. `3811.dat` Baseplate 32×32: 1024 studs, footprint 640 × 640 = 32×20. |
| Plate height = 8 LDU | VERIFIED (geometry) | `3024.dat` (Plate 1 x 1): bbox y −4..8 → body y 0..8, stud y −4..0. Same 0..8 body for every plate in `parts.csv`. |
| Brick height = 24 LDU | VERIFIED (geometry) | `3005.dat` and `3001.dat`: bbox y −4..24 → body 0..24. 24 = 3 × 8 (3 plates). |
| Stud: Ø12, 4 tall | VERIFIED (geometry) | `p/stud.dat`: bbox x,z −6..6, y −4..0 (cylinder `4-4cyli.dat` scaled 6, height −4). |
| −Y is up; stud tops above y = 0 | VERIFIED as consistent; spec citation **R0** | In every brick/plate, studs occupy y −4..0 and the body y 0..h, so if studs point up then −Y is up and the stud top is at y = −4 (above the top face y = 0). Anti-stud tubes (`stud4.dat`) are placed at y = +4 with axis (0,−1,0), i.e. hanging down into the body. The LDraw file-format spec that states "−Y is up" is on ldraw.org (blocked); not read. |
| Technic hole pitch = 20 LDU | VERIFIED (geometry) | Liftarm `32524.dat` (Technic Beam 7): 7 hole lines at z = −60, −40, …, 60 (step 20), axis ±Y, beam bbox 18 × 20 × 138. Technic brick `3702.dat` (Technic Brick 1 x 8 with Holes): 7 holes at x = −60 … 60 step 20, axis Z, centre y = 10. Its studs are at x = ±10, ±30, … so **Technic-brick holes sit midway between studs**. |
| Technic brick hole height | VERIFIED (geometry) | `3700/3701/3702…`: hole centre y = 10 below the top face (14 above the bottom face y = 24). Vertical hole spacing in a stack: brick + 2 plates = 24 + 8 + 8 = 40 = 2 × 20, so holes in bricks separated by "1 brick + 2 plates" line up with a liftarm's 20-LDU pitch (arithmetic on verified numbers). |
| Anti-stud tube fit | VERIFIED (geometry) | `p/stud4.dat` (2×2 tube) outer radius 8, inner radius 6 (= stud radius). Tube centre to stud centre in a 2×N brick = 10√2 = 14.142; 14.142 − 6 − 8 = **0.142 LDU** modelled gap. `p/stud3.dat` (1×N solid tube) radius 4; tube centre to stud centre = 10; 10 − 6 − 4 = **0** modelled gap. Grip (interference) is not modelled in LDraw. |
| Axle / hole sizes | VERIFIED (geometry) | `p/axle.dat` cross section 12 × 12 (radius 6); `p/peghole.dat` ring outer radius 8; `p/connhole.dat` 18 × 20 × 18 (one 20-long hole, radius 9). Axle *N* (`3704`…`3708`): length = 20·N (e.g. `3705` Axle 4: 80). |
| 1 LDU = 0.4 mm | Convention **R0**, but supported by library data | No library file states "1 LDU = 0.4 mm" (grep of `*.txt`, `p/*.dat`, `parts/*.dat` headers found none; the spec page on ldraw.org is blocked). Indirect evidence in the library: Technic Pneumatic Tube parts carry `!KEYWORDS` lengths in mm, and their modelled lengths are exactly 2.5 LDU/mm: `21761-f1` 3L = 60 LDU ↔ "24 mm"; `14653-f1` 5L = 100 ↔ "40 mm"; `14657-f1` 7L = 140 ↔ "56 mm"; `21767-f1` 10L = 200 ↔ "80 mm"; `14661-f1` 39L = 780 ↔ "312 mm". All give 0.400 mm/LDU. |

## Technic gears

File names found by the `0 ` description line of `parts/*.dat`. Teeth counted from geometry by
`tools/gears.py`: angular clusters of the vertices within 0.6 LDU of the tip radius; gaps larger than
0.6 × the largest gap separate teeth (a tooth tip shows as 1 or 2 clusters). The count of
`tooth*.dat` primitives ("Single Tooth for Technic Gear …") is an independent second count.
Outer radius = max distance of any vertex from the gear axis (axis from the axle-hole feature;
for `3648b` the hole is modelled inline, so the axis is the bbox's thinnest direction).

| Gear | File | Description | Teeth (geometry) | Teeth (tooth prims) | Outer radius (LDU) | Width along axis |
|---|---|---|---|---|---|---|
| 8t | `3647.dat` | Technic Gear  8 Tooth | 8 | 8 | 12.450 | 20 |
| 8t reinf. | `10928.dat` | Technic Gear  8 Tooth Reinforced | 8 | 8 | 12.450 | 20 |
| 16t | `4019.dat` | Technic Gear 16 Tooth | 16 | 16 | 21.683 | 20 |
| 16t reinf. | `94925.dat` | Technic Gear 16 Tooth Reinforced | 16 | 16 | 21.683 | 20 |
| 24t | `3648b.dat` (`3648.dat` is "~Moved to 3648b"; `24505.dat` is an alias) | Technic Gear 24 Tooth with Single Axle Hole | 24 | 24 | 32.402 | 19.25 |
| 40t | `3649.dat` | Technic Gear 40 Tooth | 40 | 40 | 52.357 | 20 |
| 12t double bevel | `32270.dat` | Technic Gear 12 Tooth Double Bevel | 12 | 12 | 17.014 | 20 |
| 20t double bevel | `32269.dat` | Technic Gear 20 Tooth Double Bevel | 20 | 20 | 27.009 | 20 |
| 12t spur (unofficial) | `69778.dat` | Technic Gear 12 Tooth | 12 | – | 17.709 | 20 |
| 20t spur (unofficial) | `69779.dat` | Technic Gear 20 Tooth | 20 | – | 27.612 | 20 |
| 16t clutch | `6542b.dat` | Technic Gear 16 Tooth with Clutch Smooth | 16 | 16 | 21.900 | 20 |
| 24t clutch | `76019.dat` | Technic Gear 24 Tooth Clutch with DkGray Center | 24 | 24 | 31.719 | 20 |
| worm | `4716.dat` | Technic Worm Gear 2L | n/a (thread; counter not valid) | – | 12.700 | 40 |

The geometric counter fails on single-bevel gears (`6589` 12t bevel → 48, no tooth prims; `32198`
20t bevel → 20 by gaps, 20 tooth prims); those are not used for the rule.

### Rule "centre distance in studs = (t₁ + t₂)/16"

The rule says pitch radius = t·20/16 = 1.25·t LDU (pitch diameter 2.5·t LDU, i.e. module
2.5 LDU = 1 mm under the R0 0.4 mm convention). Then the tip radius should exceed 1.25·t by
one addendum, the same for every gear, and for any meshing pair
`overlap = r_tip1 + r_tip2 − d` should be the same (≈ 2 addenda), positive, and less than a tooth depth.

Measured (`gear_rule_output.txt`):

| Gear | r_tip | 1.25·t | r_tip − 1.25·t |
|---|---|---|---|
| 8t `3647` | 12.450 | 10 | 2.450 |
| 16t `4019` | 21.683 | 20 | 1.683 |
| 24t `3648b` | 32.402 | 30 | 2.402 |
| 40t `3649` | 52.357 | 50 | 2.357 |
| 12t DB `32270` | 17.014 | 15 | 2.014 |
| 20t DB `32269` | 27.009 | 25 | 2.009 |
| 12t `69778` | 17.709 | 15 | 2.709 |
| 20t `69779` | 27.612 | 25 | 2.612 |

Pair overlaps at the rule's distance: 8+8 → 4.90; 8+24 (d = 40) → 4.85; 8+40 (d = 60) → 4.81;
24+24 (d = 60) → 4.81; 24+40 (d = 80) → 4.76; 40+40 (d = 100) → 4.72; 16+16 (d = 40) → 3.37;
16+24 (d = 50) → 4.09; 8+16 (d = 30) → 4.13; 12+20 DB (d = 40) → 4.02; 12+20 spur → 5.32.

**Fit:** for the 8/24/40 family the addendum is 2.36–2.45 LDU, i.e. within 0.15 LDU of the ideal
2.5 LDU, and every pair's tip circles overlap by 4.7–4.9 LDU — consistent with the rule. The 16t is
modelled with a shorter addendum (1.68), so pairs with it overlap less (3.4–4.1) but still engage.
Double-bevel 12/20 used as spur gears at d = 40 (2 studs) also overlap by 4.0. No pair has a
negative overlap (none would fail to reach). This checks the *rule against the model's tip radii*
only; root clearance and backlash could not be measured reliably from vertex samples (an attempt
gave a root radius above the pitch radius for the 8t, so it was dropped). **Highest rung for
"these gears mesh at (t₁+t₂)/16 studs": geometry-consistent, not proved (R1 not reached here).**
