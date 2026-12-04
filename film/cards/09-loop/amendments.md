# Amendments (card 09)

plan.json is frozen. Makers propose changes here, dated, with the evidence, and keep working to the bar as written.

## 2026-12-04, cell stuck
1. Needle source. Neither planned clip shows a needle or cutter head (looked at every 3rd-12th frame of b3ef2f32 and 11bb2e14: lacquer pour, hammer on a punch, press lid; a hand-held microphone, spindle, turntable). Proposed and used: the pickup arm from "Back of the Mike" (1938), clip 71e98a2b, 40-frame silent loop. Credit in cells/stuck/ledger.json.
2. Clock. The 1958 "label marks" are fixed highlights. The period (47.12 film frames, 30.6 rpm) comes from faint surface marks with a weak autocorrelation peak; the 1942 disc could not be timed. The cell end at frame 599 is 6.2 frames past a revolution boundary; to put it on one the cell would end at film frame 593 or 594.
3. Shared state. state/x.json and state/line.json did not exist at build time. The cell uses a stand-in ring (X at sheet 1436,1141, radius 463) and keeps its ink in cells/stuck/line_stuck.json. render.py reads state/x.json if present; it must be rerun once cell 1 has written.
4. Entry of the hand is on the fourth tick, not the third, so that three laps are seen whole in the wide shot with the ring's inside bare.

## 2026-12-04, cell round (maker)
- Proposed, not applied to plan.json: the rig turns the whole hand (root rotation, up to 50 degrees) at each re-plant. The task names bones heel/hand/pencil and two-bone IK only; without a root turn the planted reach is 80 px radially by 620 px across, and the ring needed more than ten re-plants and did not fit 264 frames. Evidence: cells/round/proof_numbers.json (workspace), s216_log.json (trials).
- The ring cell 1 leaves is not a smooth 1:1 oscillator ring: it has a heavy knot at each of 6 re-plants and a hook at X. Cells 2 and 3 should read it from state/line.json and not assume the ideal ellipse in state/x.json.
- Line samples carry extra fields (sub, nsub, stroke, speed, osc, arc, branch) beyond the stage contract; build/score.py needs sub/nsub to give each sample its audio range.
- "slot order (pencil under thumb, over fingers)": in this footage it is the index finger and thumb web that lie over the pencil; the slot is named thumb and says so in skeleton.json.

## 2026-12-04, cell cross
1. Ring size. The ink cell 1 laid (state/line.json) spans x 673-1515 on the sheet, about 840 px; state/x.json says ring_rx 490.5 (981 px), and the card's left half needs 981. This cell's loop is card-sized (1011 x 981 on the centreline), so the whole figure measures aspect 1.66 against 2.03 and the crossing sits at 0.42 of the width against 0.49. Proposed: the editor or cell 1 reconcile the ring with x.json; this cell reads both files and only needs a rerun.
2. The junction at X is not a plain X: the pencil ring's vertical pass, its kink blob, the needle's run-out and this cell's passes all meet there. The stage contract's eight (one line through one point twice) would need the left loop to leave X on the diagonal, which a ring with a vertical tangent at X cannot do. This cell crosses the ring line at 79 degrees 21 px from X and lifts 7 frames later, leaving a 161 px stub inside the ring. Proposed: either accept the stub as the start of the left loop's return pass or have the editor end this cell's ink at the crossing sample (line_cross.json, frame 884).
3. Which old loop. plan.json says "carried round the old loop again", plan.md says "going round the second loop again", the defining beat says "the old line of the first ring". Built as: captured by its own outgoing track (second loop again); crossing made over the first ring's line.
4. The change of foot is not in the footage as an act. Clip frames 250-331 show the feet already crossed and still; the only real step (frames 12-25) is small and seen from above. The second boot's descent is puppet animation of the cut-out; the crossed angle (29.2 degrees) is read from the footage and is what decides the crossing against theta_c 17.75.
5. Shared state. This maker was told to work only inside cells/cross, so nothing was written to state/. handover_cross.json, nib_skate.json and line_cross.json are in the cell for the editor to copy or append.
6. Blade sound is handmade from the stroke score; no foraged scrape was looked for.

## 2026-12-04, cell mend (maker)
- Where the break is: the bottom of the second loop, cross samples 78-110 (lap 1) and the lap-2 samples lying on them; 63 samples are replaced by a 48-node chain (list in cells/mend/line_mend.json). The editor should draw those samples from line_mend.json, or use sources/mend/final_mask.png / cells/mend/layers/final_ink_cardscale.png.
- The rod comes from below and the ends fall down the sheet, so the mended span hangs outside the old path as a thin V (mean 142 px off it). The final figure therefore has a tail below the second loop; B5's bounding box and loop-area ratio should be re-measured with it.
- Lamp: held at 1.0. Cell 2's mapping function was not imported; cell 3 ends at 1.0 and every frame here is new, which under that mapping stays at 1.0. state/lamp.json is not extended.
- The spider (clip 8a8be5c4) is a water spider filmed under water. Only source frames 398-452 are used.
- The plan asks for the real thread's spring-back from the rod footage: only 4 tracked points give a clean return and it is paced by the hand (1.97 s against 0.083 s simulated). Proposed wording for the plan: "compared and the mismatch stated", which is what was done.
- To keep 0 photographic pixels inside the closed loops in the whole-sheet shots, the spider hangs 280 sheet px outside the line and its legs do not reach it there.
- state/handover_mend.json written (spider position, heading, speed; lamp; ink file).

## 2026-12-04, cell stuck, repair r1
1. The ring under the needle is now cell 1's ink (state/line.json). Its bounding-box centre is (1110.6, 1028.4) and mean radius 374, not the x.json ideal (946.5, 1140; 490). The turntable turns about the ink's centre.
2. Handover changed: needle leaves the ring at sheet (1483.5, 1117.1) at film frame 550 on the incoming pencil line's own heading (35.7 degrees from the first pass at X) and ends at (1787.3, 685.6), heading 54.86 degrees. Cell 3 needs a rerun against state/handover_stuck.json.
3. theta_c stays 17.75 (frozen). It was derived with groove speed 61.74 px/frame from the r0 stand-in ring; the real ring gives 49.8, for which the same model would give 21.6 degrees. Not changed, because cell 3 was built to 17.75; both blows fall on the same sides of either value.
4. Lamp range is now 0.60-1.0 (was 0.45-1.0).
5. Sound: the 1942 track is no longer used; bed is surface noise from "Going Steady?" (1951), clip e3bb83b5.

## 2026-12-04, cell round, repair r1 (maker)
- Ring size now matches state/x.json: the r1 ink spans x 472-1437, y 621-1610 on the sheet (r0: 673-1515 wide, 840 px). Cells 2-4 that read state/line.json need a rerun; the cell-cross note 1 above is answered by this.
- The kink at X. plan.json says the last swerve "is the kink of the ring at X, and it is the rut". In r1 the point stops short along its own line (152 px along, 26 px sideways), so the closing drag bends only 12 degrees and leaves a heavier stretch (55 px wide against a ring median of 41), not a sharp kink. Proposed wording: "the closing drag is the rut: a heavier stretch at X". Cell 2 should read handover_round.json (kink_deg, weight_step_at_X, drag_samples) and not assume an angle of 20 degrees or more. Evidence: cells/round/s216_log.json records dis-16, pro-17.
- The rig pivots at the planted heel while drawing (3 degrees per frame at most). The task names two-bone IK with a reach limit; the limit is still what forces every re-plant (5 of them).
- Two re-orientations of about 190 degrees are not shown: they sit under the two hard cuts (frames 72 and 146), 12 film frames standing for 26.
- Sound bed changed to The Unique Contribution Part II (1959), clip acefc60e, after a speech check; see cells/round/ledger.json.
- Shots are now close 0-71, wide 72-145, close 146-230, wide 231-263.

## 2026-12-04, cell cross, repair r1
1. Upstream moved while this repair was being built. state/line.json was rewritten by cell round (last at 21:59): the ring is now 1012 x 1038 sheet px of ink with X at its right-hand extreme. This cell's r1 is fitted to that ring (build/params.json) and measures aspect 2.01 and crossing (0.498, 0.484) against the card's 2.03 and (0.492, 0.488). If line.json changes again, params.json must be refitted and the cell rerun; the outcome at the first return (capture) is sensitive to it.
2. state/handover_stuck.json (21:41) still describes the needle's run-out fitted to the earlier, smaller ring: it starts at (1483.5, 1117.1), 46 px to the right of the new ring's line at X, so in the whole-sheet shots a small paper gap shows between the ring and the root of the run-out until this cell's crossing pass inks over the junction. Cell stuck needs a rerun against the new ring, and then this cell needs one more.
3. Crossing. The second blade now crosses the outgoing pass (the needle's run-out, the track the skate was captured on) at 84.6 degrees, 20 px from the bank's apex (1480, 1107), then meets the pencil ring's first stroke at 14.3 degrees, is captured by it under the same rule, glides along it and lifts. No ink of this cell lies inside the ring. The crossing is therefore 59 px from X (1437, 1140), not on it: X is where the pencil started, the junction is where the needle left.
4. Wide shots of this cell are the whole sheet at 1/3 moved 62 px to the left, so that the skate is whole in frame at the far side of the second loop. Other cells' wide shots are not moved.
5. Cell mend was built on r0's loop (A 1013, B 491). It needs a rerun against cells/cross/line_cross.json of r1.
6. Sound bed is now the same 1951 stretch cell 2 uses; the 1942 track is gone from this cell.

## 2026-12-04, cell mend, repair r1 (maker)
- Rebuilt against cells/cross r1 (line_cross.json and clip of 22:05), state/line.json of 21:59 and line_stuck.json of 21:41; sha256 prefixes are in cells/mend/proof_numbers.json. If any of them changes, build/proof.py stops and render.py must be rerun.
- The base ink outside the broken stretch is read from sources/cross/final_mask.png (cell 3's last mask), because line_cross.json's width field does not carry the widths cell 3 actually draws for its second lap and ring glide. Proposed: cell 3 write drawn widths into line_cross.json so that downstream cells need no git-ignored file.
- Whole-sheet shots use cell 3's framing (the sheet at 1/3 moved 62 px left).
- Sound bed is the 1951 stretch cells 2 and 3 use; the 1942 track is gone from this cell.
- The spider now keeps its legs on the line's outer edge (body axis 206.5 sheet px from the centreline) and ends still on the line, walking away; it does not step off onto bare paper before the cut.

## 2026-12-04, editor (assembly r0)
- Coda order. plan.json: "hard cut to the whole sheet at card scale" at 1272. Cell 4 already ends on the whole sheet, so the coda is: close static shot in which the spider leaves (1272-1319), close travelling shot along the line to the crossing with no body (1320-1367), whole sheet at card scale held (1368-1439). 120 frames of line and paper only.
- Cell 2 is stale against cell 1's last ring (state/line.json of 21:59). A rerun of cells/stuck/build/render.py stops at line 53 (IndexError: the new line stops short of X and does not overshoot). Not repaired by the editor; state/ and the cell are unchanged. Cell 2 needs a repair, then cells 3 and 4 a rerun.
- state/line.json holds only cell 1. The merged index of all ink is build/line_film.json (1179 samples); it was not appended to state/line.json because cell 4's proof stops if that file changes.
- clip-r0.mp4 added to the card's .gitignore to hold the committed size down (files kept on disk).
- No blind reader and no return of cells was possible in this pass; the cause readings in assembly.md are the editor's own.

## 2026-12-04, editor (assembly r1, after the r0 review)
- Cell 2 rerun by the editor on the present state/line.json. cells/stuck/build/render.py line 53 indexed past the end of a list when the line does not overshoot X; the index is clamped. The earlier script is kept at sources/edit/stuck_render_r1.py (git-ignored).
- Cell 2 shots changed: wide two laps (311-404), medium hand enters raised (405-451), one locked close framing for both blows (452-569), whole sheet (570-599, cut 20 frames after the hard blow, off a revolution boundary by choice). The entry no longer descends, so two blows are shown. Soft blow moved to film 474 (mid-lap); hard blow stays at 550.
- The needle's run-out is replayed from cells/stuck/runout_frozen.json (the 50 samples of film 550-599 that cells 3 and 4 were built on), so those cells' ink is unchanged. The needle is knocked about 80 sheet px in the blow frame; no ink is laid between the ring and the root.
- The needle adds no ink to the ring (the bar says the line is rendered only from the line files; r1's 19 px of thickening was never drawn by later cells).
- Capture rule. theta_c stays 17.75. Re-derived on the present ring: 17.37. On this ring the run-out lies 11.5 degrees off the first pass, under theta_c; r1's assertion that this angle is a "cross" no longer holds and was replaced by a check that the run-out root is outside the groove wall. Proposed for plan.json: say that the angle rule decides meetings, and the wall decides whether a knocked needle is still in the groove.
- Cell 3 picture restaged by the editor without touching sim.py or line_cross.json (hashes equal before and after): both returns in one sheet-fixed junction framing (704-749, 858-911); second foot is the first boot mirrored; hem not drawn; second 1922 boot no longer on screen.
- Cell 4 not re-rendered. Its proof's upstream check will stop on the changed cross clip and line_stuck.json; its ink inputs are identical by content.
- Not done: a plain X at the crossing, a smaller hanging span, a hairline thin pass. These need the ring or the second loop relaid (cells 1 and 3) and cell 4 rerun.
- Size: unused mattes moved to superseded/ folders (git-ignored); cells 2 and 3 clips re-encoded at crf 27; film at 770k video.
- side-by-side.jpg is kept as a review file and is no longer shown on index.html; the plate is credited as of unknown origin (credits.json P-V057).
