# Cell D, the haul (35 to 49 s): proof (repair r1)

The first version is kept as `clip-r0.mp4`. What r1 changed is listed at the end under "Repair r1".

Numbers are in `proof.json` (from `build/proof.py`), `run_log.json`, `lab.json`, `render_log.json`. Nobody watched this in real time or with sound; frames were looked at as stills and contact sheets. Labels: measured / structurally verified / perceptually judged / unknown.

## Scene bar

| claim | result | label |
|---|---|---|
| taut step deflects at most one third of cell C's slack step, same load (full foot load, ball of foot at x 171) | 1.92 px taut in this cell's film run. Cell C's measured slack step: 14.73 px (`cells/step/proof.json`, bench record H3 band, tension 0; cell C's own taut figure is 1.66). Ratio against cell C: 0.13. This cell's own control run on its copied band: 15.93 px, ratio 0.12. Both under one third. The copy is cell C's r0 band (load spread over 4 px each side); cell C's r1 band spreads over 9 px and has a rigid sole, so the two are not the same program | measured |
| tension and line change continuously | largest tension change 0.098 per frame; largest line movement 3.28 world px per frame; 336 distinct frames | measured |
| waist gap never under 3 world px | minimum 7.13 | measured |
| neck interior empty in every frame | cut-out alpha inside the interior: 0 in all 336 frames (shoe pixels under the line are trimmed, at most 10.4 px of alpha in a frame). Non-paper pixels in the inset mask: at most 529 px, 0.41 percent of a frame's mask. r0 blamed fast line motion; that was wrong. They are constant in still frames (mean 145 px over the 74 frames with line speed under 0.05) and almost absent in fast ones (mean 0.7 px over 66 frames). Located by re-rendering 11 frames: in shot D1 about 491 of about 517 px are one antialiased column on the straight chord edge of the green disc at screen x 96.8, which the mask does not exclude; the other 24 to 28 px, and the few in shots B and C, lie where the antialiased edge of the drawn stroke meets the 1.8 px inset. None is cut-out alpha | measured |
| span ends on CARD | RMS to stage.TOP/BOT 0.024 world px at the last frame | measured |
| shoe at least 320 px in the second step | 323.7 px (shot C, zoom 6.8) | measured |
| sound continuous | lowest half-second RMS 0.048; peak 0.55 | measured |

## B9 ARAP (run, one bar missed)

- **Done.** Each of 48 hand cut-outs gets a 12 px grid mesh (274 to 392 triangles). Handles: pencil tip (pinned to the span end), shaft, knuckle, two wrist points. Local rotation per triangle, global least-squares solve, 14 iterations (`lib.Arap`; the local/global iteration, not Igarashi's two-step closed form). Triangles on the pencil and nail get 30 times the stiffness. The lean of the wrist handles is the pull; the band's tension is set from it frame by frame.
- **No inverted triangles:** 0 in 336 frames. PASS (measured).
- **Protected features:** largest area change 2.4 percent (frame 311), against the bar of 10. Frames 311, 312, 313, which failed in r0 at 11.3, 11.8 and 11.3 percent: now 2.4, 2.0, 2.1 percent, hand on screen (21,800 to 24,800 px). The stiffness of the pencil and nail triangles was raised from 30 to 400 times; the wrist lean was not capped. Cost: the largest soft-handle error is 1.49 source px (0.3 world px: about 3.3 screen px in shot E, 4.7 in shot A), at the knuckle and wrist handles, which the stiff pencil now resists; the pencil tip is still placed exactly on its target, because the mesh is translated by the mapped tip. PASS (measured).
- **Silhouettes, frame to frame** (IoU of the rendered hand alpha between consecutive frames of one shot, 186 pairs; `proof.json` B9_silhouette):
  - Shot D1, frames 140 to 169 (r0: IoU 0.39 to 0.57, hand pixels jumping between about 2,500 and 4,450): one source frame (110) is now held. Hand pixels 2,603 in every frame, IoU 1.0 in all 29 pairs. The r0 text blamed pose changes; that was wrong. The cause was the matte round the pencil tip, which differs from one source frame to the next and is all that shows of the hand at that size (measured: same pose, same lean, different pixel count per source frame).
  - Steady pairs, pose changes left out: 144 pairs, minimum 0.73, median 0.92, none under 0.7.
  - Pose-change frames, listed apart: frames 1 to 16 (the approach, the clip's lift played backward; minimum 0.69 at frame 16, where the source steps two frames, 120 to 118, into the drawing pose); frame 54; frames 311 to 335 (the letting go, the clip's own lift; 0.59 at frame 311 where the source jumps from 104 to 119, 0.66 at 315, 0.60 at 316). Every pair under 0.7 in the clip is one of these four: 16, 311, 315, 316. That these are pose changes and not matte faults is judged from the frames, not measured; the jump at 311 is a cut inside the hand's footage from the held drawing pose to the first lift frame (perceptually judged).
  - Overall: minimum 0.59, median 0.91.
- **Not done.** No comparison against weighted skinning. No independent critic inside this cell. The nail regions were set by offset from the tracked tip, not checked frame by frame.

## B35 MLS (run)

- **Done.** One trouser print (clip frame 131, hand-set polygon) on an 8 px mesh. Six handles: two on the hem follow the shoe at half its pitch; four follow a two-bone IK shin, with the middle pair lagging the ankle's speed. Trajectories smoothed (Gaussian, sigma 1.3 frames).
- **Landmark error:** largest 1.46 screen px through the rendered mesh, 0 frames over 1.5. PASS, narrowly (measured).
- **Jitter:** largest second difference 5.27 world px raw, 2.21 smoothed (right leg); 5.19 and 1.61 (left). Bounded; the remainder is at foot contacts (measured).
- **Families on the same points:** mean edge-length change affine 3.0, similarity 2.8, rigid 2.5 percent; mean area change affine 4.2, similarity 4.9, rigid 4.3 percent. Rigid is used because cloth should keep its length, and it has the smallest mean edge-length change. It is not best on area (affine is), and its worst single triangle changes area by 55 percent beside a handle (measured). The reason string in `proof.json` now says the same; in r0 it claimed rigid was best on area, against its own numbers.
- **Not done.** The print is one frame, so the cloth has no folds of its own. In r1 its top is a torn edge (handmade tear in the alpha, fixed in the print), so the leg no longer ends in a straight cut. It is still a short grey print about one shoe-length tall with a cuff line; in the stills it reads as a torn photograph of a trouser leg, not as a whole leg (perceptually judged). The source frame holds no more trouser than this: the leg leaves the film frame at its top row.

## S234 Operative Description Lab (run; the owed claim is false as written and is restated)

One description, "draw the span taut until it holds". `lab.json` holds typed records per path. "Reaches the outline" is taken as RMS under 1 world px to stage.TOP/BOT (half the drawn line's width).

| path | conditioning | RMS to CARD | reaches |
|---|---|---|---|
| (a) band simulation | tension 0 to 1 | 0.11 | yes |
| (b) ARAP paper strip | handles at ends and waist | 17.99, 9 inverted triangles | no |
| (b) | plus quarters | 14.69 | no |
| (b) | plus quarters and eighths | 10.16, 80 inverted | no |
| (b) | every outline node a handle | 0.0004, 160 inverted | only by being handed the answer, and the paper folds |
| (c) MLS affine / similarity / rigid | ends and waist | 6.38 / 8.11 / 8.86 | no |
| (c) | plus quarters and eighths | 0.90 / 1.38 / 1.53 | affine yes; similarity and rigid no |

- **Result on the owed claim.** "Each path reaches the CARD outline" is FALSE. The simulation does. The ARAP strip does not, with any handle set short of the whole outline. MLS does only as the affine map with ten control points per line pair. This is the result, not a defect to hide (measured).
- **The load, now an input to all three (r1).** r0 reported "line change under the foot: 0" for (b) and (c). That was true by construction (the load was not among their arguments) and is withdrawn. Paths (b) and (c) take positions, not forces. So the load was converted to a displacement of a handle at the outline node under the foot, d = F / k. k is not a quantity either path has; two values of d were borrowed from the band (1.87 px, its taut answer; 15.94 px, its slack answer). Each was applied to the hauled span and to the slack span, on the handle set with eighths:

| path | d handed in | returned at the foot, hauled span | returned, slack span | hauled / slack | other effects, hauled |
|---|---|---|---|---|---|
| (a) band, same force | none: force 120 | 1.87 | 15.94 | 0.12 | 44 of 48 top nodes move; bottom line moves 0.14 |
| (b) ARAP strip | 1.87 | 1.87 | 1.87 | 1.00 | top line moves up to 6.3 px elsewhere (the strip re-settles); 20 nodes |
| (b) | 15.94 | 15.94 | 15.93 | 1.00 | 23 nodes; bottom 0.42 |
| (c) affine | 1.87 / 15.94 | 1.87 / 15.94 | same | 1.00 | 9 / 21 nodes; bottom 0.02 / 0.03 |
| (c) similarity | 1.87 / 15.94 | 1.87 / 15.94 | same | 1.00 | 13 / 22 nodes; bottom 0.08 / 0.13 |
| (c) rigid | 1.87 / 15.94 | 1.87 / 15.94 | same | 1.00 | 11 / 21 nodes; bottom 0.12 / 0.17 |

- So with the foot as an input, (b) and (c) do change their line. They return the displacement they were handed, and return the same one whether the span has been hauled or not. The band returns 0.12 of its slack deflection once hauled. **Restated claim: only path (a) admits the load as a load.** In (b) and (c) "until it holds" has no referent: nothing in them can hold or fail to (measured; the restatement is structurally verified from the paths' arguments).
- What each lets you do next: (a) change the pull and the same foot sinks further or less; (b) move a handle and the paper follows, and re-settles elsewhere; (c) move a point and the line follows locally.
- The on-screen span is path (a) in every frame (structurally verified: `render.py` draws `run.json` lines only).

## S240 Plan Action Difference Engine (run)

- `plan_steps.json` (three steps, written before any haul simulation existed) and `run_log.json` (records emitted by controller branches and detectors in `sim.py`) are separate files.
- Logged sequence: step, sink, recoil (slack control run), then haul, neck, step, hold, step, ease, dip, haul, step, step, arrive, let go.
- Seven records are outside the plan, each classed as adaptation with its cause: sink and recoil (the span was slack), haul (the failed step), neck (the haul), ease (the hand tiring), dip (the pull easing), second haul (the dip).
- Rigid branch, same band: on the slack span the plan executed as written puts full weight on and goes down 15.9 px. In the crossing with no second haul the rigid walker still arrives; the span is left at RMS 13.3 from the card. So in this band the dip is not a fall: nothing in the model drops a walker. (measured)

## What failed or was changed

- **The dip.** The bar says tension falls to about 0.5. In this band the top line at tension 0.5 sits higher than at 1, and the loaded foot rises 2.3 px. He only goes down below about 0.05. The film eases to 0.02: he rises 3.9 px for a few frames as the tension passes 0.5, then drops to 8.4 px below where he held; the waist gap opens from 8.0 to 37.9 px; then the haul brings it back. Filed in `amendments.md`.
- **The hand's move.** The Caught Mapping hand does not move right; it draws, then lifts. The haul is an ARAP lean with the tip pinned. The clip's real lift is used for the letting go.
- **Left shoe.** Both legs wear the right-shoe cut-out; the left cut-outs are broken.
- **Cell C.** It had no scene when this was built. "Same source frames" means clip frames from 85, as in cell A's reach. To be reconciled.
- **Cutting.** One 8-frame fragment (frames 211 to 219) between the hand shot and the waist shot. The first hand shot is 1.5 s and the lines-rising shot 1.4 s.
- **Print edges.** r0 showed the hand's and the cloth's straight top edges. r1 tears both (see below). The hand's right side still ends at the film frame's right edge, which is also the source frame's edge; in shots A and D3 a short vertical run of it shows at the right border of the screen.
- **Steepness.** The card's top line falls 17 px to the waist, so the shoes pitch about 35 degrees.

## Repair r1 (after the critic's failed review of r0)

| asked | done | result | label |
|---|---|---|---|
| protected area under 10 percent in frames 311 to 313 | stiffness of pencil and nail triangles 30 to 400 | 2.4, 2.0, 2.1 percent; largest in the clip 2.4 | measured |
| stop the D1 corner flicker, frames 141 to 163 | hand source frame 110 held through shot D1 | 2,603 px in every frame, IoU 1.0; other low pairs listed by frame number | measured |
| trouser top and hand top | a torn edge in the alpha of both prints, fixed in source coordinates; meshes still built from the untorn mattes | no straight cut at the top of either print in the 30 frames looked at | perceptually judged |
| S234 | foot converted to a handle displacement and measured on (b) and (c); owed claim restated; ARAP failure recorded as the result | table above | measured |
| neck attribution | pixels located by re-render | mostly the green disc's chord edge in shot D1, otherwise stroke edge at the inset; not line motion. The critic's "stroke-edge overlap" covers about 5 percent of the D1 pixels | measured |
| B35 reason string | corrected in `proof.py` | agrees with this file | structurally verified |
| cell C's slack step | read from `cells/step/proof.json` in `proof.py` | 14.73 px beside the own control run 15.93 | measured |

Not changed in r1: the simulation (`run.json` is byte-identical to r0, so the step, the dip from frames 172 to 207, the gap minimum 7.13 and the final RMS 0.024 are the same run), the cutting, the sound mix, the shoes. Not done in r1: this cell still runs on its copy of cell C's r0 band and was not ported to cell C's r1 rigid-sole band; the left leg still wears the right shoe; the tear is a regular enough zigzag that at 6.8 times it can read as pinking shears (perceptually judged).
