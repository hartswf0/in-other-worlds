# Cell 2 "stuck": proof

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was watched in real time or listened to.
Clip: clip.mp4, h264,960,960,24/1,336; aac,0/0,658, 3668274 bytes. Rerun: build/cut_hammer.py, build/cut_arm.py, build/measure_clock.py, build/render.py.

## S128 Clock Synchronized Cinema
What was done: the external clock is the 1958 record. Its revolution was measured (build/measure_clock.py) and every shot is cut on it; register.json keeps represented phase, screen time and source separately.
- Period: 58.84 source frames = 1.963 s = 30.6 rpm = 47.12 film frames. Error 0.06 film frames (1 sd over random pixel subsets). (measured)
- That error is only the spread of the estimator. The real uncertainty is larger and not quantified: the autocorrelation peak is weak (0.20), only 1.5 revolutions fit in the shot, the bright "label marks" turned out to be fixed highlights, and the period could be a multiple or fraction. The other 1958 shot peaks at 29.6 source frames, read here as a half period. 30.6 rpm is 8 percent under 33 1/3. (unknown beyond the stated spread)
- 1942 disc: no mark could be timed. Not measured.
- Cuts against boundaries k*P (register.json): S0 at cell frame 0 (error +0.00); S1 at cell frame 47 (error -0.12); S2 at cell frame 188 (error -0.47); S3 at cell frame 236 (error +0.42). Largest 0.47 frame. (measured against the register)
- Gap left visible: the cell end (frame 336, fixed by the plan) is +6.18 frames from boundary 7. It is not on a boundary. Revolutions 1 to 7 have no source time: they are the handmade sheet.
- Failed / not done: 24-hour wall-clock alignment (declared in plan). Only one real-record shot (47 frames); the 1942 disc is not used as a full-frame shot.

## S015 Adaptive Performance Instrument
What was done: run_instrument() in build/render.py. Input per frame: groove sound level of the foraged chunk, tick, knock, ink under the nib. Novelty is the distance to the same phase one and two revolutions earlier. Below a threshold that rises with habituation (0.10 + 0.55 h) the frame counts as repetition and h rises (capped at 1.0, so lamp never goes under 0.45); above it h falls by 28 percent a frame. Outputs: lamp, tone level, ink.
- Control, identical three-lap input, no blows (structurally verified; computed): fixed [{'lamp': 1.0, 'tone': 1.0, 'ink': 1.0}, {'lamp': 1.0, 'tone': 1.0, 'ink': 1.0}, {'lamp': 1.0, 'tone': 1.0, 'ink': 1.0}]; adaptive [{'lamp': 1.0, 'tone': 1.0, 'ink': 1.0}, {'lamp': 0.912, 'tone': 0.841, 'ink': 0.755}, {'lamp': 0.798, 'tone': 0.632, 'ink': 0.434}].
- In the film, per lap between ticks (lamp and tone computed; audio level and luma measured from the rendered clip):
  - tick 1 to 2: lamp 0.999, tone level 0.998, ink width added 13.92 sheet px, audio -23.1 dBFS, frame luma 224.6
  - tick 2 to 3: lamp 0.898, tone level 0.815, ink width added 10.19 sheet px, audio -25.0 dBFS, frame luma 199.8
  - tick 3 to 4: lamp 0.788, tone level 0.615, ink width added 5.56 sheet px, audio -26.9 dBFS, frame luma 172.9
  - tick 4 to 5: lamp 0.624, tone level 0.316, ink width added 0.43 sheet px, audio -29.0 dBFS, frame luma 125.7
  - tick 5 to 6: lamp 0.475, tone level 0.124, ink width added 0.0 sheet px, audio -30.4 dBFS, frame luma 93.9
- Recovery after the escape (cell frame 286): lamp over the next 12 frames [0.604, 0.7149, 0.7947, 0.8522, 0.8936, 0.9234, 0.9448, 0.9603, 0.9714, 0.9794, 0.9852, 0.9893, 0.9923]; reaches 0.9 after 5 frames. (structurally verified)
- The soft knock is in the input and is under the raised threshold, so the lamp stays down; the hard knock and bare paper clear it.
- Mapping changes logged: 23 entries in instrument.json ("changes"), plus the full per-frame state. Log granularity is a change of state (repeat/new) or of h by 0.1, not every increment.
- Failed / not done: no live performer. The first lap is at full level by construction (nothing to compare with). The ring gets about 30 sheet px wider in total over the laps, so "leaves no more ink" is true only from the fourth lap. The lamp also multiplies the cut-outs. The mapping is hand-tuned; what counts as repetition is one fixed distance measure.

## B47 Sound-to-Action
What was done: audio events (tick, knocks) drive the hammer hand's pose table (build/render.py, "pose"). Hand arrives on tick 4, raises on twos, holds raised, taps on tick 5, winds up higher, holds, strikes on tick 6, leaves.
- Sync, gesture frame vs onset measured in the decoded AAC track: entry -0.1, soft blow -0.1, hard blow -0.1 frames. (measured) The onset detector looks within 6 frames of the expected event, so this confirms placement, not discovery.
- Holds: 20 frames (raised, before the soft blow) and 33 frames (high, through the dark lap). (structurally verified) A hold is one matte held still.
- Hammer matte: 31 distinct source mattes over 109 frames; on-screen width median 588 px, min 76 px (leaving frames), max 663 px; a third of the frame is 320 px. (measured)
- Blows: hammer-head speed from the mattes, soft 3.21 and hard 15.61 source px per frame. Soft: needle excursion 17.7 of 30 px, falls back, 47 frames to the next tick with lamp down. Hard: escapes at cell frame 286.
- Capture angle: theta_c = 17.75 deg (bisection in the needle model), soft 10.87 deg -> capture, hard 43.02 deg -> cross. Frozen in state/capture.json. One gain is chosen by hand so the soft blow sits at 0.6 of the critical value; the hard blow's outcome then follows from the measured speed ratio. The model's spring, damping and wall are chosen, not measured.
- Silent textless reading by a stranger: not run by me. From my own look at sheet.jpg and six frames (perceptually judged, by the builder, so weak): the darkening lap by lap is plain; the hand and hammer are readable; the soft blow is the weakest image, the hammer shaft lies almost level and its head overlaps the pickup, and the needle's shudder is about 18 px of sideways motion at 1.5x.
- Failed / not done: phonemes, visemes (no dialogue). Sonic perspective not enacted. The hard blow is real frames run backwards. Knocks and tick are synthesized, not the 1942 strike sound.

## Other checks
- No two consecutive frames identical: smallest mean difference 0.41 levels. (measured) The arm matte cycles every 40 frames.
- Wide shot, ring interior (radius under 242 px) paper fraction, worst frame 0.993; the arm and hand never enter it in that shot. (measured) In the medium and close shots the ring is not whole in view and the hand lies across its inside.
- Quietest half second of the decoded track: -37.0 dBFS. (measured)
- Handover: nib at sheet (1850.0, 760.9), heading 47.45 deg, 5.5 px/frame, lamp 0.9895.
- Ring: provisional ring from ref/geometry.json (state/x.json absent at build time). state/line.json did not exist, so this cell's ink is in line_stuck.json and the ring under the needle is a stand-in, not cell 1's ink.
