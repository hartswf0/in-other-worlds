# Candidate part inventory (Observer, FORGE pass 1)

- **Data:** `parts.csv` has 225 rows, one per (category, file). `parts_features.json` holds the full feature lists.
- **Generator:** `tools/inventory.py`, which calls `tools/ldraw_bbox.py`.
- **Library:** `/home/user/ldraw/ldraw-parts-library/complete/ldraw/`.
- **How file names were found:** each was found by its first `0 ` description line in `parts/*.dat`. `~Moved`, `=` alias and `_` lines were excluded. Every name in the CSV exists in the library, and its description is copied from the file.

## Columns
- `bbox_min`, `bbox_max` and `size` are in LDU, in the part's own frame. −Y is up and the top face is at y = 0.
- `studs` counts `stud*.dat` primitives classed as studs by their description. Positions are summarised in `stud_positions`.
- `antistud_tubes` counts the stud primitives whose description says "Tube" (`stud3*`, `stud4*`, `stud16/18/21/22/23`, `stud2s*`) and the "Underside" ones.
- `technic_holes`, `technic_axles` and `technic_features`: hole primitives on one line are merged into one hole.
  - Pin-hole primitives: `peghole*`, `connhol*`, `beamhol*`.
  - Axle-hole primitives: `axlehol*`, `axl?hol*`. A merged hole that contains any of them is marked `(axle-shaped)`.
  - Axle primitives: `axle.dat` and its kin.
  - The position is the midpoint of the hole's instances along its axis. If only one face is modelled, it is that face, so check the axis coordinate against the bbox. The axis sign is arbitrary.
- `tooth_primitives` counts `tooth*.dat` ("Single Tooth for Technic Gear …").
- `clutch_rings` counts `bushloc*.dat` ("Bush Lock").
- `unofficial` is "yes" when the header says `!LDRAW_ORG Unofficial_Part`.
  - The mirror merges unofficial parts into `parts/`; only that header tells them apart.
  - Library-wide, 2,682 `Unofficial_Part` and 466 `Unofficial_Shortcut` headers were found, against 14,027 `Part` and 2,188 `Shortcut`.
  - Unofficial parts in this inventory: `69778` (12t), `69779` (20t), `46834` (clutch outer), `20455`, `18729` (windscreens) and `65128`.

## Limits of the resolver (what it cannot see)
- **Pins** (`3673`, `4459`, `2780`, `6558`, `32556`…) are modelled with their own geometry, not with a named primitive. They show no pin feature, and their pin ends must be taken from the bbox. For example, `3673` is 40 × 16 × 16 along X.
- `3648b` (24t): the axle hole is modelled inline in `s\3648s01.dat`, so no hole feature is found.
- `npeghol*` ("Peg Hole Negative") primitives are **excluded**. Their origins lie *between* holes; for example, `npeghol2` sits at z = 0 in `43857` Beam 2, whose holes are at z = ±10.
- Snap-studs and pinholes in `60474`, `11213`, `74611` and `87081` are not found by name. Those parts report 0 holes, although their descriptions say "with Hole"/"Pinhole".
- **Clutch power, friction and color availability are not in LDraw.** Turntable, hinge and clutch function is known only from the description, so it is rung R0.
- No part in the library is described as a "ratchet" mechanism or a "latch" mechanism, apart from these:
  - `604615`, a minifig socket wrench "with Ratchet".
  - `65128`, a container lid "with Latches" (unofficial).
  - `2488c01`, a whip "Latched".
- A pawl/ratchet must be built from Technic parts, for example a gear plus a liftarm.

## Categories found (file names)
| Category | Files |
|---|---|
| Bricks | 3005 1×1, 3004 1×2, 3622 1×3, 3010 1×4, 3009 1×6, 3008 1×8, 3003 2×2, 3002 2×3, 3001 2×4, 2456 2×6, 3007 2×8, 3245a 1×2×2, 2454a 1×2×5, 3754 1×6×5 |
| Plates | 3024 1×1 … 3460 1×8, 3022 2×2 … 3034 2×8, 3031 4×4, 3032 4×6, 3035 4×8, 3958 6×6, 41539 8×8, 2817 2×2 with holes |
| Tiles | 3070b 1×1, 3069b 1×2, 63864 1×3, 2431 1×4, 6636 1×6, 4162 1×8, 3068b 2×2, 26603 2×3, 87079 2×4, 69729 2×6 |
| Technic bricks | 6541 1×1, 3700 1×2, 32000 1×2 (2 holes), 3701 1×4, 3894 1×6, 3702 1×8, 2730 1×10, 3895 1×12, 32018 1×14, 3703 1×16, 32064b 1×2 axlehole |
| Axles (length = 20·N LDU) | 3704 (2), 4519 (3), 3705 (4), 32073 (5), 3706 (6), 44294 (7), 3707 (8), 60485 (9), 3737 (10), 3708 (12); with stop: 24316 (3), 87083 (4), 15462 (5), 55013 (8) |
| Axle joiners / cross blocks | 6538a, 26287, 6536, 41678, 32039 |
| Bushes | 3713 full, 4265a / 6577 half (both have a Bush Lock ring), 32123a / 32123b half smooth |
| Pins | frictionless: 3673 (1L+1L), 32556 long, 4274 ½, 3749 axle-pin; friction: 4459, 2780, 61332, 6558 long, 42924 long, 43093 axle-pin; 32054 long with stop bush |
| Liftarms (thick, 20 LDU) | 43857 (2), 32523 (3), 32316 (5), 32524 (7), 40490 (9), 32525 (11), 41239 (13), 32278 (15); bent: 32140 2×4, 32526 3×5, 32348 4×4, 32271 3×7 |
| Liftarms (thin, 10 LDU) | 6632 3×0.5, 32449 4×0.5, 32063 6×0.5, 32065 7×0.5, 32056 3×3 L |
| Gears | 3647 8t, 10928 8t, 4019 16t, 94925 16t, 3648b 24t, 3649 40t, 32270 12t DB, 32269 20t DB, 69778 12t*, 69779 20t*, 6589 12t bevel, 32198 20t bevel; **worm** 4716 (2L), 27938 (1L), 15457 (3L); **clutch** 6542b 16t, 18946 16t, 76019 24t clutch; rack 3743 1×4 |
| Clutch (driving ring) | 46834*, 46835 |
| Turntables | 3680 + 3679 = 3680c02 (2×2); 3403 + 3404 = 3403c01 (4×4); 61485 + 30658 = 61485c01 (4×4×0.667); Technic 99009/99010 (28t), 48452/48168 (type 2), 18939/18938 (60t) |
| Round with axle hole | 4032a / 4032b plate 2×2, 3941 / 6143 brick 2×2, 15469, 6222 brick 4×4, 30367b, 2598, 2418b |
| Largest round | Plate 8×8: 6177, 74611 (160 Ø). Dish 10×10 inverted: 50990a/b (200 Ø, 28 high). Dish 9×9 with pinhole: 98606 (180 Ø). Windscreen 10×10×4 octagonal canopy: 2598 (200 × 100 × 200, axlehole). |
| Slopes | 3040b, 3039, 3038, 3037 (45°), 3043 double, 3665a / 3660a inverted, 4286, 3298, 4161, 3297 (33°), 3747b inverted 33, 2449 75° inverted |
| Hopper-wall candidates | 4864b, 2362b, 87544, 4215b, 60581, 59349 panels; 3754 / 2454a tall bricks; 2408 panel 10×6×11 (120 × 268 × 200); windscreens 2352, 2598, 2418b, 20684, 24248, 20455*, 18729*; glass 3855b, 2494 |
| Hinges | 2429c01 (2429 + 2430) 1×4, 3149dc01 2×5, 3324dc01 2×9, 3597, 30383, 30364, 30365, 30389b (with axlehole), 18455 |
| Coins | 70501a/b/c/d "Minifig Coin with 10/20/30/40" (20 × 4 × 20 LDU each), 96904–96907 Gothic type, 70501 sprue |
| Baseplate | 3811 Baseplate 32 × 32 (640 × 8 × 640, 1024 studs) |

`*` marks an unofficial part.

## 15 most useful parts for a gumball mechanism (Observer's shortlist, not a design)
1. `3811` Baseplate 32×32: the foundation.
2. `3702` / `3701` Technic Brick 1×8 / 1×4 with Holes: frame and axle bearings. Holes are at 20 LDU pitch, y = 10.
3. `3705` / `3706` / `3707` Technic Axle 4 / 6 / 8.
4. `3713` Bush and `32123a` Half Bush: axle retention.
5. `6222` Brick 4×4 Round with Holes: a dosing-wheel candidate, with an axle hole at the centre.
6. `74611` Plate 8×8 Round with Hole: a rotating floor disc candidate (160 Ø).
7. `4032a` Plate 2×2 Round with Axlehole: keys a disc to an axle.
8. `3403c01` Turntable 4×4 (Complete), or Technic `99009` + `99010` 28t: a wheel bearing.
9. `3648b` Gear 24 Tooth.
10. `3647` Gear 8 Tooth, which meshes with the 24t at 40 LDU = 2 studs.
11. `4716` Worm Gear 2L: a non-back-drivable drive (worm self-locking is R0).
12. `32524` Technic Beam 7, and `32140` Beam 2×4 bent: crank handle, pawl and lever.
13. `3673` Technic Pin (frictionless) for pivots, and `2780` (friction) for fixed joints.
14. `2408` Panel 10×6×11, or `4215b` Panel 1×4×3: hopper walls. That trans-clear exists for them is R0.
15. `3039` / `3660a` Slope 45 2×2 and inverted: the funnel and chute.

Also worth having: `70501a` Minifig Coin (20 Ø × 4 thick LDU) as the coin, and `2429c01` Hinge Plate 1×4 as the exit flap.
