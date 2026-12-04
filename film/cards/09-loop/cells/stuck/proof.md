# Cell 2 "stuck": proof (repair r1; first version kept as clip-r0.mp4)

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was seen in real time or listened to.
Clip: clip.mp4, h264 960x960 24 fps 336 frames + aac, 3.86 MB. Rerun: build/cut_hammer.py, build/cut_arm.py, build/measure_clock.py, build/render.py (reads state/line.json and state/x.json).

## What the repair changed, against the critic's list
1. Hand outside the ring. Every hammer matte is mirrored and tipped 15 degrees; the hand enters from the right edge, on the needle's side. Photographic pixels over the bare interior of the ring, all 289 sheet frames, all three shots: max 1 px (one wide-shot frame, the pickup tip), 0 in the medium and close shots. A guard in render.py would move the cut-out outward if any overlapped; it moved 0 frames. (measured)
2. Cell 1's ink. The ring is stamped from state/line.json (512 samples). The needle rides that line: radius against angle is read from the samples; the hook where the pencil overshot X and was dragged back is the kink. The stand-in ring is gone. Handover re-measured (below).
3. Two different blows. Soft: real stroke, source mattes 281-283, shown on twos, 3.89 source px per shown frame, lands on the arm's shoulder with the hand small and far (scale 2.3). Hard: the next real stroke in the footage, mattes 291-298, forward, on ones, with its own motion blur, 20.96 px per frame, hand drawn back and nearer (scale 3.8), lands at the pickup end. Contact mattes differ (283 against 298). Shudder: the arm turns 0.6 degrees and hops 1.2 px per sheet px of needle excursion, about 10 degrees at the soft blow. (measured from mattes; the enlargement is chosen)
4. Sound bed. The 1942 track is dropped: speech-band fraction 0.8-0.99 with pitched bursts and short pauses, which is what narration or music looks like, and it cannot be listened to here. New bed: 1.5 s of optical surface noise from "Going Steady?" (1951), pitch strength median 0.20, max 0.45, played forward and backward. The 1958 record's own sound is kept only below 350 Hz. (measured; whether the 1958 track is sung is unknown, and the low-pass is why it cannot matter)
5. Fresh-viewer reading: NOT RUN. This maker cannot field a viewer. See B47.
6. Clock: not confirmed further. register.json now carries period_status saying every boundary is relative to an unconfirmed period.
7. Wide-shot arm: 417 px wide (was about 165), median over the shot. Still a 118 px source matte enlarged 3.75 times, so soft. (measured)
8. Dulling moved off the whole-frame lamp: lamp floor raised from 0.45 to 0.60; the jolt the needle takes at the kink is now scaled by the instrument's tone output, so the arm kicks less each lap; ink per lap falls to zero. The lamp is still the plainest sign. (structurally verified)

## S128 Clock Synchronized Cinema
- Period 58.84 source frames = 1.963 s = 30.6 rpm = 47.12 film frames; spread of the estimator 0.06 film frames. (measured)
- Status: unconfirmed. Autocorrelation at the peak 0.20 over 1.5 revolutions. The second shot peaks at 29.62 source frames; as a half turn that is 59.24, 0.7 percent from the first. No peak at 33 1/3, 45 or 78 rpm. 1942 disc: not measured.
- Cuts against k x period (register.json): S0 +0.00, S1 at cell frame 47 -0.12, S2 at 188 -0.47, S3 at 236 +0.42 frames. Largest 0.47. (measured against the register) These are only as good as the period.
- Register lists represented phase, screen time and source separately for each shot. Gaps left visible: cell end is 6.18 frames past boundary 7; sheet shots have no source time; only revolution 0-1 is real record footage.
- Not done: 24-hour clock; a second real-record shot.

## S015 Adaptive Performance Instrument
- run_instrument() in build/render.py. Input per frame: groove sound level, tick, knock, old ink or bare paper under the nib. Repetition (distance to the same phase one and two turns back under a threshold 0.10 + 0.55 h) raises h; novelty cuts h by 28 percent a frame; h capped at 1.0.
- Control, three identical laps, no blows (structurally verified): fixed lamp/tone/ink 1.0, 1.0, 1.0 each lap; adaptive lamp 1.0, 0.936, 0.853; tone 1.0, 0.841, 0.632; ink 1.0, 0.755, 0.434.
- In the clip, lap by lap between ticks (lamp, tone, ink computed; audio and luma measured from the render):
  - 1: lamp 0.999, tone 0.998, ink +8.95 px, -24.0 dBFS, luma 226.7
  - 2: lamp 0.926, tone 0.815, ink +6.55 px, -25.3 dBFS, luma 208.8
  - 3: lamp 0.846, tone 0.615, ink +3.57 px, -27.3 dBFS, luma 189.1
  - 4: lamp 0.726, tone 0.316, ink +0.28 px, -31.1 dBFS, luma 152.9
  - 5 (soft blow in it): lamp 0.618, tone 0.124, ink 0.0, -33.3 dBFS, luma 120.0
- Recovery after the escape (cell frame 286): lamp 0.712, 0.793, 0.851, 0.893, 0.923 ... 0.994 at 12 frames; over 0.9 after 4 frames. (structurally verified)
- 23 mapping changes logged in instrument.json, with the full per-frame state. The soft knock does not clear the raised threshold; the hard knock and bare paper do.
- Failed / not done: no live performer. First lap is full by construction. The ring gains 19 sheet px of width over the laps, invisible at these scales, so the ink output is a number more than a picture. Mapping constants are hand-set.

## B47 Sound-to-Action
- Ticks and knocks on the track drive the hand's pose table: in on tick 4 (cell frame 192), raise on twos, hold raised 20 frames, soft tap on tick 5 (239), draw back and up, hold high 21 frames still (258-278; 32 frames high in all), strike on tick 6 (286), six real follow-through frames, out.
- Sync, gesture frame against onset in the decoded AAC: entry -0.1, soft -0.1, hard -0.1 frames. (measured; the detector searches within 6 frames of the expected event, so this confirms placement)
- Hammer cut-out: 40 distinct source mattes over 112 frames, median width 496 px, max 664 (a third of the frame is 320). Pickup arm 417 / 633 / 661 px in the three shots. (measured)
- Capture angle: theta_c 17.75 degrees, unchanged and frozen. Soft blow 10.87 degrees: capture; the needle rises 17.7 of 30 px and falls back, 47 frames in the groove with the lamp at 0.62. Hard blow 45.97 degrees: cross. On screen the needle then does not take the kink: it leaves on the incoming pencil line's own heading, 35.7 degrees from the first pass at X, which the rule also calls cross. The model's speed constant (61.74) is from r0; with the real ring (49.8) theta_c would be 21.6; both blows fall the same way under either. One gain is hand-set so the soft blow is 0.6 of critical; the hard outcome follows from the measured speed ratio 5.39 (needs 1.67).
- Silent textless reading by a stranger: NOT RUN. Owed. Builder's own reading of sheet.jpg and 40 enlarged frames (perceptually judged, by the builder, so weak): the paper darkens lap by lap; a hand with a hammer comes in from the right; first contact the hammer lies along the arm and the arm tilts and settles, ring still turning, still dark; second, the hand is bigger and higher, comes down on the arm's end, and a new thick line runs off the ring onto white paper.
- Weak: the hand grows from scale 2.3 to 3.8 over 16 frames between the blows (a puppet move, not in the footage); the hard stroke's blurred frames 293-296 cut as shaft with little head; the hammer was striking a punch in 1942, not a pickup; ticks and knocks are synthesized.

## Other checks
- No two consecutive frames identical: smallest mean difference 0.41 levels. (measured) Arm matte cycles every 40 frames.
- Quietest half second of the decoded track -35.2 dBFS. (measured)
- Handover (state/handover_stuck.json): nib at sheet (1787.3, 685.6), heading 54.86 degrees, 5.5 px/frame, width 89; left the ring at (1483.5, 1117.1), film frame 550; lamp 0.99. Ink in line_stuck.json (288 samples), not appended to state/line.json.
- Segmentation: cv2.grabCut and feathered alpha. No SAM model installed.
