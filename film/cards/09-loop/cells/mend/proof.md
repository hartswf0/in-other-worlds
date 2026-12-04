# Cell 4 "mend" (film frames 960-1271): proof

Maker's record. Numbers are in `proof_numbers.json` (written by `build/proof.py`); rerun with `python3 build/cut.py && python3 build/render.py && python3 build/proof.py`. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was watched at speed or listened to.

**r1 (repair).** Rebuilt against the current upstream files; their hashes are in `proof_numbers.json` under `upstream`, and `build/proof.py` refuses to run if they have changed since `build/render.py` did. The chain window, the cell grid, its two anchor cells, the cameras and the spider's path are now derived from `cells/cross/line_cross.json` and `handover_cross.json` (no fixed sample indices or offsets). The r0 clip is kept as `clip-r0.mp4`, its numbers as `proof_numbers_r0.json`.

## Continuity with cell 3 (measured)
- Outside the stretch the chain replaces, the opening ink mask is pixel-identical to `sources/cross/final_mask.png`, the mask cell 3's render ends on (written 22:05, 16 s before its clip). Inside that stretch the 47-node chain is centred on, and takes its width from, the ink in that mask. Whole-sheet difference between this cell's first-frame mask and cell 3's last: 782 px of 284,324 ink px (IoU 0.99726), all of it in the chain stretch, from resampling at 12 px. Asserted in `render.continuity` (threshold 0.995). It is not exactly equal.
- The comparison uses a git-ignored file. If it is absent the chain falls back to the json widths and only a sample-level comparison is made (`continuity.json` says which).

## What is on screen
1. 960-1079, close, static. The bottom of the second loop. The 1956 glass rod comes in from below (outside the loop) and presses the line upward. It bows 67 px and springs back; bows 115 px and springs back; the third push goes on until the line parts (cell frame 99), the ends whip up to 464 px and fall; the left one comes back to its place as a stub, the right one swings down and hangs.
2. 1080-1115, whole sheet. The eight with a gap in it; the 1956 spider comes along the outside of the line with its legs on the line's outer edge.
3. 1116-1195, close, travelling with the spider. It walks under the line to the left end, lets itself down on a thread, swings across and hauls up to the tip of the hanging right end, then goes round to the outside of the old line. The thread goes slack between the two ends and sags.
4. 1196-1247, close, static. Ink creeps along the silk from both old ends, a cell at a time, and meets (cell frame 272). The spider creeps on along the outside of the old line at the right (2 sheet px a frame).
5. 1248-1271, whole sheet. Two loops again, the second closed by a thin V that hangs below where the line was. The spider walks away up the outside of the second loop, legs on the line. Hard cut.

## S111 Stability Seeking Machine
What was run: `sim.run_chain`. The 62 samples of cell 3's ink under the rod (first-lap samples 79-109, found as the lowest point of the second loop plus 282 px of arc either way, and the second-lap samples lying on them) are replaced by 47 unit masses at 12 px. Each is held to its place by a grip spring, to its neighbours by stretch springs whose stiffness is proportional to the line's own width there, and by bending springs; the rod is a disc driven by position. Stability criterion, stated in the code before the run: every node within 130 px of its place (beyond that the grip fails for good), every segment strain below 0.85, and after release every node back within 1 px inside 24 frames.

| press | rod depth | peak displacement | peak strain | frames to within 1 px after last contact | verdict |
|---|---|---|---|---|---|
| 1 | 70 px | 67.4 px | 0.160 | 14 | recovers (measured) |
| 2 | 120 px | 114.8 px | 0.410 | 15 | recovers (measured) |
| 3 | driven at 13 px/frame until failure | 192.1 px at the contact node | 0.850 | never | fails: 9 nodes lose grip, segment 17 parts at rod depth 197 px (measured) |

- Break position: segment 17, which is the strain maximum at that substep (0.8505; next 0.8284 at segment 18, 0.7905 at 16). It is 66 px to the left of the rod's contact node (23), at the edge of the peeled zone, not under the rod and not at the thinnest ink (53.2 px there; thinnest in the chain 46.8). Nobody placed it. On the r0 line the same parameters broke segment 18 of 47; on this line 17 of 46: the place moved with the line (measured).
- Displacement and recovery curves for all three presses: `proof_numbers.json` S111.presses[].curve_mid_px and S111.third.curve_mid_px.
- Simulated against real: in clip b9bbcf68, source frames 160-232, 81 web points were tracked (LK) while the real rod withdraws; 4 of them move more than 6 px and come back to within 1 px. Their 90-to-10 percent return takes a median 1.97 s. The simulated line's takes 0.083 s (2 frames). Mismatch: a factor of about 24. Reason, as far as the frames show: the real return is paced by a hand drawing the rod slowly out of sticky threads, not by a free release; the simulation lets go in 4 frames. No parameter was fitted to the footage, so the sim is not validated by it; the comparison only says they differ and by how much (measured; 4 points is a thin sample).
- Tuning, declared: nine settings of gravity, damping, peel distance, stretch stiffness and break strain were tried. The break strain and peel distance were chosen after seeing the first two presses' peaks, so "two recover and the third fails" is partly by construction; where it breaks is not. No parameter was changed for r1: the same values were run on the rebuilt line.
- Not done: no physical homeostat; no multi-unit uniselector search (plan.json not_enacted). One chain, one disturbance family of three.

## B13 Willett Secondary Motion
- Links: (a) the two loose ends are the peeled nodes of the same chain, now with gravity 14 px/f^2 and damping 0.5/f; (b) the spider's body is a spring-damper link (0.42 rad/f, zeta 0.45) to its path target, so it lags by up to 40 px (5 px at the moment it attaches, at most 7 px while the rule runs); (c) the silk is a chain of point masses between the two ends, rest length the paid-out length capped at 1.25 of the chord, which settles into a sag.
- Numerical invariant: after the break the ends are within 1 px of rest in 27 frames (bar: 36). Deviation 287 px at +6, 119 at +12, 40 at +18, 4.8 at +24, 0.65 at +30 (measured). The first setting tried took 56 frames; gravity and damping were raised to meet the bar.
- Ablation kept: `control_links_off.mp4` (cell frames 92-149 and 170-215 with links off: the ends are at rest on the frame of the break; the spider sits rigidly on its path).
- Perceptually judged from frames 97-112: the two ends fly apart upward and the right one drops and hangs; it reads as something that was held taut letting go. Not judged by anyone who did not build it.
- Not done: the spider's legs are not separate spring-damper links. They are the footage's own leg positions; r1 advances one matte for every 9 sheet px the body actually travels, so the legs stop when the body stops, but a leg is not planted and held. The silk was still moving 0.6 px/frame when it was frozen for the cell grid (under 1 px/frame after 19 frames; it was given 34). The tips of the loose ends are held fixed while the spider and silk hang on them.

## S160 Cellular Rule Exploratory
- Engine: `sim.moore` + `sim.life_step`, neighbour counts taken from the old grid only.
- Checked before any other rule is used (proof.py asserts and stops otherwise): blinker exact for 8 generations; glider exact for 8 generations on a 12x12 torus, each generation equal to the hand-typed phase and generations 4 and 8 equal to the start shifted by (1,1) and (2,2) (structurally verified). An in-place raster-order update gives a different blinker, so the semantics tested really are synchronous.
- Finite boundary, labelled: on an 8x8 field with dead edges the same glider reaches the corner at generation 17 and ends as a 2x2 block. That is an edge artifact.
- Changed rule, labelled: G in `sim.grow_step` is not Life. Three states (paper, silk, ink). G1 silk becomes ink if any of its 8 neighbours is ink. G2 paper becomes ink if two opposite neighbours are ink. G3 nothing else changes. Dead boundary; 79x63 cells of 8 sheet px with origin (1888, 1264), derived from the bounding box of the broken line and the silk plus 64 px. `render.build_world` asserts that both anchor cells, (11,17) and (68,11), are inside the grid and on ink (structurally verified).

## S162 Self Repair Image System
- Constructed, not trained; there is no target image in the code. Test is connectivity: an 8-connected ink path between a cell on the left old line and one on the right, then 200 more steps.
- Film case: not connected before; connected at step 16 (40 silk cells, growth from both ends, none left as silk); 0 cells change in 200 further steps (measured; `proof.py` asserts all four). G2 also turned 3 paper cells to ink at notches and at the joins.
- Unseen cases, made after the rule was fixed: four random breaks (line 3-6 cells thick, gap 15-36 cells, random silk route; seeds 11-14) all reconnect (steps 9, 14, 28, 21) and are unchanged for 200 steps. Six ink cells of the mended span worn back to silk: regrown in 3 steps. One cell cut out, silk and all: not repaired on this line (on the r0 line G2 closed it in 1 step; here the span runs diagonally through that cell and its two neighbours are not opposite). Six cells cut out, silk and all: not repaired. So two of the seven damage cases fail. The rule regrows ink along silk; it does not make silk.
- Where the span is: mean distance from the lost path 146 px (max 244), against a line 55 px wide; the span is 14 px wide. So the loop it closes is not the one that was there (measured).
- Limits: the rule is trivial by design (flood along a substrate). Persistence here means "fixed point", not resistance to noise. No learned response exists to generalise.

## S206 Self Maintaining Organization Probe
- Definition used: a system is self-producing only if the processes that make its components are themselves among its components, so that with outside makers taken away it still regenerates a lost part and its own boundary.
- Paired run on the identical break: with the spider, the span carries at step 16. Without the spider (no silk), 400 steps: 1 cell changes (G2 fills a notch in the old ink, not in the gap) and the gap stays open (measured). The no-spider grid is derived from the same broken line without the silk, so its box is smaller; the break is identical.
- Finding: negative. The line does not renew itself. The silk comes from the spider, the ink only travels along it, and the rule cannot replace silk that is cut away. The line is externally maintained; nothing in this film is self-producing, and no biological claim is made.

## Frames (measured from `sources/mend/frames-mend` and the layer masks)
- Rod: 118 frames on screen, 31 distinct GrabCut mattes, up to 784 px long. Spider: 192 frames, 15 distinct mattes (41 cut, 14 rejected for shape jumps, 15 kept whose line-side legs reach 104-115 layer px), 238-529 px across in the close shots, 79-169 px in the two whole-sheet shots.
- Absence and contact: in all 60 whole-sheet frames, 0 photographic pixels inside any closed loop (one closed loop while the second is broken, two after the mend). The spider's body axis is 206.5 sheet px from the centreline, so that its line-side leg tips lie on the ink: in 59 of the 60 frames spider pixels overlap the ink (median 48 px at frame scale); in frame 308 they do not (the heading lags on the bend).
- 2 of 312 frames are within 0.02 grey levels of the frame before, consecutive. Five shots, the longest 5 s.
- Sound: the 1942 Command Performance track is dropped. Bed is now the stretch cells 2 and 3 use: optical-track surface noise from Going Steady? (1951), clip e3bb83b5, 5.0-6.5 s, laid forward, backward, forward. Speech check on the 13 s stem as laid: voicing strength (normalised autocorrelation peak at 80-300 Hz lags, 608 windows of 43 ms) median 0.20, maximum 0.47, no window above 0.6; level modulation depth 0.26; 46% of energy between 300 and 3400 Hz. Reading: no voiced speech (measured, not auditioned; an unvoiced whisper would not be caught by this test). Everything else is synthesized from the picture's numbers. Lowest half-second RMS after encoding -30.8 dBFS (measured).
- No type, no lamp change (lamp 1.0 throughout: every frame is new to the instrument; cell 2's mapping was not called, see amendments).

## What failed or is weak
- The simulated recovery is about 24 times faster than the real thread's measured return, and the sim was not fitted to it.
- The rod is a thin stick beside a very heavy line; it is long (two thirds of the frame) but under a tenth of the frame wide.
- The spider is a water spider cut from an underwater shot. r1 mattes no longer carry grey background (pixels within 7 grey levels of the water are dropped), but only 15 of them are used, from three separate runs of source frames (404-407, 411-418, 443-447), so the leg pose still jumps where the runs join; its right-hand legs are short in five of them. Legs advance with distance travelled but no foot is pinned to the line.
- In the whole-sheet shots the spider is 79-169 px: it touches the line, but it is small.
- The opening mask differs from cell 3's last by 782 px in the chain stretch.
- One more damage case fails on this line than on r0's.
- The crossing itself is short (about 130 px of sideways travel on a 240 px gap); most of the mended span's length is the drop to the hanging right end.
- No silent, textless run was shown to anyone outside the build.
