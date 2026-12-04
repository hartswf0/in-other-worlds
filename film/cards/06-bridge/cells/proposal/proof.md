# Cell B, proposal (11.0 to 22.0 s): proof, repair r1

Maker's proof after the first critic's failure (first version kept as `clip-r0.mp4`). Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played the clip in real time or listened to it; sound claims are measurements of the wav. Numbers are in `proof.json`, `atlas-s022.json` and `build/morph.json` (586 kB: every drawn frame's 240 points, pacing, crossings, clearance, the plain four-key field's crossings, the intervention frames).

## What is on screen

| film frames | shot | what happens |
|---|---|---|
| 0-71 | CLOSE on the ochre disc (zoom 3.8) | A rectangular print of the Fundo in Chile house drawing lies on the ochre paper and runs (72 film frames). The hand with pencil comes down from the top of the screen (0-11) and traces the house's silhouette over the print; the ink appears behind the tip (12-63). The tip then goes to the gable peak. |
| 72-127 | CLOSER (zoom 4.2) | Cut: the print is gone, the ink house is alone on bare ochre. Pencil on the gable peak. Strokes 1 and 2 (88-104, 110-127): the gable end is dragged left 35 px; the roof line lengthens; the eave crosses the disc rim onto the paper. |
| 128-153 | MID (zoom 3), green flat at left | Stroke 3 (130-148): gable end dragged 36 px across the gap. House still whole: gable, chimney, door. |
| 154-175 | MID on the ochre rim | Stroke 4 (154-172): the pencil, now on the far eave, pushes the far wall 60 px left to the rim. Chimney and door ride with it off the disc. Bare ochre is left where the house was. |
| 176-195 | MID | Stroke 5 (177-195): pencil on the leading corner drags it to 9.5 px from the flat; the box deepens; gable, chimney and door sink toward the edges (still present at half height at 195). |
| 196-215 | CLOSE on the green flat (zoom 4) | Stroke 6 (196-207): the end is set on the flat's two corners, door and chimney are gone by 203. The pencil lifts (208). Stroke 7 (208-215): let go, both edges belly down; the end wall's ink draws back into the corners (200-214). |
| 216-263 | WIDE, the card's framing | Two edges overshoot 1.9 px and settle on SLACK. No hand. Frames 246-263 are `stage.base(SLACK)` exactly. |

## What the critic asked and what was done

| failure | repair | result |
|---|---|---|
| House not a house; no gable | Re-traced from Fundo frame 340, levelled, **no stretch**: overhanging gable eave and peak, ridge, chimney, far roof end, doorway on the ground line. Line 1.3 px, house 45 px wide (480 px on screen). | **perceptually judged by the maker**: reads as a long low house with chimney and door. The silhouette of this drawing has a level ridge (the gable is seen end-on at the left), so the roof is an eave-and-ridge shape, not a centred triangle. **Reader test: NOT RUN.** This cell has no independent reader; the maker's own reading would not be blind. Frames for it are in `frames-proof/reader/` (f030, f076, f100, f125 early; f150, f170, f190 middle; f220, f240, f263 late; frame 70 of r0's list became 76 because the print is still on screen at 70). **Unknown** until a reader answers. |
| Trace a weak witness | The photographic drawing itself is on screen under the ink for 72 frames, and the ink is laid on it by the pencil. Same transform for print and trace. | **structurally verified**; first drawn frame equals the trace: 0.0 px **measured**. The door is an interpretation of a dark upright in the drawing (ledger, inventions). |
| Hand shows source-frame edges | Print turned 58 degrees and scaled to 0.5 world px per source px so the arm leaves through the top of the screen; cameras placed so the cut edges are off screen. Hand left out of WIDE. | Pixels of the print's source-frame border on screen: **0 in all 216 frames with the hand** (**measured**, `source_frame_edge_px_on_screen`). |
| Hand does not cause the change | The tip rides the vertex that is moving in every stroke: gable peak (strokes 1-3), far eave (4), leading corner (5-6). The outline moves only during strokes. | Tip to vertex at most 0.4 / 0.7 px in strokes 1-4; 5.0 and 6.7 px in strokes 5-6, where the tip is held up-left of the corner so no print pixel lies between the edges. No frame has the outline moving with fewer than 20,000 hand pixels on screen until the pencil lifts. Hand at least 247 px wide while on screen. **measured.** Whether it reads as dragging: **perceptually judged by the maker**, not by a reader. |
| Middle is a plain rectangle | Parts keep their traced size and ride with a wall. Gable full to drawn frame 70 (film 154), chimney and door full to drawn frame 93 (film 177, 70 percent of the 132), half at 111, gone by about 120. | **structurally verified** from the keys; **perceptually judged** on sheet.jpg. Film frames 196-215 are still a plain box becoming two lines. |
| morph.json empty | Rewritten by `build/morph.py`. | 586,303 bytes, 132 frames. **measured.** |
| Sound never heard; narration laid twice | One pass of the Caught Mapping sound (0 to 6.08 s). From 5.83 s a room bed made of the quietest 0.4 s of the same clip (starts 1.15 s; -38.0 dBFS against -20.1 for the clip), tiled with 50 ms cross-fades. Pencil noise and band tone as before. | Half-second levels between -32.1 and -15.5 dBFS, no silence. **measured.** **Still not listened to by anyone**: whether the bed holds a syllable tail, and whether a 0.35 s tiling period is audible, are **unknown**. |
| Fundo footage contributes no pixel | It now contributes the print, 72 distinct frames. Its hand is still not used (it points at the floor plan). | **structurally verified.** Plan item "Fundo hand" **not done**. |
| Interior measure without the disc | Recomputed. | 6.5 percent by the bar as written; 1.0 percent worst and 0.68 percent at rest with the ochre disc excluded; 0 hand pixels inside. **measured.** Above the bar's 0.5 percent; the remainder is antialiased ink inside the frozen 1.2 px inset (amendments.md). |

## B7 Foldes Drawn Metamorphosis

Primitives, in `build/geom.py` and `build/morph.py`:
- **Key contour drawings**: K0 house (the trace), K1 opened house, K2 long closed outline, K3 slack span (`stage.SLACK_TOP/BOT` closed by the banks). 240 vertices each.
- **Point correspondences**: 16 named landmarks at fixed vertex indices (`geom.IDX`): left wall to the green end, gable and roof to the top edge, chimney on the top edge, far wall to the ochre end, ground line and door to the bottom edge.
- **In-between field**: `morph.field(u)`, piecewise linear per vertex between successive contours.
- **Pacing**: `morph.STROKES`, seven moves with rests; the last accelerates.
- **Discontinuity markers**: the two end caps (vertices 0-14, 120-134); their ink retracts over drawn frames 116-130.
- **Intervention frames (hand-authored exceptions)**: five contours built by hand from the house's parts (`morph.INTERVENTIONS`), shown exactly at drawn frames 20-26 (u 0.5), 64-70 (u 1.34), 88-93 (u 1.68), 123-124 (u 2.7), and passed through at u 2.45; film frames 104-110, 148-154, 172-177, 207-208. Reason, seen on the atlas row R4a (four keys only): the plain field widens the door and chimney in proportion as the house stretches, starts flattening the gable at once, and bellies the box before it is docked. The hand-set contours keep each part its own size until it is spent and keep the band straight and taut until the pencil lets go.

Tests:
- One simple closed curve in every frame: 0 edge crossings in all 264 film frames; smallest clearance 0.25 px (door feet closing at the bottom edge, same edge, no fold). **measured.**
- 132 drawn metamorphosis frames (film 84-215) plus 52 traced frames and 30 settle frames. **structurally verified.**
- Greyscale: luminance ink 27, ochre 143, paper 245, green 51, hand print about 20-90, Fundo print about 130-190. The line is 116 levels from ochre; on the print it is at least 100 levels darker than the paper of the drawing. **measured** from the palette; not re-rendered in grey.
- House early / span late recognised by a reader: **not run, unknown** (see table).

Not done: no independent critic verdict on r1; no operator page; no appearance-morph branch.

## S022 Form Transformation Atlas

`atlas-s022.jpg`: five families between the same endpoints, 11 steps each, tracked points ringed. R1 arc-length map, linear. R2 landmark map, linear. R3 landmark map, intrinsic (edge lengths and turning angles). R4a landmark map with the four keys only. R4 the film's (four keys plus five hand-set contours).
- Endpoints: every family is 0.0 px from the traced house at t = 0 and 0.0 px from K3 at t = 1; K3's edges are 0.0 world px from `stage.SLACK_TOP/BOT`. **measured.**
- Topology: 0 self-intersecting samples of 101 in every family; clearances 1.47 / 1.29 / 1.29 / 0.84 / 0.10 px. **measured**, inspectable on the sheet.
- Choice: R4. Grounds (**perceptually judged** on the atlas): R1 rounds the house into a blob by t = 0.2; R2 and R3 swell the whole figure at once, the door splays and the house is gone by t = 0.3, and nothing in them moves where a pencil could be; R4a keeps a house to t = 0.4 but smears door and chimney wider as it goes; R4 keeps the parts whole while they cross and puts every change at the vertex the pencil holds. R1 to R4a are kept in `morph.RULES` and on the sheet.
- None is, or is claimed to be, the Computer Technique Group's algorithm.

Not done: no editable-correspondence interface; no throughput measurement.

## S062 Score to Habitat

Unchanged from r0 and still valid: `score-s062.json` has nine score clauses, three span candidates (rigid plank, single cord, two-edge band) each with a contract and a trace table in which every choice names a clause, a contradiction, or INVENTION; `candidates-s062.jpg` draws all three. The band is chosen because it alone meets C4, C5, C6. **structurally verified.** Not done: no physical construction, no professional review, one revision only.

## Bar items

- Hand: 137 distinct source frames (bar: 24). **measured.**
- 246 distinct frames of 264; the last 18 are the span at rest with nothing else in frame (0.75 s hold). No loop.
- Cuts only: 6 cuts, no blended frame. **structurally verified.**
- Final frame against `stage.base(SLACK)`: 0 differing pixels. **measured.**
- Where the house was: bare ochre from film frame 173. **perceptually judged.**
- Size: clip.mp4 806 kB; cell folder 9.2 MB without the ignored frames folders.
