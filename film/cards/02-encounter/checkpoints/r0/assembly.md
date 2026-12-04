# Assembly — card 02, The Encounter — r0

Editor, 2026-12-04. Built by `build/film.py` (picture, encode, sound, mux), checked by `build/records.py`, page by `build/page.py`.
Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played the film in real time with sound.

The film is assembled from the cells' lossless frames, renderers, layers and traces, not from their mp4s. Frame numbers are film frames (F) at 24 fps. Ledger ids: `SRC-*` and `A-*` are in `records/ledger.json`; `F1…`, `H1…`, `CLIP-*` are rows of the named cell's `ledger.json`.

## Sequence

| time | F | what is on screen | made from (ledger ids) | SCIONs enacted there |
|---|---|---|---|---|
| 0:00–0:02.5 | 0–59 | A1. Ochre fills the frame; the man walks right with camera and tripod | A-PIC-1; two-shots CLIP-MAN, DISCS | B29, B31 (in part), S127, S123 |
| 0:02.5–0:04.5 | 60–107 | hard cut. B1. Green; the boy pushes the mower left | A-PIC-1; two-shots CLIP-BOY, CLIP-BEDG | B29, B31, S123 (cut record) |
| 0:04.5–0:06 | 108–143 | hard cut. A2. He sets the tripod down and bends to the camera | A-PIC-1; CLIP-MAN | S123 |
| 0:06–0:07 | 144–167 | hard cut. B2. The boy stops; his head tips back | A-PIC-1; CLIP-BOY, HEAD-HINGE | S123 |
| 0:07–0:11 | 168–263 | hard cut. W. Both discs at card scale, each moving only with its inhabitant; they touch at one point on F 248 | A-PIC-1; STAGE-MOVES; A-SND (film beds enter at half gain, full on the impact) | S127, S123 |
| 0:11–0:19.4 | 264–465 | hard cut (jump: see below). He shoves: OCHRE (F 288). The boy shoves: GREEN (F 372). Four exchanges (F 444, 452, 458, 462) | A-PIC-2; who-is-in-front F1–F5, H1 | B45, S013, S214, S210 |
| 0:19.4–0:25 | 466–599 | both shove on one frame: BLACK; both strain | A-PIC-2; SRC-CARD-B | B45, S013, S214 |
| 0:25–0:29 | 600–695 | cut with state continuity. He straightens, lowers the camera, steps back: GREEN (F 660). The boy pulls back: PAPER (F 696) | A-PIC-3; the-third-opens F1–F5, H1 | B1 (Gilliam), S229, S230 |
| 0:29–0:38 | 696–911 | the lens stays paper. Tripod, arm and mower pushed across are cut at the arc and return whole; three knocks (F 816, 840, 864); both turn to the paper | A-PIC-3 | B1, S229, S230 |
| 0:38–0:38.5 | 912–923 | cut with state continuity. Re-staged by the editor: he carries the tripod back to the edge and sets it down (F 922); the boy steps up | A-PIC-4; trace.json `bridge_cell4_first_12_frames` | editor (S220 continuity) |
| 0:38.5–0:42.7 | 924–1023 | the boy lifts the mower, pushes it in, hesitates (F 954), lets go (F 960); gone at F 968; 18 frames of nothing; the crane leaves the ochre-side arc (F 986) and lands on the camera (F 1024) | A-PIC-4; passage F1, F2, F5 | B43, B3 (Ernst), S220 |
| 0:42.7–0:47.5 | 1024–1119 | the wordmark drops from the lower cusp to its place. He pushes the camera part-way in (F 1072–1112) and takes it back: nothing | A-PIC-4; passage F7 (type) | S241, B43 (partial rule) |
| 0:47.5–0:53 | 1120–1271 | he folds the camera, pushes, hesitates (F 1158), lets go (F 1162); gone at F 1170; 18 frames; the sheet leaves the green-side arc (F 1188); the boy has it (F 1224); the sentence drops to its place | A-PIC-4; passage F2 (sheet), F7 | B43, B3, S220, S241 |
| 0:53–0:55 | 1272–1319 | hard cut: the header is in place. The crane beats its wings on his arm; the sheet runs through its cut frames | A-PIC-5; SRC-CARD (header), SRC-BOSQUE | editor: B54 (this shot is the rebuild), S215 (chain c) |
| 0:55–0:58 | 1320–1391 | everything holds in the card's arrangement; 12-frame sound fade at the end | A-PIC-5 | S273 (B5 measured here) |

Sound, one mix (A-SND): 0:00–0:07 each world's own sound only (cell 1 stems). From 0:07 the two foraged beds (Broadway Limited for ochre, Mirror of America for green) are laid once to the end, loop phase as the cells had it; covered world −12 dB, both −6 dB under PAPER. Blows are the cells' act stems on logged acts. The third sound is recomputed for the whole film as the product of the two beds, gated by the trace, from F 697; +5 dB in the two unseen intervals. Longest gain ramp 4 frames; last fade 12 frames.

## What the editor changed from the cells as delivered

- **Cell 4 is rendered again here** from the current layers by its own `compose()`. Its delivered frames were made before cell 3's repair removed the stray third tripod leg from the shared piece; pasted in, the tripod would have changed shape at 0:38. The cell's entry precondition was re-checked on the current pieces (0 px outside the lens for the mower and for the folded kit; measured).
- **Cell 4's first 12 frames are re-keyed** so the figures start from cell 3's actual last trace row. Residual at the cut: see `records/edit_register.json`.
- **Sound levels**: the cells each scaled their own mix. Pasted end to end the beds stepped at every cut and the third dropped 10 dB at 0:38. All gains are now set once. The third sits at −22 dBFS at gain 1 before the film's overall gain (cell 3 used −17).
- **Not changed**: the 0:11 cut. The discs agree to 0.01 px but the figures jump from cell 1's source poses to cell 2's idle poses, and the mower is not visible in cell 2's first frames. Recorded as a jump cut.

## Editor's SCIONs

| SCION | run as | where | result |
|---|---|---|---|
| B54 Provenance Graph | file hashes, used/generated edges, crop boxes, rights; one shot rebuilt from records | `records/provenance.json` | frames F 1391 and F 918 rebuilt from layers, traces and the card only: byte-identical to the build (measured). No independent audit critic: unknown |
| S183 Derivation Ledger | entities, activities, handmade, rejected | `records/ledger.json` | written by the build, not after it |
| S215 Chain of Reference | three frames (F 24 man, F 300 boy, F 1300 crane), each link checked, losses recorded | `records/chain.json` | archive pages recorded but not fetched |
| S273 Constraint Proof Studio | each bar condition as constraint, check, measured result | `proofs.json` | see below |
| S274 Instruction Foundry | briefs as issued beside what was delivered | `records/briefs.json` | two of four cells failed their critic; nothing promoted |
| S198 Discriminating Experiment Engine | seven experiments with falsifier and outcome | `records/experiments.json` | one stronger wording falsified (replay leaves BLACK); cut continuity falsified at 0:11 |
| S127, S123 | film-level edit register; one interval record per cut between cells | `records/edit_register.json` | shot-level rows stay in `cells/two-shots/register.json` |
| S220 | the cuts between cells checked as intervals with state continuity | `records/edit_register.json` | discs continuous at all four; figures not at 0:11 |

## Cast SCIONs not enacted, or enacted only in part

- **B30 SAM 2**: not enacted. No SAM model is installed; all cut-outs are cv2.grabCut, thresholds and hand polygons.
- **B31 Alpha Matting**: in part. No matting solver; alpha is a trimap ramp. Its literal edge-band test fails in cell 1 (87 of 117 rows).
- **B45**: contact shadows not enacted (the card has none).
- **B1 Gilliam, B3 Ernst**: the independent gag critic and the alternate final beats were not done.
- **S013**: a simulated two-object graph; no physical objects, no spectator.
- **S210, S214, S229, S230**: no independent paths or critic; the same builder ran the code and the render. Whether the third sound is perceived as belonging to the empty lens is unknown.
- **S123, S220, S241, S127**: their historical inquiries (Kino-Fot pages, Deleuze's examples, Mitchell's distinctions, source contexts) were not carried out; only the operative parts were run.
- **Editor**: I read the editor SCIONs' instruction files for their state units and proof rules, not every section in full. None had the independent critic it asks for.

## Declared missing or weak

- The man is under 320 px tall from about 0:27 (cells 3 and 4), lowest 287 px. B4 does not hold for that reason.
- The crane's wing beat is hand-animated from one frame; wing, cloth, step and rattle sounds are synthesized noise.
- The mower does not read as one object in cell 2 and is mostly hidden by the arc when it is let go.
- The BLACK hold (5.6 s) and the middle of cell 4 are the stillest passages.
- Cell folders still hold unreferenced layers (`cells/two-shots/layers/STALE.txt`) and r0 clips.
