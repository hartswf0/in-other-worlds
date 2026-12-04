# Cell 3, COVER (film frames 576-839): proof

Maker cell; critic and reader are run separately and have not seen this. Nobody here viewed the clip in real time or listened to it; every perceptual statement below is from still frames. Numbers are in `build/proof_numbers.json`; the build is `build/run.sh`.

Segmentation is threshold mattes plus `cv2.grabCut` (hand, beaker, stream for source frames under 70). No SAM model is installed and none is claimed.

## What is on screen

One paper sheet with ring 1 on it (taken unchanged from `cells/lift/state/strata.json`). A beaker and fingertips (1942, photographic cut-out, cut off at the top by the 1942 frame edge) come in at the top; a dark stream falls; where it lands an ochre patch starts and spreads, its outline taken frame by frame from the lacquer pool in the footage. Three shots, hard cuts: medium (frames 576-647), close on the left end of the ring where the patch reaches the line and goes over it (648-748), close on the right end where it stops short and a crescent of paper stays between patch and line (749-839, last 9 frames held).

## S021 Photographic Derivation Press

What was done that is this SCION: the pool is not drawn. Each printed frame is source frame -> sample (threshold matte) -> encoding (contour polygon) -> transform (one frozen affine) -> print (cut from stock), each stage a hashed record.

Test: trace one print end to end; separate variation due to computation from variation due to printing.

Result (measured), film frame 748:

| stage | record |
|---|---|
| source frame | clip b3ef2f32, frame index 166, sha256 4dbc0732...775ba |
| sample | gaussian 5x5, grey < 88 (< 60 inside the beaker's pre-pour shadow), holes filled, stream severed by 33 px horizontal opening; matte 40,647 px, sha256 389935db... |
| encoding | 748 contour points -> 141 vertices (approxPolyDP 0.6), sha256 7b91ee06... |
| transform | x' = 1.6589 x + 1277.38, y' = 1.0538 y + 1376.14 (sheet px); contract sha256 84303044...; window (1180.2, 1358.0, 320) |
| stock | loc:2002724864 / ppmsca.02577, file sha256 9cd4544b..., scan crop (986,70)-(1008,730), ink (188,136,46) |
| output | frames-cover/0172.png sha256 01f57300..., recomputed from disk: equal |

Variation table (measured; full rows in `proof_numbers.json`):

| varied | what moves | what does not |
|---|---|---|
| computation: threshold 76-100, contour eps 0.3-1.2 (15 runs on frame 166) | the outline: matte area, IoU against baseline, vertex count, edge position in sheet px (columns `iou_vs_baseline`, `vertices`, `edge_shift_sheet_px`) | the stock |
| printing: other strip piecing; other ink | only pixels inside the cut: 62,940 and 71,059 px change, mean difference 5.5 and 34.0 levels; mottle std 4.3 levels | the polygon hash; pixels outside the cut changed: 0 |

So where the edge stops against the ring is a property of computation (threshold) and of the contract, not of printing. Open question kept: the threshold is a maker's choice; the table says how far the edge moves when it changes, it does not say which level is right.

Failed or not done: the 1969/1971 edition question of the lineage is not touched. "Print" is on-screen only; nothing was printed on paper. No independent verdict yet.

## B50 Library of Congress

What was done: one item found through the loc.gov/pictures JSON API, record and file fetched (User-Agent film-research/1.0), rights read at item level.

- Permalink: https://www.loc.gov/pictures/item/2002724864/ (handle https://hdl.loc.gov/loc.pnp/ppmsca.02577)
- Title (devised by Library staff): [Blank sheet of stationery with elaborate watermark for the French papermakers Canson & Montgolfier, including an 1883 calendar ...], 1883, LOT 13416 no. 48, Tissandier Collection
- Rights text, verbatim: "No known restrictions on publication." The record's `rights_advisory` field is null (recorded as such, nothing invented).
- File: tile.loc.gov .../ppmsca/02500/02577v.jpg, 1024x810, sha256 9cd4544b...35fa1
- Crop: scan px (986,70)-(1008,730), the plain right margin.

Test: sourced object and invented motion are distinguished; no historical caption.
Result (structurally verified): `ledger.json` field `sourced_vs_invented` lists them; no type on screen in any frame (the frames contain only paper, line, ochre and grey cut-out pixels).

What failed, plainly:
- The sheet is not ochre. It is grey-buff. The ochre is an ink laid in code (plate colour multiplied by the scan's relative luminance). The colour is handmade; only the mottle is the 1883 paper's.
- The sheet's watermark is a calendar with numerals and month names. A first render with the middle of the sheet put legible numbers into the cover; that was discarded (no type). Only the 22 px margin is used, pieced 30 times side by side, so the cover has a seam every 22 px and a few stains recur. That is a pieced collage of a real margin, not a single cut from a single sheet.
- www.loc.gov/search timed out; only /pictures/ answered. Three further searches for a plain or ochre sheet found none with a clear rights statement in the time available.
- The SCION's own proof scene (crowd, vehicle, building) is not what was made here; its operating rule (item-level rights, no false caption, sourced versus invented) is what was run.

## S183 Derivation Ledger

What was done: the build scripts append an event (activity, used entities with sha256, generated entities with sha256, parameters) to `build/events.jsonl` at the moment each step runs. `04_proof_ledger.py` only reads that log, builds the graph and validates it. Claims (titles, rights, what a clip shows, the frame extraction that ran before logging existed) are in `ledger.json` under `kind: claim` and are not in the event log.

Test: acyclic; no entity without a hash; claims apart from logs; every pool frame has the chain source frame -> matte -> polygon -> printed frame.

Result (structurally verified): 765 events, 964 entities, 2,734 edges; acyclic: true; entities without hash: 0; identity collisions: 0; 243 printed frames carry the pool and 243 have the full chain; the 152 sampled source frames (15-166) are all on screen, none interpolated. Recorded versus truthful: 416 hashes recomputed from the files on disk, 0 mismatches.

Not logged by any tool (the SCION's open question): the downloads, ffmpeg's extraction and its decoder version, what libx264 does to the frames after hashing, and every choice of clip, stock and threshold. The node `printed_frames_576-839` used by the encode event is an aggregate hash and is not linked by an edge to the individual frames.

## Structural proof

Stage contract `build/contract.json` was written and hashed before rendering; `02_render.py` refuses to run if it differs. Final pool width = ring 1 width (496 sheet px); one squash 0.635; centre = ring-1 centre + miss vector, length 21.87 sheet px (0.75 source px, from `state/miss.json`), rotated once to the card direction. The two close-shot positions are the ring points deepest under and farthest outside the final pool, computed, not picked.

| check | result | label |
|---|---|---|
| last frame (839): crescent inside ring 1, off the line, outside the pool | 51,359 px, paper fraction 1.000 | measured |
| last frame (839): visible line pixels under the pool | 0, but no ring arc lies under the pool in that framing (expected 0) | measured |
| frame 748 (end of shot B): ring line under the pool | 29,526 line px lie under it; visible: 0 | measured |
| ring centreline under the final pool | 33.6 percent of its 1,195 px length; the pool goes at most 20.5 px past the line (left end) and stops up to 30.1 px short (right end) | measured |
| paper inside ring 1 wherever no pool, cut-out or line is, every 4th frame | minimum 1.000 | measured |
| pool colour, last frame | mean (187.7, 135.7, 45.8) against plate (188,136,46) | measured |

## Perceptual

From the contact sheet and frames 0036, 0172, 0263 (perceptually judged, by the maker only): something dark is poured from a vessel onto the oval mark; an ochre patch grows inside it; at one end it goes over the line, at the other it stops and paper shows between. No fresh reader has been asked. That test is not done.

## What could go otherwise

Whether the cover hides the ring. The outline comes from the 1942 frames and the placement from numbers fixed before rendering, so the maker did not decide it. It came out as: one third of the line covered, two thirds not.

## Weaknesses

- The plan expected the pool to cross the ring and leave a crescent on one side. Because cell 2 measured no miss (0.75 px), pool and ring are the same size in nearly the same place: the pool grows from inside the ring and only touches the line at the very end. What is left is not a crescent of a second ring but a strip of paper between cover and line, about 30 sheet px at its widest.
- Ring 1 as delivered by cell lift is a flat, faceted oval (lower arc measured, upper arc mirrored). It reads as a track or a lozenge, not as the trace of a cup, and cell put-back drew ring 1 at a different size. This cell follows `strata.json`.
- Medium shot: beaker and fingertips are about a fifth of the frame wide and cut off by the 1942 frame edge; the lower half of the frame is bare paper. The hand is fingertips only.
- A thin strip of paper shows between the foot of the stream and the top of the pool in early frames (matte is slightly small where the stream enters); where the stream passes in front of the pool it is a dark band of fixed width.
- Shots B and C both run source frames 126-166 (the same interval at the two ends of the ring). The beaker's withdrawal is not shown; the stream is out of frame in both close shots.
- The first 6 frames of beaker movement are a staged slide-in, not footage.
- Sound is the clip's own track, seconds 0-11, unprocessed; lowest 250 ms window -49 dB, no run of digital zeros over 0.1 ms (measured). Whether it contains speech or music is unknown. Picture runs at 24 fps from 29.97 fps frames, so sound and picture are not locked.
- Deliverable names follow the task text (clip.mp4, build/, ledger.json, proof.md), not plan.json's (scene.mp4, build.py, proof.json, credits.json). No separate cause-strip; sheet.jpg is the textless run. `state/strata.json` was not written to: the pool's final polygon in sheet px is in `layers/pool_final_sheet.json` for the editor to add as a context.
