# Card 04, The Open World: assembly (checkpoint r1, first repair)

film.mp4: 47.9 s, 1150 frames, 960x960, 24 fps, H.264 + AAC, 6.36 MB. Built by `build/film.py` (r0 script kept as `build/film_r0.py`). Hard cuts only; no dissolve, no picture fade; the two plan moves are continuous camera moves over a collage; the sound fades over its last half second. Nothing was watched in real time or heard: every statement is from decoded frames, sample levels or records. "Hall" and "street" name beds by their place in the film; their content is unverified.

Order to rebuild: `python3 build/fitring.py; python3 build/film.py 24; python3 build/prove.py; python3 build/ledger.py; python3 build/proofs.py; python3 build/r1_notes.py`.

## What r1 changes, against the r0 review

- Sides: P2 and X1 put the knocker's cut-out outside the ring and the row inside it, in plan, and move from one to the other across the stroke. Inside wide shots have green to the frame edge; outside shots keep the paper round the flat. The knocks bulge the inside face (handmade shading at the mirrored contact point, on cell 2's knock times).
- Arms and cut: the cell's top-down slits are painted out; two cuts start at the hands 12 frames after a majority of arms is up (cell 2's gate, measured counts), halt through the arms-down shot H3 (cut 381.5 px on all 30 frames) and finish in H5. H3 is earlier footage placed there by the editor; the gain is authored.
- First slide from the grip only (source f98 on). Shot O shows the same measured travel from outside, in front of the man who knocked.
- Geometry: X2 shows the piece leaving the frame in plan directly after the slide.
- Cell 4: trimmed to the cleaner frames, seam removed, closer framing for the toddler with the post above his head taken out; longest fixed framing now 4.3 s (G1).
- Walker cut. Tones above 13.5 kHz removed. 3 s end card.
- Not done: the knocker walking in; a visitor approaching in plan; hand-traced clean-up of knocker, youth and boy mattes; fresh readers; rights at source.

## Sequence

| time (s) | film frames | seg | what is on screen | ledger ids | SCIONs enacted there |
|---|---|---|---|---|---|
| 0.00-1.00 | 0-23 | P1 | plan: the closed ring, whole | ED-ring.py, ED-wall.py, SRC-hall | none |
| 1.00-2.67 | 24-63 | P2 | plan collage: the man outside the right flank, the row inside the ring; one continuous move in to the man | SRC-knocker, SRC-hall, ED-ring.py | editor: staging only |
| 2.67-13.67 | 64-327 | K | outside: the man slaps and pounds; wall flexes, stays shut (cell 1 complete) | CELL-c1-knock-clip, SRC-knocker, SRC-hall | B25 (in part), S107 with broadcast control, S245 permission table (counterfactual as trace) |
| 13.67-15.67 | 328-375 | X1 | plan collage: one continuous move from the man outside, across the stroke, to the row inside | SRC-knocker, SRC-hall | editor: staging only |
| 15.67-17.83 | 376-427 | H1 | inside: the row, arms down; the knocks bulge this face of the wall | CELL-c2-show-of-hands-clip, SRC-hall | S202 silence test (arms down, no cut) |
| 17.83-19.67 | 428-471 | H2 | inside: arms up; after 12 frames of majority two cuts start at the hands and run up | same, CTRL-shut | B22 gesture gate (in part), S005 switchboard |
| 19.67-20.92 | 472-501 | H3 | inside: arms down (earlier frames, re-ordered by the editor); the cuts halt | same | gate holds below majority (editor re-order, declared) |
| 20.92-22.83 | 502-547 | H4 | inside, close: arms, hats, notebooks go up | same | B22 (in part) |
| 22.83-24.67 | 548-591 | H5 | inside: arms up; the cuts run on to the top; the panel is free | same | S202 decision record |
| 24.67-25.29 | 592-606 | S1 | inside: the boy has the panel edge in his hand and pushes (from the grip, source f98) | CELL-c3-slide-clip, SRC-boy, STREAM-push1 | B11 (in part), S203 gate; editor S215 chain (source f110 falls here) |
| 25.29-26.75 | 607-641 | O | outside: the man, head dropped; the panel in front of him slides away on the measured stream; bare paper | SRC-knocker, STREAM-push1, ED-wall.py | B11 stream replayed from the other side |
| 26.75-27.96 | 642-670 | S2 | inside: both hands on the edge, second push, open | CELL-c3-slide-clip, SRC-boy | B11, S099 records |
| 27.96-29.21 | 671-700 | X2 | plan, close on the right flank: the freed piece goes out of frame | ED-ring.py, SRC-el | none (authored constant speed) |
| 29.21-29.71 | 701-712 | E0 | inside: the opening, empty | CELL-c4-another-comes-in-clip, SRC-el | none |
| 29.71-30.71 | 713-736 | E1 | schoolgirls come through (cut before their matte widens) | same, SRC-girls | B16 slot and contact (in part), S140, S141 |
| 30.71-32.42 | 737-777 | E2 | the young man comes through | same, SRC-youth | same |
| 32.42-33.58 | 778-805 | E3 | closer: the toddler, palm up at the jamb, turns, looks at us, does not cross | same, SRC-toddler | S141 (the invitation declined) |
| 33.58-34.58 | 806-829 | E4 | the opening, empty | same | none |
| 34.58-38.88 | 830-932 | G1 | inside: the boy walks the far panel open; nobody comes | CELL-c5-second-gap-clip, SRC-boy, STREAM-push2 | B40 (in part) |
| 38.88-40.12 | 933-962 | G2 | the second opening, nobody | same | S017 (records only) |
| 40.12-42.67 | 963-1023 | G3 | plan: left piece slides out on push2 | same | B40 replay on the plan ring |
| 42.67-43.67 | 1024-1047 | G5 | plan: two gaps, nobody | same | S243 (records only) |
| 43.67-44.92 | 1048-1077 | Z1 | the ring at the card's size and place, two gaps, nobody, no type | ED-ringfit.json, SRC-el | none |
| 44.92-47.92 | 1078-1149 | Z2 | the same with the card's three lines of type | SRC-plate, ED-ringfit.json | none |

Sound per segment is in `build/edl.json` ("sound"): cells carry their own tracks cut with the picture; P1-P2 the 1937 clip low-passed; X1 cell 2's first 48 frames; S1-O-S2 cell 3's track running unbroken (not in sync on S1); X2, Z1, Z2 the El clip laid end to end.

## Editor's SCIONs

- B29 GrabCut, B31 Alpha Matting: audit only, `matte_audit.json`. The editor cut no matte. No matting solver was run anywhere. The audit flags the deliberately unmatted plate; it finds no full plate among the figure layers, and records from frames that source background survives in every cell. The B4 matte clause is not met.
- B30 SAM 2: not installed, not used.
- B54 Provenance Graph, S183 Derivation Ledger: `ledger.json` (81 entities hashed from disk, 8 activities, 101 edges; validator: acyclic, no missing hash, film inputs unchanged since assembly). The cells' frame ranges and operations are their makers' assertions; only their files are hashed here.
- S215 Chain of Reference: `chain_of_reference.json`, source frame 110 of the boy's push through matte, edge track, stream, panel transform and its film frame in shot S1. The opening measured in the film frame is 401 px; stream travel times the constant predicts 400.9 px.
- S273 Constraint Proof Studio: `proofs.json` "blocking": each condition as a rule test and a separate reading test, against three controls measured on their files (the SHUT branch has 0 paper pixels in the slit columns where the film has 5532; the broadcast wall does not move where the live wall does; the authored-curve slide from the cell record). Every reading test is unrun.
- S274 Swarm System Instruction Foundry: `proofs.json` "cells" and "editor": per SCION the primitives, proof, hashed artifacts and the cell critic's verdict. The editor did not re-run the cells' proofs.
- S198 Discriminating Experiment Engine: `experiments.json`: five silent, textless 24-frame runs cut from the film, each with its question and the answers that would count against the film, fixed before any reading. Not run again in r1: the editor has no means to call a fresh reader; the runs were re-cut from the r1 film (frames-editor/run_*.jpg). The two r0 blind readings are the only readings and they are of r0. Outcome recorded as inconclusive, not as confirmation.

## Cast SCIONs not enacted, or enacted only in part

- B30 SAM 2: no model installed.
- B22 Character Animator: no live input, lip sync or gaze; the gesture is counted from 1937 footage.
- B11 Video Puppetry, B40 Physical Tabletop Capture: no tabletop, camera or puppeteer; the performance is the real wall tracked in 1940 footage. In cell 5 the first stream is not replayed on screen.
- B25 Rive: no Rive tool; the machine runs at build time.
- B16 JibJab: no landmark alignment, viewer or operator page.
- S005: no live audience; the Kinoautomat protocol is not reconstructed.
- S099: the blind A/B of measured against authored slide was not run.
- S107, S099, S203, S243, S245, S202, S017, S140, S141: the historical inquiries these instructions ask for were not carried out; only their records, operations and proofs on this film's material.
- Cell 4's outside shot of the man walking in was not built; r1 shows him before the opening (shot O) but not crossing.
- S017 and S243 in cell 5 are records only; nothing of them is on screen. The overhead walker is cut.

## Against the frozen bar (r1)

- B1 unknown: no reader has seen r1. The r0 readers gave (a) and (c) and not (b); r1's plan shots, hand-anchored cuts and outside shot are aimed at (b) and are untested.
- B2 not met in full: settle within 12 frames holds for isolated blows only; the 6 px clause now covers only grip frames (cell record 37 of 37 in the first slide; 69 of 79 in the second, worst 15 px); SHUT control exists; visitors still appear in the opening by hard cut.
- B3 not met in full: final 3 s met (0 non-paper inside the ring and across the band, measured on r1); second opening empty from the hold on, but the boy stands before it while making it; residue still rides with the young man and the girls.
- B4 not met: mattes (see matte_audit.json, an audit of the cells' layers, not re-cut in r1). No run under 24 distinct frames is repeated in r1 (the walker loop is gone); the El sound clip is 3.2 s laid end to end.
- B5 measured part met: IoU 0.965 (fitted ring), gap rows 382-443 against 383-442, colours within 2 units, three lines of type. Fresh judgement owed.
- B6 met structurally; `proofs.json` "r1_repairs" lists what was and was not done.
- A1: three scales and more; no framing over 8 s. A2: format met, 47.9 s, 6.36 MB; quietest 100 ms -50.6 dBFS, no stretch below -60; committed folder 43.9 MB (measured) after `.gitignore` additions for superseded clips and sample layers; above 15 kHz the track is at -65.6 dB mean. A3, A4 not judged by a fresh critic.
