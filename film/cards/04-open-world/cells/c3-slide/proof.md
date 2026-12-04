# Cell c3-slide: proof (r1, repair)

4 December 2026. r0 failed a fresh critic and is kept as `clip-r0.mp4`. Numbers below are from `records/proofs.json`, written by `build/prove.py`. Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody in this cell has seen the clip run at speed or listened to its sound.

Clip: 94 frames, 3.92 s, 960x960, 24 fps, H.264 + AAC. Shots: med f70-87 (18 frames), wide f80-112 (33), plan f100-113 (14, 15% of the cell), med2 f106-134 (29). Hard cuts. No word on screen.

## What was repaired

| failure named by the critic | what was done | result |
|---|---|---|
| tracker fallback made the panel jump back 4-16 px on 9 frames | `track.py`: after the edge enters the frame, frames with no ridge are linear interpolations between the neighbouring measured edges; marked `how: interp` in the stream | largest backward step before the stop: 0.78 source px (the real spring-back at f112-119, in several steps); violations of the 2 px rule: 0 (measured) |
| "model invention: empty" was false | `openwork.model_invention()` lists the 9 interpolated frames (all 9 are shown), the 4 shown frames whose travel is rescaled grain registration (f70-73), and the extrapolated rest position | recorded in `records/openwork.json` |
| room inside the matte | second pass `matte2.py` (see ledger H4) | flat-wall-like share of the matte, f70-134: r0 first pass mean 2.3% max 6.2%; r1 mean 1.0% max 3.4% (measured). Not zero: see below |
| opening began far from his hands | the cell now starts at f70 in a camera framed like the source: the opening is off screen until the end of the panel he is dragging comes into frame at f74; the wide shot starts at f80 | perceptually judged from the sheet: the paper appears at the end of the piece his arm is on |
| panel not readable as a piece | 1.5 px cut each side, lighter cut edge, fibre offset, contact shadow on the standing wall | perceptually judged: a seam with a shadow is visible on every wall frame of the sheet |
| plan shot 44% and person-less | 14 frames (0.58 s), continuing the action (f100-113) instead of replaying it from rest | 15% of the cell; still person-less |
| close shot blocky at 5.6x | dropped; largest scale is 4.8x | |
| A/B key in plain sight | order drawn with os.urandom; key at `sources/c3-slide/sealed/ab_key.json` (git-ignored), sha256 in `records/ab_seal.json` | the maker has not compared the pair; it is owed to a fresh critic |
| knock and vote hard-coded | `render.py request()` reads `build/timeline.json` (22 blows before film frame 600) and `cells/c2-show-of-hands/records/decision.json` (tally 3 of 5) | if either is missing `palace.cut_free` raises and nothing renders (structurally verified; knock-without-vote test: rejected: C4: no knock+vote, the panel may not be cut free) |
| length 5.5 s against 11 s | NOT repaired: 3.9 s now. Frames 52-69 were dropped (a telephone table behind him could not be matted out), the replay was cut. The source was extended from f125 to f134 (his second push). Nothing is looped, held or slowed beyond the 0.8 already declared | failed against the plan |
| sound never listened to | NOT repaired: still nobody has listened | unknown |

## B11 Video Puppetry Tabletop

What was done that is this SCION: the real panel is the puppeteer's hand-held piece; its edge is tracked in rows 6-44, above the boy's head, never on him (`track.py`); the paper panel is driven by that stream times one constant K, the same K that places the boy; body and hands are separate mattes and the hands are composited last; the performance is `streams/push1.json`.

- Hand to edge. The bar as written (every frame of the slide) cannot be met and is reported failed as written: until f97 his palm is flat on the face of the panel, 10 to 80 source px from its trailing edge. Restated on the frames where he has the edge in his hand, f98-134: the panel edge lies within the horizontal span of the hand-and-forearm matte or within 6 px of it on 37 of 37 frames (max 0.0 px). All wide frames f84-134: 43 of 51; over 6 px on [84, 85, 86, 87, 88, 89, 93, 94]. With the authored ease in place of his travel: 19 of 37 grip frames, max 61 px. Measured. Caveat: the test is horizontal only, and the forearm matte counts as hand.
- Identity through overlap. Hands are drawn last on every frame (structurally verified). Where the hand matte lies over the panel span, at least 76% of its pixels are not green (measured, 51 frames); the rest are the soft matte edge. This is true by layer order; it is not an independent test.
- Matte audit. Outside the matte every pixel is hand-made (structurally verified). Inside: the number above. Perceptually judged from the sheet and frames: still present are a pale wall patch between his legs under the knickers on most frames, a grey patch at his hip on some med2 frames, and a grey smear at the hand on a few frames (f110-113, where the matte takes a piece of the real panel's edge or shadow). The arm matte flickers; 12 arm frames and 1 body frame were re-cut with a neighbour as a guide (`layers/matte_repaired_frames.json`). His shoes are not in the matte: every wall shot is framed at the socks. Not clean; better than r0.
- Trim without re-tracking. `streams/push1_trim20.json` is the stream minus the records of f100-119. Rendered: 51 -> 31 frames, the kept frames byte-identical: True (structurally verified). `records/trim20.mp4`.
- Tracking. 64 of the 73 frames from f74 are measured directly; 9 are interpolated. Before f74 the edge is outside the source frame: travel there is grain registration scaled by g = 0.758 so that it meets the first measured edge. Unscaled, the two methods differ by up to 11.7 px, so the scale of the first 18 frames of travel is unknown to about 30%. The r0 proof's statements about frames 92, 93 and 97 and its 6.9 px figure were wrong and are withdrawn.

## S203 Reconfigurable Activity Palace

`build/palace.py`: modules (flat, two panels, tracks, stops), connections, the activity request (knock AND vote), seven constraints. 288 combinations enumerated, 13 permitted, under the names both flanks open, left flank opening, right open, right flank open, right flank opening, shut (`records/palace.json`).
- Every rendered frame was passed through `palace.slide` before drawing: 227 frames over the film and the three variants, configurations seen: ['right flank opening'], all permitted: True (structurally verified).
- Forbidden moves, each run: slide_before_cut_free -> rejected: C3: panel_R slid before being cut free; cut_without_knock_and_vote -> rejected: C4: no knock+vote, the panel may not be cut free; past_stop -> rejected: C2: panel_R passed its stop (travel 1.200); off_track -> rejected: C1: panel_R left its track; left_before_right -> rejected: C6: left flank before right; knock_without_vote -> rejected: C4: no knock+vote, the panel may not be cut free.
- Not done: the film ends at 93% of the track, so the configuration "right flank open" is never reached in this cell, only "right flank opening". "Both flanks open" belongs to cell 5. The opening here (118 source px = 303 wall px at the last frame) is wider than the 280 px slot in `wall.py`; see amendments.

## S099 Open Work Instrument

`build/openwork.py`, `records/openwork.json`: author's invariants (wall, green, panel width, track, ring, K, mirror, cut points), open parameters (travel, timing, street level) filled by the participant, and model invention, now listed instead of denied.
- Opening width against measured travel, wide run f84-134: Pearson r = 1.0000, constant 3.81 screen px per source px against K = 3.8, largest residual 0.5 px (measured). This shows the render follows the stream, nothing more; what the stream is worth is in the tracking paragraph above.
- Control: authored smoothstep over the same frames. Width differs from the measured run by 46 px RMS, 68 px at most (f86); the measured run has the spring-back, the control has none (measured).
- Opening: 47% of the frame width at the last wide frame, full height; non-paper share of the opening away from the boy: 0.0 on every frame (measured).
- Fresh-critic A/B: NOT DONE by the maker, by design. `records/silent_A.mp4` and `silent_B.mp4`, 51 frames each, same mattes, same wall; the question is in `records/ab_seal.json`.

## Sound

Sync sound of the same source frames (0.8 speed) plus the Third Avenue El street bed whose gain is the opening (per second: 0.34, 0.64, 0.85); no 100 ms window below -60 dB (measured). Content unknown. One measured warning: the sync track is not louder while the panel moves (RMS at rest 0.082, during the slide 0.060; correlation with panel speed r = 0.15). So it cannot be claimed that what is audible is the wall sliding; it may be music or speech from the film. Someone must listen.

## What could go otherwise, and is seen to

At f112 the panel stops short and springs back about 2 px for seven frames; he shifts his grip to both hands and pushes it further (f120-134). The opening's width on every frame is his, including the pause. The control run shows the same boy beside a panel that opens on an authored curve.

## Not met

Length (3.9 s of 11). Hand-edge bar as originally worded. A clean matte. Shoes. A body in the plan shot. Sound content. Rights not checked beyond the archive listing. Perceptual proof (a stranger says a boy slides a piece of the green wall aside) is for the blind reader; from the sheet the maker judges it likely for the wide and med2 shots and weaker for the first 18 frames, where he drags with a flat palm.
