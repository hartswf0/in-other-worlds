# Proof — cell other-bodies (card 05, global frames 600-887)

Evidence labels: **measured** (computed by a script here), **structurally verified** (true by construction, checked in code),
**perceptually judged** (by me, from still frames and strips; nobody here saw it play or listened to it), **unknown**.
Rerun: `build/01_cut.py`, `02_engine.py`, `03_render.py`, `04_sound.py`, `05_proof.py` in that order. Numbers below are in `proof.json`.

## S064 Sonnet Possibility Engine — run

What was done that is this SCION: the three filmed dives were cut into twelve lines (line ID `L-<boy><slot>`, slot = approach,
take-off, flight, entry; `proof.json S064.lines`, each with its source frames). Slot compatibility is a pose distance at the join
between the last frame of one line and the first of the next:
`sqrt((axis angle / 30 deg)^2 + (length / 30 % of mean length)^2 + (centroid velocity / 3 px per frame)^2)`, threshold **1.00**.

- Count: 3^4 = **81** enumerated; **5** valid: BBBA, BBBB, CBBA, CBBB, CCCC (measured; all 27 join distances are in `proof.json`).
- The shown dive is **CBBA** = L-C1, L-B2, L-B3, L-A4 and is in the valid set (measured).
- Joins on screen: L-C1>L-B2 0.767, L-B2>L-B3 0.338, L-B3>L-A4 0.858, all under 1.00 (measured).
- Variation beyond the count: the 5 valid combinations fall into **3** arcs that can be told apart
  ({BBBA, CBBA}, {BBBB, CBBB}, {CCCC}) under the stated rule (mean path difference over 12 stage px or mean axis difference over 15 deg; measured).
  So 81 on paper, 5 that hold, 3 that differ as dives.
- The balk is an invalid join that is refused on screen: L-C2 > L-A3, distance 1.753 (measured). The refused flight stays on the paper as an open outline.

What failed or is weak:
- The threshold and the three normalisers are my statement, fixed before the final count but after a first run whose velocity and
  length measures were too noisy (first run: 5 valid, none with three boys; after smoothing velocity over +-3 frames and length over 5: 5 valid, one with three boys).
  I did not move the threshold. A stricter or looser threshold changes the count; no sweep was run.
- Boy A's own run-up does not join his own take-off under this metric (1.08): he lands from a jump. So the dive as filmed for boy A is "invalid" here. That is a limit of the metric, stated, not hidden.
- Slot boundaries are hand-labelled from the strips. Axis angle is modulo 180: head and feet are not told apart.
- "Distinguishable" is a numeric rule, not a viewer test (unknown whether viewers agree).

## S065 Reasoned Recombination Lab — run

Written criteria, applied in this order: C1 every join under the threshold (hard); C2 comes down within 89.6 px of the disc centre (hard);
C3 more different boys; C4 flight more unlike run 1 (mean distance of the flight line's poses to the nearest run-1 flight pose); C5 smaller worst join.
The plank was placed from the three unmixed dives only (median reach and drop), before any recombination.

- Reasoned pick: **CBBA** — valid, comes down 5.6 px from the disc centre, 3 boys, C4 0.213, worst join 0.858. Rank 1 of 81 (measured).
- Eight seeded uniform draws from the valid set (seeds 11, 23, 37, 41, 59, 73, 97, 101): CBBB, CBBA, CCCC, CBBB, BBBB, CBBA, BBBB, CCCC.
  Table in `proof.json S065.random_valid_draws`, criterion by criterion in `pick_beats_draw_on`.
- Where the pick is better: on C3 against 6 of 8 draws (3 boys against 1 or 2); on C4 against 2 of 8 (the CCCC draws). Where it is **not**: 2 of 8 draws
  *are* the pick; on C2 every draw is equal; on C5 the pick is **worse** than 6 of 8 draws (its worst join is the roughest of the valid set). Measured.
  With only 5 valid combinations a random valid draw finds the pick about one time in five, so the policy's advantage is real but small.
- All 80 rejected candidates are kept with their reason (`S065.rejected`): 76 fail C1 at a named join, 4 lose on C3.

What failed: C4 asked for the flight most unlike run 1. That is boy A's long flat flight (0.456); **no valid combination contains it** (the nearest miss is
L-B2>L-A3 at 1.008). The pick's flight is boy B's (0.213). The scene shows this: the balk is the reach for A's flight. No blinded critic compared the policies; that part of S065 was not run.

## Bolas 14 Pose2Pose — run

- Recorded action: the run-1 trace (`cells/as-it-was/trace.json`, 211 entries: stands, leaves, turns, enters; sha256 in `proof.json`).
- Pose bank: **12** representatives, k-medoids over the 85 boy frames used, all real frames (`B14.bank`). Pose distance: Euclidean on (cos 2a, sin 2a, 1.5 x length / longest).
  Transition penalty: 0.6 per change of drawing, 5.0 more for going back a slot.
- Decoded path (Viterbi), published in `B14.path_runs` and `ledger.json`: B96 (stands, 55 entries) > B97 > B98 > A34 > C163 > A39 > B107.
  **6** changes, pose cost 69.55. Nearest-pose baseline without penalty: **11** changes, pose cost 69.37 (measured). Fewer flickers for 0.18 more pose cost.
- Use in the scene: the path's dwell by slot (take-off 100, flight 49, entry 62) sets the screen time of the composed dive: 24, 12 and 15 frames
  (flight on twos fixes the scale; asserted in `03_render.py`). `engine.json timing` holds an earlier absolute allocation (14/7/9); the proportions are the same and the renderer's are the ones on screen.
- Which boy answers which phase: take-off B (agrees with the pick); flight A and C (the pick uses B); entry B (the pick uses A). The path did **not** choose the lines; S064/S065 did. Stated.

What failed or was not done: the path dwells in no approach pose (the high dive has no run-up), so the approach is timed by its own length. The SCION also asks for a
failure-frame heat map, an operator page and an independent critic: these were not produced here (the critic and the reader are run separately).
Perceptual test, from `strip_dive_silent.jpg` (perceptually judged, by the maker, not blind): three figures stand on the plank; as the dive goes on, first one and then another of the waiting figures
turns into an empty outline while a single grey body leaves the plank and goes behind the ochre disc; a ring then slips out from the disc. I think a stranger says "it ends in the disc".
I am less sure a stranger says "made by more than one boy" rather than "the others vanished": the three boys are 60-70 px in the source and look alike.

## Stage and format (measured unless marked)

- 288 frames, 960x960, 24 fps, H.264 + AAC, 12.0 s, 0.7 MB. 209 wide frames, 79 close (balk at the plank end; flight and entry).
- Disc: zero difference across all wide frames; zero variance inside it. Ring 2 from `stage.py` at local frame 240. No type.
- One filled diving body in every frame; at most three photographic figures (structurally verified from `trace.json`). The attendant is left out of this cell for that rule.
- Balk: 28 distinct frames forward, 42 in all, 14 distinct cut-outs (forward, a 24-frame hesitation at the edge, back). Longest run of identical frames in the scene: 22.
- Same beginning: the balk and the dive use the same approach line on the same track (asserted in code).
- Backbone: GrabCut and feathered alpha used (29, 31); SAM 2 (30) not installed, not used; provenance edges source frame > layer > screen frames in `ledger.json` (54, S183, S215).
- Sound: the clip's own track was measured at the three splashes and rejected by the stated rule (strongly tonal: music or voice under it). All sound is handmade and tied to trace events. Minimum 50 ms block level -37 dBFS: no digital silence.

## Not done / known faults

- Mattes are soft and some carry a sliver of fence or water; in the close the body is a grey smear with limbs, recognisable as a diving body, not as a particular boy.
- The plank ends 45 px from the disc's edge, because that is where the three filmed dives put it: the flight is short and steep and the wide dive is small in the upper half of the frame.
- Join outlines pile up near the plank end in the close and are hard to separate.
- `layers/boys/` is a superseded first cut that I could not delete in this session; `layers/cut/` is the one in use.
