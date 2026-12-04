# Cell A (room): proof, repair r1

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was watched at speed or heard. Numbers are in `proofs.json`, `feet.json`, `engine_log.json`, `score_trace.json`, all written by `build/render.py` (rerun: `python3 -B build/cut.py && python3 -B build/render.py`). The first version is kept as `clip-r0.mp4`.

NO FRESH READER WAS RUN. The maker has no tool that starts a reader. The silent, textless run is ready in `frames-run/` (every 4th frame at 480 px; `thumb240.jpg` at 240 px). The sentence "the round cover is blocked by the shelf" is therefore still the maker's judgment from thumbs only (perceptually judged), not a reader's.

## What is on screen (13.0 s, 312 frames, cuts at frames 35, 72, 221, 263)

1. WIDE (0-1.5 s): green slab, ink seam of the round cover, rail with six slot ticks, a bookshelf in slot L1 hard against the cover's leading edge. The boy comes along the wall from the right.
2. MEDIUM (1.5-3.0 s; boy 576-579 px tall, measured): palms on the cover, he pushes left. The cover moves 5.0 world px, knocks on the shelf at frame 43 (49.9 px/s), rebounds, rests; he eases off (reversed source, stepped) and it goes back to 0.5 px.
3. WIDE (3.0-9.2 s): four pushes on the shelf with the same filmed push. Each carries it one 75 px slot; between pushes he SNAPs upright one slot further on. Then three SNAPs take him back to the cover.
4. CLOSE (9.2-11.0 s): the same source frames as shot 2, the same push. Nothing in the way now: the cover goes with his hand and a paper crescent opens on the right rim.
5. WIDE (11.0-13.0 s): source time continues across the cut (212 to 213). He shifts both hands to the edge and keeps leaning; at 88 px the cover leaves his hands, runs to the park, passes it by 3.3 px once, settles at 1.5000 at frame 306. He stands on source frame 244 from frame 288, left of the opening.

## Repairs asked, and what was done

| asked | done | result |
|---|---|---|
| feet on the floor, per frame | every cut-out is placed so its lowest opaque row is on world y = 310; measured on screen for all 312 frames with the film's own placement call | max 0.00072 body lengths, mean 0.00053 (measured, `feet.json`; limit 0.04). This is the distance of the matte's bottom to the floor line. Whether the matte's bottom is the true sole: the shoes are in shadow and were drawn by hand; my reading error is about 3 source px = 0.017 body lengths (perceptually judged) |
| re-cut 164-212 (pale panel at the shoulder) and 226-253 (lost body, grey block) | all of 164-253 re-cut from nine hand-drawn keyframes (`build/cut.py`); `clean.py` removed | no panel rectangle, no grey block (perceptually judged from enlargements). What remains at his right shoulder in 170-195 is his own right hand, raised |
| ending | he keeps moving (filmed) to frame 287, while the cover is on its run; his pose is then held 24 frames, during which the cover parks; the cover's settle is the last motion (frame 306); the whole frame is still for only 3 frames | measured. The pose is 244 (the kicked-back foot of 247-253 is not used). FAILED in part: his head is toward the parked cover, not the opening; the source has no frame in which he looks right |
| bridge the cut at 229 | shot 5 now starts on source frame 213, continuous with 212 | structurally verified |
| the shelf's removal is his act | the engine no longer moves the shelf. It is a mass with slot detents pushed only by the tracked palm | measured: 283 of 300 px are travelled with the palm on it; 20 px are the detent seating it; the shelf starts 1 frame after the palm arrives in each of 4 pushes; palm overlaps the shelf's side by at most 6.8 px |
| damping split | three presets, whole disc in view, ochre proof line where the parked disc's edge rests: `damping_split.jpg` rows heavy / film / loose | zero crossings about the park 0 / 2 / 4; peak past park -0.4 / 3.3 / 14.3 px (measured). At thumbnail size the difference is plain only in tiles 2-4 (perceptually judged) |
| fresh reader | NOT DONE (see above) | unknown |
| hard-coded `collision False`, dead `and False` | removed; target-slot occupancy and the collision flag are computed from the intervals | structurally verified |
| ledger: M5 from plan.md | M5 removed from the lists | 128 scores enumerated instead of 160 |
| ledger: licence | not resolved; one archive.org title search did not find the film | unknown |

## B114 Niu Lai
- Typed scene graph in `stations.json` (SLAB, VOID, LINE, DISC, CUTOUT_MODULE, CUTOUT_FIGURE with parents). Operators on the boy: FILMED, HOLD, STARE, SNAP (stepped reversed source at 8 poses a second; whole-pose re-plants). The shelf running free into a detent is shown at 8 poses a second.
- every transform finite: True (measured). every part keeps its parent: True (structurally verified). camera locked per shot: True (structurally verified).
- planted feet: 0.00072 body lengths maximum (measured; see table for what that does and does not show). Between shelf pushes his feet are re-planted by a SNAP of 75 px: that is a step taken in one pose update, not a slide, and it is not continuous walking.
- medium on the boy at 500 px or taller: 576-579 px (measured). The boy was enlarged to 216 world px to meet it; he is taller than the 168 px wall.
- FAILED: CLOSE is no nearer than MEDIUM (both at D_MIN = 1000, different centres). The hands and the cover's edge do not fill a third of the frame. See amendments.md.
- final hold: pose held 24 frames (1.0 s, measured); "attention, not a freeze" is perceptually judged by the maker only, and weakly: he stands with his hands still up where the cover was, looking after it.
- 240 px legibility and "the cover is blocked by the shelf": perceptually judged by the maker from the sheet; no reader.
- Not done: no bird, no declaration, no alternate endings, no operator page.

## B41 Secondary Dynamics
- Masses, springs, dampers, detents, contact and integrator in `build/engine.py`; the only driver is the centre of the boy's drawn leading hand.
- response after the hand: cover lag 1 frame in push 1 (hand 39, cover 40) and 1 frame in the opening push (225, 226); shelf lag 1 frame in each of four pushes (measured, 0.5 px threshold). The lag comes from the give I put in the coupling (6 px cover, 2 px shelf).
- energy: hands stop at frame 287; the clip ends 25 frames later, where kinetic energy is 2.5e-7 of peak (measured). The 2 s window cannot be shown inside a 13 s cell; 1.04 s is what is measured.
- no interpenetration: minimum cover-to-shelf gap 0.00 px over all frames; 0 collision frames (measured).
- first push: one contact at frame 43, 49.9 px/s, rebound, rest (measured). Park: one overshoot, peak 1.5173, end 1.5000 (measured).
- Weak: the run to the park is a modelled downhill rail past 88 px, not momentum from his push. The hand track is the drawn hand polygon interpolated between keyframes, not a per-frame detection: between keyframes it moves linearly.

## S203 Reconfigurable Activity Palace
- Slots L1-L5, module M1, requests R1-R6, interlock, log in `engine_log.json` (film policy and control policy).
- R1 (frame 35) CONFLICT, conflict_module_id "M1", slot L1. R2-R5 accepted: each checks the target slot against the cover's interval (computed). Reconfigure events at frames 98, 133, 168, 203 (L2, L3, L4, L5). R6 ACCEPTED: swept slots empty. module collisions 0 (measured).
- control policy `leave_shelf`, a separate simulation: R2-R5 refused, R6 CONFLICT, cover max 0.0263, end 0.0012 (measured; bar under 0.05). `control_strip.jpg`: top film, bottom control, frames 221-311.
- Not done: one module, one actor; no simultaneous-use test; the Fun Palace drawings are not reconstructed.

## S061 Potential House Score
- Four lists, each entry with the frame it was seen in; seed 8; procedure and full trace in `score_trace.json`.
- enumerated 128; admissible under the stated filter 1; built 1 (rank 35 in the shuffled order): A ROOM FOR READING / WITH A BOOKSHELF / IN SLOT L1 AGAINST THE WALL / INHABITED BY A BOY IN A STRIPED JERSEY (measured).
- Finding kept: the filter, not the seed, chose the room. The other 127 are rows marked "enumerated, never built". The 1967-68 lists are not recovered.
- Weak: the "use" shows only as books on the shelf.

## Stage
- absence_report: 99 frames with any opening uncovered, maximum not_paper_px 0 (measured). The boy was moved 12 px left of his first r1 position because his knees covered the lower sliver of the opening (297 px in 15 frames before the move).

## Sound (measured only)
- 13.0 s, no 100 ms window below rms 0.0024; all handmade and driven by the simulation: rumble with cover speed, scrape with shelf speed, knock at the contact, a click at each of four slot changes, soft stop at the park. No foraged sound: the clip's track was not cleared of speech. No footsteps.

## Matte quality (perceptually judged from frames)
- Legs and shoes are flat drawn shapes filled with dark source pixels; they read as legs but are blocky. Small dark flecks at the hip in frames near 205.
