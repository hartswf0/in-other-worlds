# Cell 3, COVER (film frames 576-839): proof, revision r1

Maker cell; critic and reader are run separately. Nobody here viewed the clip in real time or listened to it; every perceptual statement is from still frames, every statement about sound is from samples and spectra. Numbers: `build/proof_numbers.json`, `build/sound.json`. Build: `build/run.sh`. The first version is kept as `clip-r0.mp4`.

Segmentation is threshold and difference mattes plus `cv2.grabCut` (hand, beaker, stream, source frames under 70). No SAM model is installed and none is claimed.

## What is on screen (perceptually judged, from frames)

One paper sheet with ring 1 on it (unchanged from `cells/lift/state/strata.json`, which now holds a fitted ellipse). Five shots, hard cuts, source time running forward only:

| shot | film frames | source frames | what |
|---|---|---|---|
| A medium | 576-641 | 0-59, ones | beaker and fingertips come in at the top, the stream falls, an ochre patch starts inside the ring |
| C close | 642-681 | 60-99, ones | right half of the ring with the stream and beaker lip at the left of frame; the patch spreads toward the line |
| B close | 682-715 | 100-133, ones | left half of the ring, stream and lip at the right; the patch reaches the upper-left line and goes over it |
| A2 medium | 716-773 | 134-166, ones then twos | whole ring, beaker and stream in frame, while the patch takes the upper-left arc and stops short of the lower-right arc |
| D whole ring | 774-839 | cut-outs 181-232, cover held at 166 | the thread of lacquer thins, the beaker comes back down over the cover and is taken away to the right; 18 frames held with sheet, line and cover only |

Final state, held: the upper-left half of the ring is gone under the cover; the lower-right half stands clear with a paper crescent between it and the cover.

## Repairs asked, and what was done

| asked | done | label |
|---|---|---|
| ledger entry for `state/miss.json` | `ledger.json` foraged[3], kind claim: path, sha256, producing cell put-back, what it holds, that it sets the placement through the contract | structurally verified |
| end on a framing that holds both facts; recompute the check there | shot D; last frame: 18052 line px lie under the cover, 0 visible; crescent 20510 px, paper fraction 1.000 | measured |
| no backward time jump | timeline is monotonic in source frame (`build/timeline.json`); cut-out frames 167-180 are skipped, forward, across the last cut | structurally verified |
| medium shot through the moment the line is reached | shot A2, source 134-166 | perceptually judged |
| photographic material in the close shots | both close windows are computed to contain the stream; beaker lip and stream are in every frame of B and C | perceptually judged |
| stock: no recurring stains | the 22 px tiled strip is gone. One continuous cut of the master scan, px (2300,3160)-(2673,3288), enlarged 1.362x. Autocorrelation of the cut at lags of 16 px or more: max 0.043 (a tile gives about 1). Cover pixels falling outside the cut in any frame: 0 | measured |
| inspect the audio | done spectrally; the 1942 track is narration and was dropped; see Sound | measured |
| fresh-reader test | NOT DONE. This agent has no means to start a reader; the reader is run separately. No reader words exist to record | not done |
| stream foot gap; fixed-width band | the cut-out now runs down to the matte in the stream's own columns; in front of the cover the stream is its own lit source pixels (grey above 74), not a band | perceptually judged; a small cross-tick remains on the stream in some frames |
| raise the collapsed offset upstream | `amendment.md` item 1, restated with the new numbers | - |

## S021 Photographic Derivation Press

What was done that is this SCION: the cover is not drawn. Each printed frame is source frame -> sample (threshold matte) -> encoding (contour polygon) -> transform (one frozen affine) -> print (cut from stock), each stage a hashed record.

Trace of one print (measured), film frame 748 (shot A2):

| stage | record |
|---|---|
| source frame | clip b3ef2f32, frame index 154, sha256 15a7f5f274f1... |
| sample | gaussian 5x5, grey < 88 (< 60 inside the beaker's pre-pour shadow), holes filled, stream severed by a 33 px opening; matte 36965 px, sha256 0aefbfc3562c... |
| encoding | 825 contour points -> 163 vertices (approxPolyDP 0.6), sha256 70927414cd6e... |
| transform | x' = 1.6589 x + 1277.38, y' = 0.9387 y + 1389.83; contract sha256 313541320500...; window [1239.0, 1325.0, 640.0] |
| stock | loc:2002724864/ppmsca.02577 (master tif 02577u.tif), file sha256 889feae75ee4..., crop [2300, 3160, 2673, 3288], ink [188, 136, 46] |
| output | printed frame sha256 c35e147065db..., recomputed from disk: equal |

Variation (measured; full rows in `proof_numbers.json`):

| varied | what moves | what does not |
|---|---|---|
| computation: threshold 76-100, contour eps 0.3-1.2 (15 runs on that frame) | the outline: IoU against baseline down to 0.976; edge shift -2.2 to +1.3 sheet px | the stock |
| printing: another cut of the same margin; another ink | only pixels inside the cut: 56027 and 57472 px change, mean difference 6.3 and 33.8 levels | the polygon hash; pixels outside the cut changed: 0 and 0 |

So where the edge stops against the ring belongs to computation and the contract, not to printing. Open: the threshold is a maker's choice; the table says how far the edge moves with it (about 2 sheet px), not which level is right. Not done: nothing was printed on paper; no independent verdict yet.

## B50 Library of Congress

- Permalink https://www.loc.gov/pictures/item/2002724864/ (handle https://hdl.loc.gov/loc.pnp/ppmsca.02577). Title devised by Library staff: [Blank sheet of stationery with elaborate watermark for the French papermakers Canson & Montgolfier, including an 1883 calendar ...], LOT 13416 no. 48, Tissandier Collection.
- Rights text verbatim: "No known restrictions on publication." The record's `rights_advisory` field is null and is recorded as null.
- File now used: the record's larger resource, master/pnp/ppmsca/02500/02577u.tif, 4230x3348, sha256 889feae75ee4... (fetched with User-Agent film-research/1.0; decoded with cv2 only; kept under sources/, not committed).
- Crop: master px [2300, 3160, 2673, 3288]: the plain bottom margin, below the watermark frame and above the backing board (rows chosen from row-median luminance, then looked at).

Test: sourced object and invented motion distinguished; no historical caption. Result (structurally verified): `ledger.json` `sourced_vs_invented`; no type in any frame.

What failed or is still weak, plainly:
- The sheet is grey-buff, not ochre. The ochre is an ink laid in code (plate colour times relative scan luminance). Colour handmade; mottle the paper's.
- The cut is enlarged 1.36x so that one cut spans the cover; the margin is 128 px deep and the cover needs 174 sheet px. That softens the paper grain slightly. It is a single cut, not a tile.
- The SCION's own proof scene (crowd, vehicle, building) was not made; its operating rule (item-level rights, no false caption, sourced against invented) was run.

## S183 Derivation Ledger

Build scripts append an event (activity, used entities with sha256, generated entities with sha256, parameters) to `build/events.jsonl` as each step runs. `04_proof_ledger.py` only reads the log. Claims (titles, rights, what a clip shows, the frame extraction, and the two inputs taken on trust from other cells: `strata.json` and `state/miss.json`) are in `ledger.json` under `kind: claim`.

Result (structurally verified): 782 events, 999 entities, 2758 edges; acyclic: True; entities without hash: 0; identity collisions: 0; 243 printed frames carry the cover and 243 have the full chain source frame -> matte -> polygon -> printed frame; 152 of 152 sampled source frames are on screen, none interpolated. Hashes recomputed from disk: 416 checked, 0 mismatches.

Not logged by any tool: the downloads, ffmpeg's frame extraction, what libx264 does after hashing, every choice of clip, stock, threshold and crop. The aggregate node `printed_frames_576-839` is not linked by edges to the individual frames.

## Structural proof

Contract `build/contract.json` (sha256 313541320500...) is written and hashed before rendering; `02_render.py` refuses to run on a mismatch. It was re-frozen in this revision because its inputs changed (ring 1 in strata.json is now an ellipse; the stock is the master scan) and because the five shot windows are now in it. Rules for scale, squash and centre are unchanged. Both close positions are still computed: ring point deepest under the final cover and ring point farthest outside it.

| check | result | label |
|---|---|---|
| last frame (839): inside ring 1, off the line, outside the cover | 20510 px, paper fraction 1.000 | measured |
| last frame (839): ring line under the cover | 18052 line px lie under it; visible: 0 | measured |
| ring centreline under the final cover | 47.4 percent of 1101 sheet px; cover goes up to 33.0 px past the line and stops up to 32.9 px short | measured |
| paper inside ring 1 wherever no cover, cut-out or line is, every 4th frame | minimum 1.000 | measured |
| cover colour, last frame | mean (186.9, 135.3, 45.7) against plate (188,136,46) | measured |

In frame 715 (end of B) the same test counts 4878 dark px over the cover: these are the photographic stream in front of it, not ring line (the stream is drawn last).

## Sound (measured from samples; not listened to)

The r0 track (the 1942 clip's own audio) is narration: the spectrogram shows harmonic stacks with gliding pitch in four bursts (about 1.6-3.2, 3.7-7.0, 7.7-9.3, 10.4-18 s) and the autocorrelation scan finds voiced frames in every half-second window. Its speech-free gaps are under 1.6 s. It is not used. Note for the editor: cells lift and put-back use this same track as their bed (put-back: 0.5-13.5 s), so they carry the narrator.

Bed now: optical track of cache clip acefc60e (The Unique Contribution, Part II, 1959), seconds 0-11, +14 dB, edge fades only: steady hiss with a low hum; voiced frames found: 1 of 330 analysis frames (32 ms each, threshold 0.5 normalised autocorrelation); lowest 250 ms window -34.5 dB; no run of digital zeros. It is real recorded track noise, continuous, and has no event in it. It is not the sound of the pour and is not locked to picture; the cell has no synchronous sound. That is a weakness, stated.

## Perceptual

Maker's own reading from the contact sheet (perceptually judged, not independent): a vessel pours a dark stream onto an oval line; an ochre patch grows from where it lands, overruns the far-left arc, and stops short of the near-right arc, where paper shows between patch and line; the vessel comes back and is taken away. Fresh-reader test: not done (see above).

## What could go otherwise

Whether the cover hides the ring. Outline from the 1942 frames, placement from numbers frozen before rendering. It came out as 47 percent of the line covered.

## Weaknesses

- Card geometry is still not met. Cover and ring are the same width, offset 21.9 sheet px (cell put-back's 0.75 px). The cover fills most of ring 1's interior, which the reading keeps as paper. What is left is a thin crescent (up to 33 sheet px), not a ring displaced by half a radius. This cell did not invent a larger miss.
- The cover stops at source frame 166 by contract rule while the beaker returns; in the footage the lacquer goes on spreading out of frame. Declared in the ledger as invented.
- The lower edge of the cover is notched (highlights on the lacquer break the matte). Measured, left as is.
- Hand is fingertips only, cut off by the 1942 frame edge at the top and, in shot D, at the right (a straight vertical cut edge is visible on the returning hand).
- The lower 40 percent of the medium and final frames is bare paper, because every window hangs from the 1942 frame's top edge.
- Stream: a small cross-tick where it meets the far rim of the pool in some frames; from source frame 150 the stream is a thread a few pixels wide.
- First 6 frames of beaker movement are a staged slide-in.
- The older, wider mark that put-back's amendment 2 added is not carried: it is not in `strata.json`, the register this cell reads.
- Sound has no event and no tie to the picture.
- Deliverable names follow the task text, not plan.json's.
