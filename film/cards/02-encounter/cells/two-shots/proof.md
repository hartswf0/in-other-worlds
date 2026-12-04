# Proof — cell 1 "two-shots" (0:00–0:11), card 02 The Encounter — repair r1

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing here was played back in real time with sound. Numbers are in `proof.json`; rerun with `python3 build/cut.py && python3 build.py`. The first version is kept as `clip-r0.mp4`.

## What the repair changed (against the critic's list)
| failure | what was done | result |
|---|---|---|
| mower missing / flickering | The mower is cut on its own (`build/cut.py boy_split`): hands point → handle angle by a ray search on the difference to the lawn plate → a 3 px line from the hands as sure-foreground scribble → a second `cv2.grabCut` inside an ellipse at the far end of the line for the reel. A pose whose reel is under 1,500 or over 3,600 source px, or whose handle is not found, does not print its own mower: it prints the mower of the nearest accepted frame, moved to its hands. | 39 mower poses used; area 2,597–4,288 px (median 3,590); 0 poses under 1,500; 37 from their own frame, 2 tracked (f108 from f106, f168 from f166) — measured. Handle and reel present in every tile of `layers/edge_sheet_2x_boy_*.jpg` — perceptually judged. |
| lawn shadow cut with the feet | Below the knee line a dark pixel is kept only if a light pixel of the cut lies within 6 px above it. | 22,792 source px of shadow / island removed over the 41 boy poses used (yellow in my check sheets, red in `layers/failure-masks/`) — measured; no dark blob under the feet on the edge sheets — perceptually judged. |
| boy's edge 35.5 from interior, dark rim | 1 px erosion before matting; edge foreground clamped to ±6 of the nearest interior value. | opaque-edge deviation: boy 16.0, man 16.7, mower 7.2 (limit 25) — measured. No dark rim seen on green — perceptually judged. |
| edge sheet showed one pose | `layers/edge_sheet_2x_man_1..3.jpg` (53 mattes on ochre) and `edge_sheet_2x_boy_1..4.jpg` (41 boy + mower poses on green), at 2× the wide-shot playback size; `edge_sheet_2x.jpg` keeps one of each on ochre, green and paper. | every matte used is on a sheet — structurally verified. I looked at boy sheet 2 and the composite check sheets of all 44 cut poses, not at every man tile again (the man's mattes are unchanged from r0). |
| feet slide; discs not tied to steps | No stage travel is added anywhere. Close shots: the cut-out sits at its source position (scaled, the boy mirrored). Wide: each figure is at its scaled source x and its disc keeps a fixed offset from his body x, so a disc moves on exactly the pose frames on which its inhabitant's body advances, and by that amount. | 0 disc moves without a logged step; ochre moves on 36 frames, green on 39 — measured from `trace.json`. Feet planted as in the source — structurally verified (same transform for every pose), not separately measured. |
| look-up not legible | B2 is now 5 push poses, a stop, the head hinged back 20° then 40° (handmade), held 8 frames to the cut. | the head is seen tipped back in frames 158–167 — perceptually judged; I read it as a lifted head, not securely as "looking at something". The plan's word "looks up" is only partly met. |
| peak +1.05 dBFS | mix peak held at −3 dBFS before encoding; the decoded AAC is measured and the gain lowered until it is at or below −1. | decoded peak −3.0 dBFS — measured. |

**Not repaired.** (1) 143 of 263 frame transitions are still identical frames: figures are on twos because the frozen aesthetic says 12 poses/s on 24 fps, plus the B2 hold and the 15-frame impact hold. (2) The critic asked for disc advances on *footfalls*. Footfalls are detected (leading foot stops after a forward swing: man at wide poses 9, 12, 24, 32; boy at 4 and 26) and carry the step sounds, but the discs move with the body on every advancing pose, not only on footfalls: the boy takes two footfalls in 41 poses, and two jumps of about 100 px would throw the mower out of its own disc. This follows the contract's agency rule ("pose advances a push or a step"), not the critic's wording. (3) The B31 literal band test still fails (below).

## B29 GrabCut — Cutout Extraction
**Done.** `build/cut.py`: every source frame used is cut with `cv2.grabCut` (mask-initialised: zone box, sure-foreground and sure-background scribbles from thresholds and a clean plate; 3-channel image [frame, plate, difference]). Man with camera and tripod: one layer (unchanged from r0). Boy and mower: two layers, the mower with its own seeds and its own graph cut. Failure masks (green = kept, blue = mower, red = removed shadow or island, dim red = rejected candidates) in `layers/failure-masks/` with `stats.json`. No SAM model is installed: B30 is not enacted; the two tracked mower poses are a translation from a neighbour frame, not a tracker.
**Test and result.**
- Distinct mattes used: man 53, boy 41, mower 39 (need ≥ 24) — measured, pass.
- Mower in every boy pose used: 0 missing, 0 under 1,500 px — measured, pass.
- Background islands: none away from the body (removed and logged). Detached pieces within 4 px of the body: man up to 15, at most 19 px in total (tripod fittings); boy up to 3, at most 21 px; mower 0 — measured.
- Tripod legs, hands, mower handle and reel retained at playback size — perceptually judged on the edge sheets and `sheet.jpg`: yes in the tiles I looked at.
**Failed / not done.** The reel is a dark object on a dark lawn: its outline is a blob with the wheel and bar readable inside, and its lower edge includes some of the mower's own shadow on the grass. The handle is the fitted 3 px line, so its edge is geometric, with source greys inside it (they vary along it). Boy poses f114 and f152 lost the head and are rejected (not printed). A few heads (f132–136, f144) have a small notch at the face where it met the white wall. Boy frames f57–99 are rejected (white shirt on white wall). Five man frames (60, 140, 150, 152, 154) are still separated from the ridge shadow by a geometric rule. No independent extraction critic inside the cell.

## B31 Alpha Matting
**Done.** Trimap (eroded mask = sure fg, dilated = unknown band), alpha in the band by difference matting against the clean plate, foreground decontaminated and clamped to the adjacent interior, stored straight (L+A), premultiplied on load, scaled with its matte, composited premultiplied. Fractional-alpha share of matte pixels: man 26.5 %, boy 12.8 %, mower 15.1 % — measured. No closed-form or learned solver is installed.
**Test and result** (117 rows: sampled layers × ochre, green, paper, at close-shot scale):
- Premultiplication: C_A − C_B = (1−a)(A−B) to 2.3e-5; premultiplied over equals straight over to 0.0 — measured, pass.
- Opaque-edge foreground against adjacent interior: at most 16.7/255 (limit 25) — measured, pass. (r0: boy 35.5.)
- Mean deviation of the band from the alpha-mix of adjacent interior and backing: at most 12.6/255 — measured.
- Halo pixels in the band: man at most 1.5 %, boy 4.7 %, **mower 8.9 %** (worst row: mower f108 on ochre) — measured.
- **The bar's literal wording** (mean colour of the outer 2 px band within 25 of the interior mean or of the backing) holds for 30 of 117 rows and **fails for 87**. A half-transparent band lies between the two values by construction. I have not met the literal test; the restatement is proposed in `amendments.md` and the bar stays as written until the director rules.
- No halo of sky or lawn at playback size — perceptually judged on the edge sheets: none seen on the man on ochre or on the boy on green.
**Not done.** Hair is not resolved in a 640×480 source; no strands are reconstructed. No independent edge critic.

## S127 Found Footage Relation Engine
**Done.** `register.json`: 3 clip rows (id, archive page, permitted interval, rights), 5 shot rows (motif, film frames, source frames and film interval, mirrored flag, cut type, sound cues), 5 sound rows (FORAGED or HANDMADE), 5 revision rows (rev 5 is this repair), 20 cue rows.
**Test and result.** All 264 frames, 5 shots and 20 cues resolve to a row with clip id, source interval inside the permitted interval and archive page: 0 unresolved — structurally verified.
**Not done.** Rights are as listed by the archive, not cleared. One alternative edit only (the control order). The green bed is *A Place to Live* (1948) music, not the boy's own track (narration).

## S123 Interval Montage Lab
**Done.** Each cut is a typed record (shots, outgoing length, declared relation, measured vectors) in `proof.json`. The same shots are rendered in the control order A1 A2 B1 B2 W (`sources/two-shots/control_A1A2B1B2.mp4`); `strip_alternating.jpg` and `strip_control.jpg` show six frames around each cut.
**Test and result.** Mean Farnebäck x-flow per pose: A1 +5.7, A2 +1.5 (man positive); B1 −5.7, B2 −1.5 (boy negative) — measured, pass. Direction reverses at 3 of 3 close-shot cuts in the alternating order and at 1 of 3 in the control — measured. Encoded frames either side of each cut differ from their rendered frame by at most 1.3/255 (hard cuts) — measured. What the difference between the orders means is left to the strips.
**Not done.** The 1922/1984 textual inquiry. B2's vector is weak: four push pairs pull it negative and the two head-hinge pairs pull it positive (with three push poses it measured +1.5 and failed; five were needed).

## Stage contract (measured)
Figure heights: A1 622–669 px, A2 556–632, B1 512–537, B2 523–531 (bar 480); wide 345 (man) and 354 (boy with mower) at impact (bar 320). Luminance contrast 122 (man on ochre), 106 (boy and mower on green) (bar 60). Overlap area 0 px in every frame; 0 figure pixels inside O∩G. Final centres (262.6, 410.3) and (691.6, 406.3), distance 429.0; impact at film frame 248, held 15 frames. Sound: lowest 0.5 s window −33.5 dBFS; decoded peak −3.0 dBFS; in each close shot the other world's stem is digital silence; both stems sound together only in the wide shot. 960×960, 24 fps, H.264 + AAC, 11.000 s, 1.29 MB.

## What is handmade and not from the footage
The discs and paper. The boy's stop (a held pose) and his head hinge. The level foot line in the wide shot (the source ground slopes). The wide-shot start positions: the discs start at x = 155.7 and 931.8, not at the contract's apart positions (−40, 1000), because their travel is now the figures' own measured travel (107 px and 240 px) — proposed in `amendments.md`. Footfall thumps, mower rattle and impact are synthesized in `build.py`. The ochre bed (the man's own quiet track) is levelled with a 0.25 s RMS follower.

## Housekeeping
`layers/STALE.txt` lists 90 PNGs (0.7 MB) from earlier cuts that nothing references; I could not delete them in this session. `layers/` is 5.6 MB with them.
