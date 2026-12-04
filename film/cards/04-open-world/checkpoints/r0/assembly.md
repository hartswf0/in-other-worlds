# Card 04, The Open World: assembly (checkpoint r0)

film.mp4: 52.6 s, 1263 frames, 960x960, 24 fps, H.264 + AAC, 6.57 MB. Built by `build/film.py` from `build/edl.json`. Hard cuts only; no dissolve, no picture fade; the sound fades over its last half second. Nothing was watched in real time or heard: every statement below is from decoded frames, sample levels or records.

Order to rebuild: `python3 build/fitring.py; python3 build/film.py 24; python3 build/prove.py; python3 build/ledger.py; python3 build/proofs.py`.

## Sequence

| time (s) | film frames | seg | what is on screen | sound | ledger ids | SCIONs enacted there |
|---|---|---|---|---|---|---|
| 0.00-1.50 | 0-35 | P1 | plan: the ring, whole, one piece of green paper | hall of the 1937 clip, s 0-1.5, low-passed 380 Hz | ED-ring.py, ED-wall.py, SRC-hall | none (editor's handmade shot) |
| 1.50-3.00 | 36-71 | P2 | plan, close: the right flank, closed | same bed, s 1.5-3 | same | none |
| 3.00-14.00 | 72-335 | K | outside: the man slaps, listens, raps, turns, drops his head, pounds again; close on the palm; two plan shots of the ring with its right flank trembling; the wall stays shut | the same bed running on (s 3-14) with handmade knocks on the measured contacts | CELL-c1-knock-clip, SRC-knocker, SRC-hall | B25 state machine (in part), S107 signal and broadcast control, S245 permission table and counterfactual (trace only) |
| 14.00-23.58 | 336-565 | H | inside: row of backs, arms down, knocks go on (3.96 s); close: arms, hats, notebooks go up (1.9 s); the row with arms up, two slits run down the wall and free a panel | the hall's own sound, cut with the picture; dull handmade knocks | CELL-c2-show-of-hands-clip, SRC-hall, CTRL-shut | B22 gesture gate (in part), S005 switchboard with SHUT branch, S202 decision record |
| 23.58-27.50 | 566-659 | S | inside: the boy drags the freed panel; takes its edge and pushes; plan insert of the ring's right piece moving out; both hands on the edge, open | sync sound of the same frames; street rising with the measured opening | CELL-c3-slide-clip, SRC-boy, SRC-el, STREAM-push1, CTRL-ease | B11 tracked wall drives the panel (in part), S203 palace gate, S099 open-work records; editor: S215 chain |
| 27.50-36.46 | 660-874 | E | inside, one fixed plate: schoolgirls come through; the young man comes through; the toddler puts a palm up at the jamb, looks at us, does not cross; the opening stands empty | street; the young man's own sync sound | CELL-c4-another-comes-in-clip, SRC-girls, SRC-youth, SRC-toddler, SRC-el | B16 slot and contact (in part), S140 component registry and swap, S141 import rule |
| 36.46-40.75 | 875-977 | G1 | inside: the boy reaches to a line on the wall and walks the far panel open; nobody comes | sync sound; street | CELL-c5-second-gap-clip, SRC-boy, STREAM-push2 | B40 second stream (in part) |
| 40.75-42.00 | 978-1007 | G2 | the second opening, nobody (30 of the cell's 52 identical frames) | street | same | S017 score "open for no one", first realisation |
| 42.00-44.54 | 1008-1068 | G3 | plan: right gap already open; the left piece slides out and off frame on the recorded stream | sync sound replayed; street | same | B40 replay on the plan ring; S017 second realisation |
| 44.54-48.13 | 1069-1154 | G4 | tight plan at the right gap: the man from above walks through it and out of frame | street | CELL-c5-second-gap-clip, SRC-el | S243 the crossing as reader action |
| 48.13-49.13 | 1155-1178 | G5 | plan: the ring, two gaps, nobody | street | same | none |
| 49.13-50.38 | 1179-1208 | Z1 | the ring at the card's size and place, two gaps, nobody, no type | street (last 1.25 s of the El clip) | ED-ring.py, ED-ringfit.json, SRC-el | none |
| 50.38-52.63 | 1209-1262 | Z2 | the same with the card's three lines of type | street (first 2.25 s of the El clip), fading over the last 0.5 s | SRC-plate, ED-ringfit.json | none |

What the editor changed in the cells: the first 34 frames of cell 2 (two of its six arms-down knocks) and 22 identical frames of cell 5's empty hold and its 21-frame gap before the plan shot were cut; one fixed gain per cell on the sound (cell 1 -0.35 dB, cell 2 -3 dB, cell 4 +9.2 dB); 4 ms declicks at joins. Nothing was retimed, graded or blended. The cells are decoded from their rendered clips, so the picture has passed through H.264 twice.

## Editor's SCIONs

- B29 GrabCut, B31 Alpha Matting: audit only, `matte_audit.json`. The editor cut no matte. No matting solver was run anywhere. The audit flags the deliberately unmatted plate; it finds no full plate among the figure layers, and records from frames that source background survives in every cell. The B4 matte clause is not met.
- B30 SAM 2: not installed, not used.
- B54 Provenance Graph, S183 Derivation Ledger: `ledger.json` (81 entities hashed from disk, 8 activities, 101 edges; validator: acyclic, no missing hash, film inputs unchanged since assembly). The cells' frame ranges and operations are their makers' assertions; only their files are hashed here.
- S215 Chain of Reference: `chain_of_reference.json`, source frame 110 of the boy's push through matte, edge track, stream, panel transform and film frame 614. The opening measured in the film frame is 401 px; stream travel times the constant predicts 400.9 px.
- S273 Constraint Proof Studio: `proofs.json` "blocking": each condition as a rule test and a separate reading test, against three controls measured on their files (the SHUT branch has 0 paper pixels in the slit columns where the film has 5532; the broadcast wall does not move where the live wall does; the authored-curve slide from the cell record). Every reading test is unrun.
- S274 Swarm System Instruction Foundry: `proofs.json` "cells" and "editor": per SCION the primitives, proof, hashed artifacts and the cell critic's verdict. The editor did not re-run the cells' proofs.
- S198 Discriminating Experiment Engine: `experiments.json`: five silent, textless 24-frame runs cut from the film, each with its question and the answers that would count against the film, fixed before any reading. Not run: the editor could not call a fresh reader. Outcome recorded as inconclusive, not as confirmation.

## Cast SCIONs not enacted, or enacted only in part

- B30 SAM 2: no model installed.
- B22 Character Animator: no live input, lip sync or gaze; the gesture is counted from 1937 footage.
- B11 Video Puppetry, B40 Physical Tabletop Capture: no tabletop, camera or puppeteer; the performance is the real wall tracked in 1940 footage. In cell 5 the first stream is not replayed on screen.
- B25 Rive: no Rive tool; the machine runs at build time.
- B16 JibJab: no landmark alignment, viewer or operator page.
- S005: no live audience; the Kinoautomat protocol is not reconstructed.
- S099: the blind A/B of measured against authored slide was not run.
- S107, S099, S203, S243, S245, S202, S017, S140, S141: the historical inquiries these instructions ask for were not carried out; only their records, operations and proofs on this film's material.
- Cell 4's outside shot of the man walking in was not built.

## Against the frozen bar

- B1 unknown (no readers). B2 not met in full (settle shown for isolated blows only; the 6 px clause holds on grip frames only). B3 not met in full (final 3 s met: 0 non-paper pixels inside the ring and across the band; background residue rides with the visitors in the first opening; the boy stands before the second opening while he makes it). B4 not met (mattes). B5 measured part met: IoU 0.966, gap rows 382-443 against 383-442, colours within 2 units, three lines of type; the end ring was fitted to the card, the unfitted ring scores 0.840; fresh judgement owed. B6 met structurally.
- A1 not met (cell 4's plate runs 8.96 s). A2 format met; 52.6 s, not 62; no digital silence (minimum 100 ms level -50 dBFS), but the level steps by up to 19 dB inside the prologue bed, 13.6 dB into cell 2 and 8.9 dB into cell 4. A3, A4 not judged by a fresh critic.
