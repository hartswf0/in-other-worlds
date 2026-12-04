# Proof — cell let-go, revision 1 (card 05, global frames 312-599)

Numbers are in `proof.json`, `sweep.json`, `history.json`, `trace.json`, `sound.json`. Rebuild: `build/run_all.sh`.
Nobody played this in real time or with sound: frames were looked at as stills and strips; sound was measured.
The first version is kept as `clip-r0.mp4`. This revision is re-made from cell 1's kit: it draws only through
`cells/as-it-was/build/kit.py` (cell 1's mast, stand point, body scale 2.3, attendant left of the disc, cut-outs,
outline rule: every 12th source frame, 3 px). This cell no longer cuts anything of its own.

Shots (scene frames; scene frame j is cell-1 clock 60+j throughout, cuts change the camera only):
0-23 wide (cell 1's stand) / 24-71 close at the mast head (deed at 24) / 72-167 wide / 168-239 close on the disc
(cell 1's own close-disc camera) / 240-287 wide.

## S270 Counterfactual Deed Switch

Run: `r1` is cell 1's published trace and kit, not re-made here. `r2` (parent r1) replaces one deed, the push-off
speed (old 1.00, new 0.45), and `engine.make_branch` recomputes what depends on it. `history.json` holds both
revisions, the control, and `branch_ledger`.

| test | result | label |
|---|---|---|
| First 24 frames equal run 1, mean abs difference under 1.0 (bar as written, whole frame, against cell 1's own rendered frames 60-83) | **1.78 max. Not met.** | measured |
| The same split by layer | body + mast + attendant + disc: **0.0** on all 24 frames. Run-1 outline trail alone: 1.21. Ring 1 alone: 0.56. The whole difference is those two layers, which the brief puts on the paper and which cell 1 had not yet made at frames 60-83 | measured |
| Amended bar (core layers under 1.0) | met at 0.0, **but it is the maker's restatement; the director has not accepted it** (see `amendments.md`) | measured |
| Run 1 re-renders identically after the branch | 252 frames (cell clock 60-311, wide and close-disc): SHA-256 equal before and after the branch, **and equal to cell 1's own PNG frames** (`sources/as-it-was/frames-out`), which this cell did not make | measured |
| Ledger lists old/new pair and every recomputed dependency | arc; pose schedule; landing (x 703.0 to 440.1); events (entry, splash, ring_emit removed; passes_disc_height, leaves_paper_bottom added); outline trail (15 to 28 outlines on the new arc); ring emission list ([240, 492] if repeated, [240] in the branch) | structurally verified |
| No run-1 splash or ring after the deed | branch event list has no entry, splash or ring event; ring count 1 in all 288 frames; in the 72 disc-close frames, right of screen x=200 (the disc and where the splash stood) 0 pixels differ from a render with no diving body | structurally verified + measured |
| The missing ring comes from the branch, not from the stage schedule | the engine builds the ring list from the revisions' events and draws from that list; only afterwards is it compared with frozen `stage.py`: max pixel difference 0 on 72 sampled frames | measured |

Not done: no belief-delta records (nobody in the scene holds modelled beliefs); twelve alternatives are the sweep values only; no independent oracle.
Against cell 1's decoded `clip.mp4` (not its PNGs) the bare layers differ by 6.5: that figure includes H.264 error and the disc, and is not a usable test.

## S218 Clinamen Experiment Engine

Run: baseline rule = ballistic model **fitted by least squares to cell 1's trace** as drawn in cell-1 frames 84-199
(x linear, y quadratic in frames since the deed): x0 225.92, vx 2.992, y0 86.53, vy0 -0.285, g 0.02912 px/frame².
Fit residual rms 1.48 px, max 8.58 px (the trace has four dropped source frames). Frames 200-243 were held out.
One parameter, the horizontal speed scale, swept 1.00 to 0.50 in 0.05 steps, all else matched (deterministic; no seed).

| scale | in disc | rings at 600 | body to disc edge | body over attendant |
|---|---|---|---|---|
| 1.00 control | yes | 2 | - | 0 px |
| 0.95, 0.90, 0.85 | yes (noise, kept) | 2 | - | 0 |
| 0.80 first flip | no | 1 | -50.7 px (rejected, kept) | 0 |
| 0.75 / 0.70 / 0.65 / 0.60 | no | 1 | -28.5 / -7.1 / 14.8 / 36.6 (rejected, kept) | 0 / 351 / 1074 / 1107 px |
| 0.55 **the bar's value** | no | 1 | 58.8 | 884 px: he falls through the attendant (rejected, kept) |
| 0.50 | no | 1 | 81.6 | 453 px (rejected, kept) |
| **0.45 used** | no | 1 | 104.3 | 0 px; nearest gap 1.0 px |

- **The value used is not the bar's.** By the plan's rule the value is 0.55. Cell 1 stands the attendant left of the disc, on that path. 0.45 is the first value at which the body's matte does not overlap his; it is outside the plan's sweep range. Proposed in `amendments.md`; the director decides.
- Control at 1.00 against an independent run-1 landing: model at the disc-centre height against cell 1's trace entry drawn at that frame (243, held out of the fit): **2.37 px** (bar 8). Held-out frames 200-243: max 3.78 px. **measured.** Caveat: cell 1's path is itself a handmade parabola, so a parabola fits it well; this tests the fit and the clock, not physics.
- Later operation: at global 599 (600 has the same ring state) the branch has 1 ring, the control 2 (control ring at global 492). Counted on rendered frames as ring edges on the disc's centre row: 1 against 2. The control is a real render (`control_strip.jpg`). **measured**
- Not done: no ensemble; Serres not read; "in disc" is a centroid rule (within r - 20 px), and the flip value depends on that margin.

## Bolas 38 Dynamic Pose Selection

Run: library of 10 cell-1 drawings (source frames 300, 346, 372, 386, 403, 420, 443, 464, 470, 476); feature = body-axis
angle from cell 1's trace; target = axis angle as a function of velocity direction, learned from run 1 and applied to the
new velocity; Viterbi over (pose, frames held): switch cost 1.5 + 0.04/degree, hold 6 to 18 frames, the turn never
runs backwards except between neighbours among the last three drawings; frame 0 pinned to the let-go pose.

- Schedule: 300x13, 346x14, 372x6, 386x6, 403x6, 420x7, 443x11, 470x18, then 476x18 / 470x6 alternating to the end. Nine of ten poses used. **measured**
- Minimum hold 6, maximum 18 (was 89); A-B-A within 6 frames: 0. **measured**
- Sunlit drawings (464, 470, 476) are printed by cell 1's factor 0.55, read from the kit. The body still goes from near-black to mid-grey at scene frame 87, as it does in cell 1. **measured (gain) / perceptually judged (tone step, from frames)**
- Angle error: mean 16.4, max 31.6 degrees; 126 of 267 frames are 20-40 degrees flatter than the path. **measured**
- Separation of body from outline: `strip.jpg` (no text): body on the mast among the first old outlines, then under them, then a second line of fall inside the old curve, off the bottom, old outlines running on to the disc. **perceptually judged by the maker from stills; no untold reader has seen it.**
- Failed / not done: no steeper drawing exists. Source frames 482-488 were looked at enlarged: a pale body over palms, not cuttable by hand polygon without inventing its edge; not cut. So for the last 180 frames the body is one of two drawings 3 degrees apart, changing every 18 and 6 frames. That is a two-drawing loop and it is flatter than the path. By the SCION's rule this is a request for new drawings, not met. No operator page.

## Stage, sound, format (measured)

Disc within 1 level of ochre, ring interior within 4 levels of ring paper (every third PNG frame, before encoding); one filled diving body per frame; 261 distinct frames of 288; 960x960, 24 fps, H.264 + AAC, 288 frames, 578 kB.
Sound is all HANDMADE (cell 1's air-bed and wind formulas, numpy): quietest 50 ms block -48.0 dBFS, nothing below -60. Wind tone from the let-go (24): -28.0 dBFS just before run 1's splash time (scene 152), -26.9 at it, -24.3 at run 1's ring time, -19.3 in its last half second; it is cut when the body's centroid reaches the bottom paper edge (scene 279), after which the bed alone is at -47.4. No splash and no ring tone are synthesized. The editor's continuous bed should replace this bed.

## Changed from the protected list, said plainly
- The wide fall is now two wide shots (72-167 and 240-287) with the disc close between them. Cell 1's fall is slow: from the same clock the missed body needs 264 frames to leave the paper, and the scene has 264 after the deed. No time is skipped.
- In the disc close a corner of the falling body crosses the bottom-left of the frame (about frames 200-239), behind the attendant's side. The disc, the ring and the area above the disc are untouched.
- The attendant is on threes (cell 1's clock), not on twos, so that the prefix equals cell 1.
