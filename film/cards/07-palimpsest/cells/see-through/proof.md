# Cell see-through (frames 840-1079): proof

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw this in real time or with sound. Numbers: `build/proof_numbers.json`. Rerun: `build/run.sh`.

## What is in the clip
| frames | shot |
|---|---|
| 840-905 | Operator at a desk apparatus, Photography (1946) clip frames 302-334 on twos (33 distinct poses, 66 frames); he works the controls, leans, turns to look right. Cut-out on paper. |
| 906-941 | Painted mummy case in its box, clip 339-366 (28 distinct frames), 529 x 949 px on screen. |
| 942-971 | Hard cut to its X-ray, clip 410-433 (24 distinct frames), cut with the same matte, same place. The source joins the two with a dissolve (clip 367-409); it is cut out. |
| 972-1027 | Hard cut to the sheet, tight on the left end of the ochre pool. 12 frames with the cover closed, then over 33 frames (984-1016) the covered arcs of ring 1 come back in black along their own length from the uncovered ends, then held. |
| 1028-1051 | Whole pool, ring whole across it. |
| 1052-1079 | Wider: pool, ring, and the wheel contour passing above. |

Sound: Command Performance (1942) room sound 0-10 s unprocessed; three 0.32 s transients from Hotel and Restaurant Workers at measured onsets, on the cuts at 906, 942, 972. No speech used, no synthesis. Longest stretch under -60 dBFS: 0.0 s (measured). What the transients are is unknown.

## B54 Provenance Graph
- Did: `ledger.json` carries source ids with sha256, every operation with its parameters, parents and outputs; `build/ops.py` is a generic interpreter with no scene constants.
- Test: copy `ledger.json` alone into a fresh temp directory, run every step, compare.
- Result (measured): 240/240 rebuilt PNG frames hash-equal to the delivered build frames. Against frames decoded from `clip.mp4` (972-1079): max abs difference 111, mean 1.3 (H.264 loss at line edges). No step without resolvable parents; the render's roots are the two clips, cell lift's strata file, and four handmade items. 33 layer files, all indexed to a ledger step (`layers/index.json`).
- Not done: rights are "as listed by the archive, not independently verified"; under B54 that is an ambiguous permission and is flagged, not resolved. No operator page. The rebuild needs the interpreter as well as the ledger.

## S184 Stratigraphic State Graph
- Did: appended contexts C4-C8 and relations R6-R11 to cell lift's register without touching C0-C3 (checked equal); `query_beneath` returns line contexts recorded as under C4_pool and clips them to the pool matte; the renderer draws only that.
- Result (measured): query returns C3_ring1 (467 of 1306 contour points covered, 5 runs). Wheel contour C1: 0 px under the pool. IoU of delivered black pixels inside the pool against an independent rasterisation of the stored contour clipped to the matte: 0.899 tight, 0.964 medium, 0.924 wide (same from clip.mp4 within 0.001). The shortfall is line width and end caps straddling the pool edge. Reveal: 33 distinct states, monotonic.
- Crossing: R9 stored as `uncertain`, three orderings kept. Observed relations acyclic; 5 compatible linearisations of the core contexts listed.
- Failed or weak: (a) the stored contours of ring 1 and the wheel do not cross at all in the oblique geometry (nearest approach 485 sheet px), so "the two rings cross without over/under" is not on screen here; it can only happen after cell 5's homography. (b) During the closed hold, 1111 line px lie inside the pool matte: the uncovered line's width spills over the edge. (c) Paper inside ring 1 outside the pool: 94.6 % within 6 levels (build PNG; 94.2 % in the mp4), just under the 95 % bar; the sliver is at most 22 sheet px wide and the misses are edge pixels. (d) Ring 1's upper arc is inferred by cell lift, so the flat top line that returns is an inference returning.

## S232 Deep Time Apparatus Lab
- Did: `state/apparatus.json`: site, dated apparatus, evidence, operating principle, reconstruction, five deviations. (structurally verified)
- Limits: the clip shows no X-ray machine; that the operator runs one is an inference from the edit and is written as such. The principle is general knowledge, not from the clip. The 1946 machine is not modelled. Zielinski's chapter was not read.

## S121 Quotation Constellation
- Did: `state/constellation.json`: fragment FR1 with page, source timecodes, clip and screen frames, hash, alterations; inferred relation L1 in a separate field; two alternative constellations (to put-back, to press) and a counter-reading. (structurally verified)
- Not done: narration not transcribed, so the fragment's own stated meaning is unknown.

## Perceptual (judged from frames by the maker, not by a fresh reader)
The X-ray pair reads. The return of the line reads as "a black outline grows around the left end of the blob", mostly hugging its edge. No fresh reader was run.

## Segmentation
No SAM. GrabCut with seeds was tried on the operator and rejected (lost the head or kept the wall). Delivered matte is threshold-and-flood (cv2). It keeps a wall picture behind his head in later frames and a chair shadow in early ones.

## Proposed amendments (for the editor to copy to ../../amendments.md)
1. With the measured miss (0.75 source px = 21.9 sheet px) and pool = ring size, pool and ring nearly coincide. The covered arc lies within about 22 px of the pool edge, so the see-through shows an outline around the cover rather than a line across its middle. The card's 0.47-radius offset is not supported by the footage.
2. Cell cover had not delivered a pool matte when this was built. C4_pool here is this cell's own measurement (Command Performance clip frame 170, the last frame with the whole pool in view) and a handmade ochre stock. To use cover's matte and stock, change step d5/d8 in `build/make_ledger.py` and rerun.
3. Deliverable names follow the task text (clip.mp4, proof.md, build/), not plan.json (scene.mp4, proof.json).
