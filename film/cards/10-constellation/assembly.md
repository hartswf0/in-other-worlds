# Card 10, The Constellation: assembly (checkpoint r0)

film.mp4: 60.54 s, 1453 frames, 960x960, 24 fps, H.264 + AAC, 6.84 MB (measured, build/checks.json A4). Hard cuts only. Built by `python3 build/film.py`; checked by `build/checks.py`, `build/rebuild_shot.py`. Nothing here was watched in real time or listened to; readings of the picture are from frames.

## Sequence

| Time (s) | Film frames | Segment | Ledger IDs | What is on screen | SCIONs enacted there (by the cell unless marked) |
|---|---|---|---|---|---|
| 0.00-12.29 | 0-294 | A four-sheets | SEG-A, SHOT-A-*, LAYERS-four-sheets, SRC-a1ae303e, 6022db06, cd47717f, 814e3e9c, 46874a7c (sound) | 36 cut-outs in a torrent on four sheets, two holds (policeman's palm stops a band; child's palm slides down one), three arrangements, four pieces of line apart | B4 Mouris (torrent built; naming test not run), S120, S121, S046 |
| 12.29-24.29 | 295-582 | B drawn-trail | SEG-B, SHOT-B-1..8, LAYERS-drawn-trail | the marker fist lays a line through three photographs; the band runs out, is pulled, slips twice; ring left open | S118 (replayable trail), S095 (two traversals stored), B18 (style contract and tip tracking only) |
| 24.29-40.29 | 583-966 | C held-ring | SEG-C, SHOT-C-A..H, LAYERS-held-ring, BAND, SRC-34d15d69 | climber takes the line; marker hand joins the ring; heave; child lets go (cell frame 245, film frame 828); ring sprung; child returns (film frame 913); round | B20, B26 (Python scene graph), S195 (ablations), S269 (96 runs counted) |
| 40.29-53.04 | 967-1272 | D four-views | SEG-D, SHOT-D-V1..X2, LAYERS-four-views, BAND | the same logged interval from the policeman, the fist, the child and the men; the unaltered 1947 frame with a man stepping out of it; the variant order | B53, S248, S233, S012 |
| 53.04-54.54 | 1273-1308 | W card-framing wide (editor) | SHOT-W-card-framing, BAND, LAYERS-held-ring | cell C's logged frames 348-383 re-staged at the card's framing: the ring finishes coming round, where the card's ring is | B54, S183 (this shot is rebuilt from ledger.json alone, 36 of 36 frames hash-equal) |
| 54.54-60.54 | 1309-1452 | K card (editor) | SHOT-K-card, SRC-plate | hard cut: ring and four flat discs from ref/geometry.json; the card's own type lifted from the plate crop at its positions; held | S273 (B5 geometry measured) |

Sound, one track (ledger SOUND): the four cells' tracks end to end (their foraged clip sound and handmade band pitches), then for W the four stretches of band as pitches from the log, and for K the card's four arcs (110, 261, 134.4, 149.6 Hz) struck once at the cut and left to ring over a low paper tone. Ramps of 4 ms at each cut.

## What the editor changed in the cells
- Cell D was rebuilt once more with its own build.sh on cell C's final stage.py (sha256 c2a0963c...), as its maker asked. Its json logs are regenerated; **its proof.md was not rewritten and is out of date** against them. The earlier outputs are in sources/editor/d-before/ (git-ignored).
- Cell D's marker sound under V2 was changed from clip 2.0-4.2 s to 3.2-4.15 s, and cell B's marker track from 0-4.42 s to 0-3.25 s, so that no stretch of 1 s or more of the 4.4 s marker clip sounds twice. Cell B's clip.mp4 was re-muxed (picture untouched).
- The four clip-r0.mp4 files were moved into each cell's superseded/ folder (git-ignored), not deleted.
- No cut-out was re-cut by the editor. No frame of a cell was altered; no dissolve was added.

## Departures from plan.json (S274: the cell briefs are the instruction set)
1. W1 is not "firemen on a hose". The 1947 clip shows men firing pistols; no hauling footage was found in the cache. Cells A, B and D show the row of men as what they are; cell C and the last wide shot use a climber from another film as the hauler. **The first world therefore changes identity between scenes**, and the film uses five picture sources where the card has four worlds. This is the largest departure and is not repaired.
2. The band's rest shape is not the card circle (cell C, amendments.md): it is round only under the four holds.
3. Roundness is measured against a circle fitted each frame, not the card circle.
4. Cell C's wide framing is 288 card px across, not the card's 361; the editor's last wide shot is at the card framing.
5. Cells A and B draw their own bands and stages; only C, D and W share cell C's band. "Cell C owns the shared cut-outs" holds for C, D (in part) and W only; A, B and D keep their own cut-out folders.
6. Running time is 60.5 s against the brief's 58 s (cells A and D are longer than their slots).
7. Cell B puts photographs across the open line, so the reserved inside is not bare there.

## Bars (measured half, build/checks.json; chain.json maps each bar to its support)
- B2: over 12% for 84 consecutive frames after release, peak 17.7%; under 2% before the heave and from cell frame 367 after the return; change over 13 frames. **Fails two clauses**: 5.4% during the heave while four hold; the return close shot is 1.5 s, not 2 s.
- B3: 176 decoded film frames (wide shots of C with the ring closed, and W): mean difference from paper at most 1.34 per channel, 0 cut-out pixels inside. Cell B departs (item 7).
- B5: last shot ring centre off by 0.33% of r, radius by 0.11%; discs within 2.6% in position and radius; colours within 2 per channel; type rows within 0.9 card px. Size order in the wide shots not judged by a reader.
- A1: lowest half second -48.8 dBFS; no source stretch of 1 s or more used twice, by the sound logs (largest reuse 0.95 s). What the tracks contain is unknown.
- A2: 46% close work; longest single framing 6.0 s (the card).
- A4: film passes. **The folder fails**: about 52 MB not git-ignored before the checkpoint copy, about 59 MB with it.
- B1, B6: unknown. No reader was run.

## SCIONs given to the editor
- B54 Provenance Graph, S183 Derivation Ledger: run. ledger.json, 53 nodes, no broken parent link; shot W rebuilt from it alone (build/rebuild_check.json). Limit: for cells A, B and D the per-layer masks and transforms stay in the cell ledgers and logs, which the film ledger hashes and points to.
- S215 Chain of Reference: run as chain.json (elements back to archive pages; bars to frames and logs).
- S273 Constraint Proof Studio: measured half run (build/checks.py). Recognition half not run.
- S198 Discriminating Experiment Engine: **prepared only** (experiments.json, frames-reader/). The pre-assembly test of each cause and the three-reader test of B1 and B6 were not run: the editor has no tool that starts a fresh reader.
- S274 Swarm System Instruction Foundry: only the departures list above. No instruction was compiled or tested.
- B29 GrabCut: used by every cell (cv2.grabCut). B30 SAM 2: no model installed, not used. B31 Alpha Matting: **not run** in any cell or by the editor; every matte is binary.
- The editor did not read the SCION instruction files in full during this run; the entries above describe what the scripts do, not conformance to those texts.

## Cast SCIONs not enacted, and why
- B4 Mouris: the spoken-word pivot is not enacted; the naming test was not run.
- B18 Cartoon Saloon: painted textures, turn sheets, rig and style critic are not enacted.
- B26 PixiJS: no GPU stage; a Python scene graph stands in.
- B20 Toon Boom Harmony: no Harmony project; a written node graph and exposure sheet in scene.json.
- S120, S121, S046, S118, S095, S248, S233, S012, S195, S269, B53: run by their cells to the extent each cell's proof.md states; none was re-run by the editor, and cell D's are regenerated logs with a stale proof.md.
