# Cell "cross" (film frames 600-959): proof

Maker's own account. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown.
Nobody here can play the clip in real time or listen to it. The critic and the blind reader are run separately; nothing below is their verdict.
Numbers are in `proof_numbers.json` (written by `build/measure.py`). Rerun: `python3 build/cut.py && python3 build/render.py && python3 build/measure.py`.

## What is in the clip

15 s, 960x960, 24 fps, H.264 + AAC, 2.1 MB. Six shots, hard cuts: close 600-649, wide 650-691, close 692-764, wide 765-824, close 825-917, wide 918-959.
A dark boot on a long skate blade (1922 footage, cut out frame by frame) sits still in the close frame with its blade level, and the paper turns and slides under it; black line comes out from under the heel of the blade.
Film frame 725: the score reaches X with the foot unchanged. The blade swings round short of X, runs alongside its own outgoing line, meets it at 7.5 degrees at frame 742 and is carried along it. Wide: it goes round the right loop again; the lamp falls from 1.00 to 0.52 over 138 frames.
Film frame 870-880: a second, laced boot with a white blade comes down across the first. Frame 880: change of foot. Frame 884: the new blade crosses the old line at 79 degrees, 21 sheet px from X. Frame 891: it lifts off. 892-917: the junction lies bare. 918-959: the whole sheet, a ring and a loop joined at the junction, no body.

## B6 Whitney Harmonic Motion

What was done: the path target is two oscillators, `x = X + A sin(th_x)`, `y = X - B sin(2 th_x + 0)` (`build/sim.py`), A = 1013.2, B = 490.6 sheet px taken from `ref/geometry.json` x3. The ring of cells 1-2 is the 1:1 case. Each push in the stroke score has one envelope (3-frame attack, exponential decay, tau 8 frames) that advances the phase; the bank state (th_x, th_y, target, rectified flag) is saved for every frame in `oscillator_state.json`. While the weight stays on one foot the x oscillator is rectified (|sin|); the change of foot releases it.

| test | result | label |
|---|---|---|
| frequency ratio, phase | 1:2, phase 0 rad (ring 1:1, quarter-cycle apart) | structurally verified |
| closure of the target (th_x = 0 against th_x = pi) | 3.2e-13 px | measured |
| closure of the sprung nib (nearest the crossing pass comes to X) | 19.3 sheet px | measured |
| handedness | ring anticlockwise on screen, second loop clockwise | measured (signed area) |
| second loop alone, centreline, against the card's right half (1013 x 981 sheet px) | 1010 x 978: -0.3 % and -0.3 % | measured |
| whole figure bounding-box aspect against the card's 2.03 | 1.658 (-18.31 %): **fails the 5 % bar** | measured |
| crossing position as a fraction of the bounding box (card 0.492, 0.488) | 0.425, 0.533: x off by -6.74 points (**fails**), y by 4.47 (passes) | measured |
| development from ring to eight visible in a frame run | in the wide shots 650-691 and 765-824 on `sheet.jpg` the line leaves the ring and closes a second loop of the other hand | perceptually judged, by the maker only |

Why the whole-figure test fails: the ink cell 1 actually laid spans x 673 to 1515 on the sheet, about 840 px, where the card's left half needs 981. This cell's loop has the card's size; the ring it joins is too small. That is outside this cell and is filed in `amendments.md`.
Not done: no phase visualizer page, no blind rhythm comparison, no detuned A/B beyond the parameter scan below.

## B41 Secondary Dynamics

What was done: the nib is a mass on a spring and damper (omega_n 0.26 per frame, zeta 0.7) pulled by the oscillator target; width = w_min + (w_max - w_min) * press / (1 + (v/v0)^2), press from the push envelope and the turning load. The trouser cuff and the skirt hem are single spring links (angle about a pivot) driven by the boot's acceleration, bounded per frame.

| test | result | label |
|---|---|---|
| line width max / min on free ink | 77.9 / 38.6 sheet px = 2.02 (bar: 2) | measured |
| correlation of width with nib speed | -0.546 (heavier when slower), n = 153 | measured |
| stop | the blade lifts at film frame 891 and the drive ends | structurally verified |
| cuff after the stop | 12.19 px at the stop, under 1 px after 14 frames, 0.0005 px in the last 24 frames | measured |
| hem after the stop | 14.41 px at the stop, under 1 px after 15 frames, 0.0052 px in the last 24 frames | measured |
| same scene with links off | `control_links_off.mp4` (film frames 825-917, silent); nib path identical, link angles zero | structurally verified |

What failed or was not done: the width ratio only just clears the bar and is well short of the card's ratio near 4. No laces or strap ends are visible in the two shots used, so there are none; the "coat hem" is a skirt hem. The settling is measured in the simulation; on screen the second boot and hem have risen out of frame about 8 frames after the stop, so most of the settling is not seen. The hem hangs to the right of the boot as a separate rectangle of cloth and does not read as joined to it (perceptually judged). The line does not visibly "swell on the turns and thin on the straights" so much as swell at each push.

## S266 Audiovisual Creature Score

What was done: one stroke score (pushes every 22 frames from frame 604). Each push is one event with one envelope, and that envelope is read by four things: the phase advance of the bank, the dip and tilt of the boot, the nib pressure, and the level of the scrape. The exception is the change of foot at the score's arrival at X, behind one switch. In the film the switch is off at the first arrival and on at the second. The matched control runs the second arrival again from the identical state with the switch off (`sources/cross/switch_off_state.json`, third row of `pair_sheet.jpg`).

| test | result | label |
|---|---|---|
| state identical up to the switch frame (880) in the pair | True | measured |
| switch off, first arrival (in the film) | meets own outgoing track at 7.5 degrees, below theta_c 17.75: capture; carried 138 frames | measured |
| switch on, second arrival (in the film) | new blade at 29.2 degrees to the track (above theta_c): leaves it; crosses the old line at 79.0 degrees | measured |
| switch off, second arrival (control) | no event: stays on the track and goes round again | measured |
| path difference in the pair | 91.6 px after 6 frames, 270.1 after 12, 726.0 after 30 | measured |
| push onset against sound onset, from the decoded AAC track, 14 pushes | largest offset 1.2 frames (sound leads; bar: 2) | measured |
| lamp | 0.996 at capture, lowest 0.517, 1.000 at the end; cell 2's constants unchanged | measured |
| could it have gone otherwise | with the blade angle at 17 degrees the change of foot fails (capture); at 18 it crosses. With the phase rate raised from 0.022 to 0.0235 and omega_n 0.20, the unchanged foot meets its track at 26.5 degrees and crosses instead of being captured | measured (scan) |
| a stranger says "first it went round the old way again, then it changed foot and went straight across its own line" | **not tested**. The maker, looking at `pair_sheet.jpg`, reads row 1 as a boot swinging onto a line and riding it and row 2 as a second boot coming down and a line passing under it | perceptually judged, by the maker only |

What failed or was not done: the 1922 footage shows the feet standing still. Every push, the swing, the second boot coming down and the lift are puppet animation of the cut-outs, not filmed acts; the one real step in the clip (frames 12-25, seen from above) was too small to use. The crossed pose and its angle are from the footage. The capture at the first arrival depends on two tuned constants (see the scan); the outcome is computed by the rule but the constants were chosen so that it comes out as capture. At the first arrival the nib also passes within 0.35 line-widths of the pencil's kink ink near X (logged at frame 730, 43.9 degrees, rule: cross); it is not captured by the ring, which agrees with the rule, but its ink touches that blob. In the close shots the frame is locked to the blade's heading, so the paper turns under the boot; which old line is which is hard to tell from single frames (perceptually judged).

## S020 Common Source Audiovisual Score

What was done: the tone is `score.render_tone` (cell 1's compiler, mapping A, imported unmodified) run on `line_cross.json`, the same samples the picture is stamped from. The skate nib's f0 is the ring's 220 Hz times the bank's frequency ratio.

| test | result | label |
|---|---|---|
| pitch ratio, second loop over ring, at matched oscillator phase (tone stems from the compiler, before the mix) | median 2.0, 10th-90th percentile 1.9976-2.003, n = 96 | measured |
| ratio of the two medians without matching phase | 2.0645 (outside 3 %: the two loops spend different times at each phase, and the compiler bends pitch by up to 2 semitones round a loop) | measured |
| first ink sample against first tone sample | 0.0 frames | measured |
| every ink sample owns one audio range | 291 of 291, 0 empty or duplicated | structurally verified |
| quietest half second of the decoded track | -36.2 dBFS | measured |

What failed or was not done: the ratio was measured on the stems, not on the mix. Mapping B was not run for this cell. The blade scrape is handmade (the sheet's tooth table read at blade speed under the push envelope), not foraged; no blade sound was searched for in the cache. The bed is the 1942 soundtrack cell 2 extracted; this maker did not check it for speech and cannot listen.

## Absences, scale, cycles

| test | result | label |
|---|---|---|
| cut-out pixels inside the ring, worst wide frame | 0 | measured |
| cut-out pixels inside the second loop after it closes, worst wide frame | 0 | measured |
| paper fraction of loop interiors in wide frames (interior eroded by the line's half-width) | at least 0.9922 | measured |
| body width in the close frames where a body is in view (199 frames) | at least 416 px, median 574 px of 960 | measured |
| distinct mattes | skate 43, cuff 43, second boot 82, hem 82; ping-pong, so no cycle under 84 steps | structurally verified |
| identical consecutive frames | 54: the bare junction (about 14 frames) and the last wide shot (42 frames) are still pictures | measured |

Known faults in the picture (perceptually judged): the mark behind the blade is not a plain X. At X there are the pencil ring, the pencil's kink blob, the needle's run-out, this cell's incoming pass and a 161 px stub left inside the ring before the blade lifts. The stub is ink inside the first loop. In the wide shots the skate is about 210 px long and sits at the frame edge at the far right of the loop (frames 654-670), partly out of frame. The speed-skate blade is thin and grey and GrabCut kept a wedge of ice between sole and blade. The cuff shows a paper gap where it was cut from the boot. The lamp comes back up within about 6 frames of the change of foot, before the crossing itself.
