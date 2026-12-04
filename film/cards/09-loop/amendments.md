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
