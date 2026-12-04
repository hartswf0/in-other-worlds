# Cell c1-knock: proof

Maker's record, 4 December 2026. Every number below comes from `build/prove.py` (results in `build/proof_results.json`), run on the rendered frames. Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw the clip in real time or with sound.

Rerun: `cd build && python3 matte.py && python3 measure.py && python3 render.py && python3 prove.py && python3 layers.py && python3 ledger.py` (needs the extracted source frames in `sources/c1-knock/src`, made with `ffmpeg -i <clip 9199c819> -start_number 0 f%04d.png`, and `sources/c1-knock/aud/hall.wav`, mono 48 kHz from clip 07a81b62).

## What is in the clip (11.0 s, 264 frames, 960x960, 24 fps, H.264 + AAC, 2.1 MB: measured)

| film frames | shot | what happens |
|---|---|---|
| 72-95 | wide, outside | the man steps up, raises his arm and slaps the green wall with his palm (blows at 88, 93) |
| 96-119 | close on the hand | palm and fingers on the green (blows at 98, 103), the hand drops away |
| 120-208 | wide | he lowers his arm, turns his head and listens; nothing; he pounds with his fist (159, 163), turns side-on |
| 209-242 | plan | the whole closed ring; its right flank is pushed in and trembles (210, 213, 216, 221, 228, 237) |
| 243-335 | wide | arm down, head dropped; then he pounds again (303 to 334). The wall is shut at the last frame |

The source is 24 fps film in a 29.97 fps file; the repeated frames are dropped, so one source frame is one film frame and nothing is retimed (measured: 265 unique frames in source frames 55-385).

## B25 Rive: interactive puppet state machine

What was built: `build/machine.py`. Six states (SHUT, STRUCK, SETTLING, CUT_FREE, SLIDING, OPEN); typed inputs knock, tally, hold, push, close, tick; a written priority order (close, push, tally+hold, knock, tick); a per-frame event trace (`build/trace.json`) in which every refusal names the rule that refused. The wall is the puppet: its deflection is a damped spring (`wall.py` `Spring`, period 6 frames, damping 0.5) kicked by each knock.

| test | result | label |
|---|---|---|
| deterministic replay | two fresh replays and the render run give the same SHA-256 of the trace, `22192f3bdd34f52e...` | structurally verified |
| no dead-end state | scripted run through all six states under the real table; exits exercised: SHUT to STRUCK, CUT_FREE; STRUCK to SETTLING; SETTLING to SHUT, STRUCK; CUT_FREE to SLIDING; SLIDING to CUT_FREE, OPEN; OPEN to CUT_FREE (second panel) | structurally verified |
| priority is explicit | a frame holding both a knock and a qualifying tally resolves tally first, then knock | structurally verified |
| refusal is rule-bound | 20 knock events, each answered under rule P1 and each going to STRUCK; 6 complete STRUCK, SETTLING, SHUT cycles; CUT_FREE, SLIDING and OPEN never entered; panel travel 0 px. There is no random number in the machine | structurally verified |
| deflection back to 1 px or less within 12 frames | from the picture (top edge of the green): the one blow in a wide shot that is followed by 12 clear frames (film frame 163) stays within 1 px from 5 frames on. For the spring alone, the blows that are not overtaken by the next one reach 1 px or less in 5, 5, 2, 5 and 5 frames (film frames 103, 163, 216, 228, 237) | measured, but see below |

What failed or was not done:
- The bar says "each blow". He pounds every 3 to 5 frames, so within a burst the next blow lands before 12 frames pass and the wall is struck again while SETTLING. Only blows followed by 12 clear frames can be tested, and only one of those falls in a wide shot. The last burst runs to the cut at frame 335, so the final state in this cell is SETTLING, not SHUT (it settles in cell 2's first frames if the spring is carried over).
- The film is not interactive at playback; no touch input, no mobile page, no operator page. The machine runs at build time.
- CUT_FREE, SLIDING and OPEN are exercised only in the test script here; cells 2 and 3 have to drive them for real.
- No independent player-experience critic was run by me; that role is separate.

## S107 Participation Signal Lab

What was built: typed records for input event (blow: contact frame, hand speed, hand position, in `build/blows.json`), signal transform (spring gain 1.3 px of top-edge deflection per px/frame of hand speed), frame, and display configuration (three cameras). The live render wires the measured blows to the wall; the broadcast control (`control.mp4`) runs the same machine with its output disconnected from the picture.

| test | result | label |
|---|---|---|
| mapping recoverable from the picture alone | deflection re-measured from the rendered frames (wide: sub-pixel top edge of the green; close: shift of the paper fibre at the frame edge; plan: outer edge of the right flank). All 20 measured contacts are recovered, largest offset 0 frames | measured |
| false recoveries | one onset recovered with no blow (film frame 108, in the close shot: a rebound of the spring read as a blow) | measured |
| control is flat | the same measurement on the control gives at most 0.007 px (wide), 0.18 px (close), 0 px (plan), and no onsets | measured |
| control differs only in the wall | live and control differ in 17,021,375 pixel-frames; 0 of them lie outside the wall region (wide: wall rectangle plus 8 px; plan: the right flank box). In the close shot the whole frame is wall, so the test is empty there | measured |
| amplitude | recovered deflection differs from the spring's value by up to 3.3 px at peaks (edge averaged over 41 columns) | measured |

What failed or was not done:
- The input itself is weakly measured. Blows are local peaks of optical-flow speed on the matted hand, refused during arm transits. The source has frame blending and the hand is a blur at speed, so contact frames are good to about one frame and some real blows are missed: the fist pounding at about film frames 170-200 (side-on, hand low) yields no events, so the wall does not answer there although he is seen knocking. Hand speeds (6 to 15 px per frame) are flow magnitudes, not calibrated force.
- The recovery test checks the render against its own input; it shows the mapping is legible in the picture, not that the blow detection is right. The detection was checked only against dense frame strips (perceptually judged).
- No historical inquiry into Paik's apparatus was made, and nothing is claimed about it.

## S245 Technical Image Commons

What was built: the permission table is a file, `build/permissions.json` (SHA-256 `6d2738b9...`): outside may request by knocking and may not cut or slide; inside may cut by raised arms and slide by hand; nobody may close. The machine reads it at start and decides nothing by itself. `build/permissions_counterfactual.json` (`476734b1...`) differs in one rule, P3: outside may slide, by blows.

| test | result | label |
|---|---|---|
| same blows, real table | never OPEN, panel travel 0 px, 20 refusals of slide each citing P3 | structurally verified |
| same blows, counterfactual table | SHUT to SLIDING to OPEN; OPEN first at cell frame 234 (film frame 306), travel 280 px | structurally verified |
| other refusals | outside push refused by P3; outside tally refused by P2; inside push on an uncut panel refused; close refused by P7 for both sides | structurally verified |

What failed or was not done:
- The counterfactual is a trace only. It was not rendered as picture, so a viewer cannot see it; it belongs in the records.
- In the counterfactual, granting slide to the outside also lets blows tear the panel free. That is a modelling choice written into the table file (`"frees": true`), not a finding.
- The table is inspectable by a reader of the repository, not by a viewer of the film. Nobody can contest or change it at playback.
- Flusser's text was not read for this; no claim is made about it.

## Backbone

- B29 GrabCut, B31 alpha: `build/matte.py`, 332 frames, each cut separately (clean-plate seeds, `cv2.grabCut`, hole fill, 1 px erode, feather). B30 SAM 2: not installed, not run.
- B54, S183: `ledger.json` lists both foraged clips, every handmade element and ten derivation steps with file hashes.

## Perceptual

- The 24-frame silent, textless run is `silent_run_24.jpg` (film frames 84-107: arm up, palm on the green, cut to the close hand). It has not been shown to a fresh reader by me; that test is still open. My own reading of it, as the maker: a man in a hat, seen from behind, slapping a green wall. Label: perceptually judged, not independent.
- Scale: the man is 632 to 684 px tall in the wide shots (measured from the matte). In the close shot the grey hand-and-cuff region is several hundred px across; the palm itself is about 250 px high (perceptually judged from frames; the automatic figure of 569 px includes cuff and shadow and is not a hand measurement).

## Known faults in the picture (perceptually judged from frames)

- The matte is rough. A light fringe remains on parts of the coat; pieces of his cast shadow survive as grey slabs beside the cuff in some frames, most visibly in the last second; the left shoulder against the film's dark wall has a ragged edge; in a few frames the hand is partly eaten.
- The hand is soft: the source is 640x480 and blurred in motion, and the close shot enlarges it five times.
- The source begins to fade in its last frames, so the man darkens slightly at the very end (mean luminance 59 to 49 over the last 12 frames, measured). Nothing was graded.
- The flex is small (8 to 19 px at the top edge, plus a shaded dent); at thumbnail size it is hard to see.
- The plan ring is built in `render.py` from `ref/geometry.json` because cell 5's `build/ring.py` did not exist yet; the editor should check that the two agree.
- Rights for both clips are as listed by movingimagearchive.com and not independently verified; the site did not answer from this session.
