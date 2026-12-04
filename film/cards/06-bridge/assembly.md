# Card 06, The Bridge: assembly (checkpoint r1, repair of r0)

film.mp4: 960x960, 24 fps, H.264 + AAC, 60.92 s, 1,462 frames, 4.78 MB (measured, ffprobe). Built by `python3 build/span.py && python3 build/film.py`; measured by `build/proof.py`; ledger by `build/ledger.py`; reader sheets by `build/film.py --control && build/readers.py`. Nobody played the film in real time with sound. Pictures were judged from contact sheets of stills; sound from measured levels only.

## Sequence

| time (s) | frames | segment | what is on screen (from frames) | ledger nodes | SCIONs enacted there |
|---|---|---|---|---|---|
| 0.0-3.0 | 0-71 | bank (cell clip) | Green disc; unaltered print of children crossing a log, its own sound | SRC-0f8a091e, SCENE-bank | B53 |
| 3.0-10.0 | 72-239 | bank (cell clip) | Close: legs walk to the cut edge; the leading foot reaches over bare paper, finds nothing, comes back | SRC-f97abd9f, FEET, SCENE-bank | S073 (in part), S215, B29, B31 |
| 10.0-11.0 | 240-263 | bank WIDE (editor) | The card's framing, no span: the walker shifts his weight at the edge | RIG-step, FRAMES-editor | (editor) |
| 11.0-14.0 | 264-335 | proposal (cell clip) | Close on ochre: a print of a house drawing; a hand with pencil traces it in ink | SRC-3a48bbc4, SRC-c3c494ef, HAND, SCENE-proposal | S062 (in part) |
| 14.0-20.0 | 336-479 | proposal (cell clip) | The ink house is dragged left stroke by stroke, crosses the gap, is spent into two edges | HAND, STAGE, SCENE-proposal | B7, S022 |
| 20.0-22.0 | 480-527 | proposal WIDE (cell clip + editor) | Both discs and the slack span; the walker laid in at the edge, shifting | SCENE-proposal, RIG-step | (editor) |
| 22.0-32.9 | 528-789 | step (cell clip, as delivered) | Close on the green flat: the shoe comes down on the line; the line goes down under it, the back heel lifts, the foot is pulled back, the line springs back; a toe test | FEET, BAND, SCENE-step | B33, S260, S212, S001 (in part) |
| 32.9-34.0 | 790-815 | W1 WIDE (editor) | Slack span, walker shifting at the edge; no hand print | RIG-step, FRAMES-editor | (editor) |
| 34.0-38.3 | 816-919 | M, the haul (editor) | ONE shot, no cut: walker waiting left, both lines, hand right. The nib draws the end wall down the ochre rim (830-845), hooks its middle (846-853) and pulls it right into a V (854-907, 2.25 s, 138 screen px) while both lines rise and draw in | RIG-haul, SPAN-RUN, ONEBAND | B9 (rig re-used), B35 (cloth re-used) |
| 38.3-43.7 | 920-1047 | S2, the second step (editor) | The first step's camera, prints and commanded foot path; the line does not go down | RIG-step, SPAN-RUN, ONEBAND | B33, S001 (cell step's player re-run at tension 1) |
| 43.7-47.0 | 1048-1126 | X two-shot (editor) | He goes out on the line; at 45.9 s the nib travels back toward the rim and the line goes down under him | RIG-haul, SPAN-RUN | B9, B35 |
| 47.0-47.9 | 1127-1149 | X close (editor) | Both shoes in the V | RIG-haul, SPAN-RUN | |
| 47.9-50.6 | 1150-1214 | X two-shot (editor) | The hand hauls again (from 1150); the line comes back up under him with hand and walker both in frame; he steps on | RIG-haul, SPAN-RUN | B9, B35 |
| 50.6-53.4 | 1215-1281 | X arrival (editor) | He steps onto the ochre disc (51.5, 52.7 s); the nib lifts and the V's ink draws back into the two corners (from 52.9 s) | RIG-haul, SPAN-RUN | |
| 53.4-56.9 | 1282-1365 | ending (editor) | Close, then mid: the feet walk right across the ochre disc and out of frame; the hand has gone off right | RIG-haul, FRAMES-editor | (editor) |
| 56.9-60.9 | 1366-1461 | card (editor) | WIDE, the card: two discs, two lines, paper, the card's own type; held 4 s | STAGE, SRC-plate, FRAMES-editor | S273 (B5 measured) |

Cuts: 13 made by the editor (frames 240, 264, 528, 790, 816, 920, 1048, 1127, 1150, 1215, 1282, 1318, 1366), all hard (measured: the frame after each cut is far from the one before and close to the one after); the rest are inside the cell clips. No dissolve anywhere.

Sound, one track: each cell's own mix under its own pictures to 32.9 s. From there, made in build/film.py: the shoes clip's sound under the walker (looped from different offsets per segment), the Caught Mapping clip's sound under the haul shot, a band tone pitched by the simulated pull (32 to 145 Hz), a creak from the pull's rate of change, pencil noise from the nib's speed, footfalls on simulated contact frames; lowered, not removed, under the card. Lowest half-second level -47.1 dBFS, none below -50 (measured on the mix before AAC).

## What the repair changed, against the review's list

1. **The haul is one unbroken shot** (816-919) holding both lines, the walker and the hand. The nib travels 18 world px (138 screen px) over 54 frames while tension goes 0 to 1 (largest step 0.028 per frame) and the waist gap closes from 47.7 to 10.1 world px. Measured: build/proofs.json `haul`.
2. **The second step is the first step again.** Same player (cells/step/play.py: commanded toe path identical, max difference 0.0), same camera and prints (cells/step/build/render.py), one band program (cells/step/band.py r1 through build/oneband.py; the slack take re-run on it reproduces cell step's saved take with 0.0 difference). Slack: sink 13.6 world px, recoil on screen 2.1 s, no line motion before touch, largest single-frame change 10 percent. Taut: sink 3.18 px (ratio 0.23), line moves 1.76 px (ratio 0.13). Shoe bounding box at least 334 px (slack) and 340 px (taut) while on the line. B2 measured: pass.
3. **The dip.** The pull slips at frame 1102, the line under the standing foot is more than 1 px down for 1.46 s (1117-1151), deepest 3.8 world px; the hand hauls from 1150 and the line is back by 1179, in the two-shot. The free foot is now set down where it is (no pass back behind the other leg). The whole event runs 3.2 s. It is shallower than r0's 8.4 px because this is the one band program (load spread over 9 px).
4. **B3.** Measured on every lossless frame the editor holds curves for (857 frames) with the amended mask (amendments.md, editor item 1): worst 0.06 percent, no frame over 0.5 percent; smallest gap between the lines 7.4 world px; no cut-out alpha inside the neck. By the frozen mask as written 612 of those frames fail, the card itself at 24.8 percent (the mask reaches into the ochre disc). The door notch at 18.6-19.6 s was not cleared (proposal cell not re-rendered).
5. **Blemishes.** The hand print is no longer in any WIDE. The two-shot is framed so the print's straight right edge is off screen. No shoe sliver, no ochre sliver, no green sliver at frame edges in the editor's shots (from frames). Trousers: the step renderer and the haul renderer both run the leg out of the top of the frame; the bank close shots keep their own print with a paper margin.
6. **End mark.** Curves are stage.TOP/BOT unchanged; line weight 2.8 world px as on the plate; the green flares at the chord corners; lines run on under both discs so they meet the rims without butt ends. Stage anchors were not re-derived (stage.py is frozen). B5 measured: pass (discs within 0.31 px, lines within 0.26 px RMS, colours within 3 levels, hold 4.0 s).
7. **Frozen wides.** 10-11 s and 20-22 s now carry the walker shifting his weight; longest run of still frames before the card is 15 frames.

## Editor's SCIONs

- **B29 GrabCut, B31 Alpha Matting (audit only; no matting run, no cut-out replaced):** `build/matte_audit.json`. Seven shoe frames and five hand frames were re-cut with cv2.grabCut seeded from the delivered matte and compared. Shoes: IoU 0.84 to 0.92, mean alpha difference in the edge band 0.10 to 0.20. Hand: IoU 0.95 to 0.98. Cut-out RGB equals the decoded source frame. These are agreement figures between two cuts; there is no ground-truth matte. The cuffs and fingers were not re-cut.
- **B30 SAM 2:** not installed, not used.
- **B54 Provenance Graph, S183 Derivation Ledger (run):** `ledger.json`, 23 nodes, 58 edges, validated by `build/ledger.py` (`build/ledger_check.json`: acyclic, every derived node has parents, transforms and a matching file hash, the film's only roots are the four clips and the plate).
- **S215 Chain of Reference (run):** `chain.json`, for the feet, the hand and the span, with what each link preserves, adds and discards.
- **S273 Constraint Proof Studio (measured half run; recognition half prepared, not run):** `build/proofs.json`. Reader material in `readers/`: run A, control run B (first try holds), the haul strip and the two-step strip. No reader has seen them.
- **S198 Discriminating Experiment Engine (preregistration only; no experiment run):** `experiments.json`, rewritten for r1 before any reader run, with the r0 outcome recorded.
- **S274 Swarm System Instruction Foundry (instructions written; no run by the editor):** `readers/reader-instruction.md`, `readers/critic-instruction.md`, `readers/results.md` (r0 readers summarised; r1 NOT RUN).

## Bars at r1 (editor's figures)

- B1: unknown (no reader has seen r1). No type before frame 1366 (structurally verified).
- B2: measured, pass (see 2 above). Declared: the taut line rests 9 world px lower at the landing point, so the same command touches 21 frames later.
- B3: passes by the amended mask, fails by the frozen mask as written (see 4 above).
- B4: ledger validates; editor's cuts hard; 181 distinct shoe cut-outs and 69 distinct hand cut-outs in the editor's segments (cells: 180 and 137); no ARAP triangle inverted; protected area change at most 2.7 percent.
- B5: measured, pass.
- B6: format met (60.9 s, 4.78 MB); shot scales change 13 times at the editor's cuts; the longest stretch without a cut is the 8x close of the slack step (9.25 s, not a wide); sound continuous; folder about 49 MB without git-ignored folders (limit 50), both checkpoints included.
- A1: 0.18 world px RMS to the card's curves at the end of the haul, no correction.
- A2, A3, A4: unknown for r1.

## Cast SCIONs not enacted, or enacted only in part, and why

- B30 SAM 2: no model installed.
- S073, S062, S001: in part only (plan.json `not_enacted`).
- S240 Plan Action Difference Engine, S234 Operative Description Lab: run by cell haul on its own scene (cells/haul/proof.md). That scene is no longer in the film and they were not re-run on the editor's crossing. The editor's run keeps an event log and one control branch (no second haul: the walker stays down) in build/span_run.json, which is less than S240 asks.
- B9, B35: cell haul's rigs are re-used unchanged; their proofs are cell haul's.
- B7, S022, S260, S212, B53: enacted in the cells, not re-run by the editor.
- S273 recognition test and the S198 experiment itself: prepared, not executed.

## Declared, not reconciled

- Nothing shows why the tension stays in the span after the V's ink has drawn back and the hand has left.
- The bank close shots (3-10 s) have their own trouser print with a paper margin; the proposal's close shots on the green flat (18-20 s) show no walker.
- In the haul renderer both legs wear the right shoe, and the leg is the same print laid up to five times with a torn seam.
- Bank, proposal and the slack step enter as encoded clips (one extra H.264 generation).
- The walker's weight shift in the wides and his walk off the ochre disc are authored; the footage has no such moves.
- Each cell's failed first clip (clip-r0.mp4) was moved to cells/<cell>/superseded/, which is git-ignored, to keep the folder under 50 MB.
