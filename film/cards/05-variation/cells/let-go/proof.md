# Proof — cell let-go (card 05, global frames 312-599)

Numbers are in `proof.json`, `sweep.json`, `history.json`, `trace.json`, `sound.json`; scripts in `build/`
(order: `cut_diver.py`, `cut_stage.py`, `sweep.py`, `render_scene.py`, `sound.py`, `proof.py`, then the ffmpeg line in `ledger.json`).
Nobody watched or listened: frames were looked at as stills; sound was measured.

**Read this first.** Cell 1 had not published `cells/as-it-was/kit.json` when this cell was built (it appeared at the very
end). "Run 1" here is therefore this cell's own run-1 revision, rendered by the same engine from the same clip, not
cell 1's frames. Every "equal to run 1" result below is against that revision. Equality with cell 1's actual scene is
**unknown** and has to be settled by the editor (see `amendments.md`).

## S270 Counterfactual Deed Switch

What was run: two typed history revisions (`history.json`): `r1` (deed: push-off speed scale 1.00) and `r2`
(parent r1, deed 0.50). The deed slot is the push-off at run clock 48. `make_revision` recomputes from the deed: arc,
decoded poses, landing, event list, outline trail, ring count.

| test | result | label |
|---|---|---|
| First 48 frames equal run 1 (bar: mean abs difference under 1.0) | Body, mast and attendant layers: difference **0.0** on all 48 frames. Whole frame against run 1 as it then was (no outlines yet, no ring yet): **max 2.15 in the wide frames 0-35, max 6.78 in the close frames 36-47**. The bar of 1.0 is **not met** on whole frames; all of the difference is the run-1 outline trail and ring 1 that the brief asks to be on the paper | measured |
| Ledger lists old/new pair and recomputed dependencies | old 1.00 (6.63 px/frame) -> new 0.50 (3.31); recomputed: arc; pose schedule; landing x 701.6 -> 463.1; events (entry, splash, ring_emit removed; passes_disc_height, leaves_paper_bottom added); trail; ring count after 1 -> 0 | structurally verified |
| No run-1 splash or ring after the deed | branch event list has no entry/splash/ring event; ring count is 1 in all 288 frames (ring 1 is run 1's own, from global 240); the 72 disc-close frames differ by 0.0 from a render with no diving body at all | structurally verified + measured |
| Run 1 re-renders identically after the branch | 160 frames, SHA-256 of every frame equal before and after | measured |

Not done: no belief-delta records (nobody in this scene holds beliefs; the attendant's waiting is not modelled as state);
no twelve alternatives, only the eleven sweep values; no independent oracle beyond the measurements above.

## S218 Clinamen Experiment Engine

What was run: baseline rule = ballistic model (P0 224.6,158.6; vx 6.63, vy0 -1.5 px/frame; g 0.1385 px/frame²).
One bounded parameter, the horizontal speed scale, swept 1.00 to 0.50 in 0.05 steps, all else matched (no random seed
is involved; the model is deterministic). Table in `sweep.json`.

| scale | lands in disc | rings at 600 | body clearance from disc edge |
|---|---|---|---|
| 1.00 control | yes | 2 | - |
| 0.95, 0.90, 0.85 | yes (noise: outcome unchanged; kept) | 2 | - |
| 0.80 first flip | no | 1 | -70 px (body overlaps disc; rejected, kept) |
| 0.75 / 0.70 / 0.65 / 0.60 / 0.55 | no | 1 | -50 / -28 / -6 / 16 / 39 px (rejected, kept) |
| **0.50 chosen** | no | 1 | **63 px** |

- Control at 1.00 reproduces the run-1 landing: 0.0 px. This is true by construction (same model), so it is weak evidence. **measured**
- Later operation: last scene frame (global 599; frame 600 has the same ring state) has 1 ring; the control rendered with its own emission has 2 (ring-edge pixel count 341 against 614). **measured**
- "In disc" is a rule on the centroid (within r - 20 px at disc height); the flip value depends on that margin.
- Not done: the model is not fitted to a measured trace. The source camera pans with the diver, the pan was not undone,
  and cell 1's trace was not available; the arc is set by two stage anchors and a chosen duration (72 frames, about half
  the real 6 s). Serres was not read. No ensemble (one deterministic trajectory per value).

## Bolas 38 Dynamic Pose Selection

What was run: library of 10 real cut-outs (source frames 299, 301, 349, 370, 380, 389, 394, 415, 433, 452); feature =
body-axis angle (PCA of the matte); target = axis angle as a function of velocity direction, learned from run 1 and
applied to the new velocity; DP over (pose, hold) states with switch cost 1.5 + 0.04/degree, minimum hold 3; frame 0
pinned to the let-go pose (protected key pose).

- Decoded schedule: 299x11, 349x10, 370x4, 389x3, 415x7, 433x4, 452x89. Seven of ten poses used. **measured**
- Minimum hold 3; A-B-A within 6 frames: 0. **measured**
- Error histogram (pose angle minus target, degrees): mean abs 13.1, max 26.4; 72 of 128 frames are 20-30 degrees too flat.
- Separation of body from outline: in `strip.jpg` (frames 40-172, no text) the filled body sits on the first outlines,
  then lies under and behind them, then drops inside the old curve and goes off the bottom while the old outlines run
  on into the disc. **perceptually judged by the maker from stills; no independent or untold reader has seen it.**
- Failed / not done: the steepest clean pose is 40 degrees (frame 452); later source frames are over trees and did not
  cut. The body therefore holds one pose for the last 89 frames (3.7 s) and falls flatter than its path. By the SCION's
  own rule this is a request for new drawings, not met. No operator page, no independent critic run by this cell.

## Stage contract and sound (measured)

Disc within 1 level of ochre and ring interior within 3 levels of ring paper on every third frame (PNG, before
encoding); at most one filled diving body per frame; ring count 1 throughout. Sound: no 100 ms window below -40.8 dBFS;
wind tone from frame 48 to 175 (the body's last frame on paper), level -22.9 dBFS in the fall and -23.2 dBFS at the
time run 1 splashed (118-126), then the bed alone at -35.5 dBFS; no splash event synthesized.
