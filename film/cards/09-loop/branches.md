# Card 09, The Loop: two branches from checkpoint r1

Written by the promotion editor. Evidence labels: measured / structurally verified / reported / unknown. I viewed nothing at speed and listened to nothing. The independent review's own text is not on disk in this card folder; what I know of its outcome is only what the promotion order states (reported), and I say so where it matters.

## The question

The r1 review found that the two acts the film turns on (the harder blow that frees the needle; the change of foot that crosses the line) were not read. Two explanations were built, each from checkpoint r1, each touching only cells 2 and 3.

## Hypothesis A: staging fault (`branch-a/`, builder's record `branch-a/branch.md`, copied to `restage-r2.md`)

The material is adequate; the consequence was given no screen time or scale. Same clips, same cut-outs, same simulations, same ink. Changed: one whole hammer matte carried rigidly at 4.2x (hammer-and-fist median 607 px wide), two wind-ups of different height (13 and 38 degrees), contact held (soft 474-476, hard 550-564), the needle seen to leave the line and fall back after the soft blow, the run-out stroke growing under the hammer; in cell 3, 24 frames inserted so the second foot lands (892), is held 16 frames with no ink laid, the first boot leaves (last seen 902), and only then the blade crosses (912). film.mp4 sha256 prefix 287979cca359a35e.

## Hypothesis B: material fault (`branch-b/`, builder's record `branch-b/branch.md`)

The foraged cut-outs cannot carry the two acts at any staging. Changed: a handmade cut-paper hammer placed in the foraged 1942 hand (raise 50 against 92 degrees, median 544 px); one boot only, its blade turned 29.2 degrees on its tail over 10 frames before crossing, no second foot. film.mp4 sha256 prefix 92f417a62eaa5ed7.

## Verdicts

| | verdict | label |
|---|---|---|
| A | beat checkpoint r1 in independent review; promoted to r2 | reported (promotion order); the reviewers' scores and wording are not on disk here |
| B | not promoted | reported by implication only: the promotion order names A as the branch that beat r1 and says nothing of B. Whether B also beat r1 and lost to A, or failed against r1, is **unknown** to me |

Review frames exist for both (`frames-critic-branch-a/`, `frames-critic-branch-b/`, `frames-reader-a-1/`, `-a-2/`, `frames-reader-b-1/`, `-b-2/`) but hold pictures only, no written verdict.

## Why A won

The reviewers' stated reasons are **unknown** here; I will not invent them. What can be said from the two builders' own records, which is consistent with the outcome but is not the review:

- A keeps the bar's letter where B gives it up. B's hammer is drawn, not a cut-out from footage (B's record: "B4 is now unmet for the hammer, by choice"), and B removes the act itself: "B2(c) 'changed foot' cannot be met by this branch. Nobody changes foot." A still shows two feet and a change of foot, and every body on screen is still foraged.
- A changes nothing downstream: final ink mask 0 pixels different from r1 (measured), so cell 4 and the coda stand. B makes the same claim for its last frame (mean absolute difference 0.14 of 255).
- A's own declared costs, which r2 inherits: the blows use ONE matte carried rigidly (B4 broken in letter for that sequence; 9 frame-by-frame mattes plus that one on screen, not 33); the hammer head is about 95 px, not a third of the frame; the hammer changes look across the cut at 452; the needle's hop height is staged (3.5x the model's excursion); the second foot is still the first boot mirrored; the entry click is 4.3 frames early; the final figure is still not a plain X.

So the outcome supports explanation A (staging) at least as far as "restaging alone was enough to beat r1". It does not show B's explanation false: no record here says the material is adequate in a blind reading.

## Promotion (r2)

- `branch-a/build/` copied to `build/`; `film.py`, `stuck_render.py`, `cross_restage.py` re-pointed to card paths (frames and stems to `sources/edit/r2/`, records to `build/out/`; `cells/`, `state/` and r1's frames in `sources/` are not written).
- All three scripts rerun from `build/`. Cell 2: 336 frames, cell 3: 360 frames, both stems and all 11 record files byte-identical to the branch's (measured, sha256). film.mp4: 6,657,107 bytes, 1440 frames, 960x960, 60.0 s, H.264 + AAC, sha256 prefix 287979cca359a35e, byte-identical to `branch-a/film.mp4` (measured).
- poster.jpg remade by `film.py` from the last frame; byte-identical to r1's and the branch's (the last frame did not change); mean absolute difference from the film's decoded last frame 1.1 of 255 (measured).
- credits.json, notes.txt, assembly.md, index.html are the branch's copies with the label changed to r2 and paths corrected. `restage-r2.md` is the branch's `branch.md` unchanged (it still says `branch-a/` in its paths).
- Not done: `build/measure.py`, `docs.py`, `ledgers.py`, `pages.py` were not run (docs.py and pages.py would overwrite the hand-corrected pages; measure.py reads r1's cell records). `build/film_measures.json`, `register.json`, `lamp_film.json`, `line_film.json`, `ledger.json` and `side-by-side.jpg` still describe r1; `build/branch_measures.json` holds the r2 measurements and was copied, not re-measured by me. Cell ledgers and cell proofs under `cells/` are untouched and stale for cells 2 and 3.
- Checkpoints r0 and r1 are untouched; `branch-a/` and `branch-b/` are kept on disk (git-ignored).
