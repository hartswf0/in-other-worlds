# Cell four-views (card 10), repair r1: proof

Evidence labels: measured / structurally verified / perceptually judged (from still frames) / unknown. Nobody has seen this at speed or listened to it.
r0 is kept as clip-r0.mp4. Rebuild: `build/build.sh` (reads cell C's live `cells/held-ring/build/stage.py`).

## Read this first: the stage was moving
Cell C rewrote stage.py at least four times while this repair ran (different physics, different schedule, a different hauler: an Antarctic climber).
This build read the revision with sha256 `6de5e5c8589bfb1a…` (in graph.json, variant.json, viewlog.json). When the build finished the live file already had another sha (`c2a0963c…`).
So every number below is true of revision 6de5e5c8 and of the frames in clip.mp4, and unknown for whatever cell C ends on. One run of build/build.sh brings the cell onto the final revision; it rewrites every json here. proof.md is prose and must then be checked against variant.json and checks.json. The frozen snapshot of r0 is deleted.

## What is on screen (306 frames, 12.75 s, 960x960, 24 fps, cuts only, no type)
| shot | screen frames | logged frames | place | what the log has there |
|---|---|---|---|---|
| V1 | 0-49 | 148-274 | policeman, W4 | reaction on his pin 0.32 -> 0.62; node moves 2.3 card px |
| V2 | 50-99 | 148-274 | marker fist, W2 | node carried 19.0 card px (348 px on screen) |
| V3 | 100-149 | 148-274 | child, W3 | reaction on the palm up to 0.93; grip off at logged frame 245; band then travels 19.6 card px (471 px on screen) away from the child |
| V4a | 150-185 | 148 held | men, W1 | archive frame as found; cut-out steps out of it |
| V4 | 186-235 | 148-274 | men, W1 | node travels 10.0 card px over the shot (87 px on screen); 7.3 of it after the release |
| X1 | 236-257 | 241-262, variant | child, now at W4 | same release; band travels 18.5 card px |
| X2 | 258-305 | 239-286, variant | men, now at W3 | node travels 22.6 card px (170 px on screen) |

Every view V1-V4 shows the same 50 logged frames: every 6th from 148 to 238, then every frame from 241 (4 before the release) to 274. Stride changes once inside each shot; nothing is left out of order.

## S248 Moment Viewpoint Atlas
- Did: views.json is the table (shot, viewpoint, logged frames, clock in seconds, what the log holds at that grip: reaction range, node travel, grip changes, written from the numbers and not from the brief). An alternate selection from the same interval by another rule (every 3rd logged frame of the whole interval, 43 frames a view) is rendered and kept: alt_selection.mp4, viewlog_alt.json.
- Test: every screen frame of the selected run maps to a logged frame inside 148-274 (checks.json S248: true); both selections exist and are compared (views.json "comparison").
- Result (measured): the selected cut gives the 24 logged frames after the release 24 screen frames; the alternate gives them 8 and spends 21 of 43 frames on the hold. That is why the alternate was rejected.
- Not done / weak: the four views are not four cameras on one picture, they are four close framings of one log. In V1 the policeman's own event is small in the log (2.3 card px; 5 distinct poses, clip frames 16-24), so his view is still the quietest. "The child's arm is pulled straight" is drawn only as far as five clip frames (53-57) chosen by the logged reaction; my cut of frames 37-52 lost the head, so the longer reach is not used.

## S233 Variant Constellation Workshop
- Did: all six circular orders are simulated (variant.json six_orders). The variant is picked by a rule, not by taste: of the other five, the order whose logged shift of the hauler's node after the release differs most from the selected order's. Picked: halt-mark-fire-child (policeman W1, marker W2, men W3, child W4). Shots X1, X2, hard cut, no type. No lineage is claimed: it is another arrangement of the same four, not a version of the first.
- Test: does the same release give a measurably different outcome?
- Result (measured, revision 6de5e5c8): selected order, hauler's node shifts 7.3 card px and the ring is 17.5% out of round after the release; variant, 25.6 card px and 24.6%. Reaction on the policeman after the release rises in the selected order (0.35 -> 0.54) and falls in the variant (0.84 -> 0.54).
- The brief's sentence ("the heave reaches the child before the policeman can halt it") is not what the log distinguishes: reaction at child and policeman pass 5% of the hauler's peak at the same logged frame (150) in both orders. Recorded in variant.json, not shown as if true.
- Weak: X1 is 0.92 s and 20 distinct frames. X2 is 2.0 s and starts 6 logged frames before the release, as asked.

## S012 Exhibition as Runnable Index
- Did: graph.json: four works (id, operator, clip, what each needs from the band, what it supplies), one relation (the band), slots, the constraint that fixes the marker at W2. The six arrangements, the selected one and the variant are generated from it by build/views.py; four ablations are run from it.
- Result (measured): without the men nothing is hauled; without the marker the line is never joined (joined=False); without the child nobody can let go (peak 20.7% of r); without the policeman peak deviation is 31.5% of r. The centre is recorded as absent: no work, slot or edge has it as an endpoint, and checks.json measures the enclosed region in every frame.
- Not done: no claim about any historical exhibition; this is a graph of this film only. The ablation figure for "men absent" (54.2%) comes from cell C's band having a non-circular natural shape and is the band's own sag, not a heave; the sentence generated in graph.json says "no heave travels" and gives that figure without this explanation.

## B53 Atlanta Civic Footage (archive frame as found)
- Did: V4a shows the whole 320x240 frame of clip a1ae303e ("Fire and Police Service", 1947), only scaled, on plain paper, playing at the clip's own rate (clip frames 34-78). From screen frame 162 the near man's cut-out, registered on the same clip frame, crosses the rectangle's edge, turns over and lands with his hand on the band; the row goes on firing behind. Ledger keeps title, year, cache URL, timecodes (clip start from the cache index plus frame / 29.97) and says what the clip shows: men firing pistols, not firemen on a hose. No place, date or event beyond the cache's title is stated.
- Test: rectangle pixels against the source frame, and against paper.
- Result (measured): mean absolute difference from the scaled source frame 0.0 at three frames (171,000-193,000 px compared, cut-out area excluded); straight edges; mean grey 120-127 against paper 242. The rectangle is in V4a only.
- Sound sync (structurally verified, not listened to): the fire clip sound starts at 34/29.97 s, the instant of the first clip frame shown, and the rectangle plays at clip rate.
- Not independently verified: rights (as listed by the cache) and the cache's clip start time.

## Critic's failures, one by one
1. Superseded band: now the live stage (see the warning at the top).
2. B6 in this cell's frames: in the selected run (V3 then V4) the child lets go and the men's node goes 7.3 card px further out over the following logged frames, each shown as one screen frame. Measured. In stills it is a modest move (87 px across the whole shot); the strong throw is in the variant (X2, 170 px). Whether a reader sees V4 as "thrown by the child" is unknown.
3. Could go otherwise in the main run: V3, the band leaves the child's hand and travels 19.6 card px. Measured.
4. B3: 0 cut-out pixels inside the enclosed region in all 306 frames; mean difference from paper 0.0. Measured (checks.json). Done by a keep-out rule that pushes a cut-out straight out when its outline reaches inside the band (up to 3.5 card px), so some hands sit a little off the line.
5. Bodies acting: which clip frame is exposed is now read from the log (policeman's arm by reaction; fist's stroke by distance carried, 25 distinct clip frames; child forward footage from the release, 31 distinct frames). No authored lean except a stagger on the men (0 to 6 degrees in V4, to 12 in X2).
6. Mattes: men re-cut to the near man only (second man's limbs gone); child re-cut without the door panel, footage forward, no broken frame found on the sheet. Remaining: the near man's back and legs are cut by the source frame's left and bottom edges, so two straight edges remain and read as a slab when tilted; slivers of door strip remain on the child's hair in some frames; a little grass at the men's feet.
7. V4a sound: in step by construction (above).

## Not done
- No SAM model is installed; mattes are cv2 thresholds and cv2.grabCut.
- The policeman's odd clip frames were never cut (cell C cut even frames only), so his arm moves in steps of two clip frames.
- Sound ranges were not checked against the other cells' repaired ledgers (soundlog.json lists them). The child has no clip sound.
- Cell C's hauler is now a climber; this cell's W1 is still the row of men, because the brief's B53 shot and the protected V4a are built on that clip. The film cannot have both. See amendments.md.
