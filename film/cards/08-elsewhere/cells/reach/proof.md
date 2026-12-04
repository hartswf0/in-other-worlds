# Cell reach (13-27 s): proof, repair r1

Maker's own account of the second version. The first version is kept as `clip-r0.mp4`. Nobody here ran the clip in real time or listened to it. Labels: measured / structurally verified / perceptually judged (from frames) / unknown.

**The silent, textless reader test owed by the bar was NOT run by the maker.** This agent has no way to start a fresh reader. A textless frame run is ready for one in `frames-reader/` (every 6th frame). My own reading from frames is given at the end and is not a substitute.

Shots (cell frames, 24 fps, cuts only):

| shot | frames | what |
|---|---|---|
| A | 0-100 (4.2 s) | stage. The wall with the whole opening; the toddler under it at d = 60, about 350 px tall, reaching, palm on the wall, then looking round at us. The lower rim is in frame throughout. |
| C | 101-132 (1.3 s) | close print: the hand in the pan of seeds, lifting out. The pick-up alone. |
| D | 133-287 (6.5 s) | stage. Pan on a near plane; the hand comes up from behind it with a pale seed in its fingertips, crosses the green corner, goes in at the lower right rim, comes back with nothing in the fingers. |
| E | 288-335 (2 s) | stage. The bare opening. |

Rebuild: `python3 build/cut.py && python3 build/cut2.py && python3 build/render.py && python3 build/sound.py && python3 build/verify_s039.py && python3 build/s039_candidates.py`.

## What the critic asked and what was done

| asked | done |
|---|---|
| Toddler at the wall, under the opening, large, rim in frame | Done. One shot. Figure 353 px tall on screen, gap from his highest point to the rim 168 screen px (measured). He stands under the opening's centre line. The cut to bare paper is gone. |
| Fix the toddler matte | Recut (`build/cut2.py`). Faces are whole, the door square and forehead bite are gone (judged from a sheet of 18 frames). Left: a few specks near the back in frames 40-50, a grey slab of blurred arm in frames 60-100, ragged collar edge late. |
| Hand seen to enter the hole, cut edge on the rim | Done. The hand crosses the green corner at lower right and is cut along the round rim. Nothing is drawn inside the opening. |
| Seed in the fingers, no white bar, hand back empty | The seed is now the seed's own pixels in the pose frames (source 16-24), cut with the hand; no patch. The white bar was a slit in the matte and is closed with source pixels. The hand comes back as a loose fist with three fingertips showing and nothing pale at them. The source hand never opens flat: "open" is not met. |
| Pan shot: cut-out form or shorten | Shortened to the pick-up alone (1.3 s). It is still a rectangular print. The pan also appears as a cut-out in shot D. |
| B44 on the frames shown, sub-pixel, visible depth, two foraged planes | Done, see below. |
| S039: say refusal-only or build the candidate set | A candidate set is built as numbers (`s039_candidates.json`). No mesh. See below. |
| Reader test | Not run. |

## S208 Affordance Probe Studio

- `s208_vision_only.json` is written by render.py before any frame is rendered: "the opening looks reachable; anyone at the wall can put something through". Then two typed actor records in `s208_probe.json`.
- Toddler: the highest non-paper pixel below the square, over frames 0-100, taken back to world px at d = 60: world y 284.89 at frame 58, **60.19 world px below the lower rim (224.7)**. FAILS to reach. Measured from rendered frames. That highest point is the curl of his hair in the later frames; his fingertips are lower still (judged from frames), so the bar's "highest fingertip at least 60 below" holds with room.
- Hand: fingertip anchor at depth -20.6 in frames 236-247 (model state). On the control frame rendered with the law off (frame 241) the farthest hand pixel is found by its pixels and lies at **depth -21.48**. PASSES (bar: 15). Measured on the control frame. In the film frames the smallest depth of any drawn hand pixel is 0.0 (measured).
- Verdict: the vision-only judgment is wrong for the toddler and right for the hand.
- Not done: no third actor; no independent oracle (probe and renderer share one geometry). The toddler's failure is set by where he was stood and how big he was made. To be large and 60 px below the rim he cannot stand on stage.FLOOR_Y (amendments.md).

## B44 Multiplane Parallax

- Planes: wall d = 0; toddler d = 60; hand on a rigid plane tilted in depth (d = 0 on a line 15 world px inside the rim point, rising 0.5 per world px, capped at 150); pan d = 350. Camera glides right at D = 1000: 0.7 world px per frame in A, 0.4 in D and E. Standees are placed with one uniform scale and sub-pixel translation. The tilted plane is a true perspective view of a rigid plane; its near end is drawn up to 18 percent larger than its far end, which is the tilt, not a stretch.
- Test: camera stations of the first and last frame actually shown in each shot, poses frozen so only the camera moves. Measured:

| shot | plane | depth | measured px | stage.scale px | error |
|---|---|---|---|---|---|
| A | wall | 0 | 186.0 | 186.15 | 0.08 % |
| A | toddler | 60 | 198.03 | 198.03 | 0.00 % |
| D | wall | 0 | 164.0 | 163.81 | 0.12 % |
| D | hand at its cut edge | 3.5 | 164.06 | 164.39 | 0.20 % |
| D | hand, d 20-25 | 22.5 | 167.61 | 167.58 | 0.02 % |
| D | hand, d 40-45 | 42.5 | 167.84 | 171.08 | 1.89 % |
| D | pan | 350 | 252.0 | 252.02 | 0.01 % |

  All within 2 percent. Near moves more than far. The cut edge moves with the wall (164.06 against 164.0), not with the nearer parts of the hand.
- Occlusion: in 138 frames the hand and the pan overlap; in all 138 every overlap pixel where the pan is opaque shows the pan (measured). Wall, then hand, then pan is the depth order.
- Weak: the d 40-45 band is partly hidden by the pan in one of the two frames, which is why it sits at 1.89 percent. The band at d 60-65 could not be measured (hidden). In shot A the toddler moves 12 px more than the wall over 4.2 s; measured, but hard to see as depth (judged). In shot D the pan moves 88 px more than the wall, which is visible on the contact sheet (judged). The toddler was measured with his pose frozen; in the shot as shown he also moves himself. No tracing-paper sheet, no fog, no depth audio, no independent spatial critic.

## S038 Negative Instance Bench

- `s038_bench.json`: 4 queries x 336 frames = 1344 typed records (query, frame, annotation positive / absent / ambiguous from the scene state, absent flag, pixel evidence, prediction, revision 2). Predictions come from pixel detectors that see only the frame and the camera station.
- Measured:
  - anything foraged inside the opening: absent 336 / 336, **0 false positives**.
  - hand inside the opening: absent 336 / 336, 0 false positives.
  - dot: absent 336 / 336.
  - seed: found 21; **misses 23** (frames 171-190, 200, 201, 214: the pale seed over pale paper, or low in the frame where the detector is blind so as not to take the pan's seeds); **false positives 0**; correct absent 253; **ambiguous 39, kept apart**: frames 101-132 (the pan of seeds in the print: which is "the seed" is not annotated), frame 170 (seed partly behind the pan) and frames 215-220 (seed partly cut at the rim).
  - Seed at the rim: half cut at frame 219 (22.1 s in the film), gone at 221. Absent in every frame after.
- Control: frame 241 with the law off, `layers/control_hand_not_cut_f0241.png`: hand-in-opening 24,021 px, foraged-in-opening 24,847 px, absence_report not_paper_px 25,181. **Flagged.**
- Failed or not done: the seed detector misses the seed whenever it is over paper; it only finds it against the green. Annotations come from the renderer's own state, not from an independent annotator. No temporal identity test.

## S039 Occluded Object Foundry

- Records: `layers/s039_records.json`, one per cut-out frame (toddler 127, hand 45, pan 30): source clip and frame, mask hash, visible surface, bounding box, missing region, `proposed_unseen_surface: null`. Masks in `layers/*_masks.npz`.
- Pixel test, `s039_verify.json`: of 1,896,609 (toddler), 230,332 (hand) and 104,798 (pan) opaque cut-out pixels, **0 differ from the source frame and 0 lie outside the mask**. Measured. On screen they are resampled (bicubic, Lanczos). Nothing is inpainted. The seed is no longer a patch from another frame.
- Candidate set, `s039_candidates.json` (new): for each object the observed surface and several candidate extents for what the source never showed, each with its assumption and a test against the stage. Toddler: stature of 4, 4.5 or 5 head heights puts his feet at world y 570, 606 or 642, which is 260 to 332 px below stage.FLOOR_Y and taller than the wall square: every candidate collides with the stage, so he cannot be completed here. Hand: three upper-arm lengths. Pan: two depths. The seed past the wall: three fates (stays, falls, rises), each with its assumption. `chosen: null` and `drawn: []` throughout.
- Truncations on screen: the toddler's is below the film frame in every frame of shot A (source edge at world y 443, frame bottom at 410; structurally verified). The arm's runs out of frame behind the pan (judged from frames).
- `handoff.json`: wall-plane crossing point (222.75, 213.85, 0), half cut at cell frame 219, gone at 221, last modelled position (177.7, 174.7, d -20.6; model state, never drawn), three fates, none chosen, none drawn.
- Not done: no mesh, no unseen view, no held-out-view test. No 3D tool is installed and the source gives one view. The candidates are proportion rules, not reconstructions. This is more than the refusal clause and less than the SCION's object foundry.

## Stage

- `absence.json`: stage.absence_report not_paper_px = **0 in all 304 stage frames** (A, D, E). Measured. Shot C has no opening on screen. No camera has D < 1000. No dot in this cell.
- The frozen stage's Lanczos ringing inside the opening is reset to exact paper after stage.wall, as cells drift and approach do.

## Sound (measured only; unknown as heard)

- Room: 14 s of the track of *Under Western Stars* clip 233bd201 (1.5-15.5 s of the clip), cut above 350 Hz so that no speech can be intelligible, -30 dBFS rms, no stretch repeated. Whether it reads as a room is unknown.
- Handmade: two palm slaps (0.54 s as his palm lands, 3.08 s as it lands lower), seed ticks 4.25-5.3 s under the print. From 9.1 to 10.4 s, while the seed goes in and is let go, the mix is sample-identical to the room alone (measured). Lowest 100 ms level -56.5 dBFS: quiet, not digital silence.

## My own reading from frames (not the reader test)

A small child in white stands under a big round hole in a green square, puts a hand up the wall well short of it, and looks round frowning. A hand takes something from a pan of pale lumps. A hand comes up past a pan with a pale bead in its fingers, goes into the lower right edge of the hole, and comes back as a fist with nothing pale in it. Then the hole alone. Perceptually judged.

## Known weaknesses

- The toddler is about 37 percent of the frame height, not half. He cannot be larger while the whole lower rim, the 60 px gap and D = 1000 are kept.
- Three scales share one wall: a toddler taller than the wall, a hand as wide as half the opening, a pan nearer still.
- The seed is 4 source px, about 30 px on screen. It reads white against the green corner for about a second and is nearly lost over paper before that.
- The hand is a 320 x 240 source enlarged about eight times: soft, with stair-stepped matte edges. It is a fist throughout and does not open.
- The hand is cut by the rim up to 15 world px before its plane meets the wall (amendments.md item 4). The straight physical picture, a hand seen in front of the hole, is forbidden by the stage.
- The hand moves slower than it was filmed on the way in: nine poses, each held about 11 frames while the cut-out slides.
- The pan in shot D is 30 source frames played forward then back; it stands still in them, so only grain moves.
- Shot C is still a rectangular print.
