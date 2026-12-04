# Cell D (approach), 40 to 52 s: proof

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody has seen this at speed or listened to it. No fresh reader was run by the maker (readers and critic run separately).

Files: `camera.json` (the program), `sources/approach/raw/` (raw frames, git-ignored, rerun `build/render.py`), `clip.mp4` + `montage.json` (the montage), `measure.json`, `events.json`, `absence.json`, `sound.json`, `map.json`, `stations.json`, `arc_rejected.jpg`, `control_strip.jpg`, `depth_passes.jpg`, `sheet.jpg`, `layers/`.
Rerun: `python3 -I build/cut.py; python3 build/camera.py; python3 build/render.py; python3 build/sound.py; python3 build/montage.py; python3 build/map.py`.

## B5 Yuri Norstein (multiplane)

What was done: the room is a scene graph of planes at stated depths (`build/scene.py`): dot -120, wall 0, boy 1050, sheet S3 1250, row 1600, sheet S2 1750, woman 1850, sheet S1 2300. Sheets are flat paper at opacity 0.42 painted in depth order, so each veils only what is behind it; torn edges are fixed in each plane; no blur. A plane the camera has passed is no longer drawn.

| test | result | label |
|---|---|---|
| each plane's scale against stage.scale, 14 sampled frames (standees from their on-screen matte height, sheets from the area of their aisle tear, wall from its width) | worst error 0.60 percent (limit 2) | measured on depth passes and frames |
| near/far order persists | painter order by depth every frame; woman overlaps boy at frames 0-63, row never crosses the wall | structurally verified |
| veil on the wall at frame 0 | contrast of the four green corners 0.195 / 0.336 / 0.336 / 0.580 of full = 3, 2, 2, 1 sheets (TL, TR, BL, BR): it differs across the frame | measured |
| veil steps down when sheets are passed | corner TL: frames 47, 146, 239; sheets logged passed at 54, 153, 243. The step comes 4 to 14 frames early because the aisle tear sweeps over the corner before the plane is reached | measured |
| veil only ever falls | NOT MET: outer torn edges come to cover TR at frame 65, BL at 113, BR at 58 and 130 (partial cover growing as the sheet nears) | measured |
| silhouettes read as people with their backs to us | hats, collars, belted coats and the boy's striped back are legible in frames 0-60; the row is veiled to about 58 percent contrast | perceptually judged by the maker from frames; no fresh reader |

Not done: no fog field beyond the three sheets; no focus schedule (blur is forbidden here); the hard proof scene of the SCION (figure follows a light and finds a hand) is not this scene.

## S125 Duration and Attention Lab

What was done: one move held for 288 frames with eight logged events and no other incident; one handmade sine rising an octave; room sound stepped down as groups leave; the move measured on the rendered frames with four rulers on the wall; a control with a hidden cut.

| test | result | label |
|---|---|---|
| duration | 288 frames, 12.000 s (ffprobe) | measured |
| distance from the wall's on-screen size | 2590.5 at frame 0, 998.8 at frame 287 (program 2600, 1000); worst disagreement with the program 0.92 percent | measured |
| largest frame-to-frame step | 0.81 percent (limit 1.5) | measured |
| monotone fall | NOT FULLY MET: 274 of 287 frame pairs fall, 8 hold, 5 rise by 0.06 to 0.18 percent (frames 40, 48, 63, 68, 124). The rises are at frames where a torn sheet edge crosses a ruler; the holds come from the frozen stage drawing the wall's edges to half pixels. The program's D falls strictly every frame | measured |
| control, hidden cut at film 46.0 s (cell frame 144, ten poses dropped) | step of 3.40 percent at frame 144; largest other step in the control 0.58 percent. Detected. `control_strip.jpg` | measured |
| events against frames | S1 passed 54, woman out 64, row out 140, S2 passed 153, boy out 222, S3 passed 243, shutter and rail out 269, arrival 287 (`events.json`); "out" = first frame where that plane's alpha has no pixel on screen | structurally verified (from depth passes) |
| sine | spectral peak 113.2 Hz at 0.5 s to 214.2 Hz at 11.5 s, within 0.1 Hz of the program each second, rising every second | measured on the wav |
| room thins | energy below 80 Hz: -44 dB (0.5 s), -48 (4.5 s), -61 (7.5 s), -77 (10.5 s); no 100 ms window below -28 dBFS overall | measured |

Not done: no full-duration viewing or listening by anyone; attention and anticipation are unknown.

## S124 Nonhuman Camera Engine

What was done: `build/camera.py` holds poses (id, frame, time, cx, cy, D, lens, sine pitch) and two trajectory families; it draws nothing. `build/render.py` turns poses into raw frames; `build/montage.py` turns raw frames into the clip. Three separate files, with hashes in `camera.json` and `montage.json`.

| test | result | label |
|---|---|---|
| path continuous | largest step 5.575 world px in D, 0 in cx, cy; largest relative step 0.554 percent | structurally verified |
| clearance, straight family | boy 56.0, row 40.0, woman 62.8 world px at their planes; sheets 2.05, 2.20, 2.05 (through the tears) | structurally verified |
| arc family | rejected: clearance 0 at the row and at sheets S1 and S3; rendered every 6th pose, 27 of 48 frames break the absence rule (up to 52,432 px), the lens ends inside the row's coats. Kept: `camera.json` families.arc, `arc_rejected.jpg` | measured |
| stop | the program's next step asks for D = 994.4 and is refused (D_MIN); recorded in `camera.json` next_step | structurally verified |

Not done: no motion-comfort critic; the camera never rotates, so this is a small part of what the SCION names.

## S010 Movie Map Navigator

What was done: `map.json`, 15 nodes and 17 edges for the whole film, from cells/room/stations.json, cells/reach/stations.json and its shot list, cells/drift/build/path.py, and this cell. Seven inaccessible edges are listed with reasons.

| test | result | label |
|---|---|---|
| every node lists footage evidence | true | structurally verified |
| every transition in film order is an edge | true | structurally verified |
| graph connected | true, none unreached | structurally verified |
| no shot uses an inaccessible edge | true | structurally verified |
| no station below D = 1000 | minimum 1000.0 in every cell's stations and in all 288 poses | structurally verified |
| nothing foraged at d < 0 | standees at 1050, 1600, 1850; asserted in place_big | structurally verified |

Weak points: reach shots B, C and D have no stated start times in a station file (null in the map); the editor's cut list did not exist when this was written, so the film order is the plan's.

## Shared bar

- Last frame against stage.wall(CARD, 1.5, dot_world()): largest difference 0 grey levels. measured.
- absence_report not_paper_px: 0 in all 288 frames. measured. In 88 frames 1 to 4 pixels of Lanczos ringing from the frozen stage were first reset to paper (none in the last frame); see amendments.md.

## What failed or is weak

- The boy's matte keeps patches of wall shadow by his shoulders and a dark wedge of floor at his feet.
- Each group has only 24 distinct source frames, played forward then backward. The backward half is not how they were filmed.
- The sheets are paper-coloured and show only where they lie over something; on bare paper they are invisible.
- The row's left edge is a straight scissor cut.
- The cut-outs are enlarged up to about 4 times as the camera nears them and go soft.
- The rail between the shutter and the wall is not drawn here.
