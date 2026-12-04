# Cell lift (frames 0-263): proof, revision r1

Labels: **measured** / **structurally verified** / **perceptually judged (from frames)** / **unknown**. Nobody played this clip in real time with sound. Numbers: `build/proof_numbers.json`, `build/measured.json`, `build/timeline.json`, `build/sound.json`. Rerun: `build/run.sh`. The failed first version is `clip-r0.mp4`.

## What changed in r1
| critic's failure | what was done | result |
|---|---|---|
| Shot 4 cut in cold, no cause, no anchor | Shot 4 (168-263) is now one framing (72 source px wide): the cup stands on its place (168-173), the hand takes it and lifts it out (174-203, source poses 246-260 on threes), the forearm leaves (204-215), the ring is alone for 48 frames (216-263). The near and far arcs of the wheel line are in frame throughout. | structurally verified from `timeline.json`; perceptually judged from `shot4-strip.jpg` |
| Ring 1 was a staircase capsule | Ring 1 is an ellipse fitted to the measured lower foot edge: a 8.49, b 2.78 source px, 137 arc points, largest residual 0.16 (normalised). Far half inferred. | measured |
| Nothing could go otherwise | See "Could go otherwise" below. Partly met. | perceptually judged |
| Transients of unknown cause, speech-like bed | Both r0 sources dropped; one new source with its cause on picture. See Sound. | measured + perceptually judged |
| Bent head a backdrop slab | Convex hull removed; hair clipped to a scissor ellipse. The head is now a rounded dark shape with the headband across it. | perceptually judged |
| Static close half of shot 2 | Cut from 36 to 24 frames, and its 12 poses (source 86-108) are the stretch with the most measured change inside the close window. | measured |
| Proof inaccuracies | No slide exists in r1. Edges and lines are anti-aliased (about one screen px). R3 is tagged inferred and constructed. `parents` is computed from the relations. | structurally verified |

## B29 GrabCut (backbone)
`02_segment.py` runs `cv2.grabCut` (mask-initialised) per even source frame for the woman and, in resting frames 44-246, for the cup; `03_measure_contours.py` runs it once for the wheel head on the bare-wheel median plate. No SAM model is installed; none is claimed. The cup foot is a half-level threshold matte on the median resting plate (foot grey 143.8, wheel grey 93.0), not GrabCut, because it is 17 x 6 px. Kept failures: bent-head hair cannot be told from the backdrop on its right and top, so that edge is a handmade ellipse (inference). In poses 248-262 the hand is motion-blurred in the print; its matte is a soft-edged grey mass in which fingers are not readable (perceptually judged).

## B52 Gilliam Ephemera: craft-to-digital lexicon actually used
| craft action | digital operator here | screen frames | observable as |
|---|---|---|---|
| substitute | each pose is a different cut-out from a different source frame | on twos: 4-31 and 40-73 (shot 1), 80-103 and 104-139 (shot 2), 140-167 (shot 3); on threes: 174-215 (shot 4) | figure changes every second or third frame |
| hold | same cut-out re-exposed | 0-3 (pose 14); 32-39 (pose 44: the cup stands, her hand has let go); 72-79 (pose 78: bent to the cup); 168-173 (pose 244: cup standing, close); 192-200 (pose 258: forearm over the place); 216-263 (sheet, wheel line and ring only) | identical consecutive frames |
| pin | registration peg only: every cut-out is laid at its raw source coordinates against lines fixed on the sheet | all | cut-out weaves about 1 source px against the fixed line |
| mask / under-lay | ring 1 is withheld wherever a cut-out covers it (alpha >= 0.5), so it comes out from under the hand | 183-203; visible fraction 0.18, 0.62, 0.67, 0.38 (hold), 0.82, then 1.0 from 204 | ring grows, is half covered again, then whole |
| scissor cut | hair edge of bent poses clipped to an ellipse | 54-79, 104-167 | rounded head edge |

Test: listed frames checked against `timeline.json` (structurally verified); visible in `sheet.jpg`, `cause-strip.jpg`, `shot4-strip.jpg` (perceptually judged). Distinct poses per shot: 33, 30, 14, 14 (90 pose/shot pairs); no loop.
**Not done:** no slide in r1 (the r0 slide was staging and is removed). The shoulder is not pinned with separate arm layers: head, arms and blouse are one cut-out per pose. The cup is its own layer only at rest. No paper test was filmed and no Gilliam source was consulted in this session: the lexicon is inference from general knowledge of the method.

## S126 Film Substrate as Content
| cut-out | feature | type | source frames | value | kept? |
|---|---|---|---|---|---|
| woman | exposure fade-up at the head of the shot | historical or transfer: unknown | 14, 30, 44, 78, 150, 220, 244, 268 | backdrop grey 43.5, 48.9, 53.2, 60.5, 81.8, 83.2, 79.7, 72.8 | yes, greys not normalised |
| woman, cup | vignette | historical, optical | 14, 44, 150, 244, 268 | corner greys in `measured.json` | inside mattes only |
| woman, cup | gate weave | mechanical or transfer: unknown | 18-254 | std 0.39 / 0.48 px; range -0.91..0.50, -1.73..0.17 | yes, not stabilised |
| woman | single-frame specks inside the matte | unknown: dirt cannot be told from motion edges | in `proof_numbers.json` | 92 | untouched |
| cup | single-frame specks | as above | none | 0 | n/a |
| woman (hand) | motion blur of the lift | historical, exposure time | 246-262 | not quantified | yes, not sharpened |
| all | frame doubling | transfer | 0-489 | 229 of 489 successive differences are real | even frames only |
| all | 320x240 softness | transfer | all | unknown share | Lanczos, no sharpening |

Introduced-defect diff: in all 264 frames every pixel outside the cut-out mattes and line masks equals (249,241,230) before encoding: **0** non-paper pixels (measured; not re-measured after H.264). Nothing is synthesised (structurally verified from the scripts).
**Not done:** no second print compared; edge lettering and sprocket holes are not in the transfer.

## S184 Stratigraphic State Graph
`state/strata.json`: C0 sheet, C1 wheel contour, C2 cup 1 at rest, C3 ring 1. Five relations: R1, R2 **observed** (line over paper; cup over paper); R3 **inferred, constructed** (ring 1 derived from cup 1: the maker drew it; the 1926 print does not show this line); R4, R5 **inferred**. `parents` is computed from the `derived_from` relations: ring 1 has cup 1 as its only parent. Validator: no cycle, all tagged, parent check: **0 errors**; control with an injected back-edge is rejected with `cycle` (structurally verified). Two linearisations kept.
**Not done:** one maker wrote the relations and the validator.

## Shots (perceptually judged from frames)
1. 0-79 medium: she brings the cup in, stands it inside the wheel line, lets go, bends. Profile face and hands readable in upright poses.
2. 80-103 close (foot 17 of 51 source px, one third of the frame): cup and brush hand. 104-139 wider: cup, brush, bent head.
3. 140-167 medium: she straightens; her hand comes toward the cup. Cut on the action.
4. 168-263 close: described above.

## Could go otherwise
On screen: the forearm goes back over the place after the cup is up (hold 192-200, ring 38 % visible), and only when it clears (204) is the ring whole. In shot 1 the same arm crosses the same place before the cup has stood there (frames 0-20) and leaves bare paper. So the sheet is seen uncovered twice, once without a mark and once with one. **Honest limit:** part of the ring already shows at 183-191, so the outcome is not withheld until the arm clears, and nothing in this cell fails or is contested. The plan puts the film's contingency in cell 2 (`plan.json`, "otherwise"); this cell should be judged with cell 2. Filed in `amendment.md`.

## Perceptual test on shot 4 alone
**Not run by a fresh reader.** The maker has no way to call one, and the maker is not fresh. `shot4-strip.jpg` (16 textless frames, 168-263) is ready for the reader role. Maker's own reading, which does not count as the test: a cup stands on a line-ringed surface, a grey hand-shaped mass wraps it and carries it up and out, and a small black ellipse is left where its foot was. Weak points a reader may hit: the hand is a blurred mass; the ring is 226 px wide in a 960 frame.

## Sound (spectrogram and picture inspected; not listened to)
r0's bed (Command Performance 0-11 s) shows harmonic stacks from 1.6 s on: it is narration. r0's transient source (Hotel and Restaurant Workers) shows a static empty table: nothing on picture causes its onsets. Both dropped.
r1 uses one source: All My Babies (1953), clip 0-9.8 s, an overhead shot of a hand setting a small jar into a cloth-lined tray. Its spectrogram has broadband room noise with a mains-like line and short broadband impulses, and no harmonic stacks before 10.6 s (perceptually judged from the spectrogram). Bed: clip 1.55-9.75 s then 1.95-4.90 s, 60 ms crossfade, +22 dB, -29.7 dBFS RMS. Transients: onsets at clip 1.145 s (set-down, screen 1.000 s) and 0.385 s (lift, screen 7.625 s); in the frames within 0.2 s of each the hand is on the jar at the tray edge (perceptually judged). The exact contact frame is **unknown**. Longest run below -60 dBFS: 0.0 s; clipped samples 0 (measured).
**Weak:** a 1953 room under a 1926 bench; the bed repeats 2.9 s of itself at 8.1 s; a jar on cloth and wood is not a cup on a wheel.
