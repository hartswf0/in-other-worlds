# Card 06, The Bridge: assembly (checkpoint r0)

film.mp4: 960x960, 24 fps, H.264 + AAC, 58.0 s, 1,392 frames, 4.8 MB (measured, ffprobe). Built by `python3 build/ending.py && python3 build/film.py`; measured by `build/proof.py`; ledger by `build/ledger.py`. Nobody played the film in real time with sound. Pictures were judged from contact sheets of stills; sound from measured levels only.

## Sequence

| time (s) | frames | segment | what is on screen (from frames) | ledger nodes | SCIONs enacted there |
|---|---|---|---|---|---|
| 0.0-3.0 | 0-71 | bank | Green disc; unaltered print of children crossing a log, its own sound | SRC-0f8a091e, SCENE-bank | B53 |
| 3.0-10.0 | 72-239 | bank | Close: two shoes walk to the cut edge; the leading foot reaches over bare paper, finds nothing, comes back | SRC-f97abd9f, FEET, SCENE-bank | S073, S215, B29, B31 |
| 10.0-11.0 | 240-263 | bank | WIDE: green disc with flat, legs at the edge, ochre disc, nothing between | STAGE, SCENE-bank | |
| 11.0-14.0 | 264-335 | proposal | Close on ochre: a print of a house drawing; a hand with pencil traces it in ink | SRC-3a48bbc4, SRC-c3c494ef, HAND, SCENE-proposal | S062 |
| 14.0-20.0 | 336-479 | proposal | The ink house is dragged left stroke by stroke, crosses the gap, is spent into two edges set on the green flat's corners | HAND, STAGE, SCENE-proposal | B7, S022 |
| 20.0-22.0 | 480-527 | proposal | WIDE: both discs and the slack span, no hand | STAGE | |
| 22.0-32.9 | 528-789 | step | Close on the green flat: toe test, then the shoe comes down on the line; the line goes down under it, the heel behind lifts, the foot is pulled back; the line settles | FEET, BAND-C, SCENE-step | B33, S260, S212, S001 |
| 32.9-35.0 | 790-839 | step | WIDE in SLACK: feet home, small hand print at the ochre end | HAND, SCENE-step | |
| 35.0-37.9 | 840-909 | haul | Close: hand takes the span end and hauls; both lines rise and draw in to the card's curve | HAND, BAND-D, RUN-haul, SCENE-haul | B9, S240 |
| 37.9-42.0 | 910-1009 | haul | Close: the same step; the line holds; the walker goes out on the top line | FEET, RUN-haul | B35, S234 |
| 42.0-45.7 | 1010-1096 | haul | The pull eases, the line deepens into a V under the shoe; the hand hauls; he comes up | RUN-haul | S240 |
| 45.7-49.0 | 1097-1175 | haul | He walks on, steps onto the ochre disc; the hand lets go | RUN-haul | |
| 49.0-51.0 | 1176-1223 | ending | Close on the ochre end: the hand is drawn off right frame by frame; the feet start to walk off | FEET, HAND, RUN-haul, ENDING | (editor) |
| 51.0-54.0 | 1224-1295 | ending | Mid: the feet walk right across the ochre disc and out of frame; span in the card's curve | ENDING | (editor) |
| 54.0-58.0 | 1296-1391 | ending | WIDE, the card: two discs, two lines, paper, and the card's own type; held 4 s | STAGE, SRC-plate, ENDING | S273 (B5 measured) |

Sound, one track: each cell's own mix under its own pictures (clip sound first, band tone from that cell's simulation, footfalls on its contact frames), joined with a 6 ms declick; ending: shoes clip sound carried on, footfalls on the six contact frames of the ending gait (two fall after the feet have left the frame), band tone at the last simulated pull (131 Hz), lowered under the card. Lowest half-second level -47.1 dBFS, none below -50 (measured on the mix before AAC).

## Editor's SCIONs

- **B29 GrabCut, B31 Alpha Matting (run, audit only):** `build/matte_audit.json`. Seven shoe frames and five hand frames were re-cut independently with cv2.grabCut seeded from the delivered matte, and compared. Shoes: IoU 0.84 to 0.92 against the delivered cut, mean alpha difference in the edge band 0.10 to 0.20. Hand: IoU 0.95 to 0.98. Cut-out RGB equals the decoded source frame (0.0 mean abs difference). These are agreement figures between two cuts; there is no ground-truth matte. No cut-out was replaced. The trouser cuffs were not re-cut: three different trouser treatments remain (bank, step, haul).
- **B30 SAM 2:** not installed, not used.
- **B54 Provenance Graph, S183 Derivation Ledger (run):** `ledger.json`, 22 nodes, 65 edges, validated by `build/ledger.py` (`build/ledger_check.json`: acyclic, every non-source node has parents, transforms and a matching file hash, the film's only roots are the four clips and the plate). Cell-level detail stays in each cell's ledger.json, which the film ledger hashes.
- **S215 Chain of Reference (run):** `chain.json`, for the feet, the hand and the span, with what each link preserves, adds and discards.
- **S273 Constraint Proof Studio (half run):** rule compliance is measured in `build/proofs.json`. The recognition half is prepared, not run: silent textless frame run A and the control run B (first try holds) are in `readers/`. No reader has seen them.
- **S198 Discriminating Experiment Engine (run as preregistration only):** `experiments.json`, written before any reader run, lists nine answers that would count against the film.
- **S274 Swarm System Instruction Foundry (run):** `readers/reader-instruction.md`, `readers/critic-instruction.md`; results file says NOT RUN.

## Bars at r0 (editor's figures)

- B1: unknown (no reader run). No type before frame 1296 (structurally verified: the type layer is composited only in the last shot).
- B2: from the cells, not re-measured: slack step sinks 13.6 world px (cell step), taut step 1.92 px (cell haul), ratio 0.13 to 0.14. Not met as written in one respect: the two cells run different band programs (cell haul uses a copy of cell step's r0 band), and cell step's own critic found the shoe hovering above the sagging line.
- B3: in the ending, 0 cut-out alpha inside the neck. By the mask as written the card frame itself measures 19.3 percent (the frozen mask reaches into the ochre disc and counts steep ink); with the disc excluded and a 1.8 px inset, 0.65 percent, still above 0.5. Fails as written; see amendments.md.
- B4: ledger validates; all editor joins are hard cuts (frame after each join differs from the one before by 34 to 92 levels and from the next by under 2); feet 180 distinct cut-outs, hand 137 (cell figures).
- B5: disc centres and radii within 0.31 world px, lines within 0.25 px RMS, paper, green, ochre within 3 levels; ink reads 33 levels light as the median of thresholded 5 px strokes after H.264 (the ink is stage.INK exactly in the lossless frame). Hold 4.0 s.
- B6: format met; 66 detected picture cuts; sound continuous; committed folder about 47 MB without ignored folders, checkpoint r0 included (limit 50).

## Cast SCIONs not enacted by the editor, and why

- B30 SAM 2: no model installed.
- S073, S062, S001 in full: see plan.json `not_enacted`; enacted in part by cells bank, proposal, step.
- B33, B9, B35, B7, S022, S260, S212, S240, S234, B53: enacted in the cells (see each proof.md), not re-run by the editor; the ending re-uses cell haul's ARAP hand rig and MLS cloth unchanged.
- S273 recognition test and the S198 experiment itself: prepared, not executed.

## Not reconciled (declared)

- The walker's trousers change look at 22 s and again at 35 s (paper-margin print, creased print with turn-ups, torn-top print). The shoes are the same cut-out set throughout.
- Cell step's WIDE (32.9-35 s) shows the hand as a small dark print laid as in proposal r0; proposal r1 ends WIDE with no hand.
- Cell step runs band.py r1 (rigid sole); cell haul runs a copy of r0.
- The cell scenes enter the film as their encoded clips (one extra H.264 generation), not re-rendered from layers.
- In the ending the feet walk at the ochre bank's floor level across the disc and leave by the frame edge; the footage has no such walk to the right (gait copied from cell haul's swing).
