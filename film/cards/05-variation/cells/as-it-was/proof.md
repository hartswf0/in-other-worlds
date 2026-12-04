# Proof — cell as-it-was (card 05)

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played this in real time with sound.
Numbers are from `proof.json`, written by `build/06_proof.py`.

## B39 Multiview Turn Lab
What was done that is this SCION: an atlas of orientation states cut from real frames (`kit.json` atlas), each drawing with its own pivot at the matte centroid; the turn is played by drawing substitution only (`kit._place`: uniform scale and a left-right flip, no rotation, no warp, no in-between synthesis, no 3D).

| test | result | label |
|---|---|---|
| at least five orientation states from real frames | {'upright': 43, 'leaning': 91, 'flat': 33, 'head-down': 29, 'entering': 31} — pass | structurally verified |
| pivot of every drawn body and outline on the trace within 6 px | max 0.659 px over 2448 draws — pass | measured |
| no scale pop above 8 % between neighbouring poses, flight | scale factor max 2.5 % — pass; silhouette length max 9.9 % (p95 4.4 %): scale factor passes; silhouette length exceeds 8 percent at 1 of 166 neighbour pairs | measured |
| same, climb | scale factor constant; silhouette length max 37 %, 13 of 42 pairs over 8 % — **fail** | measured |
| recognisably the same man through the turn | `atlas.jpg`: leaning, flat, head-down and entering read as one diver; the three "upright" drawings (climb) are blobs and do not; the entering drawings are grey where the others are black (sunlit source frames, printed down) | perceptually judged by the maker; the independent critic has not seen it |

Failed or not done: the SCION's own proof scene (a head turning front to profile with a blink) is not possible at 40-60 px and was not attempted. Four flight frames with broken mattes (297, 426, 444, 445) were dropped by hand after measuring. Frames 405-407 dropped as blurred.

## S003 Performance Remanifestation
What was done: `trace.json` is the authoritative execution of run 1 (312 filled-body draws come from it): one id per source frame with centroid, body-axis angle, length, event, sprite, scale, world position and where that position comes from. `04_render.py` draws only through `kit.draw_*`, which take a trace id; `render_log.json` records every draw.

| test | result | label |
|---|---|---|
| every rendered body maps to a trace id | 2700 draws (312 bodies, 2136 outlines, 252 attendant), all ids in the trace/kit | structurally verified |
| invented entities | 0 | structurally verified |
| missing (frames without exactly one filled body) | 0 | structurally verified |
| changed (drawn body differs from the entry asked for) | 0 | structurally verified |
| re-render | video stream md5 identical on two renders (before and after repacking the layers) | measured |

Declared, not hidden: 21 trace entries (477-503) reuse the cut-out of 476 because the source is motion-blurred; by then the body is going behind the disc. Invention ledger (things on screen that the source execution does not contain as drawn): splash: HANDMADE seeded green jets (not in the source execution as drawn; keyed to trace event "enters"); ring 1: stage.py, keyed to global frame 240; flight path: handmade ballistic curve, not the measured camera-undone path; mast shaft: one source section repeated downward.
Not done: there is no game engine and no generative renderer; "repeated seeds from one trace" was not run in this cell (cells 2-5 are the other manifestations). The SCION's open question (which inventions become reusable) is answered only in part: the outline function and the splash function are in `kit.py` for reuse.

## S096 Exercises in Media
What was done: `invariants.json` holds the event kernel (climbs, stands, leaves, turns, enters, splash, ring), eight retained relations each with a rule and a test, and for every later cell its one declared deviation and the relations it must still hold. It separates relations held by rule (R1-R7) from the one that is reader inference (R8).

| test | result | label |
|---|---|---|
| names same mast head, same disc, same order of events, and each cell's one deviation | yes (R1, R2, R3; cells let-go, other-bodies, chorus, world-otherwise) | structurally verified |
| an independent pass over the five scenes' strips can point to what survived | **not run**: the other cells' strips were not all present and the pass must not be the maker's | unknown |

## Stage and format (shared bar)
- Disc: 0 levels from ochre on the rendered frames; up to 23 levels on frames decoded from this cell's H.264 (codec ringing near edges, 4 px inside the rim). Ring interior: 0 rendered, up to 25 decoded. The 6-level bar is met on rendered frames and **not** on the decoded cell clip; the editor's final encode has to be measured again. (measured)
- 265 distinct frames of 312; three shot scales (close-climb, close-disc, wide); body length: close climb 325.1 px, wide 112.3-151.7 px, close disc 373.7 px. (measured) The wide minimum is below the plan's 120 px for a few foreshortened poses.
- Ring 1 at global frame 240; one ring in the cell. No type. ['h264,960,960,24/1,312', 'aac,0/0,611']; 741959 bytes.
- Sound: longest stretch below -60 dBFS 0.0 s; quietest 50 ms block -51.3 dBFS; level before/at splash -24.8/-18.6 dBFS. Foraged bed rejected by measurement ({'clip': '652e9a2d', 'seconds': 6.59, 'rms_dbfs': -32.7, 'spectral_flatness_median': 0.026, 'tonal_peak_ratio_p90': 16.4, 'syllabic_3_8Hz_share': 0.282, 'rule': 'use only if flatness>0.25 and tonal ratio<12 and syllabic share<0.30', 'accepted': False}). (measured; not listened to)
