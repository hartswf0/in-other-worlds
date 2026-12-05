# Cell drawn-trail (card 10, 11-23 s): proof, revision r1

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was watched in real time or heard. The first version is kept as `clip-r0.mp4`; its checks, sheet and proof are in `sources/drawn-trail/r0/`.

## What is on screen (288 frames, 12 s, cuts only, paper upright and still in every shot)
| frames | view | what happens |
|---|---|---|
| 0-37 | close, 3x | the fist comes down the left side laying the black line behind it; it pushes the photograph of the toddler's head and palm on the door (1938) onto the line and squares it up |
| 38-65 | medium, 2x | the arc lengthens along the bottom toward the tilted photograph of the policeman |
| 66-99 | close | the fist carries the policeman with his raised palm (1951) to his place and goes on up the right side |
| 100-131 | medium | the line climbs to the large photograph of the row of crouched men (1947); the fist carries it home |
| 132-187 | close | the line comes out of the men's photograph, the band runs out at frame 156, the fist pulls it straight for 27 frames, the end leaves the fist at frame 182 and the free end swings back and down over about 8 frames |
| 188-220 | medium, 2.6x | the hand comes back, takes the hanging end, lifts it to the ring |
| 221-251 | close | second pull; the end leaves the fist at frame 247 at the same travelled angle (310.8 deg) |
| 252-287 | wide, card framing | hand gone; the ring is open across the W1-W2 side; the free end hangs inward |

Tip travel on screen per shot (measured, framelog.json): 719, 461, 616, 377, 733, 94, 115 px. The line now grows across a still frame in every drawing shot.

The inside of the ring: the band's free end hangs up to 18.8 card px inside the circle (measured, framelog.json), and the three photographs straddle the line as the card's discs do (the men's photograph reaches 24 card px inside, the same as the large disc's radius). No hand, type or other object enters it.

## Repairs asked by the critic, and what was done
| asked | done | result |
|---|---|---|
| ink never beyond the tip in the taut pulls; ahead <= 0.5 px, tip distance <= 6 px on every sample incl. frame 128 | the rendered band end is cut at the tracked tip: ink within 8 card px of the tip and beyond it (along the band's own end, and along the ring in the direction of travel) is not drawn | measured, 75 gripping samples (every 3rd frame, event frames, frame 128): ahead max 0.0 px; ink end to re-detected tip max 3.48 px, median 1.32; frame 128: 3.24 px, ahead 0.0. "Ink" in this test means pixels at least about 45% covered; the anti-aliased fringe below that is not counted |
| silent reader test | NOT RUN. This agent has no means of starting a separate reader, and reading my own clip would not be the test. The reader is run separately by the workflow | owed |
| enact B18's painterly discipline or say plainly what is claimed | stated plainly below: only the shot style contract, the tip tracking and the replacement-frame rule are claimed | |
| make the drawing visible in close | the paper is still in every shot, the hand travels; close is 3x, not 7x locked to the fist | perceptually judged from the contact sheet and full-size frames: the arc lengthens behind the fist in shots 1 to 5 |
| larger, nameable pieces, nearer the card's ratio | three new rectangular cuts at source resolution: the row of crouched men, the policeman with raised palm (cut from 1440x1080), the toddler's head and palm on the door; upright, untinted | widths 90 : 52 : 44 (hand) : 26 card px against the discs' 23.5 : 13.8 : 9.5 : 6.6 (= 90 : 52.9 : 36.4 : 25.3). In the wide shot they are 239, 138 and 69 px wide. Perceptually judged: the policeman and the men can be named in medium and wide; the toddler is nameable in close, a small grey rectangle with a head in wide |
| hand not about 50 px | no drawing happens in the card-framing wide any more; the hand's cut-out is 352 px long in close (fist about 150 px), 234 px in medium, 304 px in the 2.6x shot | measured from the transforms |
| sound peak | mix normalised to -2 dBFS before encoding | measured: wav peak -2.0 dBFS; decoded AAC peak -0.92 dBFS (astats), volumedetect max -0.9 dB |
| one-frame whip | the free tail has a speed limit of 3 card px per frame | measured: largest one-frame move of the free end after either slip is 3.0 card px (was about 14) |

## S118 Associative Trail Engine
- Done: `trail.json` (revision 2) holds typed records: items (W2 ink, W3 child at the door, W4 policeman, W1 row of men, each with clip id, source time, cut rectangle and artifact hash), edges item to item with arc, frame span and how the token was placed, revisions (try 1, try 2), the last edge marked `unresolved` (W1 to W2, 61 of 121 degrees drawn). The shown trail (anticlockwise) and a branch (clockwise) are both stored with all parameters.
- Test: `python3 build/trail.py --replay` rebuilds every frame's stroke geometry from trail.json and compares.
- Result (measured): shown hash c1ae3725077bb5cd equal, branch hash 3634571b6cd79efb equal, edges and revisions equal, replayed end point against the rendered framelog within 0.0005 card px on all 288 frames. A branch exists (`branch_cw_last.png` is its last frame, wide).
- Limits: the replay shares the integrator code in stage.py with the render (structurally verified determinism, not an independent implementation). No source-change test (stale link reconstruction) was run. The viewer of the film cannot follow or branch the trail; it is a record, not an interface. Nothing is claimed about Bush's text.

## S095 Crossing Story Score
- Done: the same four tokens traversed from W2 both ways by one engine with one band (rest length 300 degrees of the ring, authored) and one slip rule.
- Result (measured, from trail.json):
  - anticlockwise (shown): W2, W3 child, W4 policeman, W1 men. All three placed while drawing. Band at rest ends at ring angle 110, 60 degrees short of W2, on the 121 degree side. Free tail 61 degrees, hanging from W1. Both tries stop at 310.8 degrees travelled.
  - clockwise (stored, not shown): W2, W1 men, W4 policeman, W3 child. The band at rest ends 9 degrees short of the child's place; the child's photograph is only placed while the band is stretched, and the band springs back off it. Free tail 90 degrees, hanging from W4. Both tries stop at 327.2 degrees travelled.
- Not done: no independent reader tested whether the two orders read as two different accounts. The clockwise order is one still, not a shot. Nothing is claimed about Calvino or authorial intent.

## B18 Cartoon Saloon: what is and is not claimed
Not claimed: the painterly puppet discipline. There are no hand-painted textures, expression or turn sheets, or deformable rig, and no independent style critic has seen it. Claimed, and only this: a written shot style contract (`build/style_contract.json`) that is checked numerically, and a puppet made of replacement frames whose photographic identity is never blended away.
- Line weight (measured, coverage integrated across the line at points along the stroke, 84 frames, min/median/max per frame): 1.988 to 2.165 card px over all shot scales, spread 8.7 percent. Within 10 percent. (r0 measured with a distance transform, which is biased at 5 px widths; r1 also renders the ink with exact coverage.)
- Ink colour in the core of the line (measured): (30,30,24) in every sample.
- Ink end to the marker tip re-detected from the composited hand matte (measured, 75 samples): max 3.48 px, median 1.32 px. Bar 6 px: met.
- Never ahead (measured, 75 samples, both pulls included): 0.0 px. Bar: met, with the 45% coverage definition above.
- Hand: every output frame shows exactly one source frame of the hand under scale, rotation and translation (structurally verified from render.py; no cross-fade exists in the code).
- 288 of 288 frames distinct (measured).
- Silent reader test: NOT RUN (see above). My own judgment from frames (perceptually judged, not a substitute): a fist travels with the growing end of a black line; the line stops short of its start and its end hangs loose.

## What could go otherwise, and is seen to
Whether the line closes. The stop is not drawn in: the band has a fixed rest length, the fist loses the end when the mean strain of the free tail passes 0.115, and that happens at the same travelled angle on both tries. Authored constants: rest length 300 degrees, slip strain, pull rate, gravity, stiffness, speed limit. The other traversal is computed by the same rules and ends differently.

## Departures and weaknesses
1. The plan's reading of clip a1ae303e is wrong: the men are firing pistols in a row, there is no hose. The r1 cut is larger so that the men can be named, and the nearest pistol hand and the smoke are now inside it (visible in close, frames 132-187). See amendments.md.
2. The reach does not end "as in the footage". The footage arm only draws a short arrow. The stop comes from the band running out and slipping from the fist.
3. The arm always reaches in from outside the ring, so over the whole stroke it swings through about 300 degrees round the paper, which no single seated arm does. Within a shot it turns by up to about 70 degrees (perceptually judged: reads as a hand going round, but it is a puppet's logic).
4. The marker is a few dark pixels at the top of the fist in 320x240 video. It reads as a fist dragging a line, not as a pen (perceptually judged).
5. The men's and the toddler's photographs are 320x240 sources enlarged about 3x in close and are soft. The policeman is sharp.
6. The hand hides each photograph while carrying it (the piece is under the fist for about 12 frames); the toddler is mostly covered in the first shot until the hand moves on.
7. After a slip the hand leaves the close frame in 4 frames. The pulls are slow (about 4 px per frame on screen) and the two close pull shots look alike.
8. The last shot is 36 frames of a nearly settled ring; the tail still moves a little (all frames distinct) but it is close to a hold.
9. Sound was never heard. The marker clip's track very likely carries a voice; it is used once, unrepeated, and the 0.9 s of the 1947 track may contain shots. Levels per quarter second -34.1 dBFS at lowest, no digital silence (measured).
10. Cell C's stage did not exist when this cell was first built, so the band and cut-outs here are this cell's own (rest length 300 degrees; marker W2, child W3, policeman W4, men W1). The editor has to reconcile them with held-ring.
