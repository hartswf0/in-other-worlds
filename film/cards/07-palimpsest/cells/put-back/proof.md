# Cell 2, put-back: proof (repair r1)

Numbers: `proof.json`, `state/miss.json` (r0, untouched), `state/miss-r0-refiling.json`, `state/miss-r1.json`, `state/miss-r2.json`, `state/render_log_r1.json`. Nobody has seen this at speed or with sound; frames were looked at as stills and strips. r0 is kept as `clip-r0.mp4`.

## What changed, and what did not

No miss is staged. The footage still does not support "cup 2 lands beside ring 1". The cell is re-planned on the critic's alternative route: the wheel head in the 1926 print already carries a pale oval mark where earlier cups stood (31 x 14 source px, twice the width of the cup foot). Its contour, measured from the bare-wheel frames, goes on the sheet as a black line when the lift first bares the wheel, and stays.

On screen now: (a) the lift tail-first, close: the cup comes down on its own small ring and covers it; clean sheet. (b) hard cut, same framing, forward: she lifts it; cut wide, her arm reaches left across the bare wheel and the pale mark is there, photographic, with its line round it and paper inside ring 1; cut close on the mark alone (12 frames); her hand brings cup 2 down onto it. (c) cut closer: the foot (a third of the frame) standing inside a line ring twice its width.

Two put-backs, two end pictures: the first ends with no line on the sheet; the second ends with the cup standing in the outline of a mark it does not cover.

## S198 Discriminating Experiment Engine

Three files, each frozen before its measurement; `proof.json` S198 has times and hashes; order true for all three (structurally verified).

- r0 (`predictions.json`, untouched): d = 0.75 px. **Refiled INCONCLUSIVE** in `state/miss-r0-refiling.json`, strictly by the frozen controls: the wheel head could not be located to 1 px and d is under 3x scatter. The r0 "H-hit confirm" was too strong and is withdrawn. `state/miss.json` is left as it was.
- r1 (`predictions-r1.json`): the preferred route. Lift-instant ring against landing-instant foot, on a placement not yet seen. **NOT RUN**: the only other moving POTTERY material in the cache (loop 5b9312ac, 3 s) shows a saucer set once on a bare wheel; no lift followed by a set-down. The full reel cannot be downloaded from here. The r0 exploratory 2.71 px stays unused.
- r2 (`predictions-r2.json`): do the cups land on the centre of the older mark? e1 = 7.76 px, e2 = 7.66 px, sigma 0.9 and 1.0 (measured). By the frozen wording: **H3-beside confirm**. Two things against it, both written into `state/miss-r2.json`: (1) the mark matte had two components over 20 px, and my frozen text says "not one connected region" means inconclusive, so a strict reader files it **inconclusive**; (2) nearly all of e is in y, where my estimator compares the foot's bottom edge with the middle of an oval, unlike points; corrected it is about 4 px, and in x the offsets are -1.6 and +1.2 px. e1 and e2 differ by 0.1 px: **the two put-backs cannot be told apart against the older mark either**, as I guessed in advance.

So no measurement here separates where cup 1 stood from where cup 2 landed. That is the finding and it is the third time.

## S049 Reversible Cinema Apparatus

- Done: one strip of 35 stabilised frames (clip 190-258, even), through the same renderer in two transport modes, each frame held for two.
- Test: hashes of film frames 12-81 equal those of 84-153 in exactly reversed order; count 70 = 70, 35 distinct; re-hashed from PNGs on disk and equal to the log. Result: true (measured).
- Not done: nothing about the Cinematographe itself. Sound is not reversed.

## S043 Dual Exhibit Verifier

Same framing for both landings (window M, 64 source px, 15x); two records, no combined score (measured from the render's own masks, `render_log_r1.json`):

| outcome | film frames | registration error | line visible |
|---|---|---|---|
| reversed, cup 1 onto its own ring | 12-83 | 0 px against ring 1 (same frames) | ring 1: no, for 56 consecutive frames from frame 18; 29 px show in frames 74-75 (matte dropout). Older mark: not yet on the sheet |
| forward, cup 2 as set down in 1926 | 182-221, close 222-311 | 0.75 px against ring 1 (inside noise); 7.7 px from the older mark's centre (see caveat above) | ring 1: no in 90 of 98 resting frames; peeks in 8 frames, at most 156 of 3155 line px. Older mark: yes in every resting frame, 2358 to 10878 of 16153 line px |

**The owed bar is not met as written.** It asked for the forward outcome to show a crescent of ring 1 with its measured miss. There is none. The visible line in the forward row is a different trace (the older mark), and it is visible because it is wider than the foot, not because cup 2 landed differently. The earlier second exhibit stands: whether a ring-1 crescent shows depends on how ring 1 is defined more than on the landing. Gap between the cut-out and the older-mark line in shot c, at the row where it is widest: 308 px on the right and 7 px on the left in film frame 262, 258 px and 12 px in frame 300 (measured on the rendered frames; foot about 330 px wide, mark 642 px). So at those moments the foot stands at the left end of the mark and a paper-filled crescent over 90 px wide is open on its right. The foot rides about +-3 source px on the turning wheel, so this one-sidedness comes and goes; it is not a landing offset and is not claimed as one.

## B31 Alpha Matting

- Done: trimap by two thresholds above an empty-bench plate, fractional alpha between, foreground recovered by subtracting the plate's share, premultiplied over paper; r1 adds a 3x3 median on recovered colour, closing, dropping of loose components, and a fill of small enclosed dropouts in clip frames 340-350. No SAM (none installed); GrabCut not used.
- Test, replaced: on the **delivered H.264 frames** (film frames 60 cup at rest, 200 hand and cup, 262 close foot and line), and on the same three frames rendered on black and encoded with the same settings. Edge pixels (alpha 0.1-0.9, recovered from the paper and black renders; 5203-6509 per frame) compared channel by channel with the span between their own foreground and the ground, tolerance 8 levels.
  - On paper: 0 px lighter than the span by more than 8 (max 5), 0 darker (max 5.7), 0 more coloured than the paper (measured).
  - On black: 1 px lighter by more than 8 in frames 60 and 200 (max 14.9), 0 in 262; 18, 50 and 8 px with a chroma range over 6 (max 14), next to the warm black line (29,22,7), whose own edge pixels were excluded. So: no halo on paper; on black a few dozen faintly warm pixels per frame beside lines (measured). Stills: `layers/stress_r1_*`.
- Cut rather than repaired: clip frames 300-318 (arm over the tray seam). Still wrong: her hair and face are not in this cell; cut-out edges wobble by a pixel or two between frames; at 15x and 21x from a 320x240 print the cup and hand are smooth grey shapes with little inner detail. The hand reads as a hand in frames 182-200 (knuckles and finger gaps), less so at 202-210 (perceptually judged).

## Sound

Room bed only (Command Performance 1942, 0.5-13.5 s, forward): mean -30 dB, never below -55 dB over any 50 ms (measured from samples; not listened to). The press-lid transients are gone. The set-downs make no sound of their own; I did not find a ceramic sound in the time.

## Perceptual

From `cause-strip.png` (silent, textless) I judge a stranger would say: a cup comes down on a small mark and hides it; it is lifted; an arm reaches away; there is a grey oval stain on the turntable; a hand sets a cup on it; the cup stands inside a ring bigger than its foot. They would say "put back twice". They would not say "once on its mark and once beside it"; nearer "the second time it is standing in a bigger mark". Not tested on a fresh reader by me. The bar as frozen is not met; the proposed rewording is in `../../amendments.md`.

## Weakest point

The difference between the two end pictures comes from when the older mark's line enters the sheet (my rule: at the first bare-wheel frame in forward time), not from anything the woman does differently. Nothing in this cell is seen to go otherwise by her hand. Marks 58 and 80 are enacted only in the weak sense that an older mark is left standing beside the newer one.
