# Cell TWINS — proof

Evidence labels: **measured** / **structurally verified** / **perceptually judged (from frames)** / **unknown**.
Nobody here played the clip in real time with sound. Numbers are in `proof.json`; rerun with `python3 build/06_tests.py`.
Film frames: prelude 0–71, run A 72–203, run B 204–335 (24 fps). "Run frame n" counts from the start of a run.

## S054 Counterfactual Twin Bench

**What was done that is this SCION.** One twin pair, `twin_pair.json`: pair id, shared first frame (kept as
`layers/shared_first_frame.png`), hidden value `ring_in_front` (A false, B true), action (132 frames of op, pose,
contact, ring position), rule, expected endings, judge responses. Both runs are rendered from the same snapshot by
`run()` in `build/03_render.py`; the simulation never reads the hidden value, only the compositor and the sound do.
A blind judge, `build/04_judge.py`, is given image paths only, under opaque file names, and never opens the trace.

| test | result | label |
|---|---|---|
| first frames of A and B before encoding | max abs difference **0**; also 0 against the last prelude frame | measured |
| op, pose, contact and ring-position lists of A and B | identical over all 132 frames | structurally verified |
| judge on first frame of A / of B | "cannot tell" / "cannot tell" | measured |
| judge on last frame of A / of B | false / true, both correct | measured |
| judge on every 3rd frame of each run, one at a time | first able to tell at run frame 39 = first overlap frame in the trace; no wrong answer in 88 frames | measured |
| lens-region mean luminance, end of A / end of B | **33.6** (< 45) / **243.8** (> 230) | measured |
| lens interior (6 px inside both lines), every frame of B with a lens | exactly one colour, the paper, in all 87 frames | measured |
| the same two first frames after H.264 | max abs difference 58, mean 0.06 | measured |

**Failed or not done.** One pair, not fifty. The judge is a script by the same maker and shares the public stage
geometry with the renderer, so builder and judge can share a blind spot; no independent model or person judged.
The pixel identity does not survive encoding exactly (last row). The source's open question (which pairs fail
because the ending is ambiguously rendered) is not answered by one pair.

## S091 Forking History Machine

**What was done.** `build/05_fork_history.py` reads the executed trace and writes `fork.json`: for each branch its
branch condition (variable, value, who reads it), event propositions with times (stare, each ring step, each plant,
first contact, lens_open, rim_lost_under_disc, sound_cut_to_silence, boy wholly in lens, arms drop, held end),
temporal relations between consecutive events, world states at the fork, before first contact, at first contact
and at the end, and a witness (film frame range and a hash of the frame hashes).

| probe | result | label |
|---|---|---|
| same snapshot | true | structurally verified |
| events before first contact identical (7 events) and frames identical | true, true | structurally verified |
| first contact at the same time (run frame 39) | true | structurally verified |
| `lens_open` mutually exclusive (A false, B true; no A frame has a lens; every B frame from contact has one) | true | structurally verified |
| the histories never reconverge (no equal frame after contact) | true | structurally verified |
| both branches kept in the film, A before B | true | structurally verified |

**Failed or not done.** The 1941 text was not retrieved and nothing is claimed about it. The record is built from
one trace by one script; nobody independent proposed a rival branch semantics.

## B45 Occlusion Compositing

**What was done.** Seven RGBA layers (paper, ring, boy_contour, disc, lost_edge, boy_photo, man) and an explicit
DAG in `03_render.py` with one switch. false: `paper, ring, boy_contour, disc, boy_photo, man`. true:
`paper, disc, ring, boy_contour, lost_edge, boy_photo, man`. Holdout masks: the lens (disc × ring interior) holds
out the disc, the boy and the man when the switch is true; the ring interior outside the disc holds out the
boy's photograph and admits only his contour. The order is produced by a topological sort and asserted against
every edge in every composited frame; alpha is asserted finite and within [0,1] for every layer.

| test | result | label |
|---|---|---|
| order re-derived from the DAG and compared with the recorded order, 336 frames | no mismatch | structurally verified |
| cycle | none for either switch value (Kahn sort completes) | structurally verified |
| pixels or boy coverage changing without a state change | none | structurally verified |
| lens area: zero outside B, never shrinking in B | holds | structurally verified |
| A and B compared frame for frame outside the overlap region | max difference 0 | measured |
| failure-frame gallery | `failure-gallery/` — empty, README says so | structurally verified |

**Failed or not done.** Contact shadows are in the SCION's language and are deliberately absent: the card has no
shadow. The independent spatial critic was not run inside the cell. No operator page. "No pop" is tested as
"nothing changes off a tick and nothing differs outside the declared holdout"; whether the crossing looks
continuous in motion is unknown.

## B114 Niu Lai — the gate that stayed closed

**What was done.** The disc is the gate: its alpha is computed once and never transformed. The ring is the fence:
it moves only by typed ops recorded per frame (`STARE`, `SLIDE`, `SNAP`, `HOLD`), on an 8 poses/s tick, by
unilateral contact with the boy's leading hand, with no in-betweens. Figure poses change on a 12 poses/s tick.
One locked camera. A held pose ends each run.

| test | result | label |
|---|---|---|
| disc circle fitted from pixels in every frame (81 edge samples on the upper-left arc) | centre and radius deviation from frame 0: **0.0, 0.0, 0.0 px** over 336 frames; fit (407.59, 404.12, 228.92) | measured |
| ring changes | 12 SLIDE + 1 SNAP per run, all on the 8/s tick, all leftward, at least 3 frames apart; ends at 621.3 | structurally verified |
| planted support against declared contact | max 0.011 body lengths (limit 0.04), on the placed matte layer | measured, near-tautological: placement pins the support, so this bounds rounding only |
| the barrier is understood before it moves | the boy stands with both hands on the rim facing the disc for 12 + 15 frames before the first step; I judge this legible in stills, thin in duration | perceptually judged (from frames, by the maker) |
| the last hold reads as attention | A: he stands in the black with arms down for about 21 frames — reads as a stop, short. B: 38 frames of the open lens with no figure but the man — reads as an empty place, not as someone attending | perceptually judged (from frames, by the maker); inconclusive |

**Failed or not done.** No primitive-built figures, tiled meadow or voice (as `plan.json` records). One camera
station, not three. Two endings, not three. No independent critic. The walk-in climbs the paper on a declared
diagonal because the flat stage has no ground; this is a naive staging choice, not a measured one.

## Backbone
- B29 GrabCut: 53 boy mattes and 1 man matte by `cv2.grabCut`; 49 distinct boy mattes are on screen (measured).
- B30 SAM 2: not run; no model installed.
- B31 Alpha matting: not run as such; mattes are binary GrabCut with a 3 px softened edge.
- B54 / S183 / S215: `ledger.json` (source to screen), `trace.json` (state to frame, with a hash per frame).
- S273 / S198: the judge sweep is the discriminating experiment: the hidden value becomes nameable at exactly the frame of first overlap and not before.
- Sound: 12 frames of exact digital silence in run B from film frame 243 (PCM max 0; decoded AAC RMS 0.0 in the inner 8 frames against 1666 in the half second before) — measured. What it is like to hear: unknown.
