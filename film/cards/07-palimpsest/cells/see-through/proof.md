# Cell see-through (frames 840-1079): proof, revision r1

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw this in real time or with sound. Numbers: `build/proof_numbers.json`. Rerun: `build/run.sh`. First version kept as `clip-r0.mp4`.

## What is in the clip
| frames | shot |
|---|---|
| 840-887 | Operator at a desk apparatus, Photography (1946) clip frames 302-325 on twos (24 poses, 48 frames): he works the controls and leans in. Cut-out on paper. |
| 888-917 | Painted mummy case in its box, clip 339-366 (28 distinct frames), 529 x 949 px, centred. |
| 918-941 | Hard cut to its X-ray, clip 410-433 (24 distinct frames), same matte, same place. The source's dissolve (clip 367-409) is cut out. |
| 942-959 | Operator again, clip 326-334 on twos (9 poses): hands on the dials, head turned to look right. |
| 960-995 | Hard cut to the sheet. Whole ochre cover, centred where the case was, closed for 36 frames. A black arc comes out from under it at lower right and stops at its edge; a sliver of paper lies between. |
| 996-1049 | Hard cut close on the left end. Closed for 13 more frames; then over 33 frames (1008-1040) the line runs on from both uncovered ends across the ochre, up to 40 sheet px inside the edge; held 9 frames. |
| 1050-1079 | Hard cut back to the framing of 960: same cover, ring whole across it. Held. |

Sound: Command Performance (1942) 0-10 s unprocessed; three 0.32 s transients from Hotel and Restaurant Workers at measured onsets on the cuts at 888, 918, 996. No synthesis. Longest stretch under -60 dBFS: 0.0 s (measured). What the transients are: unknown. Whether the bed has a voice in it: unknown here; cell lift reports speech in that clip.

## What changed in r1, against each failure
| failure | done | result |
|---|---|---|
| line traced the rim | The cover is now cell cover's delivered layer and ring 1 is cell lift's r1 ellipse. Offset between them 38.6 sheet px (0.16 ring half-widths), not chosen by this cell. | 53.3 % of the ring is under the cover in one run; line lies up to 40.2 px inside the edge, median 25.7 (measured). Still far from the card's 0.47. |
| nothing says the ochre covers anything | 36 + 13 closed frames; the uncovered line is cut off exactly at the matte. | line px inside the matte during 960-995: 0; outside: 11,635 (measured). |
| link to X-ray not in the picture | Operator's look moved to just before the sheet; sheet shown as a pair in one framing (closed, then with ring), centred like the case pair. | structurally verified; whether it reads: not tested. |
| numpy stock | Replaced by cover's RGBA layer (1883 Canson & Montgolfier margin, LoC, inked in code by cell cover). | ledger step d5 `cover_import`, hash-checked. |
| operator matte | Flood matte united with a frame-to-frame cv2.grabCut matte, temporal fill over 4 frames, wall picture cut off by one straight cut. | non-paper area per pose 341k-395k px, largest step between poses 5.9 % (was a fall of 25-40 %) (measured, `state/operator_matte.json`). |
| ring 1 a kinked polygon | Not this cell's doing: lift r1 now stores an ellipse fit. | The upper arc is still inferred. |
| crescent 94.6 % | Line cut at the matte; zone measured 3 px clear of line and cover edge. | paper fraction 1.000 (build PNG), 0.9998 (clip.mp4), 4,968 px (measured). |
| R7 "observed" | Now `derived`; R11 also `derived`. R10 stays `staged`. | |
| fresh reader | **Not run.** This maker has no means to start a separate reader and must not judge its own clip blind. | unknown |

## B54 Provenance Graph
- Did: `ledger.json` holds sources with sha256, each operation with parameters, parents and outputs; `build/ops.py` + `build/segtest.py` interpret it and hold no scene constants.
- Test: copy `ledger.json` alone into a fresh temp directory, run every step, compare.
- Result (measured): 240/240 rebuilt PNG frames hash-equal to the delivered build frames. Against frames decoded from `clip.mp4` (960-1079): max abs difference 90, mean 1.2 (H.264). No step without resolvable parents. Roots of the render: the 1946 clip, cell cover's layer, cell lift's strata, and handmade paper, lines, timing. 34 layer files, all indexed to a step.
- Not done / weak: the rebuild reads two other cells' files by path and hash (cover layer, lift strata); their own derivations are in those cells' ledgers, not replayed here. Archive rights are "as listed, not independently verified": flagged, not resolved. No operator page. The interpreter is needed as well as the ledger.

## S184 Stratigraphic State Graph
- Did: appended C4-C8 and R6-R11 to lift's register without touching C0-C3 (checked equal). `query_beneath` returns line contexts recorded under C4_pool, clipped to its matte; the renderer draws only that inside the cover.
- Result (measured): query returns C3_ring1, 654 of 1226 points, one run. Wheel contour: 0 px under the cover. Delivered black pixels inside the cover against an independent rasterisation of the stored contour clipped to the matte: IoU 0.900 in the whole-cover shot (0.8997 from clip.mp4), 0.824 in the close shot. In the whole-cover shot every delivered line pixel lies inside the expected set (13,824 of 13,824); the shortfall is all width: the delivered line is about 1 px thinner each side than the reference and edge pixels fail the black threshold. Reveal: 33 distinct states, monotonic; line core mid-reveal deviates 0 levels from black (drawn along its length, not faded).
- Crossing: R9 stored `uncertain`, three orderings kept. Edges acyclic; 32 linearisations of the core contexts are compatible with the observed and derived edges and are listed (that many because lift's r1 register marks few relations observed).
- Failed: the stored ring-1 and wheel contours do not cross in the oblique geometry (nearest approach 516 sheet px), so "the two rings cross without over/under" is not on screen in this cell. The wheel line is no longer in any of this cell's framings. Most of what returns is lift's inferred upper arc.

## S232 Deep Time Apparatus Lab
- Did: `state/apparatus.json`: site, dated apparatus, evidence, operating principle, reconstruction, seven deviations (two added in r1). (structurally verified)
- Limits: the clip shows no X-ray set; that the operator runs one is an inference from the 1946 edit, and r1 leans on that inference harder by cutting from his look to the sheet. Principle is general knowledge. The 1946 machine is not modelled. Zielinski not read.

## S121 Quotation Constellation
- Did: `state/constellation.json`: fragment FR1 (page, source timecodes, clip and screen frames, hash, alterations) and inferred relation L1 in separate fields; ALT1 (to put-back), ALT2 (to press) and the counter-reading (recollection versus discovery) kept. (structurally verified)
- Not done: narration not transcribed, so what the fragment says of itself is unknown.

## Perceptual (judged from frames by the maker only)
Closed: an ochre patch with a black arc coming from under its lower right edge. Open: an oval line the size of the patch, shifted right and down, running across the ochre. The two framings match. Whether a stranger says "the mark shows through the cover" and ties it to the X-ray is unknown.

## Segmentation
No SAM. Operator: threshold-and-flood plus propagated cv2.grabCut. Visible faults: a square block of wall stays behind his shoulder from about frame 870, the straight cut beside his hair is plainly a cut, and the back of the coat is ragged in the first second.

## Weak points
- The see-through is still a code-drawn line on a paper cut-out. No hand, no weight in frames 960-1079.
- Offset 0.16, so in the whole-cover shot ring and cover read as near-concentric; the closed state already shows an arc of the ring.
- What could go otherwise (the cover might be opaque) is posed for 49 frames and answered by the film's own rule, not by anything that resists.
- Sound and picture are not locked; the bed may carry a voice.

## Proposed amendments (for the editor)
1. Offset between cover and ring is 38.6 sheet px as delivered by cells cover and lift; the card's 0.47 radii is not supported by the footage. Editor's decision.
2. Check the Command Performance bed by spectrogram (lift's amendment 6) and swap it in `build/sound_encode.py` if it carries speech.
3. Shot order differs from plan.md: the operator shot is split in two and the sheet is shown closed / close / open.
4. Deliverable names follow the task text, not plan.json.
