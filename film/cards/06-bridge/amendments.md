# Amendments to the frozen bar (card 06, The Bridge)

plan.json, stage.py and ref/geometry.json are frozen. Makers propose changes here (date, cell, what, why, evidence) and keep working to the bar as written.

## 2026-12-04, cell proposal (B)

1. **B3 cannot be met by the frozen stage itself.** `stage.neck_interior_mask` runs from x = 155.5 to 226, but the ochre disc reaches left to x = 219.5, so about 6 percent of the mask is ochre in every frame with both lines, the final card included. Leaving the disc out, `stage.base(SLACK)` in WIDE still has 0.68 percent of mask pixels more than 18 levels from paper (antialiased ink inside the 1.2 px inset). Evidence: cells/proposal/proof.json `interior`. Proposal: subtract the ochre disc from the mask and raise the inset to 1.8 world px, or the limit to 1.5 percent.
2. **"Long narrow outline" is not what the stage gives.** The span is 70.5 px long and 47 px deep, so the closed outline before it becomes two lines is a squarish box, not a long narrow one. Cell B draws it as the stage has it.
3. **Line weight.** plan.md says a 12 to 16 px stroke in close work; stage.base draws 2 world px (29 px at zoom 5.5). Cell B draws the house at 1 world px, growing to 2 as it becomes the span, and ends on stage.base exactly.
4. **Hand print edges.** The Caught Mapping hand is cut by the source frame at its top and right, so in MID and WIDE the print shows two straight cut edges on the ochre disc. Cells D and the editor will meet the same edges.

## 2026-12-04, cell step (C)

1. **Reserved-absence mask.** `stage.neck_interior_mask` insets the lines 1.2 px vertically. On a steep line (the slack step: up to 55 degrees) the ink is taller than that, so the line's own ink is counted as intrusion (worst 1.6 percent, 74 frames, nothing but ink and the chord edge in the flagged pixels). In WIDE the polygon also reaches into the ochre disc (7.6 percent raw). Proposal: inset perpendicular to the line and exclude disc pixels. Evidence: `cells/step/proof.json` B33.interior, `sources/step/look2.jpg`.
2. **Band tone direction.** plan.md says the tone drops in pitch as the line sags. In the simulation the pull rises under load, so a pitch taken from the simulation rises. Cell C follows the simulation. Proposal: reword to "pitch follows the simulation's pull".
3. **Foot load width.** `band.FOOT_HALF` is 9 world px (the sole), not a point load. Cell D should use the same constant.
4. **Shoe width bar.** Read as bounding-box width the shoe falls to 315 px when pitched 26 degrees on the sagging line (381 px along the sole). Proposal: measure the shoe along its sole.

## 2026-12-04, cell haul (D)

1. **Easing to tension 0.5 lifts the walker; it does not dip him.** Measured on cells/step/band.py as it stood (sha in cells/haul/plan_steps.json), full weight at x 189: loaded top line y 141.0 at tension 1, 138.8 at 0.5, 139.5 at 0.2, 143.9 at 0.05, 149.2 at 0. The card's top line is drawn down to the waist by the web pull, so less pull raises it. Cell D eases to 0.02 (dip 8.4 px below the held level, waist gap opens to 37.9 px). Proposal: change "about 0.5" to "nearly to nothing".
2. **"All three can reach the card's outline" is not true of the ARAP strip** with handles at ends and waist (RMS 18.0, see cells/haul/lab.json).
3. **The Caught Mapping hand has no rightward move**; it lifts. Cell D pins the tip and leans the wrist.
4. **band.py interface.** Cell D's copy accepts a list of (x, force) loads so two feet can stand on the line. Proposal: take that edit into cells/step/band.py.
5. **Trouser cloth and left shoe.** Cell D adds a trouser print to both legs and uses the right-shoe cut-out for both; cells A and C show shoes only. The editor will see the walker change at 35 s unless C adopts cells/haul/layers/cloth_print.png.

## 2026-12-04, cell proposal (B), repair r1

1. **No hand in the cell's WIDE shot (film frames 216-263 of the cell).** At the scale where the hand reads as a hand (0.5 world px per source px) its cut arm cannot reach a screen edge in WIDE, and the critic failed the small print with straight edges. Cell B now ends WIDE with banks and slack span only. plan.md 33.0-35.0 and 49-54 put "the hand at the ochre end" in WIDE: cells C, D and the editor will meet the same limit. Proposal: the hand appears only in MID and CLOSE, entering from the top of the screen (print turned 58 degrees).
2. **Interior measure, ochre disc excluded (amendment 1 above, not yet ruled on).** r1 figures: 6.5 percent by the bar as written; 1.0 percent at worst and 0.68 percent at rest with the disc's own pixels left out; 0 hand-print pixels inside the mask in any frame. Evidence: cells/proposal/proof.json `interior`.
3. **The Fundo hand is not cut out.** It points at the floor plan, not at the house drawing used. The Fundo clip now contributes the print of the drawing (72 frames) instead.

## 2026-12-04, cell haul (D), repair r1

1. **S234 owed claim restated.** "Each path reaches the CARD outline" is false for the ARAP strip (RMS 10.2 to 18.0 short of handing it the whole outline) and for similarity and rigid MLS on ten control points (1.38, 1.53). Proposal: replace "only (a) responds" with "only path (a) admits the load as a load": given the foot as a handle displacement, (b) and (c) return that displacement unchanged on the hauled and on the slack span (ratio 1.00), where the band returns 0.12. Evidence: cells/haul/lab.json `load_as_handle`.
2. **Scene bar reference.** Cell D cites cell C's slack step (14.73 px, cells/step/proof.json) but still runs on a copy of cell C's r0 band; cell C's r1 band (rigid sole, 9 px spread) was not adopted.

## 2026-12-04, cell step (C), repair r1

1. **band.py now has a rigid sole** (`Band.place_sole`, `lift_sole`, `sole_pose`, `touches`; class `Sole`). Without a placed sole `step()` is unchanged. Cell D's copy does not have it; two feet on the line would need two soles.
2. **Band tone** now follows the plan (falls with sag); item 2 of this cell's earlier list is withdrawn.
3. **Cut to WIDE at frame 262 of the cell (32.9 s), not 236**, and a toe test before it. The plan's "end on WIDE in SLACK with the hand at the ochre end" is kept; the WIDE is 2.1 s.
4. **Contact bar**: 70 percent of sole columns within 6 px is met in sink and release, not in 8 early bear frames and the last release frame (see cells/step/proof.md).

## 2026-12-04, montage editor, repair r1

1. **B3 mask, amended measure (proposal).** The frozen `stage.neck_interior_mask` reaches into the ochre disc and insets the lines vertically, so it counts ochre and steep ink as intrusion; the card itself fails it. The editor measures every frame it draws with `build/film.py neck_mask`: the polygon between that frame's own curves, minus the ink stroked perpendicular to each line (line weight + 0.4 world px + 3 screen px), minus both discs (0.6 world px margin). Both figures (as written, amended) are logged per frame in build/frame_log.json and summarised in build/proofs.json `B3`. Proposal: adopt the amended mask as the B3 measure.
2. **Timeline.** plan.json gives 58 s (step 22-35, haul 35-49, ending 49-58). The review asked for the haul as one unbroken shot of at least 1.5 s, the second step re-made in the first step's camera, and a dip of about 2 s. The film is now 60.9 s: step 22.0-32.9, WIDE 32.9-34.0, haul 34.0-38.3, second step 38.3-43.7, crossing 43.7-53.4, ending 53.4-56.9, card 56.9-60.9. Within B6 (40 to 75 s).
3. **The hand takes hold of an end wall.** The band's anchors are fixed on the ochre rim, so a pull has nothing to show. The editor lets the nib draw the span's end wall down the rim (the wall whose ink drew back into the corners in the proposal), hook its middle and pull it 18 world px right into a bridle; the band's tension is that pull. When the pull slips the nib travels back; at the let-go the bridle's ink draws back into the two corners. The ink lies on the ochre disc, right of the anchors, outside the reserved paper. Nothing in the film explains why the tension stays once the ink is gone.
4. **One band program.** Both steps, the haul and the crossing run cells/step/band.py r1 through build/oneband.py (the same class plus a list of foot loads). Cell haul's copy of the r0 band and cell haul's scene are no longer in the film; its ARAP hand rig and MLS cloth are. On this program the dip under the walker is 3.8 world px below the held level (it was 8.4 on cell haul's copy, which spread the load over 4 px, not 9).
5. **End mark.** stage.py is frozen, so the anchors were not re-derived. The card shot keeps stage.TOP/BOT and adds two things read from the plate crop: the line weight (2.8 world px against 2.0) and the green flare at the chord corners (the part of the green disc right of the chord and outside the lines stays green). Proposal: add both to stage.base.
6. **Door notch in the gap at 18.6-19.6 s.** Not repaired: the proposal cell was not re-rendered. The editor's reading is that the outline is one closed curve (a house) until the end wall's ink draws back at cell frame 215, and that the two edges count as lines from then on.
7. **Second step, contact height.** The taut line rests 9 world px lower at the landing point than the slack line (stage.TOP against stage.SLACK_TOP), so the same commanded foot path lowers for 21 more frames before it touches. The command is identical; the contact frame is the world's.
