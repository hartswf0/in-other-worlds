# Amendments — card 02

plan.json is frozen (director, 2026-12-04). Makers propose changes here and keep working to the bar as written.

## From cell 2 (who-is-in-front), maker, 2026-12-04 — proposals only; the cell is built to the bar as written
1. **Tangent start positions.** plan.json fixes the tangent centre distance (429.0) but not the two centres. Cell 2 starts from ochre (262.61, 410.3) and green (691.59, 406.3): symmetric about the registered midpoint. Cell 1's last frame should use these, or the editor should tell cell 2 the values to use (one line in `build/sim.py`, `P['start']`).
2. **Figures cannot stand at their arc.** At 320 px or more in a disc of radius 214, a figure whose front is at its world's edge is clipped at head and feet by its own disc, and the mower's body lies where the overlap is. The contract's clip rule is applied; the result is that the mower's body is held out (not drawn) in most frames after the discs are registered and only its handle shows. Proposal: allow 280 px figures in the wide shots of cells 2-4, or accept that the mower's nose is under the overlap.
3. **"A run that never leaves BLACK".** With the boy's fatigue at zero the replay leaves BLACK for GREEN each time the man rests and returns to BLACK when he comes back; it never reaches PAPER. The proof text ("ends in BLACK and never reaches PAPER") holds at the fixed horizon of 672 frames; "never leaves BLACK" does not.
4. **Beds.** The inhabitants' own tracks were tried first and not used: THE PHOTOGRAPHER track is quiet (-32.5 dBFS, lifting it brings up noise) and Health: Your Posture is narration (spoken words would act as a caption). Cell 2 uses Broadway Limited (1941) 51ce11f9 for ochre and Mirror of America (1963) 497f7a8c for green, from the plan's measured candidates. Cells should agree on one pair.

## two-shots (cell 1) — proposed
- Green bed: the boy's own clip track (0f8a091e) is narration with gaps measured at -52 dBFS; rejected. Used instead: *A Place to Live* (1948) 3f308fbb music (the director's listed candidate). Stems: sources/two-shots/stem_{ochre,green}_scene.wav.
- Man's usable frames are f60-166 of the extraction (clip 3.5-7.0 s): before that he is fused with a dune shadow, after it a woman passes behind him. Plan said clip 2-12 s.
- The boy is 240 px tall in source, not 180: close scale is 2.25, wide 1.45.
- B31 bar wording ("outer 2 px band within 25 of interior or backing") fails by construction for a fractional band (43 of 63 rows); proposed measure: deviation from the alpha-mix of adjacent interior and backing (max 10.9) plus halo fraction (max 3.6 %). The boy's opaque edge still fails at 35.5.
- Wide shot: the man stops at frame 48 of 96 and sets the tripod down; his disc stops with him and the boy closes the gap alone. Hold after impact is 14 frames, not 8.

## From cell 3 (the-third-opens), maker, 2026-12-04 — proposals only; the cell is built to the bar as written
1. **Mower matte.** Cell 3 prints one mower matte (b058, index 4) in every pose; cell 2 cycles six. Cell 4 should use the same one so the mower does not change shape across the cut.
2. **Rest positions.** After frame 96 the boy stands 35 px back from cell 2's deadlock position (`b_dx` REST) and the tripod 4 px back (`kit_dx` REST); the man's body is 16 px back. Cell 4 should start from the last row of `cells/the-third-opens/trace.json`.
3. **Man's height.** Without the camera on his head the man is under 320 px at cell 2's scale. Cell 3 prints the hinged man 4.5% larger about his feet. Proposal: count the camera in his height while he holds it, or accept 310 px.
4. **Beds under PAPER.** The plan's sound rule does not say what the beds do under PAPER. Cell 3 ducks both 6 dB so the third (−17 dBFS) sits over them. The editor should keep or change this in one place.
5. **Third sound continuity.** The third is the product of the two bed loops in the phase they have at film frame 600. If the editor re-lays the beds, the product must be recomputed from the re-laid beds (`build/sound.py`), not pasted from this cell's stem.

## passage (cell 4), maker, 2026-12-04 — proposals and deviations; built to the bar as far as the material allows
1. **The crane has no wing cycle.** plan.json says clip ad58742c gives a "frame-by-frame wing cycle". It does not: the flight shot (clip frames 127-180) and the wing-spread shot (92-121) are freeze frames (looked at enlarged frames, sources/passage/crane_look.jpg). The contrast test passes (cut-out mean luminance 86.9 against ochre 150.1: 63.2, measured), so the bird was kept, cut once into body and two wings and hinged; the wing beat is HANDMADE (8 poses, 12/s). One forage query for another bird found nothing usable in the time. Proposal: accept the puppet, or forage a real wing cycle.
2. **"Lands on the camera" has 65 px of head-room.** The camera top is 17 px under the top of the ochre disc. The crane (scale 2.4) lands on the camera front, then moves to the man's hat when he grips the camera, and to his held-out arm at the end. It is clipped by the disc top on up-strokes.
3. **The camera and tripod do not fit the lens** (141x333 px; lens 180x350). For the complete entry the man first folds the camera down onto the legs (frames 208-214) and tilts it 15 degrees; the all-pixels-inside precondition is then met (0 px outside, measured). The partial entry is 36 % inside, not half.
4. **The mower is lifted, not rolled.** At ground level the lens is a point (cusp at y 583), so the boy lifts and turns the mower 30 degrees and pushes it in at chest height.
5. **The sheet is held out, not draped "over both arms".** Draped on the boy it is white on white. He steps back 50 px and holds it at arm's length.
6. **Man under 320 px.** The man is 317 px at this cell's first frame (inherited from cell 3's bent pose and its clip rule) and 287 px at his lowest; 296 of 360 frames are under 320. Not repaired here (rescaling would break continuity with cell 3).
7. **Cut at the arc.** Cell 3 cuts figures 1 px outside the lens (LENS dilated); this cell cuts exactly at the lens so the seam test (2 px) holds: max 1.92 px. The lens pixels are untouched either way.
8. **Wing and cloth sounds are synthesized noise bursts** (declared HANDMADE), not foraged.

## two-shots (cell 1), repair r1, 2026-12-04 — proposals only
- **Wide-shot start positions.** With the discs carried by the figures' own source travel (no added stage travel, so no foot slide) the ochre disc travels 107 px and the green disc 240 px in 41 poses. They start at x = 155.7 and 931.8 and end at the tangent centres (262.6, 691.6); the contract's apart positions (−40, 1000) are not reached. Proposal: accept, or lengthen the wide shot.
- **Disc advance.** Discs move on every pose frame on which the inhabitant's body advances (agency rule as written). Footfall-only advance was rejected for the boy: two detected footfalls in 41 poses.
- **B31 bar.** Still proposed: replace "outer 2 px band within 25 of interior or backing" (fails 87 of 117 rows by construction) with (a) opaque-edge foreground within 25 of the adjacent interior (now 16.7 max, pass) and (b) band within 25 of the alpha-mix of interior and backing (12.6 max, pass).
- **Boy source interval.** Usable frames are f100–186 of the extraction, every 2nd frame (f114, f152 rejected: head lost). Close scale 2.25, wide 1.55.
- **Twos.** 143 of 263 transitions are held frames because figures are at 12 poses/s as the aesthetic requires. If the critic's objection stands, the director would have to allow ones in the close shots (the source has the frames).
- **Mower for later cells.** `layers/mower/` now has 44 sound mattes with handle and reel; cells 2–4 may want to re-pick theirs (cell 3 uses the r0 matte b058, which is no longer in layers.json).

## film, r2 (branch A promoted), 2026-12-04 — amendment proposed by branch editor A, appended by the promotion editor when the branch was taken

plan.json is not touched. The branch works to the bar as written; this is the one place it departs from the plan's timeline.

1. **Cell boundary 2|3 moves from F 600 to F 540.** plan.json gives who-is-in-front 0:11–0:25 (336 frames) and the-third-opens 0:25–0:38 (312 frames). Branch A gives who-is-in-front 276 frames (F 264–539) and the-third-opens 372 frames (F 540–911). The 60 frames come out of the BLACK deadlock (cell 2 rows 212–227, 248–263, 284–301, 326–335, which were static or held two short slips) and go to the two yields. The film's length (1392 frames, 58.0 s), the boundary at F 912 and every frame from F 708 on are unchanged.
2. **The yields are re-keyed by the editor, not by cell 3.** Cell 3's rows 48–107 are replaced in the film by 120 rows keyed in `build/film.py` (was `branch-a/build/film.py`) (`YM`, `YB`, `YACTS`), using the cell's own pieces, mattes, rig and one-frame flip on FOOTFALL_YIELD. Cell 3's `trace.json`, `proof.json` and `clip.mp4` still describe the cell as delivered (flips at its frames 60 and 96; in the film they are at cell-local 80 and 136).
3. **The man steps back 48 px, not 40**, and comes forward 22 px (was 14) when he grips the tripod at F 708.
4. **A fifth camera, OY (scale 2.0, stage origin 100, 175)**, is used for the man's yield so that the whole ochre disc and the whole lens are in frame; at scale 2.2 he was cropped by the frame edge when he stepped back.
5. **Cell 3's blow track is rebuilt from the film trace** by the rule in `cells/the-third-opens/build/sound.py` (same two foraged blows, same levels per act) instead of being laid from the cell's wav, so that each blow sits on its act as re-timed.
