# Cell 2, put-back: proof

Numbers are in `proof.json`, `state/miss.json`, `state/line_visibility.json`, `state/render_log.json`. Nobody has seen this at speed or with sound; frames were looked at as stills and strips.

## Result first

The second cup does **not** miss. By the criterion frozen in `predictions.json`, cup 2's resting foot centre is 0.75 source px from cup 1's (threshold 2.0). The outcome is filed as **H-hit: confirm; H-miss: refute** (measured). No crescent is drawn. An amendment is filed in `../../amendments.md`. The scene as delivered shows the cup put back twice and the mark hidden both times.

## S198 Discriminating Experiment Engine

- Done: two rivals, quantity, threshold, controls and falsifiers written to `predictions.json` before any position was measured (sha256 6127dda6..., in `predictions.sha256`). Then `build/measure.py`.
- Test: file time and hash of `predictions.json` earlier than `state/miss.json`. Result: true, hash matches (structurally verified).
- Measured: cup 1 median (111.19, 166.62), cup 2 median (110.46, 166.79), d = 0.75 px. Scatter of the foot centre at rest 1.6 px in x for cup 1, 1.9 px for cup 2: the cup rides the turning wheel and its foot wanders about +-3 px.
- Not clean: d is below the noise floor as well as below the threshold, so "hit" means "cannot be told from the first placement", not "identical". The stabiliser is the fixed bench, not the wheel head (too low in contrast to find to 1 px).
- Exploratory, not a test: cup 2's first resting frames against cup 1's last give 2.75 px (local scatter 0.2-0.5 px). I saw this before stating it, so it confirms nothing. It is in `miss.json` under `exploratory_not_preregistered` and in the amendment.

## S049 Reversible Cinema Apparatus

- Done: one strip of 35 stabilised frames (clip frames 190-258, every second), run through the same renderer in two transport modes: tail-first for shot (a), head-first for the start of shot (b), each frame held for two.
- Test: output frame hashes of (a) equal those of (b) in exactly reversed order, count preserved; re-hashed from the PNGs on disk. Result: 70 = 70 frames, 35 distinct, order reversed true, hashes equal true (measured).
- Not done: nothing is claimed about the Cinematographe itself. Sound is not reversed.

## S043 Dual Exhibit Verifier

Same framing (source window x 40-175, y 62-197), two records, no combined score (measured):

| outcome | film frames | registration error | ring line visible |
|---|---|---|---|
| reversed (tail-first) | 12-83 | 0 px (same frames) | no, for 40 consecutive frames after landing (longest clean run in the shot 56); visible while the cup is still in the air and in 2 frames at clip frame 196 (110 px, a matte dropout at the foot) |
| forward, cup 2 | 190-227, close 228-311 | 0.75 source px = 5 px on screen in (b), 14 px in (c) | no at rest in (b); in (c) 4 of 84 frames show up to 28 of 3060 line px |

The bar asked for a visible crescent in the forward row. There is none, and that is the finding.

A second exhibit, not in the clip: with ring 1 taken as the *median* foot matte (15 px wide, nearer the foot's real size) instead of the always-covered core (7 px wide), the line shows in about half of the reversed hold frames and in about 60 percent of shot (c) (up to 3176 of 5308 px). So whether a crescent shows depends on how the ring is defined, more than on where the cup lands. I used the conservative definition and say so.

## B31 Alpha Matting

- Done: trimap by two thresholds above a plate of the empty bench, fractional alpha between, foreground colour recovered by subtracting the plate's share, premultiplied over paper. Edge hardened to a 1-2 px cut after upscaling.
- Test on three stress frames (clip 236 cup at rest, 330 hand and cup, 352 close foot), on paper and on black: no edge pixel lighter or darker than both its own foreground and the ground (max overshoot below 0 levels), none more coloured than the ground (measured). Stills in `layers/stress_*.png`; looked at, no light or coloured fringe seen (perceptually judged).
- Failed: around film frames 180-190 (hand arriving with cup 2) the matte breaks into a notch and loose patches where the arm crosses the plate seam. Her hair is dark on a dark wall and is not recovered; the hairline in the brief does not exist in this cut-out. Her face is mostly outside the close framing. Matte edges at the foot flicker by a pixel or two from frame to frame. No SAM, and GrabCut was not used.

## Perceptual

From `cause-strip.png` (silent, no text) I judge a stranger would say: a cup is set on a small mark by a hand, taken away, the mark is there, another cup is set on it. They would not say "once beside it", because it is not beside it. Not tested on a fresh reader by me.
