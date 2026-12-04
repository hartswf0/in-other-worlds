# Cell 1 "round" (frames 0-263): proof

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was seen at speed or listened to. Numbers are in `proof_numbers.json` (made by `build/proof.py`); rebuild with `python3 build/cut.py && python3 build/make.py && python3 build/proof.py`.

## What is in the clip

A 1940 hand and pencil, cut out frame by frame, comes down on bare paper and makes a dot (X). It draws away, has to lift and re-plant six times, and each stop leaves a heavy knot in the line. When the oscillator has gone once round, the point is 104 sheet px (78 screen px in the close shot) up and to the right of its first dot. The hand lifts a little and leans toward the dot, re-plants because the dot is out of reach, then drags the point down into it bearing down. Hard cut to the whole ring: the hand lifts off to the right; 12 frames of ring and paper only, interior bare. Shots: close 0-60, wide 61-96, close 97-240, wide 241-263 (three hard cuts).

## B23 Spine Runtime

What was done that is this SCION: `build/rig.py` holds a skeleton (bones heel > hand > pencil; slots heel, fingers, pencil, thumb drawn in that order; one two-bone IK constraint with joint limits; seven clips; a transition table) and `skeleton.json` is the saved runtime file. `build/perform.py` is the runtime: it steps clips, solves IK each frame and mixes at transitions. Attachments are sequences (116 source mattes, ping-pong), anchored by tracked landmarks. The reach limit comes from the joint limits: wrist to point 521-601 px, reachable patch 229 x 619 sheet px (measured on the rig). The joint ranges themselves are the maker's choice, not taken from the footage.

| test | result | label |
|---|---|---|
| bone lengths constant within 1 px | largest deviation 0.0012 px over all frames | measured |
| point within 2 px of IK target | max 5.1e-13 px, all frames | measured |
| ink lies under the rig's point | max 0.007 px (rounding of the score) | measured |
| no transition pops more than 6 px | **FAILS at one kind of transition.** draw>lift_replant: 7.2 px at the grip (frame 60). All others are under 6: lift_replant>draw 4.9, lift_replant>drag 2.2, hesitate>lift_replant 0.6, draw>hesitate 0.3, drag>hold 0.3, hold>withdraw 0.2, dot>draw 0.1 | measured |
| silent textless closing reads as a hand drawing a ring and pulling it shut, judged by someone who did not build it | **NOT DONE.** `closing_silent.mp4` (frames 188-263, no sound, no text) and `branch_artifact_sheet.jpg` are ready for the critic. The maker's own look at the sheet: the point stops beside the first dot, the hand shifts, the line is pulled into the dot. | perceptually judged, not independent |
| hand size | 576 px wide in close shots (60 percent of the frame), 458 px in wide shots | measured |

Pop is defined as: how far each joint on the first frame of the incoming clip is from where the outgoing clip's last per-frame motion would have carried it, in screen px. Motion inside a clip is not counted as a pop, and it is large: the hand swings to its next plant with up to 59 px of frame-to-frame change in velocity (frame 153). A critic may reasonably call that a pop.

Not enacted: no Spine engine, no mesh skinning, no atlas, no face, no phone playback benchmark, no operator page. Contact-gated mixing: clips that lay ink take full weight at once, because the ink has to lie under the point.

## S216 Work To Be Made

What was done: `s216_log.json` holds typed records in order: creative_intent (with the acceptance criteria, written before any render), proposed_change (the pop repair), proposed_change (rate fit, with the full trial table), artifact_checkpoint, discovered_problem (the miss), proposed_change (two branches), approval, revised_intent.

| test | result | label |
|---|---|---|
| both branches exist as frame runs from one checkpoint hash | `checkpoint.json` sha256 `e2674c9792c19bbd...`, frame 188; both branches reload that file and assert the hash. Frame runs 188-263 in `sources/round/frames-main` (artifact-led) and `sources/round/frames-branch-fixed` (fixed-goal, the control); sheets `branch_artifact_sheet.jpg`, `branch_fixed_sheet.jpg` | structurally verified |
| decision logged before assembly | approval record precedes encoding in `build/make.py`; decision artifact_led: kink at X 127 degrees against 44 for fixed-goal; miss 78 screen px against half a line width of 30 | measured |
| independent look decides | **NOT DONE.** The decision was made by the pre-written criteria applied to measurements, plus the maker's look. No second agent was available to this cell. | - |
| plan.json not rewritten | sha256 identical before and after, recorded in the log | measured |

What failed or is weak, stated plainly:
- The miss is not blind. The first timing rule (hand gone by frame 254) selected oscillator rate 0.12 after the pop repair. At that rate the hand makes one re-plant fewer and comes back within about 10 px of X by itself; the fixed criteria would then have promoted the fixed-goal branch. The maker relaxed the deadline to frame 260, which selects 0.11, knowing its miss. The size and direction of the miss (83, -64 sheet px) are measured and were not set; that the film has a miss was a choice among rates. Six of seven rates tried leave 100-125 px; the table is in the log.
- The fixed-goal control also shows a kink of 44 degrees by the same measure, because the ring up to the checkpoint is already knotted. The kink criterion alone would not separate the branches at 20 degrees; the miss criterion does.
- The lift was repaired twice after first runs (8 to 12 frames, joint-space re-pose, ease-in after pen-down). Those are logged as one proposed_change; nib parameters were not touched.

## S020 Common Source Score

What was done: `build/score.py` is the compiler for the whole film. From the list of ink samples in `state/line.json` it renders the picture of the line (`render_ink`) and the tone (`render_tone`, mapping A), and a second mapping (`render_tone_b`) kept as `tone_mapping_B.m4a` beside `tone_mapping_A.m4a`. Each sample's audio range is `sample_range()`: frame x 2000 samples, divided by its sub-step.

| test | result | label |
|---|---|---|
| every ink sample has exactly one audio range | 512 samples, 512 ranges, 0 empty or duplicate | measured |
| image-to-sound offset at three cues, after the final encode | point meets paper (first ink) (frame 8): audio lag 0 samples, picture lag 0 frames; line resumes after the first re-plant (frame 46): audio lag 0 samples, picture lag 0 frames; drag into the dot begins (frame 218): audio lag 0 samples, picture lag 0 frames. Method: decoded audio cross-correlated with the intended mix around each cue; decoded picture matched to the rendered frame. | measured |
| tone breaks at lifts | tone stem RMS 0.094 on contact frames, 0.0006 on lifted frames | measured |
| pitch returns to where it began | 220.0 Hz at X, 246.9 Hz at the far side, 220.0 Hz at closing | measured |
| second independent mapping kept | mapping B uses heading and width only; its frame envelope correlates 0.998 with A, which says only that both are gated by contact. No one has compared them by ear. | measured / unknown |
| sound continuous | longest stretch below -50 dBFS 0.1 s; median -25 dBFS | measured |

Weak or not done: the offset of 0 is partly what the method would find for any clean encode; it shows there is no AAC priming shift, not that the sync feels right. The bed (Going Steady?, 1951) was chosen from index statistics; what it sounds like is unknown. Its level and the tone's level were set by number. The tone is six harmonics plus grain; whether it reads as a pencil is unknown. No historical optical process is claimed.

## Reserved absence and material (cell-level checks)

- Closing wide shot, frames 241-263: photographic pixels inside the ring 0; interior paper fraction 1.000; one enclosed region (measured). Before closing, the hand does lie over the open ring's inside in the close shot around frames 100-160; the ring is not closed then.
- 116 distinct mattes; no cycle shorter than 116 frames (structurally verified). The only identical consecutive frames are ring-and-paper frames after the hand has left.
- Line width 41-110 sheet px, ratio 2.70; 8 strokes; 512 samples (measured).
- Clip: 960x960, 24 fps, 264 frames, 11.0 s, H.264 + AAC, 1.50 MB (measured).

## Known weaknesses of the picture (perceptually judged by the maker)

- The cut-out shows its joins: a thin light seam between the finger and thumb slots, a serrated pencil edge, and the heel piece splays like a second limb when the wrist turns. The straight scissor edges of the 320x240 source are visible in wide shots.
- Source is 320x240 enlarged 3.2 times: soft.
- The ring is a knotted hexagon, not a round ring, and its line is 41-110 px wide, heavier than the card's left loop at its thinnest.
- Between frames 97 and 240 the framing is one close travelling shot for 6.0 s, at the plan's limit.
- The re-plants are fast and large; they may read as the hand jumping, not lifting.
