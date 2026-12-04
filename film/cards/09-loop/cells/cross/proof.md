# Cell "cross" (film frames 600-959): proof, repair r1

Maker's own account. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown.
Nobody here can play the clip in real time or listen to it. The critic and the blind reader are run separately; nothing below is their verdict.
Numbers are in `proof_numbers.json` (written by `build/measure.py`). `clip-r0.mp4` and `proof_numbers_r0.json` are the failed first version.
Rerun: `python3 build/cut.py && python3 build/render.py && python3 build/measure.py`. Every constant is in `build/params.json`, read by `sim.py`; `render.py` and `measure.py` override nothing, so `python3 build/sim.py` alone prints the film's events.

Built against: `state/line.json` as cell round rewrote it at 21:59 (ring ink 1012 x 1038 sheet px, X at its right-hand extreme) and `state/handover_stuck.json` of 21:41. Both upstream cells were being repaired at the same time; if either file changes, this cell must be refitted and rerun (see `amendments.md`).

## What is in the clip

15 s, 960x960, 24 fps, H.264 + AAC, 2.2 MB. Six shots, hard cuts: close 600-649, wide 650-695, close 696-769, wide 770-835, close 836-911, wide 912-959.
A dark boot on a long skate blade (1922 footage, cut out frame by frame) sits still in the close frame and the paper turns and slides under it; black line comes out from under the heel of the blade.
Film frame 727: the score reaches the apex with the foot unchanged. The blade swings round short of the junction, meets its own outgoing line at 9.5 degrees at frame 733 and is carried along it. Wide: it goes round the second loop again on the line already there; the lamp falls from 1.00 to 0.62 over 151 frames and stays down.
Film frame 874-884: with the camera heading held, a second, laced boot with a white blade comes down across the first, 29.2 degrees clockwise of it; the first boot is taken out of frame downward. Frame 888: the new blade crosses the outgoing line at 84.6 degrees and the lamp comes up. Frame 895: it meets the pencil ring's first stroke at 14.3 degrees and drops into it. 895-911: the boot glides on along the ring's line, and the crossing lies in view behind its heel (from frames). 912-918: whole sheet, the boot on the outside of the ring; 919 it lifts and leaves over the top edge; from 926 the figure alone (34 frames).

## What the r0 critic asked for, and what was done

| asked | done | result |
|---|---|---|
| aspect and crossing within 5 % | A, B and tilt of the bank refitted to the ring as laid (`params.json`) | aspect 2.010 against 2.03 (-1.0 %); crossing at (0.498, 0.484) of the bounding box against (0.492, 0.488): +0.56 and -0.39 points. **measured, passes** |
| end the stub; no ink inside the first loop | the crossing pass is captured by the ring's first stroke and glides along it; its ink there is drawn no wider than 36 px on a line at least 41 wide | 0 free-ink samples inside the ring beyond its line; interior paper fraction at least 0.9999. measured |
| make the crossing visible | camera heading held from 12 frames before the change of foot; first boot leaves downward in 6 frames; the boot stays on the sheet 31 frames after the crossing (888 to 919), 23 of them in the close shot | crossing in view behind the heel from about frame 892. perceptually judged, by the maker only |
| cross the track it was captured on; lamp after the crossing | the second blade crosses the needle's run-out, which is the track the capture happened on (capture at 1532,1063; crossing at 1496,1096, 67 px back along the same line); the lamp is held down until the crossing sample | lamp 0.62 at frame 887, rising from 888. measured |
| S020 on the decoded mix | measured on decoded AAC of both clips | matched phase 2.000; unmatched 2.071, **fails** (below) |
| constants in sim.py | `build/params.json` | structurally verified |
| body-width figures | one definition, below | measured |
| hem; skate whole in wide | hem pivots on the top of the second boot's shaft, drawn behind it; wide shots moved 62 px left, cut-outs at 0.62 | from frames: the hem reads as cloth behind the boot; at the far right the skate's toe is at or just inside the frame edge for a few frames |
| speech check of the bed | 1942 track dropped; 1951 stretch measured | below |

## B6 Whitney Harmonic Motion

What was done: the path target is a two-oscillator bank about one apex (1480, 1107): `x = A sin(th)`, `y = -B sin(2 th + 0)`, turned by a tilt. Ratio 1:2, phase 0. The ring of cells 1-2 is the 1:1 case. The bank carries one amplitude set per half-cycle of the x oscillator: the right half (A 1040, B 420, tilt -5 deg) is the new loop, scaled to the ring as laid; the left half (A 600, B 380, tilt 7 deg) is a grid least-squares fit to the first 60-420 px of the pencil ring's first stroke (rms 9.6 px), so that when the x oscillator goes negative the target runs up the ring's own line. Each push has one envelope (3-frame attack, exponential decay, tau 8 frames) that advances the phase. While the weight stays on one foot the x oscillator is rectified (|sin|): the same loop again. The change of foot releases it. Bank state per frame is in `oscillator_state.json`.

| test | result | label |
|---|---|---|
| frequency ratio, phase | 1:2, 0 rad | structurally verified |
| closure of the target (th = 0 against th = pi) | 2.3e-13 px | measured |
| closure of the sprung nib (apex to where it crossed its outgoing pass) | 19.5 sheet px | measured |
| handedness | ring anticlockwise on screen, second loop clockwise | measured (signed area) |
| whole-figure bounding box | 2088 x 1039 sheet px, aspect 2.010 (card 2.03, -1.0 %) | measured |
| crossing position in the box | (0.498, 0.484) against (0.492, 0.488) | measured |
| left reach over right reach from the crossing | 0.991 (card 0.976) | measured |
| ring to eight visible in a frame run | wide shots 650-695 and 770-835 on `sheet.jpg`: the line leaves the ring and closes a second loop of the other hand | perceptually judged, by the maker only |

Failed or not done: the left-half amplitudes are a fit to existing ink, not a free oscillator; only its first 30 frames are used. The right loop is flatter and more angular than the ring (centreline 996 x 836 against the ring's 965 x 988), with a knot where it leaves the needle's run-out: the run-out ends 111 px off the fitted bank. No phase visualizer page, no blind comparison.

## B41 Secondary Dynamics

What was done: the nib is a mass on a spring and damper (omega_n 0.30 per frame, zeta 0.7) pulled by the bank target; width = w_min + (w_max - w_min) * press / (1 + (v/v0)^2). The trouser cuff (first boot) and the skirt hem (second boot) are single spring links driven by the boot's acceleration.

| test | result | label |
|---|---|---|
| line width max / min on free ink | 85.8 / 39.2 sheet px = 2.19 (bar 2) | measured |
| correlation of width with nib speed | -0.445, n = 144 | measured |
| stop | blade lifts at film frame 919 | structurally verified |
| cuff after the stop | 12.5 px at the stop, under 1 px after 15 frames, 0.49 px at most in the last 24 frames | measured |
| hem after the stop | 30.3 px at the stop, under 1 px after 15 frames, 0.85 px at most in the last 24 frames | measured |
| same scene with links off | `control_links_off.mp4` (film frames 836-911, silent); nib path identical | structurally verified |

Failed or not done: no laces or strap ends as separate links (the second boot's laces are part of its matte). The settling is measured in the simulation; on screen the boot has left the frame about 16 frames after the stop. Width ratio 2.19 is well short of the card's near 4. The line swells at each push more than on the turns.

## S266 Audiovisual Creature Score

What was done: one stroke score (a push every 22 frames from frame 604). Each push is one envelope read by four things: phase advance, dip and tilt of the boot, nib pressure, scrape level. The exception is the change of foot when the score reaches the apex, behind one switch: off at the first arrival, on at the second. The control reruns the second arrival from the identical state with the switch off (`pair_sheet.jpg`, row 3).

| test | result | label |
|---|---|---|
| state identical up to the switch frame (884) in the pair | True | measured |
| switch off, first arrival (in the film) | meets own outgoing track at 9.46 deg, below theta_c 17.75: capture; carried 151 frames | measured |
| switch on, second arrival (in the film) | new blade 29.2 deg to the track: leaves it; crosses the outgoing pass at 84.6 deg; meets the ring's first stroke at 14.25 deg: captured by the ring; glides; lifts | measured |
| switch off, second arrival (control) | no event: stays on the track | measured |
| path difference in the pair | 75 px after 6 frames, 288 after 12, 681 after 30 | measured |
| push onset against sound onset, decoded AAC, 15 pushes | 14 pushes at 1.1 frames (sound leads); the push at 890 reads 3.1, because the detector lands on the crossing click at 888. **Bar of 2 met for 14 of 15** | measured |
| lamp | 0.997 at capture, lowest 0.615, held down until the crossing at 888, 1.000 at the end | measured |
| could it have gone otherwise | foot angle 17 deg: the rule says capture and it stays in the rut; 18 deg: it leaves. Left-half tilt 5 deg instead of 7: the blade meets the ring at 19.5 deg, crosses it and inks the inside. In a 5 x 3 scan of phase rate (0.020-0.024) and omega_n (0.22-0.30) the unchanged foot is captured in 6 combinations and crosses its own track in 9 | measured (scans) |
| a stranger says "first it went round the old way again, then it changed foot and went straight across its own line" | **not tested by anyone but the maker** | perceptually judged, by the maker only |

Failed or not done: the 1922 feet stand still. Every push, the swing, the descent of the second boot, its glide and its lift are puppet animation of cut-outs; only the crossed pose, its angle and its sense come from the footage. The capture at the first arrival is computed by the rule, but the two constants were picked from the scan so that it comes out as capture. The margin at the ring is 3.5 degrees. In the wide shots of the ring glide the second-boot cut-out is mirrored. During frames 884-890 two boots overlap in the close shot and the junction is under them.

## S020 Common Source Audiovisual Score

What was done: the tone is cell 1's `score.render_tone` (mapping A, imported unmodified) run on `line_cross.json`, the samples the picture is stamped from. f0 is the ring's 220 Hz times the bank ratio.

| test | result | label |
|---|---|---|
| pitch ratio, second loop over ring, at matched oscillator phase, on the decoded mixes of `cells/round/clip.mp4` and this clip | median 2.000, 10th-90th percentile 1.9973-2.0027, n = 44 | measured |
| same on the stems | 2.000 (1.9979-2.0023), n = 104 | measured |
| ratio of the two medians without matching phase | 2.071 on the decoded mixes, 2.045 on the stems: **outside 3 %, fails**. The compiler bends pitch by up to 2 semitones round a loop and the two loops spend different times at each phase | measured |
| first ink sample against first tone sample | 0.0 frames | measured |
| every ink sample owns one audio range | 315 of 315 | structurally verified |

The bar is met only by the matched-phase method. Mapping B was not run. The scrape and the two knocks are handmade.

Bed (foraged): 1.5 s of surface noise from "Going Steady?" (1951), laid forward and backward. Speech check by measurement: voicing strength (normalised autocorrelation at 80-300 Hz lags) median 0.20, max 0.45; level modulation depth 0.28; -48 dBFS. Voiced speech would give above about 0.6 in runs. Not auditioned: unknown to the ear. Quietest half second of the decoded track -33.5 dBFS. Licences of both sources remain "not independently verified".

## Absences, scale, cycles

| test | result | label |
|---|---|---|
| cut-out pixels inside the ring, worst wide frame | 0 | measured |
| cut-out pixels inside the second loop after it closes, worst wide frame | 1114 (about 1 % of the loop's interior; not located): **bar of 0 not met** | measured |
| paper fraction of loop interiors in wide frames | at least 0.9999 | measured |
| body width, close shots | all 200 close frames have a body in view; minimum 478 px, median 582 px of 960. (r0's "minimum 0" counted close frames after the lift with no body; r1 has none) | measured |
| body width, wide shots | 126 frames with a body, median 229 px | measured |
| distinct mattes | skate 43, cuff 43, second boot 82, hem 82; ping-pong | structurally verified |
| identical consecutive frames | 34: the bare figure at the end | measured |

Known faults in the picture (perceptually judged): the root of the needle's run-out does not touch the new ring (46 px gap, upstream) until the crossing pass inks the junction. The junction is a knot where five strokes meet, not a clean two-line X; in the last wide shot it reads as the waist of an eight. The second loop has corners. The speed-skate matte keeps a wedge of ice under the sole.
