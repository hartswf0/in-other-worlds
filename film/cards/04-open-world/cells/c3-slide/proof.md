# Cell c3-slide: proof

Maker's record, 4 December 2026. Nobody here can play the clip in real time with sound; everything below is measured from files or judged from still frames, and labelled. Critic and blind reader are run separately and have not reported.

Clip: `clip.mp4`, 960x960, 24 fps, H.264 + AAC, 132 frames (5.5 s). Rebuild: `python3 build/track.py && python3 build/matte.py && python3 build/render.py && python3 build/prove.py && python3 build/finish.py && python3 build/mkproof.py`.

## B11 Video Puppetry Tabletop

What was done that is this SCION. Its primitives are kept as separate things: source video (Let Yourself Go, 1940), a paper cut-out (the green panel), per-piece masks (boy, hands and forearms, panel, standing wall), a tracked transform (`streams/push1.json`), hand occlusion (hands composited last), a background stage (paper), and a recorded performance that can be edited. The "puppeteer" is the boy in the footage and the "puppet" is the real wall he moves; the paper panel is driven by the wall's measured motion. The tracker never looks at the boy: it works in rows 6-44 of the frame, above his head.

| test | result | evidence |
|---|---|---|
| Tracking, two independent methods (grain registration A, bright trailing edge B) on frames 74-125 | median disagreement 0.46 source px, worst 6.9 px (at the frames where the edge is just entering the picture); reading at rest (f0-48) wanders up to 1.7 px | measured |
| Panel edge within 6 px of his hands, whole slide (f56-112) | **NOT MET as written**: 20 of 57 frames. In f56-87 his hands are not on the trailing edge at all: he pulls the leading edge, then the panel passes behind him with a palm on its face (see amendments, item 2) | measured |
| Same, frames where he grips the trailing edge (f88-125) | 33 of 38 frames within 6 screen px. Frames outside: [(88, None), (89, 24), (92, 48), (93, 54), (97, 62)] (frame, px; None = the hand matte is empty on that frame). On those frames the hand matte is short of the fingers, the panel is where the real edge is | measured |
| Same, authored-curve control | 32 slide frames over 6 px | measured |
| Identity survives overlap | on 52 frames the hand matte overlaps the panel; the fraction of those pixels that are his and not green is 1.00 at worst. This is true by layer order; it shows the order is never swapped, nothing more | measured |
| No part of the original room remains | **NOT MET.** Outside the boy's matte every pixel is a hand-made layer. Inside the traced line some room survives: a sliver of wall beside the trunk and between the legs on several frames, a patch of floor round the shoes in f52-70, blocky matte edges in the close shot | perceptually judged from frames |
| Trim without re-tracking | `streams/push1_trim20.json` is `push1.json` with 20 frame records deleted (f106-125). `render.py` made `records/trim20.mp4` from it: 74 frames became 54; the kept frames are byte-identical PNGs (True); track.py was not run | structurally verified |
| Preview latency, capture hardware | not enacted: there is no tabletop, camera or live puppeteer | unknown |

## S203 Reconfigurable Activity Palace

What was done. `build/palace.py` holds typed records: modules (flat, panel_R, panel_L, track, stop), connections, the activity request (knock AND show of hands), seven written constraints, and a function that names the configuration of any state. `render.py` submits every frame's panel position to the model before drawing it and stops if the model refuses. `records/palace.json` has the full enumeration.

| test | result | evidence |
|---|---|---|
| Every rendered frame is in the permitted set | 334 frames over four renders; configurations seen: right flank open, right flank opening, shut; all permitted: True | structurally verified |
| Forbidden: panel slid before being cut free | rejected: C3: panel_R slid before being cut free | structurally verified |
| Forbidden: cut free without knock and vote | rejected: C4: no knock+vote, the panel may not be cut free | structurally verified |
| Forbidden: past the stop / off the track / left flank before right | rejected: C2: panel_R passed its stop (travel 1.200); rejected: C1: panel_R left its track; rejected: C6: left flank before right | structurally verified |
| Enumeration | 288 combinations of request, cut state, panel positions and flat position; 13 permitted, named: both flanks open, left flank opening, right open, right flank open, right flank opening, shut | structurally verified |

Not done: the knock and the vote are taken as given (cells 1 and 2 had not written `build/timeline.json`). The stop is not an independent fact about the paper wall: it is set to the largest travel the real wall reached, so "cannot pass its stop" is true of this render by construction. The model and the renderer were written by one maker, which is the correlated blind spot the instruction warns of. No archival drawing of the Fun Palace was read.

## S099 Open Work Instrument

What was done. `build/openwork.py` and `records/openwork.json` keep three typed lists apart: author's invariants (wall, green, panel width, track, ring geometry, the one scale constant K = 3.4, the mirror, the cut points), the participant's contribution (the travel of the real wall the boy moves, per frame, including when it starts, when it meets the stop and its rebound), and model invention (empty: no smoothing, no in-betweens). The street sound's level is the travel divided by the stop. One control realisation replaces his travel with an authored smoothstep over the same frames.

| test | result | evidence |
|---|---|---|
| Opening width per frame = travel x one constant | width counted in paper-coloured pixels on rows 100-140 of each wide frame against stream travel: r = 1.00000; fitted constant 3.395 against K = 3.4; worst residual 1.0 px | measured |
| Control differs measurably | RMS difference in opening width 25.8 px, largest 95 px at f97; the measured run has the rebound at the stop (True), the control has none (False) | measured |
| Opening empty | non-paper pixels in the opening, away from the boy: 0.0000 at worst | measured |
| Opening a third of the frame | final width 371 px = 38.6% of frame width, full wall height (wide shot); wider in the close shot | measured |
| Fresh critic says which run looks pushed by the boy | NOT DONE by the maker. The pair is ready and unlabelled: `records/silent_A.mp4`, `records/silent_B.mp4`, key in `records/ab_key.json` | unknown |

Not done: no edition of The Open Work was compared.

## Perceptual bar

Judged from the contact sheet and frames only: a boy in a striped jersey, about 590 px tall, stands against a green wall; a slot of bare paper opens at the left from top to bottom and grows; in the close shot his fist is on the green edge with paper beside it; in the last shot both hands are on the edge and the opening is 39% of the width. Whether a stranger says "a boy slides a piece of the green wall aside" is for the blind reader: unknown.

## What failed or is weak

- The matte. 320x240 source enlarged 3.4 and 5.6 times; grey arms and socks against a grey wall. Edges are soft and in places blocky; room slivers remain; on a few frames the fingers are cut short.
- The first 1.4 s (f56-87): his hand is not at the opening. The opening starts at the far (left) end of the panel while he pulls the near end. This is what the real wall did, but the cause reads less directly than in f88-125.
- The panel slides in front of green wall, so it is seen mostly by its edge, its moving fibre and a thin shadow.
- Length 5.5 s, not 11 s. The plan cut replays the stream instead of continuing it.
- Sound: sync track at 0.8 speed (pitch lowered with it). What the track contains (wall rumble, music, a voice) was not listened to: unknown. The street clip is 3.2 s, repeated with cross-fades.
- The rest position of the panel edge is off-frame in the source and is an extrapolation.
- Rights are the archive's own listing, not checked.
