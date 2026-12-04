# c4-another-comes-in: proof

Scene delivered: `clip.mp4`, 960x960, 24 fps, 215 frames (8.96 s), H.264 + AAC. Rebuild: `cd build && python3 matte.py children && python3 matte.py youth && python3 matte.py toddler && python3 registry.py && python3 render.py && python3 sheet.py` (source frames must first be extracted with `ffmpeg -vsync 0` into `sources/c4-another-comes-in/raw/<key>/`).
Numbers below are from `records/run_film.json`, `records/run_swap.json`. Nobody has played the clip in real time with sound; picture claims are from frames (`sheet.jpg`), sound claims are measured levels.

What is on screen: one fixed plate from the inside camera (green wall, open slot x 64-512, bare paper beyond, threshold line y 955). Empty for 18 frames; three schoolgirls (1951, black and white) walk up and out over the jamb; empty 12; a young man with his hat in his hand (1949, colour) comes in and walks off in front of the left strip; empty 12; a toddler (1938, amateur black and white) stands in the opening with a palm raised at the jamb, turns and looks at us, and does not cross; empty 30. Hard cuts only, no text, nothing ever placed in the slot except bodies.

## B16 JibJab Recastable Performance

What was done that is this SCION: the slot is the face slot (`registry/cast_manifest.json`: slot geometry, time base, cast order); the wall is the occlusion matte (`layers/wall_alpha.png`); each cast has a timecoded contact; one plate takes three casts without being rebuilt.

| test | result | label |
|---|---|---|
| plate identical across recasts | `plate_pixels_changed_outside_visitor_matte` = 0 in all three passes (every frame compared with the empty plate before encoding; any pixel where the cut-out alpha is 0 must equal the plate). Plate hash identical in the film run and the swap run. | measured (on rendered frames, before H.264) |
| behind the wall until contact | pixels differing from the plate on solid green up to and including the contact frame: children 0, youth 0, toddler 0 | measured |
| order flips on the logged frame | children: contact source frame 66, film frame 35, in front from 36 (294,896 cut-out pixels over green afterwards). Youth: contact source frame 47, film frame 77, in front from 78 (714,492 afterwards). Toddler: never crosses; behind the wall plane for all 59 frames, 0 pixels over green. | measured |
| no floating figures | lowest matte row at contact: children y 956, youth 959, toddler 959; threshold y 955; limit 6 px | measured |
| the flip is not a one-frame pop | contact is defined as the last frame on which the cut-out still lies wholly inside the opening (0.5 % tolerance), so the change of order happens when nothing overlaps the wall | structurally verified |
| original acting survives | not judged by me. From frames: the girls' faces, the youth's smile and hat, the toddler's raised palm and turn are legible. | perceptually judged (maker only); fresh critic not run |

Failed or not done: (1) for the youth and the toddler the "feet" are the bottom edge of their source frame (both are framed at the knee or waist in the footage); they stand on the threshold only in the sense that the cut-out's lowest row is at the frame foot, 4 px below the line. Only the girls have a real walk down to the line, and GrabCut lost their lower legs, so their lowest row is the hem and shins. (2) No landmark alignment or tracking curves except the youth's camera pan (LK on background points, median, 5-frame smoothing). (3) No comparison viewer or operator page. (4) No independent critic was run inside this cell.

## S140 Shared Creation Medium

What was done: `registry/components.json` holds each visitor as a typed component: id, author, licence, source page, dependencies (source clip, every source frame and matte by path and sha256, matte method, sound), placement, remix revision and permission note. `render.py` reads only the registry and the cast manifest.

| test | result | label |
|---|---|---|
| dependency completeness | on each build every listed frame and matte is opened and its hash compared: children 40/40, youth 44/44, toddler 59/59, bad 0 | measured |
| rebuild from the registry alone | `render.py` has no path to the matte work folder; the film run and the swap run were both built this way | structurally verified |
| swap one cast | swap run casts the toddler in pass 2 instead of the youth. Segment hashes (sha256 of raw frames): pass 1 `bdf476830bc2` in both runs; pass 3 `5705bdb49506` in both; pass 2 `a2a031510007` -> `5705bdb49506`. Only the swapped segment changed. | measured |
| no unauthorised reuse | every component declares a licence; two of the three are "as listed by the archive, not independently verified" | unknown beyond the archive listing |

Failed or not done: the archive pages were not opened from here, so rights are not independently checked. Components are not exportable outside this repository's file layout (paths are relative to the card folder; archive frames must be re-extracted). No concurrency or collision protocol was needed or run: one maker.

## S141 Play Create Share Fabric

What was done: `build/fabric.py: import_rule` is the slot's rule. R1 a declared, allowed licence with author and page; R2 all dependencies present with matching hashes; R3 24 or more distinct frames; R4 a cut-out, not a rectangle (matte fills at most 93 % of its bounding box); R5 fits the opening (on its first frame at most 0.5 % of it over the wall; no wider than the opening at contact); R6 lowest row within 6 px of the threshold line at contact. `render.py` runs every component through it and refuses to render a cast that fails.

| test | result | label |
|---|---|---|
| three pass | children (width 440 of 448 at contact, row 956), youth (343, 959), toddler (291, 959) accepted | measured |
| bad one rejected with a reason | `BAD-unmatted-plate` (the 1949 frames with a full-rectangle matte): "R4 matte: the component is a rectangle (matte fills 100% of its bounding box)" and "R5 fits the opening: on its first frame 39.9% of the component already lies over the wall". Casting it makes `render.py` exit with REFUSED. | measured |
| the rule is not decorative | it rejected my own real components during the build: children at three placements (R6 by 9 px; R5 at 1.8 % and 0.6 %) and the toddler at the first placement (R5, 3.0 %: the palm lay on the wall on frame 1). Placements were changed, the rule was not. | measured (build log, not kept as a file) |
| originals preserved | 168 source frames hashed before and after the run: 0 changed | measured |

Failed or not done: "clean build" here means a fresh process that reads only the registry; it was not run on a separate machine or checkout. No playtrace beyond the per-frame log in `records/run_film.json`.

## Sound

Street bed (Third Avenue El clip, laid end to end with 0.25 s cross-fades) for the whole scene; the youth's own sync sound from his clip at source seconds 1.268-3.101 under his 44 frames (rms 0.045). Children and toddler clips are silent, so the street is what is there. Minimum rms per half second 0.012: no digital silence. Label: measured. What the sync sound contains (speech, music) is unknown to me.

## Not delivered against the plan

- The outside shot (the man of Door to Heaven, clip 6a336c56, walking in) is NOT in the clip. In the frames he is a black suit against a black starred wall, he carries a child, and he leaves by an in-camera dissolve; GrabCut returned the door frame, not the man (`sources/c4-another-comes-in/msheet_enter.jpg`). I did not fake a walk with a slid cut-out. See `amendments.md`.
- Third cast is the alternate (toddler, cd47717f), not the 1984 children in white: in that clip they run away from the camera, small and blurred.
- Duration 8.96 s, not 13 s.
- Matte quality: the girls are a blob with a soft outline, part of the woman behind them is included and their lower legs are lost; the youth has a hole beside his face in his first frames and some dark door edge attached; the toddler carries a strip of door above and beside his head. Perceptually judged from `sheet.jpg`.
