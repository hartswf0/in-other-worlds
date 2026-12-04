# Cell c1-knock: proof

Maker's record, 4 December 2026. Every number below comes from `build/prove.py` (results in `build/proof_results.json`), run on the rendered frames. Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw the clip in real time or with sound.

Rerun: `cd build && python3 matte.py && python3 measure.py && python3 render.py && python3 prove.py && python3 layers.py && python3 ledger.py` (needs the extracted source frames in `sources/c1-knock/src`, made with `ffmpeg -i <clip 9199c819> -start_number 0 f%04d.png`, and `sources/c1-knock/aud/hall.wav`, mono 48 kHz from clip 07a81b62).

## Repair r1 (after the first critic; `clip-r0.mp4` is the failed version)

| critic's failure | what was done | result | label |
|---|---|---|---|
| headless for about 12 frames (cell 97-108) | `matte.py`: the hat is located, and the columns under its crown are filled from hat to collar where the picture is even slightly darker than the empty door; nose and chin are taken only next to that fill | checked at full rate, cell frames 86-119 (`silent_run_24.jpg` and a 24-frame strip): hat, head and collar are joined in every frame. In frames 98-102 the front of the face (cheek, which has exactly the door's grey) is still bitten away, so the profile is hollow, not missing | perceptually judged (from frames) |
| pounding unanswered at cell 97-128 | four contacts marked by eye at cell frames 100, 105, 110, 115 from a full-rate strip of the fist (the frame where the blurred fist turns sharp; same 5-frame rhythm as the measured burst at 16-31). Flagged `hand_marked` in `blows.json` and `timeline.json`, nominal speed 6.0 (the detector's threshold), not flow-measured | the wall flexes and a knock sounds on each; all four recovered from the picture at offset 0 | contacts: perceptually judged; recovery: measured |
| ruler line down the left of the coat | it was not the source frame edge: the coat-against-dark-wall rule failed at the door frame (x 228). Replaced by the median-filtered plate difference; the door-frame seam is bridged | no straight vertical edge in the 44-frame sheet; the left edge is now ragged in places (small drips where painted streaks cross the coat) | perceptually judged |
| shadow slabs, worst in the last second | past the door groove only the dark sleeve and its 4 px rim are kept. The last second was a dissolve beginning in the source (pale ghosts), so the man is not shown after cell frame 243 | slabs gone from the last second (it is now the plan ring). A grey strip still hangs under the cuff in a few frames near cell 88-92 and 132; pale pieces of door survive beside the head when the palm is up (cell 12-36, 48-60, 84-92) | perceptually judged |
| audio at 0 dB, 25 full-scale samples | mix scaled to a -3.1 dBFS peak before encoding | wav peak -3.10 dBFS, 0 full-scale samples; encoded file `max_volume` -2.8 dB, mean -26.6 dB (ffmpeg volumedetect) | measured |
| settle shown for isolated blows only; cell ended in SETTLING | bar restated as measured: isolated blows only. The cell now takes no blow after cell frame 251 and ends on the plan ring | isolated blows settle within 1 px in 5 and 6 frames from the picture (blows at 115 and 251); the machine is SHUT from cell frame 257 (film frame 329) to the end; cell 2 starts from SHUT with a still spring | measured / structurally verified |
| flex too small | `wall.py` FLEX_GAIN 1.3 to 1.8 px per px/frame, dent shading nearly doubled | top edge moves 11 to 27 px; the dent reads as a light and dark bruise in 213 px thumbnails (`sheet.jpg`, frame 234); diff against the control still 0 pixels outside the wall region | measured / perceptually judged |

Changed for other cells: `build/wall.py` (FLEX_GAIN and shading only; API unchanged) and `build/timeline.json` (knock list, `c1_wall_SHUT_from_film_frame`) were re-copied to the card `build/`. Noted in `amendments.md`.

## What is in the clip (11.0 s, 264 frames, 960x960, 24 fps, H.264 + AAC, 2.26 MB: measured)

| film frames | shot | what happens |
|---|---|---|
| 72-95 | wide, outside | he raises his arm and slaps the green wall with his palm (blows at 88, 93) |
| 96-119 | close on the hand | palm on the green (blows at 98, 103), the hand drops away |
| 120-208 | wide | arm down, he listens; slaps twice (159, 163), turns his face to us in profile and raps with his fist (172, 177, 182, 187, hand-marked), turns back |
| 209-242 | plan | the whole closed ring; its right flank is pushed in and trembles (210, 213, 220, 223, 228, 237) |
| 243-315 | wide | arm down, head dropped, still for two seconds; then he pounds again (301, 306, 310, 314) |
| 316-335 | plan | the ring takes two more blows (319, 323), trembles, and is still and closed from frame 329 |

One source frame is one film frame; repeated frames of the 29.97 fps file are dropped; nothing is retimed. The picture of the man is used to cell frame 243, his blows to 251; the two later detections (256, 263) lie in the dissolve and are listed as `blows_not_used`.

## B25 Rive: interactive puppet state machine

`build/machine.py`: six states, typed inputs (knock, tally, hold, push, close, tick), written priority (close, push, tally+hold, knock, tick), per-frame trace in which each refusal names its rule. The wall's deflection is a damped spring (period 6 frames, damping 0.5).

| test | result | label |
|---|---|---|
| deterministic replay | two fresh replays and the render give the same SHA-256, `5c7b5202a19f2a83...` | structurally verified |
| no dead-end state | every state has an exit exercised in a scripted run: SHUT to STRUCK, CUT_FREE; STRUCK to SETTLING; SETTLING to SHUT, STRUCK; CUT_FREE to SLIDING; SLIDING to CUT_FREE, OPEN; OPEN to CUT_FREE | structurally verified |
| priority | a frame with a knock and a qualifying tally resolves tally first | structurally verified |
| refusal is rule-bound | 22 knocks (18 flow-measured, 4 hand-marked), each answered under P1 and going to STRUCK; 7 complete STRUCK, SETTLING, SHUT cycles; CUT_FREE, SLIDING, OPEN never entered; panel travel 0 px; final state SHUT | structurally verified |
| deflection back to 1 px within 12 frames | isolated blows only. From the picture: blow at 115 within 1 px from 5 frames on, blow at 251 from 6 frames on. Spring alone: every burst-ending blow (31, 91, 115, 156, 165, 251) is under 1 px in 5 or 6 frames | measured |

Failed or not done: inside a burst the next blow lands 3 to 5 frames later, so "each blow" cannot settle and is not claimed. The machine runs at build time; nothing is interactive at playback. CUT_FREE, SLIDING and OPEN are exercised only in the test script here. No independent player critic was run by me.

## S107 Participation Signal Lab

Typed input events (`blows.json`: contact frame, hand speed, hand position, and whether hand-marked), signal transform (1.8 px of top-edge deflection per px/frame), three display configurations (wide, close, plan), and the broadcast control `control.mp4` (same machine, output disconnected).

| test | result | label |
|---|---|---|
| mapping recoverable from the picture alone | all 22 contacts recovered from the rendered frames; largest offset 1 frame (blow at 26 read at 27) | measured |
| false recoveries | one onset with no blow, cell frame 36, in the close shot (a rebound read as a blow) | measured |
| control is flat | at most 0.004 px (wide), 0.03 px (close), 0 px (plan); no onsets | measured |
| control differs only in the wall | 21,362,159 differing pixel-frames, 0 outside the wall region (the test is empty in the close shot, where the whole frame is wall) | measured |
| amplitude | recovered deflection is up to 5.1 px off the spring's value at peaks | measured |

Failed or not done: the input is weakly measured. Flow peaks on a blurred hand are good to about a frame; the four rapping contacts are my eye's reading of a pale fist on a pale door and could each be a frame or two out, or be the top of the stroke and not the contact; their strength is a nominal number. The blow list moved when the matte changed (for example 144, 149 became 148, 151), which shows how soft the detection is. The recovery test checks the render against its own input, not the detection against the world. No inquiry into Paik's apparatus was made.

## S245 Technical Image Commons

`build/permissions.json` (SHA-256 `6d2738b9...`): outside may request by knocking, may not cut or slide; inside may cut by raised arms and slide by hand; nobody may close. `build/permissions_counterfactual.json` (`476734b1...`) differs in one rule, P3.

| test | result | label |
|---|---|---|
| same blows, real table | never OPEN, travel 0 px, final SHUT, every slide refusal cites P3 | structurally verified |
| same blows, counterfactual table | reaches OPEN, travel 280 px (frame in `proof_results.json`) | structurally verified |
| other refusals | outside push (P3), outside tally (P2), inside push on an uncut panel, close by either side (P7) | structurally verified |

Failed or not done: the counterfactual is a trace, not a picture. Letting blows tear the panel free under the counterfactual is a choice written into that table, not a finding. The table can be read in the repository, not contested at playback. Flusser was not read for this.

## Backbone

- B29 GrabCut, B31 alpha: `build/matte.py`, 324 frames, each cut separately (clean-plate seeds, head fill, `cv2.grabCut`, 1 px erode, feather). B30 SAM 2: not installed, not run.
- B54, S183: `ledger.json` lists both foraged clips, every handmade element and ten derivation steps with file hashes.

## Perceptual

- `silent_run_24.jpg`: cell frames 86-109, silent and textless (two palm slaps, the turn of the head, two raps). Not shown to a fresh reader by me; that test stays open. My own reading as maker: a man in a hat, from behind, hitting a green wall that dents and does not open. Perceptually judged, not independent.
- Scale: the man is 634 to 684 px tall in the wide shots (measured from the matte). In the close shot the palm is about 250 px high (perceptually judged; the automatic figure of 637 px includes cuff and stray door and is not a hand measurement).

## Known faults in the picture after r1 (perceptually judged from frames)

- Profile frames (cell 98-102): the front of the face is bitten away. No frame is headless.
- Pale pieces of the white door survive beside the head and between head and raised palm in many palm frames, and in the close shot beside the hand. The matte cannot tell lit skin from the door there.
- The coat's left edge has small ragged drips; a grey strip hangs under the cuff in a few frames.
- The hand is soft (640x480 source, enlarged five times in the close shot).
- The film now ends on the plan ring, not on the man; the man's last 20 source frames were dropped because the source dissolves.
- The plan ring is built in `render.py` from `ref/geometry.json`; the editor should check it against cell 5's `build/ring.py`.
- Rights for both clips are as listed by movingimagearchive.com and not independently verified.
