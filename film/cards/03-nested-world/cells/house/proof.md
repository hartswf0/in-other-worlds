# Cell "house" (0–9.5 s) — proof

Maker run, 2026-12-04. Evidence labels: **measured** / **structurally verified** / **perceptually judged (from frames)** / **unknown**. Nothing here was seen in real time or listened to. Rebuild: `build/run.sh`. Numbers below are in `proof_results.json`, `tour.json`, `score.json`, `scene.json`.

## What is on screen

- 0–2.0 s (48 frames): full-frame source, Television Remote Control (Tuner) 1961, clip 5c34a4f6 frames 694–754, cropped square (x 50–290): a woman from behind, a keypad remote in both hands, a television across the room; its own sound.
- Hard cut. 2.0–9.5 s (180 frames): paper stage. The television set (cut from frame 530 of the same clip, ×3) upper right; her two hands and the remote (cut from frames 744–778, ×6.8, cut-out 536×519 px of a 960 frame) lower left, in front of the set's foot. The lifted hand comes down flat on the keys; at the first pressed frame the room in the set is replaced by another. Six rooms (kitchen, curtained room, living room, front hall, telephone booth, empty dining room), 24 frames each. On the sixth press the screen is bare paper for 36 frames; the hand lifts and stays up.
- Sound: establishing track; then each inner room's own track (−25 dBFS RMS), cut at the press; a low floor from clip 5c34a4f6 (−44 dBFS) throughout; a handmade click at each press. After the sixth press only the floor remains.

## B20 Toon Boom Harmony — node network

**Done as that SCION.** `scene.json` is the scene package and the renderer reads it back from disk before drawing anything: colour-card `paper`; pegs `peg_set`, `peg_screen` (child of `peg_set`), `peg_hand`; drawing `set` (alpha 0 inside the screen); `room_read` → matte-cutter `screen_inset` (matte `layers/screen_matte.png`, declared screen quad); drawing-substitution `hand` (14 drawings exposed, named by source frame, on twos); composite order paper / inset / set / hand; a `switch` node for the hard cut; dependency list; palette; a 228-row exposure sheet (per frame: shot, hand drawing, room, room source frame). Merged roles: rig supervisor, substitution artist, node-compositing engineer, scene integrator, pipeline reviewer (one owner).

| test | result | label |
|---|---|---|
| inner-room pixels outside the matte, all 180 close frames (frame vs. the same pose rendered with no room) | **0** | measured (rendered PNGs) |
| matte pixels outside the declared screen quad | **0** | measured |
| outer room identical across presses within a held pose: for each of the 14 exposed hand drawings, number of distinct images outside the inset | **1 each**; all 14 recur under more than one room, the press drawings under all six | measured (md5 of the pixels outside the matte) |
| paper segment: non-paper pixels inside the inset (36 frames) | **0** | measured |
| hand alpha overlapping the inset, any drawing | **0** | measured |
| broken node dependencies | none (asserted at render) | structurally verified |
| same test on the decoded H.264 clip, ≥16 px clear of the inset edge | worst mean abs difference 0.39/255 over 58 pairs (lossy codec; not exact) | measured |
| format | 960×960, 24 fps, 228 frames, 9.5 s, H.264 + AAC 48 kHz, 1.5 MB | measured (ffprobe) |
| lowest half-second sound level | −42.3 dBFS (no digital silence) | measured |
| each shown room: distinct frames | 24 of 24, all six | measured (md5); liveliness is a different matter, see below |

**Viewing-only achievement (not proved by me):** that the hand reads as pressing and the set as changing because of it. My own judgement from frames (`sheet.jpg`, frames 66–84): lifted and spread fingers → flat on the keys → new room in the same frame → lifted again. Perceptually judged, by the maker, which is not independent.

**Not done / failed.** No deformation chains (none needed; nothing bends). B20's own proof scene (three actors, prop handoff, lighting shift) was not built: this cell's scene replaces it. No operator page, no regression suite beyond the invariants above. The critic is run separately. Per-frame GrabCut on a 96×84 px source was unstable (edges boiled; frame 764 lost a hand), so the 28 hand drawings share ONE scissor outline (union of the per-frame masks): the hand cut-outs are frame-by-frame in content, not in silhouette, and carry some dark background between the fingers. SAM 2 is not installed; GrabCut and a fitted superellipse were used.

## S093 Constrained Building Narrator — knight's tour on 3×3

**Done as that SCION.** `build/tour.py` holds typed records (room cell, traversal step, constraint list, exception) and computes everything by exhaustive search; a separate validator function checks paths.

| test | result | label |
|---|---|---|
| cells with a knight move into the centre / out of it | none / none (all 9 cells tested) | measured (exhaustive) |
| all maximal simple knight paths from every start | 17 enumerated: 16 of length 8 and the centre alone; no path longer than 1 contains the centre | measured (exhaustive DFS) |
| chosen strict tour (index 11 of 16, the index drawn by S061's sampler) | (2,0) (1,2) (0,0) (2,1) (0,2) (1,0) (2,2) (0,1): every consecutive pair a knight move, 8 cells, centre not visited, 0 exceptions | measured (validator) |
| ninth press in the strict branch | 0 legal moves to an unvisited cell → the world state has no room → the matte node outputs nothing | structurally verified (scene.json `world.states[6]`) |
| exception branch | same 8 steps, then (0,1)→(1,1), delta (1,0): 9 cells, 1 exception, logged in `tour.json` `exception_ledger` | measured |
| comparison | strict: the rule cannot name the ninth address. Exception: the address is named by breaking the rule once, and S061 assigned it no room. Both end on paper for different reasons; the film uses strict. | structurally verified |
| validator control | a path with a non-knight first move is rejected | measured |

**Not done / weak.** The film shows tour steps 3–8, not all eight: 180 frames hold six rooms of 24 frames plus the paper. Steps 1–2 (girl in a doorway 6a336c56, boy at a door 46874a7c) are computed, cut as stills in `layers/`, and not on screen. So "the sixth press shown" is the ninth step of the tour, as the plan words it, but a viewer cannot count eight. The knight order is not perceivable from the film; it is the hidden order of revelation, verifiable only in the files. S093's "100× failure point" measurements and an independent oracle were not run. The open question (planned or emergent omission) is answered for this grid: the centre's omission is forced by the rule.

## S061 Potential House Score — four lists, seeded sampler

**Done as that SCION.** `build/score.py`: lists room (8), person (6), act (8), light (3) = 1,152 enumerable quatrains. Sampler: an explicit LCG, seed 3057; draws room, person, act, light; a quatrain is BUILT only if a looked-at clip span carries exactly those four entries and that clip is unused; cells are filled row-major, the centre gets no draw; one last draw picks the tour.

| test | result | label |
|---|---|---|
| draws until all eight outer cells had a room | 915 quatrain draws + 1 tour draw; full trace in `score.json` (`trace`, sha256 3d344dd729ce6541…) | measured |
| replay | `score.py --verify` regenerates the identical trace, cell→clip map and tour draw | measured |
| control | seed 3058 gives a different assignment/tour | measured |
| seed → room order | cell map {0 kitchen d2156bef, 1 dining 45ace48f, 2 living 1f03935f, 3 front hall a267fee7, 5 hallway 46874a7c, 6 back room 6a336c56, 7 curtained 491529e4, 8 booth 575666be} × tour index 11 → order 6a336c56, 46874a7c, d2156bef, 491529e4, 1f03935f, a267fee7, 575666be, 45ace48f; `scene.json` is built from these two files and nothing else | structurally verified |
| built / only enumerated | BUILT: 8 quatrains (listed in `score.json` `built`), of which 6 are on screen and 2 exist only as cut stills. ONLY ENUMERATED: the other 1,144; no claim is made that any of them exists as a room, in the archive or anywhere. The centre has no quatrain. | measured count; the boundary is stated |

**Not done / weak.** The sampler can only ever land on the eight catalogued quatrains, so chance decides *where each room lives and which tour is taken*, not *which rooms exist*: the lists were written after looking at the footage, which is exactly S061's hypothesis that the lists allocate authority before chance operates. The four tags per clip are my reading of frames (perceptually judged), not archive metadata; "flat studio light" and "lamplight" in particular are judgement calls. No stratified alternatives or spatial realisations beyond this one were generated.

## Silent textless frame run

`sheet.jpg` (every 6th frame, no sound, no type). My reading as maker, perceptually judged from frames: a woman with a remote faces a television; then large hands on a keypad, the top hand goes flat on the keys and the picture in the box becomes another room, six times, while the box, the hands' cut-out and the paper do not change; after the last press the box is empty. The stranger's answer is the reader's to give: **unknown** here.

## What could have gone otherwise, and is seen to

Six presses do the same thing and the seventh state is not a room. The same gesture, the same set, the same frame; the world state returned nothing because the rule had nowhere left to go. The last room before it is the dining room with nobody in it.

## Honest weaknesses

1. The source is 320×240 and the hands occupy about 80×70 px of it; at ×6.8 they are soft and cyan-tinted. Nameable (hands, keypad), not crisp.
2. It is not a thumb. In this shot the upper hand's fingers lie on the keys and lift; no thumb press is resolvable anywhere in the clip (in the first shot the hand is about 30 px). The descent is the real lift played backwards (declared in `scene.json`), because the source holds only one lift and the clip ends 3 frames later.
3. The change in the set is a one-frame cut, as a channel change is. The body's act around it lasts 16 frames (6 down, 4 pressed, 6 up), but earlier card films were faulted for one-frame flips and this may be faulted too.
4. The dining room (45ace48f) is a static shot: 24 numerically distinct frames, but only grain moves (perceptually judged). The curtained room is dark.
5. One fixed close tableau for 7.5 s, press rhythm exactly 1 s: metronomic. Only one scale change (the cut from the source shot).
6. The woman does not "look at the remote" after the sixth press (plan.md); the hand lifts and hovers. Her head is not in the close shot.
7. Sound content is **unknown**: levels are measured, but whether the 5c34a4f6 track or any room track carries intelligible speech could not be checked (several are tagged "speech" in the archive index: d2156bef, 1f03935f, 491529e4). The click is synthesised, not foraged.
8. Rights are as listed by movingimagearchive.com and not independently verified. Hotel and Restaurant Workers (45ace48f) has no year in the index.
9. `layers/` holds 28 hand drawings though 14 are exposed (about 9 MB); the editor can drop the unexposed ones.
