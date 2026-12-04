# Cell lift (frames 0-263): proof

Labels: **measured** / **structurally verified** / **perceptually judged (from frames)** / **unknown**. Nobody played this clip in real time with sound. Numbers: `build/proof_numbers.json`, `build/measured.json`, `build/timeline.json`, `build/sound.json`. Rerun: `build/run.sh`.

## B29 GrabCut (backbone)
`02_segment.py` runs `cv2.grabCut` (mask-initialised) on each of 165 even source frames for the woman and, in resting frames 44-244, for the cup; `03_measure_contours.py` runs it once for the wheel head on the bare-wheel median plate. No SAM model is installed; none is claimed. The cup **foot** is not a GrabCut matte: it is a half-level threshold matte on the median resting plate (foot grey 143.8 against wheel grey 93.0, threshold 118.4), because the foot is 17 x 6 px. Failures kept: the bent head (source 58-246) is dark hair on a dark backdrop; its matte is the convex hull of the dark region with clipped zones, so the head is a rounded dark mass, and around screen frames 46-66 a slab of backdrop comes with it (perceptually judged). Hair is partly missing in upright poses.

## B52 Gilliam Ephemera: craft-to-digital lexicon actually used
| craft action | digital operator here | screen frames | observable as |
|---|---|---|---|
| substitute (replacement cut-outs) | each new pose is a different cut-out from a different source frame, exposed for 2 frames | first frames 6-34, 42-74 (shot 1); 84-154 (shot 2, 36 poses); 156-192 (shot 3) | figure changes every second frame |
| hold | same cut-out re-exposed | 0-5 (pose 14), 34-41 (pose 44: cup stands, hand has let go), 74-83 (pose 78: bent to the cup), 192-197 (pose 268), 210-215 and 216-263 (sheet only) | identical consecutive frames |
| slide | one rigid cut-out (pose 268) translated 48 source px per step, 6 steps on twos, off the right edge | 198-209 | figure leaves without changing pose; ring and wheel line stay |
| pin | registration peg only: every cut-out is laid at its raw source-frame coordinates against lines fixed on the sheet | all | cut-out weaves about 1 source px against the fixed line |
| mask / expose | hard-edged matte; camera on ones and twos at 24 fps | all | cut edge, no soft blend |

Test: mechanics listed with frames and checked against `timeline.json` (structurally verified); visible in `sheet.jpg` and `cause-strip.jpg` (perceptually judged). Distinct poses per shot: 33, 36, 19, 1; no loop anywhere.
**Not done:** the shoulder was not pinned with separate arm layers. Head, arms and blouse are one cut-out per pose; "slide the arms" was not built. The cup in her hand (set-down, lift) is cut with the hand, not as its own layer; the cup is a separate layer only at rest. Swivel and flip are not used. No physical paper test was filmed and the 1974 BBC demonstration was not consulted in this session: the lexicon is inference from general knowledge of the method, not a reconstruction from a consulted source.

## S126 Film Substrate as Content
Typed features, per cut-out, with source frames (measured unless marked):
| cut-out | feature | type | source frames | value | kept? |
|---|---|---|---|---|---|
| woman | exposure fade-up at the head of the shot | historical or transfer: unknown | 14, 30, 44, 78, 150, 220, 244, 268 | backdrop grey 43.5, 48.9, 53.2, 60.5, 81.8, 83.2, 79.7, 72.8 | yes, greys not normalised |
| woman, cup | vignette | historical, optical | 14, 44, 150, 244, 268 | corner/top-mid greys in `measured.json` | inside mattes only; the backdrop is cut away |
| woman, cup | gate weave | mechanical or transfer: unknown | 18-254 (116 frames with correlation > 0.5) | std 0.39 / 0.48 px (x / y); range -0.91..0.50, -1.73..0.17 | yes, not stabilised; about 7 px on screen in the 18.8x close shot |
| woman | single-frame specks inside the matte | unknown: dirt cannot be told from motion edges at this resolution | listed in `proof_numbers.json` | 88 | untouched |
| cup | single-frame specks | as above | none | 0 | n/a |
| all | frame doubling (59.94 fps transfer) | transfer | 0-489 | 229 of 489 successive differences are real | even frames only |
| all | 320x240 codec softness | transfer | all | unknown share of print softness | Lanczos enlargement, no sharpening |

Introduced-defect diff: in all 264 frames, every pixel outside the cut-out mattes and the line masks equals (249,241,230) exactly before encoding: **0** non-paper pixels of 177.8 million checked (measured; after H.264 this is no longer exact and was not re-measured). No grain, scratch, flicker or vignette is synthesised (structurally verified from the scripts).
**Not done:** edge lettering and sprocket holes are not in the transfer. No second print or projection variant was compared, so historical damage and transfer artefact are not separated; the table says "unknown" where that matters.

## S184 Stratigraphic State Graph
`state/strata.json`: contexts C0 sheet, C1 wheel contour, C2 cup 1 at rest, C3 ring 1, each with source frames, matte hash and sheet coordinates; five relations, three **observed** (line over paper; cup over paper; ring 1 derived from and after cup 1) and two **inferred** (wheel before cup; ring 1 after wheel contour). Validator in `06_state_proof.py`: no cycle, every relation tagged, ring 1's only parent is cup 1: **0 errors**; control with an injected back-edge is rejected with `cycle` (structurally verified). Two linearisations are kept because the wheel/cup order rests on an inferred relation. Ring 1's far half is marked inferred (point reflection of the measured near arc).
**Not done:** one maker wrote both the relations and the validator; no independent relation extraction.

## Shots (perceptually judged from frames)
1. 0-83 medium: she brings the cup in her hand, stands it inside the wheel line, lets go, bends. Face in profile and both hands readable in upright poses.
2. 84-119 close (foot 17 of 51 source px = one third of frame width); 120-155 wider on cup, brush and bent head. Weak: in the close half little moves but the weave and the dark head mass at the right.
3. 156-215 medium: hand takes the cup up and left (ring 1 appears at frame 180, source 256), arm sweeps away, figure slides off, wheel line and ring remain.
4. 216-263 card-scale close: ring 1 alone, 48 frames, static.

Could go otherwise: nothing in this cell; it lays down the trace that cell 2 tests.
Perceptual test "a cup or round thing stood there and was taken away" on shot 4 alone: **not run** by a fresh reader (reader is a separate role). Maker's own judgement: shot 4 alone shows a flat oval outline on paper and does not by itself say "cup"; the reading depends on shot 3.

## Sound (measured, not listened to)
Bed: Command Performance (1942) clip 0-11 s, unprocessed, -24.4 dBFS RMS. Transients: two 0.32 s cuts from "Hotel and Restaurant Workers" at measured high-band onsets (clip 0.805 s and 1.445 s), placed at 1.083 s (set-down) and 7.417 s (lift). What makes those sounds is **unknown**; they may be speech consonants. Longest run below -60 dBFS: 0.001 s.
