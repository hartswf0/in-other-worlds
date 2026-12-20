# ATLAS · patents (forage 2) · gene pool from the three patent tracks

Atlas-keeper (patent merge). Date 2026-12-20. Built from:
- `patents-vending.md` (29 opened)
- `patents-singulation.md` (25 opened)
- `patents-universal.md` (22 opened)

**74 unique patents were opened with their drawings.** US 2,990,975 and US 5,191,998 were opened by two tracks each.

**Why this file is `ATLAS-patents.md` and not a merge.** `breeder/forage2/ATLAS.md` and `seeds.json` did not exist when I checked, at 23:24, 23:27 and 23:31 UTC. So, as the task instructs, this file and `seeds-patents.json` use the atlas format standalone. Section 10 says how to fold them into `ATLAS.md` once the parallel keeper writes it.

Tags, kept from the tracks:
- `[text]`: patent description or claims.
- `[drawing]`: read off a figure that was opened.
- `[snippet]`: a lead, not a source.
- `[LDraw]`: measured from the `.dat` file.
- `[R3]`: measured in this repo's arena.
- **ASSUMED**: no source.

The rung of every species claim below is **R0**: no patent species has yet been built in the arena. The only exception is the reference pocket wheel (`arena/runs/ref_wheel_v2`), which is R3 at S1.

---

## 0. What the patents say, in five lines

1. **"One" is always two parts.** A cell sized to one article on one axis, plus a strike-off or stripper that removes everything else before the release point (all three tracks: vending V1/V3, singulation S1–S4, universal U1/U5).
2. **The jam lives at one place.** It is the edge where a moving metering element closes against a fixed wall while an article is half in the cell. The cures:
   - side inlet (3,574,411 FIG. 1);
   - gap > 2d (4,427,136 FIG. 2);
   - relief passage (6,206,247 FIG. 8–9);
   - brush or knife before the edge (5,655,853 FIG. 14A);
   - tapering slot (5,603,429 FIG. 8C);
   - yielding detents (2,664,227 Fig. 3–6);
   - no shear edge at all (4,470,519; 6,988,465).
3. **Keep the pile's weight off the meter:**
   - channel W < 2d, D ≥ 1d (4,470,519 FIG. 1–5);
   - shield bracket over the star wheel (5,749,797 FIG. 1–4);
   - compartments outside the wall (5,603,429 FIG. 1–2).
4. **Universality is one indexed change part, and industry already does it:**
   - pocket plate (4,534,492 FIG. 7);
   - drop-in wheel (6,536,623);
   - replaceable cup (3,028,049);
   - user-installed seed disc (3,888,387 abstract);
   - counting disc per 6–7% size band (4,111,332 FIG. 10);
   - brush-height notch (5,191,998 FIG. 2a);
   - divider angle (4,312,460);
   - bolt-on orienting section (3,114,448).
5. **Sensorless "one per actuation" is drive-side indexing, never product watching:**
   - cam to HOME (6,008,597; 4,600,119 FIG. 1);
   - Geneva (2,540,259);
   - counting motor steps from a known position (9,980,463);
   - current tells EMPTY from JAM (6,008,597);
   - stall before break (5,172,605).

---

## 1. Species ranked under FITNESS (G1 jam, G9 sensorless, G10 universal)

**How the rank is made.** It follows FITNESS's lexicographic order as far as R0 evidence allows:
1. the predicted gate profile, with G9 first, then G1;
2. the payload classes reachable with one change part (G10);
3. evidence strength (opened patents with figures, plus any R3);
4. whether the arena can represent the mechanism at all.

That last criterion matters. The arena does **not** simulate part-on-part contact (cams, pawls, ratchets, clutches, teeth). Passive joints swing under gravity only (no springs). Followers are linear (`follows='drive', ratio=r`) (`arena/CONTRACT.md`, `CONTRACT_V2.md`). A species whose "one" depends on springs or cams can only be R0 here.

| Rank | ID | Species (merged cards) | G9 sensorless (predicted) | G1 jam: patent cure for the shear edge | G10: one change part, classes reachable (R0) | Arena-representable | Evidence (opened, number + figure) |
|---|---|---|---|---|---|---|---|
| 1 | **PA1** | Vertical-axis pocket plate (coin-plate) under a yielding strike-off; drop-in pocket disc as the change part (V1, V2, V3, U5, U9, S6-shield) | **Yes.** Pocket volume plus pitch (one fits, two do not; pocket < 2d on every chord). The strike-off keeps non-pocketed units off the aperture. | Partial. A both-ends-anchored or two-axis-yielding strike-off and pocket < 2d cure the doubles and the partly-seated jam. The guard edge is still a shear edge: `[R3]` ref wheel G4 peak 11.34 N·cm (> 9) and G5 radial 16.3 N (> 14) at S1. | P1, P2, P3, P6, P7 by pocket disc (4,534,492 FIG. 7: 3 configurations; 6,536,623 drop-in wheel). P4 and P5 need an orienting stage (PA8). | **Yes.** Gravity flaps on passive revolute joints, with range limits as the "anchor". | 5,191,998 FIG. 1–7; 6,536,623 FIG. 1–4; 4,534,492 FIG. 5–7, 12, 14; 2,664,227 Fig. 3–6; 964,782 FIG. 1; 2,990,975 FIG. 2–6; 3,028,049 FIG. 2; 3,822,004 FIG. 5, 8; 5,259,532 FIG. 4–11; 2,540,259 FIG. 1–5; 5,655,853 FIG. 14A; 5,749,797 FIG. 1–4. **R3:** `arena/runs/ref_wheel_v2` (S1 closed loop 120/120). |
| 2 | **PA2** | Peripheral compartment ring outside a fixed wall, fed through one tapering entry slot; outward-sloped floors or outward-open holders eject sideways (V5, V6) | **Yes.** One compartment per pitch, and the wall closes it between entry and exit. | **Strong.** The tapering slot cams half-entered pieces back (5,603,429 FIG. 8C). The pile sits on the centre dish, not on the compartments (head relief). The floor has no hole for extras (10,380,833). Slip clutch 62/64 (not simulated). | P4 lentil is the design case. P1 and P2 are stated ("bubble gum balls", 5,603,429). P3, P6, P7 via the compartment ring as the change part (the patent says the slots and turntable "may need to be modified"). | **Yes**, all rigid with gravity exit. The V6 cam pusher is not representable (dropped). | 5,603,429 FIG. 1–3, 6, 8A–8D; 10,380,833 FIG. 2–4, 7, 8, 12 |
| 3 | **PA3** | Horizontal-axis pocket rotor fed from the side on the rising half (rotary airlock); clearance rule; pocket blocks as change part (U1, U2, U3, U4) | **Yes.** One pocket per 360/N step. The pocket caps the count at one, so the risk is zeros, not doubles. | **Strongest documented cure.** Fill to repose below the vane tip (3,574,411 FIG. 1); every gap < 0.25d or > 2d (4,427,136 FIG. 2); relief passage (6,206,247 FIG. 8–9); staggered edges (6,966,466 FIG. 3). | Spheres P1–P3 by pocket blocks (4,511,067 FIG. 7 blocks 80). Flat pockets for P4 and P6. P5 needs axial pockets (ASSUMED). | **Yes.** The floating spring rotor (U3) and hinged tips (U4) are not (no springs; centrifugal return negligible). | 3,574,411 FIG. 1; 4,427,136 FIG. 2, 5; 6,206,247 FIG. 5–9; 6,966,466 FIG. 2a, 2b, 3; 4,511,067 FIG. 1–4, 7; 6,964,355 FIG. 2; 8,893,654 FIG. 3a, 3b; 11,553,691 FIG. 3, 7, 9 |
| 4 | **PA4** | Lift out of the heap: vertical wheel or steep disc whose wells or shallow cells rise out of the pile, extras fall back by gravity, a shelf or retainer closes the well before one release angle (V10, S4, S5) | **Yes.** One well per pitch. The residual error is an unfilled well (zero), worst near empty (singulation F19). | **Strong.** No strike-off edge: excess leaves by gravity (5,664,698 FIG. 1–3). Progressive exposure along a ledge (4,450,979 FIG. 1–12). Shallow cells so the held unit protrudes (5,170,909 FIG. 17–19). | Shape-agnostic, so the **best P7 irregular** candidate. Well width or cell insert per class. | **Yes** for the wheel and disc. The pocket belt (S5) is **no**: a tread-link chain needs part contact. | 5,664,698 FIG. 1–3; 4,450,979 FIG. 1–12; 5,170,909 FIG. 11–23; 3,888,387 FIG. 2, 6–17; 3,999,690 FIG. 1–6; 6,581,535 FIG. 1–6 |
| 5 | **PA5** | Inclined disc with gravity-seated cells: Hurst undercut slot disc (one unit per slot inner end) and coin-hopper pin disc with knife and antidoubling wiper (S1, S2) | **Yes within a band.** One disc covers a 6–7% diameter band (4,111,332 FIG. 10), so ±3% P1 fits. The pin disc is "partly": a skip is its residual error. | Good. Steep 60° middle slot section rolls a second article out; outer section reversed 10° "to clear jams" (4,111,332). Spring preload against joggle (4,589,433). | One disc per class, matching the rule exactly (18 Hurst discs; Upjohn detachable disk). Lentils are Hurst's tablet case. Capsules use the 25–40–35° slot. | **Yes** for the slot disc. The retracting pins on a tilted carrier (5,092,817) are **no**. | 4,111,332 FIG. 2, 3, 6, 10, 11, 15, 16; 2,930,509 FIG. 1–12; 453,873 FIG. 1–3; 4,589,433 FIG. 1–3; 5,092,817 FIG. 1–2; 9,401,060 FIG. 1–4 |
| 6 | **PA6** | Rotary two-gate escapement: two gates one pitch apart, never open together (stacked notched discs on one shaft, U8; two-pawl verge, S7; tube claws rocked by a fixed wall) | **Yes, strongest in principle.** Never open straight through (6,988,465). One cam revolution passes one article (8,146,778). | **Mixed.** No edge cuts across a falling column (6,988,465, disc faces horizontal). But a gate inserting between two touching spheres is the Cronan "scissoring" hazard (4,470,519 background). Oversize stalls a pawl rather than wedging a rotor (5,224,659). | Size tolerant: pawls close on whatever is there. Only the gate spacing (one pitch) changes, so one change part. May bridge on P7. | **Partly.** Pawls on cams are not representable, so the gates must be rotating notched discs on follower axles. | 6,988,465 FIG. 2, 6, 7, 8; 5,224,659 FIG. 1–7; 8,146,778 FIG. 1–6; 4,470,519 FIG. 1–5 |
| 7 | **PA7** | Two-stage cascade: an upper loose meter onto a single-file buffer, a lower meter on the same shaft sets the count (V11) | **Yes, twice.** The lower stage alone sets the count; bulk doubles become queue items. | Good: the lower stage never sees the pile's weight. The risk is transfer misalignment (5,833,117 text). | The lower module (wheel plus ramp insert) as one bolt-on change part (3,114,448 pattern). | **Yes.** | 5,833,117 FIG. 1–5; 3,114,448 FIG. 1–3 |
| 8 | **PA8** | Orienting stage before the pocket: channelled cone for capsules (V7), tapering slot (V5), bolt-on orienting section (U10) | Not a meter: it feeds PA1, PA3 or PA5. | Removes the capsule "wedge and jam" (2,880,906 background). | This **is** the change part for P5 (2,880,906 retrofits a ball wheel). | Yes (rotating cone with channels, rigid). | 2,880,906 FIG. 2–3; 3,114,448 FIG. 1–3 |
| 9 | PA9 | Helix coil and feed screw (U6, U7) | Yes when pre-loaded (cam on the drive). As a bulk screw: volume only. | Products driven under the coil (4,312,460); funnel flow (5,101,961). | Divider angle (4,312,460), or a tray plus coil. | **No legal LEGO helix at 10–25 mm** (U6). Stepped-helix approximation is R0. | 4,600,119 FIG. 1–3; 4,240,563 FIG. 1–3; 4,312,460 FIG. 1–6; 5,101,961 FIG. 1–3; 11,219,329 FIG. 2, 3, 5, 7 |
| 10 | PA10 | Stack magazine over a notched wheel with snap-over detent (V8) | Yes, strongly. | Good. | Fails "anything that pours": it needs pre-stacking or an upstream orienter. | Detent spring: **no**. | 1,662,472 FIG. 2–5 |
| 11 | PA11 | Reciprocating shuttle with a one-article counterbore (S8) | Yes: the purest geometric dose. | Shear at the tube edge (Cronan); bore ≥ 1d plus a chamfer (ASSUMED). | Shuttle plate. | **No.** The drive is forward-only; a rack follower cannot reciprocate; no crank-slider loops. | 5,624,054 FIG. 1–14 |
| 12 | PA12 | Step feeder with adjustable tread depth (S9) | Partly: it can skip a tread. | Good. | Tread depth (adjustable in 10,421,615). | **No** (crank-slider stairs need a closed loop). Gen0 g0u05 tried a rotating stair comb. | 8,413,795 FIG. 1–3; 10,421,615 FIG. 1A–3 |
| 13 | PA13 | Finger pickup with cam-closed fingers and a dimpled strip zone (S3) | Yes. | Good. | Two-size cell, no change part (3,552,601). | **No** (spring fingers plus cam track). | 3,552,601 FIG. 3, 4, 4A, 9–12; 3,308,774; 6,273,010; 7,162,963; 5,377,867; 7,086,269 |
| — | PA-X | **Excluded:** combination weigher (4,609,058) fails G9 by construction; vibratory bowl (3,114,448) is continuous flow with no LEGO drive, and survives only as gene G-f; gravity-bin door (6,241,123) is on/off flow; volumetric shuttles (5,685,435) and paddle chambers (11,089,894) are portion meters. | | | | | |

### 1a. What changed in the ranking

There was no previous atlas ranking, so the comparison is against the species list in `BREEDER.md` and the 10 gen0 units in `pop/gen0/population.json`.

**Promoted, or new to the list**
- **PA2 peripheral compartment ring (5,603,429)** is new: not in BREEDER's list or gen0. It is the only opened patent built for lentils (P4). It also has three G1 cures at once: tapering slot, head relief, and a floor with no hole. Gen0 g0u06 ("indexed concentric carousel") is a relative, but it has no tapering slot.
- **PA4 lift-out-of-heap** is now ranked above every inclined-disc and escapement form. Gravity spill removes the strike-off shear edge, which is the measured R3 weak point of PA1, and it is the only shape-agnostic exclusion, which matters for P7. Gen0 g0u04 (cleated paternoster) is its relative.
- **PA3 side-entry rotor** moves above the generic "star wheel". The airlock line gives the best-sourced shear cure (3 opened patents on one edge). Gen0 g0u03 is a top-fed star wheel; the patents say feed it from the side.
- **PA7 cascade** is new as a structural species. It is also a natural crossover operator (BREEDER operator 6).

**Merged**
- "Pocket wheel", "slotted coin-plate", "star wheel", "pill-counter tray" (flat-disc form) and the Geneva cup turret are one vertical-axis pocket species, **PA1**. 5,191,998 FIG. 1 and 2,540,259 FIG. 1 are the same geometry.
- The "seed-planter plate" splits across PA4 (shallow cell, progressive exposure) and PA5 (inclined disc).
- The "coin-hopper disc" is PA5.

**Demoted**
- **Auger and vending spiral (PA9)**: no lattice-legal helix at this scale. A feed screw is only volume-sensorless (5,101,961). Gen0 g0u02 used a custom coil, which costs G7 full marks.
- **Escapement (PA6)** stays mid-table rather than top, although it is the cleanest sensorless principle on paper. In this arena its gates must be rotating notched discs, and a gate entering between two touching balls is the documented scissoring jam (4,470,519). It needs an arena run before it can rise (gen0 g0u07, g0u09).
- **Shuttle, step feeder, finger pickup (PA11–PA13)**: arena cannot represent them. They are kept as gene donors only.

**Released or excluded**: combination weigher, vibratory bowl.

**Gen0 mapping:**

| Gen0 unit | Atlas species |
|---|---|
| g0u01 | PA1 |
| g0u02 | PA9 |
| g0u03 | PA3 |
| g0u04 | PA4 |
| g0u05 | PA12 |
| g0u06 | PA2 (partial) |
| g0u07 | PA6 |
| g0u08 | PA1 with PA7 |
| g0u09 | PA6 |
| g0u10 | PA5 |

---

## 2. Cross-species genes (paste into any P)

| Gene | What it does | Evidence (opened) | Arena form |
|---|---|---|---|
| **G-a Strike-off that yields correctly** | Strike-off gap = pocket rim + less than a second article. It yields forward and up. Both ends are anchored so the load cannot push it aside. Height is the change part. | 2,664,227 Fig. 3–6; 5,191,998 FIG. 2–7; 964,782 FIG. 1 (Hull: "near enough to throw back all articles lying on the disk but far enough to leave articles in perforations undisturbed") | Gravity flaps on passive revolute joints, with `range` as the anchor (swing only forward and up). Or a rigid counter-rotating roller (2498 car wash brush, follower) as Hull's brush 31. |
| **G-b Clearance rule** | Every running gap a unit can reach is < 0.25d or > 2d. Never between. | 4,427,136 FIG. 2 (gap > 2 × mean particle diameter [text]); the 0.25d bound is ASSUMED | Static geometry audit per payload class. `[R3]` `tests/jam_wheel.py`: `ball6` wedged between `guard_plate4x4_3031` (~10 N) and the rotor, a gap in the forbidden band. |
| **G-c Head relief** | The pile bears on a roof, a wall or a channel, not on the meter. Channel W < 2d, D ≥ 1d. | 4,470,519 FIG. 1–5; 5,749,797 FIG. 1–4 (bracket 52, arm 60); 5,603,429 FIG. 1–2 | A fixed roof 1 plate above the pocketed units over the strike-off sector. |
| **G-d Yielding agitator coupled to the meter** | It sweeps the zone just above the pockets on every pitch. Put it flush in a wall bay so it does not narrow the throat. | 2,990,975 FIG. 2–6; 3,028,049 FIG. 2; 6,536,623 FIG. 1; 9,980,463; 4,561,572 FIG. 1–3; 7,178,697 FIG. 1, 2A | Rigid stalks on the rotor (compliance not representable); or a follower paddle in a wall recess |
| **G-e Drive and jam protocol** | One command = one pitch from an encoder home. Current or speed tells EMPTY from JAM. Stall before break. Reverse 30–180° and retry. | 6,008,597 FIG. 1–2; 5,172,605 FIG. 1, 2, 7, 9; 9,980,463 sheets 1–3; 5,603,429 FIG. 3, 6 (slip clutch); 4,600,119 FIG. 1 (cam = one revolution); 6,182,861 FIG. 14–17 | Pybricks `run_angle(open_loop_deg)`. The slip clutch 76019 goes on the BOM, but the arena does not model it. |
| **G-f One change part as one module** | All payload-specific surfaces on one drop-in part (pocket disc, ring, or module). The hopper, drive, strike-off and frame stay identical. | 4,534,492 FIG. 5–7; 6,536,623; 3,028,049; 3,888,387 abstract; 4,111,332 FIG. 10; 3,114,448 FIG. 1–3 | `META['change_parts']` = {class: one part name} |
| **G-g Orient before the pocket** | Capsules and lentils fail on orientation, not size. Use a channelled cone (wall 18° from vertical, channels about 7°), a tapering slot, or a corkscrew slot. | 2,880,906 FIG. 2–3; 5,603,429 FIG. 8A–8D; 4,111,332 (25–40–35° capsule slot) | Rigid rotating cone with channels (P5 change part) |
| **G-h Positive ejector plus rider holder** | For units taller than the pocket: a low roller presses the seated unit down, and a higher bar holds the rider. | 6,182,859 FIG. 2–6 (ejector 0.23 in above the wheel ≈ 0.12 capsule height; rider holder 0.3–0.7 heights) | Fixed axles with free-spinning wheels (passive continuous joints) |
| **G-i Antidoubling wiper** | A stripper just before the release point catches a unit pushed up by agitation. | 4,589,433 FIG. 1–3 (wiper 14); 9,401,060 FIG. 1–4 | Fixed bar, 1 d above the cell floor (ASSUMED) |
| **G-j Relief passage, staggered edges** | Give the excess a path away from the closing edge; never meet a whole row of units with one edge line. | 6,206,247 FIG. 8–9; 6,966,466 FIG. 3 | Side bypass into a second pocket ring, or skewed vanes |
| **G-k Per-pocket error ledger** | Log every double and zero against the pocket index (seed-meter test stands). | 7,086,269 FIG. 1, 5–11 | Referee change (proposed) |

---

## 3. Prompt-fragment bank (opened-patent fragments only; each is pasted into a seed in `seeds-patents.json`)

Each fragment's card and figure follow it in brackets.

1. "One command turns the wheel exactly one pocket pitch; the single discharge aperture is in a stationary floor under one pocket position, and the 80° of travel before it is covered by a strike-off, so only what sits inside a pocket reaches the hole." [V1; 5,191,998 FIG. 4; 6,536,623 text]
2. "Never make a pocket as long as two article diameters along any chord: the 'peanut' slot of 6,536,623 holds two." [V1; 6,536,623 claims 6, 10]
3. "Make the pocket size a single drop-in change part … N recorded in META so each command turns 360/N." [V2; 4,534,492 FIG. 7]
4. "Hang the strike-off as separate flaps that can swing forward and up independently, anchored at both ends of their travel so the moving mass cannot shove them aside; rest height one plate above the pocket rim." [V3; 2,664,227 Fig. 3–6; 5,191,998 FIG. 2–7]
5. "Bulk on a central dish sloping outward inside a fixed wall; compartments outside the wall; one entry slot about two and a half compartments long, taller than the piece at its leading end and tapering after it, so a half-entered piece is cammed back; floors slope outward so the piece slides out at the exit slot." [V5; 5,603,429 FIG. 1–3, 8A–8D]
6. "Holders are notches open outward at the plate's rim, closed by the fixed wall, so the floor has no hole for loose articles." [V6; 10,380,833 FIG. 2–4]
7. "Feed the pocket rotor from the side on the rising half, never from the top; the inlet ramp ends at shaft height so the unit settles below the vane-tip circle before the casing closes." [U1; 3,574,411 FIG. 1]
8. "Every gap a unit can reach is smaller than a quarter diameter or larger than two diameters." [U2; 4,427,136 FIG. 2]
9. "Lift units out of the bottom of the hopper on a vertical wheel whose wells scoop from the pile; tilt each well so a piece not fully seated rolls back while it rises; close the well with a fixed shelf before it tips its one piece into the exit." [V10; 5,664,698 FIG. 1–3]
10. "Make the cells shallower than the unit so a held unit protrudes and a second has nothing to nest in; expose the cells to the pile gradually along a ledge." [S4; 5,170,909 FIG. 17–19; 4,450,979 FIG. 1–12]
11. "Undercut slots exactly one article thick and 1.15 diameters wide; a steep 60° middle section rolls a second article back out; slots open only over one drop hole." [S1; 4,111,332 FIG. 10, 11]
12. "A fixed knife tangent to the hub at the top peels each unit into the chute; an antidoubling wiper just before it." [S2; 4,589,433 FIG. 1–3]
13. "Two gates exactly one pitch apart, driven from one shaft 180° out of phase, so they are never open together; one revolution is one dispense." [S7; 5,224,659 FIG. 3–6; 8,146,778 FIG. 3; U8; 6,988,465 FIG. 2, 7, 8]
14. "Feed the meter through a channel narrower than two unit widths and at least one unit deep, so units arrive single-file and carry no pile load." [S6; 4,470,519 FIG. 1–5]
15. "Upper wheel meters onto a single-file ramp; a lower wheel on the same shaft takes one from the ramp's end per pitch; bulk doubles become queue items." [V11; 5,833,117 FIG. 1–5]
16. "One command = one pitch measured by the motor encoder from a known home; on a stall reverse 30–180° and retry three times, then JAM; two dry pitches = EMPTY." [V12; 9,980,463; 6,008,597]

---

## 4. Failure table (merged and deduplicated from the three patent tracks)

- **Track codes:** Vend (patents-vending), Sing (patents-singulation), Univ (patents-universal), each with its own F-number.
- **"Rep."** = representable in the arena: Y, N, or proxy.

| # | Failure as a mechanism | Patents (opened) | Track refs | Field cure | Arena test | Rep. |
|---|---|---|---|---|---|---|
| PF1 | **Inlet or closing-edge shear and pinch** ("rotor crunch", scissoring): a unit half in a cell meets a fixed edge | 3,574,411; 4,427,136; 6,206,247; 5,655,853; 4,470,519; 5,603,429 FIG. 8C | Univ F1, Sing F9, Vend F16 | Side inlet; gap > 2d; relief passage; brush then knife; tapering slot; no shear edge | Phase-binned stall histogram: fail if torque peaks cluster within ±10° of the closing edge. Shear event = a unit centre within 0.5d of a closing edge with relative speed > 0. | Y |
| PF2 | **Gap squeeze**: a clearance between 0.25d and 2d traps a unit | 4,427,136 | Univ F2 | Clearance rule | Static clearance audit per payload class. `[R3]` jam_wheel reproduces it. | Y |
| PF3 | **Strike-off pushed aside by the load**, so a double | 5,191,998 bkgd; 2,664,227 | Vend F1, Univ F4 | Anchor both ends; few radially aligned detents | Double rate vs fill level (10/50/100%); log strike-off joint deflection at each double | Y (gravity flaps) |
| PF4 | **Fixed strike-off height**: large units stall, small ones squeeze under | 5,191,998; 2,664,227 | Vend F2, Univ F5 | Height as the change part | Run P2 and P3 on one setting, then with the change part; the change part must fix it | Y |
| PF5 | **Pocket sized for the large unit takes two small ones; sized for the small, misses large ones** (graded-seed problem) | 3,552,601 bkgd; 4,111,332 FIG. 10 (6–7% band) | Sing F1, Univ F13 | One disc per band; two-size finger cell | S2 at ±3% and a ±7% stress seed; doubles and zeros per class | Y |
| PF6 | **Extra unit partly seated in the aperture, or lodged between pocket edge and floor**, so a jam | 6,536,623 bkgd | Vend F3 | Pocket < 2d on every chord; agitator springs | d ±3%, μ 0.3–0.6; body pair at each stall | Y |
| PF7 | **Arching or bridging above the pockets**, so zeros | 2,990,975 FIG. 6; 7,178,697; 4,561,572; 3,028,049; 9,980,463 | Vend F4, F12, F15; Univ F6, F17 | Yielding hub agitators; flush wall rotor; throat ≥ largest dimension | Arch detector (units within 3d of the throat, zero velocity > 1 s) on P5, P6, P7 | Proxy (the arena under-reports arches: failures track) |
| PF8 | **Head load on the meter** jams it | 4,470,519; 5,749,797 | Sing F10 | Channel W < 2d; shield bracket | S1 at 30/60/100% fill: peak torque must not rise > 25% | Y |
| PF9 | **Rider follows the seated unit down**, so a double | 6,182,859 FIG. 3–6; 4,589,433 (agitated rider) | Vend F7, Sing F6 | Upper holder spring; antidoubling wiper | Tag doubles where the 2nd unit's centre was above the rotor top at release | Y |
| PF10 | **Elongated units wedge** in pocket or chute | 2,880,906 bkgd | Vend F8, Sing F5 | Orienting cone channels | P5 at random orientation: stalls; entry angle | Y |
| PF11 | **Shaped units interlock** in one opening | 2,930,509 | Sing F5 | Stepped cavity admitting a fixed pose | P6 and P7: a pair in contact inside one pocket at release counts as a double | Y |
| PF12 | **Darter or bounce**: a late unit or one unit counted twice | 4,111,332 | Sing F3, F4 | Guard section; debounced switch | Exit crossing times; G8 mock with a double pulse | Y |
| PF13 | **Agitator pin carries extra units** | 5,092,817 | Sing F7 | Pins retract at the outlet | Units touching an agitator at the outlet angle = 0 in G9 | Y |
| PF14 | **Disc joggle / axial play**: the knife strikes pins | 4,589,433 | Sing F8 | Axial preload | ±0.2 mm axial jitter on the rotor; knife contact force ≤ G5 | Proxy |
| PF15 | **Fragment or oversize unit wedges between rotor and chute; reversing cannot free it** | 5,224,659 bkgd | Sing F11, F12; Univ F9 | Size-tolerant gates; access plate | Inject one 0.5d piece per 50 and one +10% unit; must clear within 3 retries | Y |
| PF16 | **Unit stuck in a container, crushed against the exclusion shell** (carry-back) | 4,534,492 text; 4,427,136; 5,655,853 | Vend F10, Univ F7 | Yielding notches on both sides; closed pockets | Carry-back count after the outlet at μ 0.6 | Y |
| PF17 | **Rotor rides up on stuck material** | 4,511,067 | Univ F8 | Spring float with a lift stop | Rotor lift and axle radial force (G5) | N (no springs) |
| PF18 | **Jam breaks the gear train before the motor stalls** | 5,172,605 bkgd; 4,534,492 (curb 109, debris) | Vend F11, F14 | Gear so the motor stalls first; slip clutch | G4/G5 at stall; tooth force ≤ 10 N | Partial (clutch not simulated) |
| PF19 | **Jam not reported** | 6,182,861; 6,008,597 | Vend F13 | Vend sensor; current trichotomy | G8 mock JAM scenario | Y (G8) |
| PF20 | **Pocket fills only if the pile reaches it** (an empty pocket is a skip, the residual error of every sensorless pocket meter) | 4,450,979; 6,581,535; 5,092,817; `[R3]` ref wheel open loop: the first command was a zero in every seed | Sing F19 | Uphill loading leg; agitator; progressive exposure | G9 near-empty run: zero rate in the last 20% of the hopper reported separately | Y |
| PF21 | **Deep tread or cell passes small units in groups** | 10,421,615 FIG. 1B | Sing F17 | Adjustable tread | P2 on a P1 cell: units per cell > 1 = fail | Y |
| PF22 | **Stripper stiffness or position wrong for the unit** (too stiff starves, too soft doubles; needs per-meter tuning) | 6,273,010; 7,162,963; 5,170,909 | Sing F13, F14 | Two-set brush; adjustable position; design the stripper out with cell geometry | Stripper position ±0.5 mm robustness; stiffness sweep (proxy) | Proxy |
| PF23 | **Products driven under the helix, or wedged at its discharge**; a sagging coil jams a divider | 4,312,460; 4,240,563 | Univ F10, F11 | Hold-down pin; insert trough | Helix phenotypes only | Y (if a helix is built) |
| PF24 | **Screw draws only from the back** (dead zones, stranded units) | 5,101,961 | Univ F12, F15 | Growing capacity per pitch | Draw-down profile; stranded ≤ 2 (G3) | Y |
| PF25 | **Crushing, fines, opened capsules** from rigid deflectors and gates | 6,182,859; 6,964,355; 4,561,572; 11,089,894; 5,685,435; 9,980,463 | Vend F5, F6, F18; Univ F14 | Rolling sleeves; soft vanes; gentle reverse | Peak per-unit contact force vs an ASSUMED damage limit | Proxy (rigid bodies never break) |
| PF26 | **Narrow size range: adapting means a new machine** | 4,534,492 bkgd; 3,114,448 bkgd; 3,888,387 | Vend F9 | One change-part module | G10: count the parts that differ between class configurations; > 1 fails | Y (static) |
| PF27 | **In-phase stairs**: uneven power, weak singulation | 8,413,795 | Sing F18 | Phase variator | RMS/peak torque ratio | N (no step feeder) |
| PF28 | **Error not attributable to a part** | 7,086,269 | Sing F16 | Per-finger ledger | Log the pocket index with every error | Referee change |
| PF29 | **Sensor dependence**: a failed detector halts the machine | 4,609,058; 5,655,853 | Univ F18 | Drive-side count | G9 open loop plus a sensor-dead run | Y |

---

## 5. PATENT GENEALOGY (backward links among opened patents; merged across tracks)

`A → B` means B cites A. `✗` = not opened. No track walked forward ("cited by") links, because Google Patents is blocked.

```
BULK-VENDING POCKET WHEEL (PA1) — Vend §3 + Univ §3, joined
 Hull 964,782 (1910, counting disc + revolving brush 31)
 │   ├─→ Schwarzli 5,191,998 (1993, brushes anchored both ends, height ring = change part)
 │   │     └─→ Coleman 6,536,623 (2003, drop-in wheel; 'peanut' two-up slot)
 │   └ ⋯ Hall 2,930,509 (1960, SK&F tablet counter) names "Hull (1910)" without a number:
 │         probably this patent [link R0, not verified]
 Probasco 2,537,317 (1951, Oak) → 2,664,227 (1953, detents yield fwd + up)
 │   ├─→ Schwarzli 4,534,492 (1985, pocket plate 98 + reducer 87 = change-part stack)
 │   │     └─→ 5,191,998
 │   ├─→ 5,191,998
 │   └─→ Northwestern 6,182,859 (2001, sleeved ejector + rider holder)
 2,537,317 → 2,880,906 (1959, capsule-orienting cone) ─┬─→ Eppy 3,028,049 (1962, replaceable cup)
 │                                                      │     ├─→ 3,822,004 → Parkway 6,182,861 → Lama 9,607,465
 │                                                      │     └─→ 4,534,492
 │                                                      ├─→ Haymond 5,452,822 → Kovens 5,833,117 (PA7) → 6,536,623
 │                                                      ├─→ 6,182,859
 │                                                      └─→ 6,536,623
 Sereno 2,990,975 (1961, capsule pockets + skew wire agitators) → 4,534,492, 5,191,998, 6,182,859
 3,018,148 → 5,452,822;  3,783,986 → 5,190,133 → 6,182,859
 Molon 5,172,605 (stall before break) → 6,182,861, 9,607,465
 Mars 5,685,435 (volumetric shuttle) → 6,182,861, 9,607,465

ROTARY AIRLOCK (PA3) — Univ
 Raymond 1,437,863 ✗, Hogin 2,663,465 ✗ → MacKay 4,427,135 ✗(text) ~ sibling of 4,427,136 (gap > 2d)
                                            4,427,136 → Young 6,206,247 (relief passage)
 Oholm 2,886,216 ✗ … Vogt 3,399,931 ✗ → Sprout 3,574,411 (side inlet)
 Diez 3,995,777 ✗ … Gerritsen 5,118,224 ✗ → Wormser 5,655,853 (brush + knife) → 5,997,220 ✗ (continuation)
 Hohne 3,195,241 ✗, Mitchell 5,413,256 ✗ → ASJ 6,966,466 (staggered edges)

HOUSEHOLD MEASURING ROTOR (PA3 variants) — Univ
 Field 2,920,796 ✗ → Martin 4,511,067 (floating rotor, pocket blocks) → 5,833,097 (text), Landau 6,964,355 (silicone paddles)

SEED METERS (PA4, PA5, PA13) — Sing; one reflective-mutation chain
 Oehler 2,647,662 ─┐
 Keeton 3,308,774 ─┴→ Hansen 3,552,601 (fingers + dimples) → Schick 5,377,867, Sauder 7,086,269, Sauder 7,162,963
 Deckler 3,888,387 (air pocket; user-installed discs)
   ├→ 3,999,690 → 4,450,979 (progressive exposure) → Luxon 6,273,010 → Barry/Kinze 6,581,535 → 7,162,963
   │                                                 ├→ 7,086,269 ; → 7,162,963
   └→ Lundie 5,170,909 (shallow teardrop cells; also cites 3,999,690 and 4,450,979) → 6,581,535, 7,086,269, 7,162,963

COIN HOPPERS (PA5) — Sing
 Breitenstein 3,942,544 ✗, Abe 4,437,478 ✗ → Abe 4,589,433 (knife + antidoubling wiper) → Abe 5,092,817 (tilted-carrier pins)
 Crane 9,401,060 cites Abe 5,066,262 ✗ (no opened link)

PILL COUNTERS (PA5) — Sing
 Upjohn 453,873 (1891) · Hall 2,930,509 (1960) · Hurst 4,111,332 (1978): no links among the opened

HELIX VENDING (PA9) — Univ
 Wittern 3,929,255 ✗, Pitel 3,935,966 ✗, Lotspeich 4,061,245 ✗ → 4,240,563, 4,312,460 (→ 7,367,471 ✗), 4,600,119
SCREW FEEDER: Laidig 4,015,734 ✗ … → Jenike & Johanson 5,101,961
VIBRATORY BOWL: 3,114,448 → 3,224,553 ✗
STEP FEEDERS: Petryshen 8,413,795 → Saastamo/USNR 10,421,615
SPHERE FEEDERS / ESCAPEMENTS (PA6, PA11): five independent roots, none cites another —
 Cronan 4,470,519 · grinding-ball verge 5,224,659 · Burns shuttle 5,624,054 · star wheel 5,749,797 · Shen tube claws 8,146,778
ISOLATES (no link to any opened patent): 1,662,472; 5,259,532 (citation block unreadable); 5,603,429 (PA2);
 5,664,698 (PA4); 6,008,597; 6,241,123; 9,980,463; 10,380,833; 11,089,894; 4,561,572; 6,988,465 (PA6);
 11,553,691; 8,893,654; 11,219,329; 2,540,259; 4,609,058
```

**Cross-track links found only by merging**
- 2,990,975 and 5,191,998 sit in both the vending and universal trees. Joined above.
- Hall 2,930,509's unnumbered "Hull (1910)" is very likely the vending track's opened Hull 964,782. This is R0 until someone reads 2,930,509's citation line against it.
- The universal track's "4534429" in its unread list looks like a typo for 4,534,492, which the vending track opened.

**Read as a lineage of prompts.** These are the M-prompts the field itself used:
- **Oak/Schwarzli line:** "make size a change part" (plate → brush height → wing angle).
- **Airlock line:** "move the inlet, widen the gap, or give the excess a path."
- **Seed-meter line:** each child names its parent's failure and adds one part. This is the cleanest real-world example of BREEDER's reflective operator.
- **Sphere feeders:** they never cite each other, so the escapement, shuttle and shielded star were re-invented. That is a crossover niche (PA6 × PA1 × S6 head relief).

---

## 6. Evidence upgrades (a snippet or unread lead is now an opened patent)

| Patent | Status in the other track | Now | Opened by |
|---|---|---|---|
| US 6,536,623 | failures.md F-1: `[snippet]`, figs NOT | Opened, FIG. 1–4, claims 6, 10 read | patents-vending |
| US 6,964,355 | failures.md: host blocked (fab.cba.mit.edu PDF) | Opened, FIG. 2 | patents-universal |
| US 6,182,859 | patents-universal: downloaded, unread / snippet | Opened, all 4 sheets, FIG. 1–9 | patents-vending |
| US 11,089,894 | patents-universal: snippet only | Opened: abstract plus sheets 1–18 (FIG. 5 seen) | patents-vending |
| US 6,241,123 | patents-universal: downloaded, unread | Opened, sheets 1 and 4 (on/off gate; excluded) | patents-vending |
| US 4,534,492 | patents-universal: cited by 5,191,998 ✗ | Opened, all 9 sheets | patents-vending |
| "Hull 1910" | patents-singulation: number not given | 964,782 opened (link R0) | patents-vending |

Still **snippet only**, with no patent track opening them:
- 11,641,954; 6,182,864; 8,870,024; 9,278,788; 10,450,152; 11,051,636; 8,025,180; 10,679,455; 8,712,585; 5,356,035; 3,998,357; 5,616,075; 1,584,395; 3,894,657 (Eckmayr); 7,878,376; 5,997,220; EP 2,241,521 / US 2010/0237267; 5,524,796; 6,050,456
- 3,572,548; 3,670,671; 7,093,548; 6,997,341; 6,561,377; 4,018,358; 2,509,069; 5,152,716; 7,497,769; EP 1,544,805; 7,144,319; 5,392,955; 6,877,501; 6,460,530; 9,352,909; 9,840,372; 9,517,890
- PMC8831804 (finger-clip meter rates)
- US 11,219,329 "1 g per rotation"

---

## 7. LDraw spot-check (done by this keeper, `/home/user/ldraw/ldraw-parts-library/complete/ldraw/parts/`)

I checked 70+ IDs; every ID used in the seeds is present. Five quoted:

| ID | First line of the `.dat` file |
|---|---|
| 54696 | `0 Electric Spike Prime Medium Motor` |
| 18938 | `0 Technic Turntable 60 Tooth Top` |
| 76019 | `0 Technic Gear 24 Tooth Clutch with DkGray Center` |
| 30565 | `0 Plate  4 x  4 Corner Round` |
| 37308 | `0 Electric Powered Up Colour Sensor` |

Also present:
- 45601 (`Electric Powered Up 6 Port Hub ...`, the SPIKE Prime hub)
- 3649, 3648b, 3647, 4716, 74611, 11213, 44375a, 60581, 3040b, 3665a, 6629, 6632, 32063, 32316, 32524, 3707, 3713, 4032a, 2498, 2497, 4185a, 3941, 3958, 41539, 2431, 3023, 15573, 3794b

**Traps**
- `45603` (the FITNESS motor number) is **absent**. It cost the reference wheel G7 (`unknown_ids: ['45603']`, `runs/ref_wheel_v2/report.json`). Always name the motor `_54696`.
- `3665` and `4265c` are "~Moved to" stubs. Use 3665a and 32123a.
- `6538c` is missing.

---

## 8. Arena-representability notes (from `arena/CONTRACT.md`, `CONTRACT_V2.md`, README limits)

- **What the arena can represent**
  - Rigid pockets, walls, slots, ramps, cones.
  - Follower gears and discs (linear ratios).
  - Gravity flaps on passive revolute joints with range limits.
  - Free-spinning passive rollers.
- **What it cannot represent**
  - Springs: passive joints have no stiffness.
  - Cams, pawls, ratchets, detents and clutches: no part-on-part contact.
  - Reciprocation: the drive is forward-only and followers are linear.
  - Bristle compliance, crushing, cohesion.
- **Consequences for the seeds**
  - Every "yielding" strike-off is written as gravity flaps with range anchors, or a rigid moving roller.
  - Every "pawl" is written as a rotating notched disc.
  - The slip clutch 76019 goes on the BOM as a real-build part, but the arena's stall-reverse controller is what protects the drive in simulation.

---

## 9. Gaps (what the patents could not give)

- **No drive torque, force or speed numbers** for any vending, singulation or airlock patent in 74. Every G4/G5 margin is still R0 or R3-from-reference only.
- **No measured double, skip or jam rates** in any opened patent. Only Sauder 7,086,269 gives the test method. The rates in PMC8831804 are a snippet.
- **Every discrete-article ratio outside these is ASSUMED:**
  - 4,111,332 FIG. 10 (1.15d width, 6–7% band, 20/60/10° sections)
  - 4,427,136 (gap > 2d)
  - 6,536,623 (two-up slot ≈ 2d)
  - 5,191,998 FIG. 4 (pocket/wheel ≈ 0.33, centre ≈ 0.59R; drawing measure)
  - 6,182,859 (ejector heights)
  - 6,988,465 (90° notch, 1.5 in, 3:1)
  - 6,964,355 (80 mm, 6 paddles)
  - 9,980,463 (bucket 25–35% of circumference, 50–90% of radius; reverse 30–180°)
  - 4,470,519 (W < 2d, D ≥ 1d)
- **Image-only PDFs not OCR'd** (tesseract > 100 s per page): 9,607,465; 10,380,833; 11,089,894; 5,685,435; 9,401,060; 10,421,615; 11,553,691; 11,219,329.
- **Forward citations** were not walked by any track, so the genealogy is backward-only.
- **CPC-class search** (G07F 11, B65G 47/14, A01C 7) was not run systematically.
- **No service manuals**: no real wheel dimensions in mm.
- **Compliance-dependent mechanisms cannot be tested here:** springs, brushes, detents, fingers. They need an R4 bench or a spring-proxy referee extension.

---

## 10. How to merge this into `ATLAS.md` (for the keeper who owns it)

1. **Species.** Add PA1–PA8 as patent-sourced species. Where `ATLAS.md` already has the same mechanism, attach the "Evidence" column instead of a new row:
   - pocket wheel, coin plate, candy wheel (failures F-1, videos V3, V6): PA1
   - star wheel, rotary valve: PA3
   - heap-dipping ring, Ferris pocket wheel (lego-movers L1, videos V6): PA4
   - inclined holed disc (videos V1): PA5
   - rotating-cylinder escapement, two-knuckle gate (failures F-6, F-12; videos V7): PA6
   - helix (failures F-7; videos V4, V5): PA9
   - step lifter (lego-movers L2): PA12
2. **Evidence upgrades.** Apply §6. In particular, failures F-1's 6,536,623 is now opened.
3. **Failures.** Append PF1–PF29 to the failure table, and keep the X-codes of failures.md as cross-refs. PF1/PF2 ≈ X8, PF7 ≈ the arch rows, PF18 ≈ the 76019 fuse rows.
4. **Genealogy.** Copy §5 as the PATENT GENEALOGY section.
5. **Seeds.** Merge `seeds-patents.json` into `seeds.json`:
   - Keep at most 2 units per species after the merge; where both files seed the same species, keep the one with more opened evidence.
   - Keep ≥ 4 units whose P carries opened-patent fragments: units pat-s01, s03, s05, s07, s09 and s11 qualify, and all 12 cite patents.
