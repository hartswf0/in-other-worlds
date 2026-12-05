# Assembly — card 01, The Threshold (branch-global: re-edit of r2 after the two global critics)

film.mp4 (branch-global/): 960x960, 24 fps, H.264 + AAC, 37.79 s, 907 frames, 2 149 048 bytes (measured, ffprobe). Built by `branch-global/build/film.py`,
which renders the r2 timeline and encodes only the ranges in its EDIT list. Changes, timecoded before and after, are in `changes.md`.
Nothing was played in real time with sound.

## Sequence (branch-global)

| time | r2 frames | camera | what happens |
|---|---|---|---|
| 0:00-0:03.0 | 40-112 | wide | KNOCK: the man raises his fist and raps three times at one rim point (118 deg), and the lean begins. |
| 0:03.0-0:07.8 | 294-410 | wide | RUN A of the push: the ring slides under the disc; dull stop; slip; arms drop. |
| 0:07.8 | 462 | wide | HARD CUT BACK to the identical frame (pre-encode max abs diff 0 between 294 and 462). |
| 0:07.8-0:11.9 | 462-560 | wide | RUN B: the same push; the lens opens as bare paper. |
| 0:11.9-0:22.7 | 640-898 | medium, 1.4x on (508, 412) | CALL: the child's hand at the lens edge; whistle; the light woman crosses, the dark one halts at the edge and steps back; contour in the ring; the child looks at us; whistle again. |
| 0:22.7-0:26.4 | 960-1049 | wide | LAW: the first dive. |
| 0:26.4-0:30.6 | 1068-1170 | wide | LAW: the ring turns; the same dive ends otherwise. |
| 0:30.6-0:33.8 | 1224-1300 | wide | CODA: three raps at the same point, stopped; hard cut on the fist at the rim. |
| 0:33.8-0:37.8 | 1366-1462 | wide | END CARD, unchanged (type from ref/card.png, the plate V057 crop), 4.0 s. |

Sound: one continuous grain bed of the foraged optical-track hiss under the whole film, so there is no digital zero (silencedetect -60 dB/0.2 s: none). Body sounds are
still gated out while a body is in the lens. Compressor plus gain gives -23.3 LUFS, LRA 13.5 LU, peak -5.4 dBFS (measured). No speech.

Checks re-run in film_trace.json: man 0 rejected moves, 0 matte px inside the disc; boy 0 px inside ring or disc; px under the man not paper 0;
run A and run B first frames identical before encoding. proofs.py was NOT re-run for this branch.

---

The r2 assembly this branch was cut from follows, unchanged (its times refer to the 60.9 s r2 film).

# Assembly — card 01, The Threshold (r2: branch B, from checkpoint r1, promoted)

film.mp4: 960x960, 24 fps, H.264 + AAC, 60.9 s, 1462 frames. Built by `build/film.py` (with `build/push.py`); proofs by `build/proofs.py` (results in `proofs.json`). Cells call and law in `cells/` are the branch-B copies (re-run in `branch-b/cells/`, copied here at promotion; their r1 state is in `superseded/r1/cells/`); cells knock and twins are unchanged.
Nothing was played in real time with sound. Picture statements are from decoded frames; sound statements are level measurements.

## Sequence

| time | frames | what happens | ledger ids | SCIONs enacted there |
|---|---|---|---|---|
| 0:00-0:12 | 0-287 | KNOCK. One wide station. The man lifts his head, raises his fist and raps three times at ONE rim point (118 degrees): contact, two exposures of recoil (38 and 66 px off the rim), contact. Every contact is the identical pose and carries a handmade knock. The fist stays on the rim and his head leans in for 1.8 s. Three more raps; 2 s listening. Three harder raps (recoil to 100 px); listening; the arm falls to his side. No open hand anywhere. The ring stands 10 px from the disc. | el:man, el:bed, hm:stage, hm:knocks, hm:cloth | B2 Reiniger (hinged rig), S237 Boundary Atlas and S224 Mechanic Contract (the cell's records; knock() and enter() recomputed by the editor, every pose through the collider) |
| 0:12-0:19 | 288-455 | RUN A of the push, unchanged from r1. | el:boy, el:man, el:bed, hm:steps | S054, S091 (cell records describe the first staging; not re-run on this push), B45, B114 in part |
| 0:19 | 456 | HARD CUT BACK to the identical frame, unchanged from r1. | | S091 |
| 0:19-0:26 | 456-623 | RUN B, unchanged from r1: the lens opens as bare paper, 12 frames of silence. | el:boy, el:man, hm:steps | S054, S091, B45 |
| 0:26-0:40 | 624-959 | CALL (branch re-run of the cell runtime and renderer). Whistle; the child puts a hand on the edge; two women come, the dark one waiting just behind the light one. The light one walks into the lens; the dark one follows, reaches the lens edge and halts on the tick the other is wholly gone (cell tick 64, film frame 752), stands three ticks, steps back 42 px. The light one comes out as a contour; whistle again; she walks on; the child looks at us. Silent while she is in the lens. | el:child, el:women, el:whistle, el:man, hm:steps | B48, B25 in part, S153 in part, S097 in part (all four re-tested in the branch: cells/call/build/tests_output.txt) |
| 0:40-0:50 | 960-1197 | LAW (branch re-render, cell frames 0-237). The dive; the contour boy walks the rim and the ring turns a quarter turn, a black bar on the ring line turning with it; the same dive ends otherwise. The film leaves the cell here: the second turn and the car are not in the film. | el:diver, el:boy, el:man, hm:mark, hm:steps | S084 in part, S239 in part, B5 in part. S217: its filmed transfer body (the car) is NOT in this branch |
| 0:50-0:57 | 1198-1365 | CODA. The registered mark, lens and ring side empty. The man raps three times at the same rim point, is stopped each time, keeps his fist there and leans in, lets the arm fall, stands. Hiss bed, knocks and cloth run to the cut. | el:man, el:bed, hm:stage, hm:knocks, hm:cloth | B2, S224/S237 (knock() recomputed: stopped at edge; enter() refused) |
| 0:57-1:01 | 1366-1461 | Hard cut. The mark alone with the card's own type; the hiss bed continues and fades in the last half second. The type is FORAGED from the project plate; the plate's origin and licence are unknown. | hm:stage, el:type (src:plate-V057), el:bed | S273 |

## What branch B changed, and why

See branch-b/branch.md and branches.md. In short: the knock is three quick raps at one point, repeated, with listening holds, and the open palm is gone; the car is out; the coda is completed with sound to the cut; the dark woman halts at the edge when the other vanishes; the ring carries a mark that turns.

## Backbone results (details and labels in proofs.json)

- Format: 960x960, 24 fps, H.264 + AAC, 60.92 s, 1462 frames, 2800614 bytes (measured, ffprobe).
- Lens holdout on the decoded file: 990 lens-open frames, 0 failures, worst deviation 11 (measured). Ring interior: 0 failing frames, worst dark fraction 0.055 (measured); the ring mark lies outside the ring interior.
- Push twice (unchanged from r1): decoded first frames (288 and 456) differ by 0.04 mean, 0 before encoding; lists identical over 168 frames; overlap luminance 26 after run A, 242 after run B (measured).
- Final hold: disc fit [407.5, 404.1, 228.4], ring fit [621.4, 397.1, 216.7] against ref/geometry.json (measured, within 1 px). Against the plate itself the film's lens is still wider than the drawn one (recorded, not repaired).
- Cuts: no blend-like frame runs (measured).
- A1 (advisory): pass. Windows: lens opens (push run B) frames 472-484 drop 99 dB; light woman in the lens (call) frames 708-780 drop 117 dB; diver in the lens (law) frames 996-1012 drop 96 dB; diver in the lens (law) frames 1142-1158 drop 96 dB (measured on the decoded track, not listened to).
- The man: 42 distinct poses in the film, 0 moves rejected by the collider, 0 matte pixels inside the disc, joint gap 0 (measured, film_trace.json checks). 12 knock events: 9 in the knock, 3 in the coda, all at 118 degrees.
- Cell call (branch re-run): 16 tests pass, 0 fail (cells/call/build/tests_output.txt). The dark woman is in state stop from tick 64; the light woman's photographic pixel count reaches 0 at tick 64 (render_log.json; measured).
- Cell law (branch re-render): 22 tests pass, 0 fail (cells/law/build/tests_output.txt). The mark starts 20 degrees below 3 o'clock so that it does not sit on the row where the cell's test measures the ring line.
- A3 (advisory, perceptually judged from frames by the branch editor, who knows the film; not blind): see branch-b/branch.md.
- S198 script reader: finds the repeated action and the photograph/outline split; still reads the man as "unclear" and does not find the untouched region (its frame window is the r1 one). The branch editor ran no blind reader; the later independent review preferred this branch to r1, but its written verdict is not stored here, so the perceptual half of B1 stays recorded as unknown in proofs.json.
- Matte audit (B29, B31), ledger (B54/S183), chain of reference (S215), instruction record (S274): in proofs.json and ledger.json. SAM 2 not installed (B30); no matting solver run.

## Cast SCIONs not enacted, or only partly, and why

- B30 SAM 2: no model installed; GrabCut and hand masks used.
- B31 Alpha Matting: edge check only; no matting solver run.
- S274 Instruction Foundry: instructions and returns recorded with hashes; no instruction was authored or tested by the editor. The cell critics' own outputs are not on disk; their verdicts are known only from the r1 editor's summary.
- S198: one experiment with a script reader. Blind readers read r0 and r1. The branch was then reviewed independently and beat r1 (stated by the review stage; the written verdicts are not stored in this folder, only the working frames in frames-reader-b-1, frames-reader-b-2, frames-critic-branch-b).
- B25 Rive: no Rive tool, touch input or hit areas; typed-input state machine and replay only.
- B48: no live player.
- B114 Niu Lai: only the fixed gate and stepped operations, in the editor's push.
- B5 Norstein: no diffusion or fog; planes, parallax, occlusion only.
- B2 Reiniger: photographic hinged cut-out, not a backlit silhouette.
- S054 / S091: the cell's judge and fork.json describe the first staging and were not re-run on the r1 push that is in the film; the push's record is film_trace.json.
- S237: no game probe or filmed comparison. S084: no force feedback and no participant. S239: the source section was not read. S217: the prior was not naive; the unlisted outcome was found and tested with the car in the cell, but the car is cut from this branch, so the film does not show it.
- S153: two agents and one practice; the branch adds one declared rule (the decliner follows to the edge and steps back). S097: one word, not four.
- Cells call and law as re-run here have no critic verdict; their tests were re-run by the branch editor only.
