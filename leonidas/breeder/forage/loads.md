# Load forage · torque, axle, pin, gear and clutch limits for gates G4 and G5

Forager: LOAD FORAGER, 2026-12-20. Feeds `breeder/FITNESS.md` gates **G4 (torque margin)** and **G5 (mount and axle load)**.

## How to read this

- **opened = yes** means I read the primary text myself. Here that is only the local Pybricks source clone (`/tmp/claude-0/s/647365824121/scratchpad/src/pybricks-micropython`, commit `922d142e85f946dbff0a08a6d2bb91095bfe7662`, 2026-11-26, the same clone that `phone.md` cites) and the local LDraw library.
- **opened = no (SNIPPET)** means the number came only from a WebSearch result summary. I could not open the page. Treat these as leads, not measurements.
- **Blocked hosts.** Fetches failed with `ENOTFOUND` (outside the session's allowed network domains) for:
  - `www.philohome.com`: the motor comparison page, the main measured source for LEGO motors
  - `cdn.shopify.com`: copies of LEGO's SPIKE 45603 and 45602 fact sheets
  - `research.usq.edu.au`: the Lostroh 2012 Technic connection test report

  After three hosts failed I stopped trying more, as the tool advised. Not attempted: eurobricks.com, hackaday.com, solidsmack.com, brickarchitect.com, education.lego.com, YouTube (Brick Experiment Channel), lugnet.com and static.rapidonline.com. To open them, these hosts would have to be allowed in the session's network settings.
- **DERIVED** means computed by me from cited or opened numbers. The scripts are `breeder/forage/tools/loads_motor_stall.py` and `breeder/forage/tools/loads_derive.py`, both run with `/home/user/s3dvenv/bin/python`. **ASSUMED** means it has no source.

## Table of claims

### Motors

| # | Claim | Value | Source | Opened |
|---|---|---|---|---|
| M1 | SPIKE Medium Angular 45603: stall torque | 18 N·cm (at 7.2 V) | LEGO fact sheet, https://cdn.shopify.com/s/files/1/0539/2056/3365/files/SPIKE_Prime_Tech_fact_sheet_Medium_Angular_Motor_45603.pdf (also https://www.scribd.com/document/803747697/techspecs-technicmediumangularmotor) | no (SNIPPET; host blocked) |
| M2 | 45603: maximum-efficiency point | 3.5 N·cm at about 135 rpm (7.2 V) | same LEGO fact sheet | no (SNIPPET) |
| M3 | 45603: no-load speed and current; supply range | 185 rpm ±15 %; 110 mA ±15 %; 5–9 V | https://static.rapidonline.com/pdf/70-6713_2.pdf (distributor copy of the LEGO spec) | no (SNIPPET) |
| M4 | 45603 Pybricks measured model point | 1018.64 g·cm = **9.99 N·cm at 4.6 rad/s (44 rpm)**, 0.51 A; no-load 16.6 rad/s (159 rpm), 0.09 A, at 7.2 V. The comment reads "Data from experiments by Pybricks authors". | `lib/pbio/doc/control/motor_data.py` (pybricks-micropython @922d142) | **yes** |
| M5 | 45603 stall torque implied by the Pybricks model | **13.8 N·cm at the shaft at 7.2 V** (16.0 N·cm motor side; internal friction 2.14 N·cm; stall current 0.67 A); 14.5 N·cm at 7.5 V; 17.8 N·cm at 9 V | DERIVED from M4 with Pybricks' own `make_model` equations (`motor_model.py`) | yes (inputs) |
| M6 | Pybricks default torque cap (`actuation_max`) | model torque at the maximum voltage, 9000 mV for the M and L angular motors, so about **20 N·cm**. This is not an axle-safe limit. User-settable via `motor.control.limits(torque=…)` in mN·m. | `lib/pbio/src/servo.c` lines 255–285; `motor/servo_settings.c` lines 326–329; `pybricks/common/pb_type_control.c` line 90 onward; `control_settings.c` lines 110–126 and 231 | **yes** |
| M7 | Pybricks default stall detector | speed below 20 °/s for 200 ms. FITNESS.md uses 0.5 s, which is a separate program-level rule. | `lib/pbio/src/servo.c` lines 269–270 | **yes** |
| M8 | 45603 / 45602 rated maximum speed in Pybricks | 1000 °/s (167 rpm) | `servo_settings.c` lines 300–315 | **yes** |
| M9 | SPIKE Large Angular 45602: stall and maximum efficiency | 25 N·cm stall; 8 N·cm at maximum efficiency (7.2 V) | LEGO fact sheet, https://cdn.shopify.com/s/files/1/0539/2056/3365/files/SPIKE_Prime_Tech_fact_sheet_Large_Angular_Motor_45602.pdf | no (SNIPPET) |
| M10 | 45602 Pybricks model point | 9.99 N·cm at 12.7 rad/s, 0.53 A; no-load 16.6 rad/s, 0.10 A, at 7.2 V. A linear extrapolation gives 42.5 N·cm at the shaft, which **disagrees** with the 25 N·cm in M9. The model point sits far from stall, so do not use this extrapolation. | `motor_data.py` (opened) + DERIVED | yes |
| M11 | Technic L 88013 (Pybricks model, "partially based on philohome") | 8.81 N·cm at 198 rpm, 0.52 A; no-load 315 rpm, 0.12 A, at 9 V. Extrapolated stall 23.7 N·cm (1.20 A). Rated 1500 °/s. | `motor_data.py`, `servo_settings.c` lines 277–283 + DERIVED | yes |
| M12 | Technic XL 88014 (Pybricks model) | 8.81 N·cm at 198 rpm, 0.47 A; no-load 330 rpm, 0.06 A, at 9 V. Extrapolated stall 22.0 N·cm (1.09 A). Rated 1500 °/s. | same + DERIVED | yes |
| M13 | XL compared with L | an informal test measured about 15 % more torque from the XL; speed and power are "very close" to the L | https://www.eurobricks.com/forum/forums/topic/173842-updated-motors-comparison-page | no (SNIPPET) |
| M14 | philohome measured torque/speed tables for all of the above | not obtained | https://www.philohome.com/motors/motorcomp.htm | no (host blocked) |
| M15 | Range of LEGO motor torques | 0.5 N·cm (weakest) to 16.7 N·cm (strongest, NXT). The NXT value 16.7 N·cm also appears as `tau_x` in Pybricks `motor_data.py`. | eurobricks/hackaday snippet; `motor_data.py` | partly (the NXT value is opened) |
| M16 | EV3 Medium motor | 12 N·cm stall | https://www.oreilly.com/library/view/learning-lego-mindstorms/9781783985029/ch02s02.html | no (SNIPPET) |

### Axles, gears, pins and clutch

| # | Claim | Value | Source | Opened |
|---|---|---|---|---|
| A1 | Technic axle: torsion where permanent damage starts | **about 180 mN·m = 18 N·cm** (10L axle, unbraced). Braced with ½ bushes: "mild damage" at 300 mN·m. This is anecdotal, quoting the Brick Experiment Channel. | https://eurobricks.com/forum/forums/topic/186378-how-strong-are-lego-axles-when-braced-by-12-bushes | no (SNIPPET) |
| A2 | Axles twist ("twizzlers") rather than snap | qualitative | https://news.lugnet.com/technic/?n=6452 | no (SNIPPET) |
| A3 | A large PF motor geared 9:1 reaches the torque at which an axle starts twisting | qualitative | https://www.eurobricks.com/forum/forums/topic/96367-axles-and-torque/ | no (SNIPPET) |
| A4 | Fatigue: an axle twisted to yield fails in 10–100 cycles | 10–100 cycles | https://hackaday.com/2020/03/17/can-lego-break-steel | no (SNIPPET) |
| A5 | LEGO universal joint pops apart | 0.4 N·m (40 N·cm) | https://hackaday.com/2025/07/01/there-are-better-lego-compatible-universal-joints-out-there | no (SNIPPET) |
| A6 | The plastic LEGO axle fails first in the Brick Experiment Channel comparison against carbon, aluminium and steel axles | qualitative; no number in the snippet | https://hackaday.com/2023/11/14/testing-various-properties-of-lego-compatible-axles ; video https://yt.d0.cx/v/yt/83MWj9viNhU | no |
| A7 | Axle cross-section geometry | 12 LDU = **4.8 mm** across; arm half-width 2 LDU, so the arm is **1.6 mm** wide | `/home/user/ldraw/ldraw-parts-library/complete/ldraw/p/axle.dat` (type-5 and type-2 lines); 1 LDU = 0.4 mm from `forge/facts/units.md` | **yes** |
| A8 | ABS strength lower bound used for LEGO | 5000 psi = **34.5 MPa** ("seems a safe lower bound") | https://bdml.stanford.edu/pmwiki/pmwiki.php/Main/CrawlerNotes | no (SNIPPET) |
| A9 | Axle bending yield moment | I = 15.84 mm⁴, Z = 6.60 mm³, so **M_yield ≈ 227 N·mm**. Yield force on a cantilever overhang: 57 N at 4 mm, **28 N at 8 mm (1 stud)**, 14 N at 16 mm. | DERIVED (A7, A8); elastic beam theory, no stress concentration | yes (inputs A7) |
| A10 | Axle torsion yield, thin-rectangle approximation | J ≈ 9.8 mm⁴, τ_y = σ/√3 = 19.9 MPa, so **T_yield ≈ 12.2 N·cm**. This is the same order as A1's 18 N·cm, and conservative. | DERIVED (A7, A8) | yes (inputs) |
| G1 | 24t clutch gear 76019: slip torque | **2.5–5 N·cm**, stamped on the part. It "always slips above 5.0, never below 2.5"; wear and static friction vary it. | https://news.lugnet.com/robotics/?n=12775 ; https://legomindstormsnxtstore.blogspot.com/2013/07/limiting-strength-with-clutch-gear.html | no (SNIPPET) |
| G2 | Clutch slip varies by version | the light-grey-centre version (76244) needs "much more torque" to slip than the marked dark-grey one (76019) | https://www.eurobricks.com/forum/forums/topic/41562-variations-in-24t-clutch-gear-60c01s-resistance | no (SNIPPET) |
| G3 | 8t gear strength (Brick Experiment Channel test with a PF M motor) | **4 N·cm: no trouble** (1:1). **12 N·cm** (3:1, against an 8t) and **20 N·cm** (5:1): teeth bent, counted as broken. Type 2 is weaker than Type 1. | https://www.solidsmack.com/engineering/how-much-load-can-lego-gear-handle | no (SNIPPET) |
| G4 | Gear-rack test: teeth snap | runs at 20, 36 and 60 N·cm (5:1, 9:1, 15:1); the snippet does not say which run broke first | same | no (SNIPPET) |
| G5 | Spur gear rule of thumb | "about 5 N·cm per tooth" (second-hand, from the BEC blog); bevel gears lower | https://www.eurobricks.com/forum/forums/topic/198474-bevel-knob-gears-max-torque | no (SNIPPET) |
| G6 | 8t and 12t gears have too few teeth for good load sharing | qualitative | https://bdml.stanford.edu/pmwiki/pmwiki.php/Main/CrawlerNotes | no (SNIPPET) |
| G7 | Gear pitch radius | r = 1.25·t LDU = **0.5·t mm** (module 1 mm): 8t 4 mm, 16t 8 mm, 24t 12 mm, 40t 20 mm | `forge/facts/units.md` "Technic gears" (geometry-verified against LDraw) | **yes** |
| G8 | Tooth force at the measured 8t failure | 12 N·cm ÷ 4 mm = **30 N** (failure); safe 4 N·cm ÷ 4 mm = **10 N** | DERIVED (G3, G7) | yes (inputs G7) |
| P1 | Technic liftarm pin connections in tension | baseline beam tension 715–816 N; 5-hole overlap with 2 pins **≈ 253 N** (about 126 N per pin); brick beam 843 N in tension | Lostroh 2012, https://research.usq.edu.au/download/9664f3e7f421869893937d61522186e342856e076cabdc2b42a9fc230d038324/2015329/Lostroh_LegoTesting_2012.pdf | no (SNIPPET; host blocked) |
| P2 | Friction pin compared with frictionless pin: rotational torque | **no newton figure found.** An informal test (bricks needed to turn a pin) gave a median of 3 bricks (new friction pin) against 4.5 (old), p = 0.03. Frictionless pins are meant for rotation points. | https://ramblingbrick.com/2021/01/27/what-if-they-introduced-a-new-technic-pin-and-nobody-noticed/ ; https://brickset.com/article/74062/a-history-of-technic-pins | no (SNIPPET) |
| P3 | Pull-out force of a single pin | **not found** | — | — |
| C1 | Clutch power (stud holding force) | LEGO keeps it secret but defines it in newtons | https://brickarchitect.com/cite/C2 | no (SNIPPET) |
| C2 | Separation force of two 2×4 bricks | **15.6 N**, method not stated (hobby site) | https://sean-reid.github.io/bananas-for-scale/thing/lego-brick-2x4/ | no (SNIPPET) |
| C3 | 2×2 brick crush failure (Open University) | 4240 N; compressive, not clutch | https://www.smithsonianmag.com/smart-news/how-much-abuse-can-a-single-lego-brick-take-343398/ | no (SNIPPET) |

### Load scale for comparison

| # | Claim | Value | Source |
|---|---|---|---|
| L1 | Weight of one 16 mm gumball at 1.2 g/cm³ | 2.57 g = 0.025 N; 150 balls = **3.8 N** in total | DERIVED from FITNESS.md (the density is ASSUMED there) |

## What the numbers say (plainly)

1. **The motor can break the drivetrain before it stalls.** The 45603 stall torque is 13.8 N·cm (Pybricks model, M5) to 18 N·cm (LEGO sheet snippet, M1). The Pybricks default torque cap is about 20 N·cm (M6). Axle torsion damage starts at about 12 N·cm (DERIVED, A10) to 18 N·cm (anecdote, A1), and an 8t gear bends teeth at 12 N·cm (G3). So **any reduction gearing, or even direct drive at full stall, can twist an axle or strip an 8t gear.** The arena's "torque limit = stall" lets the simulated motor push harder than the parts survive.
2. **Gravity loads are tiny.** A full hopper weighs about 3.8 N (L1). Radial loads come from torque reacting through gears (tooth force = torque ÷ pitch radius) and from wedged balls, not from weight. A jam at stall through an 8t pinion puts 34 N on the tooth (13.8 N·cm ÷ 4 mm), which is above the 30 N failure point (G8).
3. **The clutch gear is a ready-made mechanical fuse.** 76019 slips at 2.5–5 N·cm (G1). It caps transmitted torque below every failure number above. The price is that normal running must stay under 2.5 N·cm at the clutch, or it slips by accident.
4. **The motor mount is not the weak link if it is pinned.** Pin joints carry about 126 N per pin in tension (P1, snippet). Stud clutch is about 15.6 N per 2×4 pair (C2, unverified). A stud-only mount is the weak point.

## RECOMMENDED LIMITS for FITNESS.md

### G4 · Torque margin

| Item | Recommended limit | Status |
|---|---|---|
| Stall reference `τ_stall` | **13.8 N·cm**: the 45603 shaft stall at 7.2 V from the Pybricks model (M5). This is lower and more conservative than the 18 N·cm snippet (M1); keep 18 N·cm as the upper bound. | sourced (opened Pybricks data + DERIVED) |
| Peak motor-shaft torque | ≤ 50 % of τ_stall = **≤ 6.9 N·cm** (FITNESS.md currently says 9 N·cm, which is 50 % of the unverified 18) | the 50 % factor is ASSUMED (it was already in FITNESS.md); the value is sourced |
| RMS motor-shaft torque | ≤ **3.5 N·cm**. This is both 25 % of 13.8 (3.45) and LEGO's maximum-efficiency point (M2). | sourced (SNIPPET M2) and DERIVED |
| **NEW:** peak torque on any axle downstream of gearing | ≤ **6 N·cm**: half of the 12.2 N·cm torsional-yield estimate (A10), and a third of the 18 N·cm anecdote (A1) | DERIVED; the safety factor of 2 is ASSUMED |
| **NEW:** firmware torque cap in `control.py` | Set `motor.control.limits(torque=T)` with T (mN·m) ≤ 60 ÷ (gear reduction from the motor to the weakest axle). The arena must simulate the motor with this cap as the actuator force limit, not the 20 N·cm Pybricks default (M6). | DERIVED (opened Pybricks API source M6) |
| **NEW (optional):** clutch-gear fuse | If a 76019 is in the drive path: peak torque at the clutch must be ≤ 2.5 N·cm to avoid accidental slip, and the arena models slip at **U(2.5, 5) N·cm per seed** | sourced (SNIPPET G1); the per-seed draw is ASSUMED |

### G5 · Mount, axle and gear-tooth load

| Item | Recommended limit | Status |
|---|---|---|
| Gear tooth force F = τ ÷ r_pitch, with r_pitch = 0.5·t mm (G7) | Peak **≤ 10 N** for every mesh: the 8t safe point, 4 N·cm ÷ 4 mm (G3, G8). Failure ≈ 30 N. **8t pinions at the output stage get a hard fail when F > 15 N** (half of the failure force). | sourced (SNIPPET G3) + DERIVED; the factor of 2 is ASSUMED |
| Axle bending, replacing the flat 20 N | The bending moment at the bearing face is M = F_radial × overhang (or F·S/4 for a span S between supports). Limit **M ≤ 110 N·mm**, about half of the 227 N·mm yield (A9). Examples: ≤ 28 N at a 4 mm overhang, **≤ 14 N at 8 mm (1 stud)**, ≤ 7 N at 16 mm. | DERIVED from a SNIPPET ABS strength (A8) and opened geometry (A7); the safety factor of 2 and the neglect of stress concentration are ASSUMED |
| Flat radial cap (if the referee cannot compute overhang) | **≤ 14 N**, the 1-stud-overhang value, in place of the ASSUMED 20 N | DERIVED / ASSUMED overhang |
| Motor mount, pinned | ≤ **30 N per pin** in any direction (about ¼ of the 126 N per pin from P1) | SNIPPET + ASSUMED factor of 4 |
| Motor mount or any load path that depends on stud clutch | ≤ **7.8 N per 2×4-equivalent stud joint** in pull-off (half of C2's 15.6 N). Recommend that the referee **forbid stud-only motor mounts**. | weakly sourced (C2 unverified) + ASSUMED factor |
| Friction-pin pivots used as bearings | No number exists. Recommend that rotating joints in the drive path use frictionless pins or axles in round holes (design intent per P2), and that the arena add an **ASSUMED** 0.2 N·cm drag per friction-pin pivot until it is measured. | ASSUMED |

## What I could not do

- I could not open any primary web source. philohome, LEGO's fact sheets (cdn.shopify.com) and the Lostroh report (research.usq.edu.au) were blocked with ENOTFOUND. After those three failures I tried no other host. Every web number above is a search-snippet summary.
- No measured single-pin pull-out force, no newton or torque value for friction-pin rotation, and no 24t or 40t tooth-failure torque were found.
- The Brick Experiment Channel videos, which are the primary source for A1, A6 and G3–G5, were not watched.
- The axle bending and torsion numbers (A9, A10) are elastic estimates with no stress concentration, notch or creep. ABS at 34.5 MPa is a "safe lower bound", not a LEGO datasheet value. Both need a bench test (hanging masses on a cantilevered axle; a torque arm on a 10L axle) before R4.
- No hardware was run. The 45602 stall is inconsistent between the LEGO snippet (25 N·cm) and the Pybricks extrapolation (42.5 N·cm), and this is unresolved.
