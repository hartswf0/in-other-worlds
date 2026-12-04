# Chain of reference for the ring (S215), card 07, checkpoint r0

From the 1926 source frames to the last film frame. Each step: what it takes in, what it puts out, and what it preserves, adds and discards. Steps are the cells' own, read from their ledgers and state files; the editor replayed none of them and added steps 9 and 10. Evidence label per step.

**The chain is broken twice (steps 4 and 8).** The line in the last frame is not the line of step 3 carried forward unchanged.

| # | step (who) | in | out | preserves | adds | discards | evidence |
|---|---|---|---|---|---|---|---|
| 0 | source fragment | POTTERY, ca. 1926, cache clip 163bcd54, 320x240, 490 frames, silent | | | | the rest of the reel (not downloadable here) | measured |
| 1 | extraction (lift) | clip | even frames as PNG, `sources/lift/src` | every picture frame | nothing | the doubled transfer frames | structurally verified |
| 2 | representation (lift) | resting frames 44-244 | threshold matte of the cup-1 foot, 17 x 6 source px (`matte_hash 69ec3e4d`) | where the foot met the wheel, to about 1 px | a threshold | the cup above the foot, greys, grain | measured |
| 3 | transform (lift) | lower edge of the matte, 137 points | ellipse, least-squares fit (a 8.49, b 2.78 source px), `C3_ring1` in `cells/lift/state/strata.json` | the measured near arc | **the far arc, inferred by symmetry; the idea that the foot leaves a closed ring at all (relation R3 is constructed)** | the raw lumpy contour (kept in `measured.json`) | measured (near arc), inferred (far arc) |
| 4 | **break** (put-back) | resting frames 190-236 | its own ring-1 polygon, 7 px wide, centre (110.5, 163.5) (`cells/put-back/state/geometry.json`) | the same foot, measured again by a different matte | a second, different outline for the same trace; from film frame 422 a third line, the older pale mark on the wheel | the ellipse of step 3 for 312 frames | measured; the inconsistency is structurally verified in `state/strata.json` |
| 5 | transform (lift) | ellipse | sheet coordinates by one similarity (scale 29.18, so the half-width is 248 sheet px) | shape and proportions | the card's ring radius as the target size | absolute size | structurally verified |
| 6 | print (cover) | `C3_ring1` contour + pool matte of Command Performance clip frames 15-166 | black line on the sheet, ochre cover printed over it; 47.4 percent of the centreline under the cover | the line's position | **the cover's position relative to the ring: the 0.75 px measured miss scaled to 21.9 sheet px, its direction rotated** | the covered half of the line (hidden, by opaque printing) | measured by the cell |
| 7 | exposure (see-through) | `C3_ring1` clipped to the cover matte | `C8_ring1_through_cover`, drawn in full black over the ochre; rebuilt 240/240 frames hash-equal from the ledger | the stored contour (IoU 0.900 and 0.824) | **the act of seeing through: a rule of the film, staged (R10), not a measurement** | nothing | structurally verified |
| 8 | **break** (press) | card geometry + the exploratory vector of `state/miss.json` | a circle of radius 248 at disc + (-74.5, +91.8) px; a wheel circle and a disc circle at card positions | the ring's radius; the lift similarity's scale | **plan view; a circle in place of the ellipse; a different offset (118.3 px, down-left) from the one in steps 6-7; ring A and the disc as card geometry, not traces** | the measured oblique shapes; the registered result (H-hit) as the final position | structurally verified from the cell's records |
| 9 | selection (editor) | cells' build frames | 1392 film frames, pixel copies, `state/edl.json` | every pixel | cuts between cells | each cell's own sound | structurally verified (per-frame hashes) |
| 10 | encoding (editor) | frames + one sound track | `film.mp4`, H.264 crf 19, yuv420p | geometry | chroma subsampling, compression error at line edges | exact colour values | measured |

## The open question S215 asks: which transformation introduces the consequential category?

Step 3. Before it there is a blob where a foot met a wheel. After it there is a *ring*, closed, with an inside, and half of it was never seen. Everything the card says about a trace that carries on rests on that fit and on the constructed relation R3. Step 7 adds the second category (a cover that can be seen through) by rule. Neither is hidden in the records, and neither is a measurement of the 1926 film.

## Claim against chain

"The ring from the pottery bench is on every disc at the end" points to steps 0-3, 5 and 8. Step 8 does not take its position from steps 6-7, so the claim holds for the ring's size and origin and does **not** hold for its place.

## r1: the chain as it now runs

| step | from -> to | preserves | adds | discards |
|---|---|---|---|---|
| 1 | 1926 print, source frames 44-244 -> cup-1 foot matte (lift, GrabCut) | where the foot's lower edge was, to about 1 px | a threshold | grey values, the wheel's turning |
| 2 | foot matte -> ring 1, an ellipse fit (lift `strata.json` C3) | the lower arc, 137 points | the upper arc (inferred) | the lumpy raw contour (kept in `measured.json`) |
| 3 | ring 1 -> screen, cells 1-2 (frames 180-509) | the same ellipse through one similarity per shot; two rendered moves (244-263, 490-509) keep it in frame while scale changes | stroke width | nothing |
| 4 | ring 1 -> cover's and see-through's sheet (510-1013) | the same ellipse; registered to the move's last frame (line IoU 0.89) | cover's stroke (16 px) | the wheel line leaves the frame |
| 5 | oblique sheet -> plan (1014-1049) | ring 1 and the ochre's outline under one affine; the vector between them, length unaltered | a camera turn of -43.6 degrees (recorded, on screen) | the oblique view; the ochre's grain is stretched |
| 6 | plan sheet -> pressing, run, last frame (1149-1354) | ring 1 as circle B at the same place, drawn over every print | the print's circle (card radius, centred on the ochre centroid) and ring A (the lid's rim, card geometry, staged) | the ragged edge of the pour, which the print replaces |

Both r0 breaks (the ring redrawn in cell 2, the vector changed in cell 5) are closed. One weak link stays: step 4 covers two cells whose ring-to-ochre offsets differ (21.9 and 38.6 sheet px).
