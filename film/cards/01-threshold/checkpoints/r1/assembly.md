# Assembly — card 01, The Threshold (revision r1)

film.mp4: 960x960, 24 fps, H.264 + AAC, 64.0 s, 1536 frames. Built by `build/film.py` (with `build/push.py`); proofs by `build/proofs.py` (results in `proofs.json`).
Nothing was played in real time with sound. Picture statements are from decoded frames; sound statements are level measurements.

## Sequence

| time | frames | what happens | ledger ids | SCIONs enacted there |
|---|---|---|---|---|
| 0:00-0:12 | 0-287 | KNOCK. One wide station throughout. The man knocks three times on the disc's rim (fist, fist, flat hand); after each contact the fist is thrown back 20 px and returns (two exposures); he leans his hat to the rim, gives up. The ring stands 10 px from the disc. | el:man, el:bed, hm:stage, hm:knocks, hm:cloth | B2 Reiniger (hinged rig), S237 Boundary Atlas (collision records of cell knock), S224 Mechanic Contract (knock, enter) |
| 0:12-0:19 | 288-455 | RUN A of the push. The boy, outside the ring at its lower trailing flank, shoves it toward the disc; he comes into frame as he pushes. The ring goes under the black. At registration it stops; three more plants are refused and his feet slip; his arms drop. The overlap is black: nothing has changed. | el:boy, el:man, el:bed, hm:steps | S054 Twin Bench, S091 Forking History, B45 Occlusion (disc in front), B114 in part (the disc never transformed, stepped moves) |
| 0:19 | 456 | HARD CUT BACK to the identical frame (0 difference before encoding). The first three push poses are held four frames each in both runs, with the same footfall sample. | | S091 (both histories kept in the cut) |
| 0:19-0:26 | 456-623 | RUN B. The same push from the same snapshot with the same action list. From first overlap (frame 472) the black is held out and the lens opens as bare paper, with 12 frames of silence. The boy stays outside. The stop makes no sound. | el:boy, el:man, hm:steps | S054, S091, B45 (ring in front, lens holdout) |
| 0:26-0:40 | 624-959 | CALL (cell frames, unaltered). Whistle; child puts a hand on the edge; two women come; one stops and steps back, one walks into the lens, is absent, comes out as a contour; whistle again; child looks at us. The mix is silent while she is in the lens (frames 704-775). The man stands. | el:child, el:women, el:whistle, el:man, hm:steps | B48 State Machines, B25 in part (typed inputs, replayable trace), S153 Practice Based Drama, S097 Builder Language Game |
| 0:40-0:54 | 960-1295 | LAW (cell frames, unaltered). The dive, twice, the ring turned in between by the contour boy; then the car crosses the lens from the ring side. Silent while a body is in the lens, and while the boy is carried into it. The man stands. | el:diver, el:boy, el:car, el:man, hm:steps | S084 Force Display, S239 Rule Invention, S217 Emergent Possibility, B5 Norstein in part (planes, parallax) |
| 0:54-1:00 | 1296-1439 | CODA. The registered mark, lens and ring side empty. The man lifts his head, raises his fist, knocks at the same rim point (118 degrees), is stopped at frame 1366, recoils, and holds on the edge. One knock, then no sound. | el:man, hm:stage, hm:knocks, hm:cloth | B2 Reiniger (same puppet), S224/S237 (knock() recomputed: stopped at edge, enter() refused) |
| 1:00-1:04 | 1440-1535 | Hard cut. The mark alone with the card's own type. The type is FORAGED from the project plate (its pixels, Lanczos-enlarged, used as a matte); it is not handmade and the plate's origin and licence are unknown. | hm:stage, el:type (src:plate-V057) | S273 (final hold measured against ref/geometry.json) |

## What the editor changed in r1, and why (review of r0 failed)

- The push did not read as a person's decision, and run A changed something (the boy entered the black). It is re-staged in `build/push.py` from the twins cell's mattes: the boy is 310 px tall, outside the ring, and the ring is moved only by a collider on his matte (structurally verified: the simulation never reads the hidden switch; 0 boy pixels inside ring or disc in any frame, measured). The cell twins frames are not in the film.
- The knock had a blurred close station and no impact. It is re-rendered wide from the cell's exposure sheet (the re-render reproduces the cell's own wide frames with mean difference 0.2, measured) with recoil poses solved by the rig's two-bone solver and committed through the collider (0 rejected).
- The man's mid-film arm raises are removed: he knocks at the start and in the coda only.
- Sound: silence gates while a body is in the lens (film frames listed in film_trace.json). The whistle is cut off when the woman enters.
- The plate is credited (credits.json, last entry) and recorded as foraged with unknown provenance.

Not repaired in r1 (each needs a cell re-run; see amendments.md): the stage ring re-fit to the plate; the dark woman at the lens edge; the law boy as the striped boy with a mark on the ring. The "diver patch at the left edge" was not found in the frames.

## Backbone results (details and labels in proofs.json)

- Lens holdout on the decoded file: 1064 lens-open frames, 0 failures, worst deviation 11 (measured). Ring interior: 0 failing frames (measured).
- Push twice: decoded first frames (288 and 456) differ by 0.04 mean; action, pose, contact and ring lists identical over 168 frames; overlap luminance 26 after run A, 242 after run B (measured).
- Final hold: disc and ring fits within 1 px of ref/geometry.json (measured). Against the plate itself the film's lens is wider than the drawn one (plate 445-614, film 407-633 along one row; measured; not repaired).
- Cuts: no blend-like frame runs (measured).
- A1 (advisory): every lens window is now digital silence in the decoded track; the window in which the contour boy is carried into the lens follows a half-second that is already silent, so its drop is 0 dB by arithmetic; the other five drop by more than 90 dB (measured, not listened to). Mean level -28.6 dB, peak -4.5 dB.
- A3 (advisory): not re-judged blind in r1. From frames, by the editor: the boy's shove, slip and dropped arms are legible at 400 px; the fist's recoil is a 20 px throw-back of a dark block; the woman's stop is as in r0 (weak).
- S198: the script reader (frames only, last six seconds removed) confirms an untouched region at the lens and photograph on the black side only. In r1 it did NOT find the push as the repeated action (it locked onto another returning frame late in the film) and its "man kept out" test read "unclear". Two independent blind readers were run by the review on r0, not on r1: unknown for r1.
- Matte audit (B29, B31): figures in matte_audit.json. Nothing re-cut by the editor. No alpha-matting solver was run. SAM 2 is not installed (B30).
- B54/S183 ledger.json, S215 chain of reference, S274 instruction/return record: in proofs.json and ledger.json.

## Cast SCIONs not enacted, or only partly, and why

- B30 SAM 2: no model installed; GrabCut and hand masks used.
- B31 Alpha Matting: edge check only; no matting solver run.
- S274 Instruction Foundry: instructions and returns recorded with hashes; no instruction was authored or tested by the editor.
- S198: one experiment with a script reader; the blind readers of r0 belong to the review, and none has read r1.
- B25 Rive: no Rive tool, touch input or hit areas (a film); typed-input state machine and replay only (cell call).
- B48: no live player; circumstances change by the second whistle and the alternative profile.
- B114 Niu Lai: no primitive-built animals or voice; in r1 only the fixed gate and stepped operations remain, in the editor's push.
- B5 Norstein: no diffusion or fog (would be a filter); planes, parallax, occlusion only.
- B2 Reiniger: photographic hinged cut-out, not a backlit silhouette; no operator page.
- S054: one twin pair, not a benchmark; the cell's judge was the maker's script and was not re-run on the r1 staging.
- S091: the 1941 source text was not retrieved; the fork record for r1 is the editor's trace (film_trace.json push), the cell's fork.json describes the first staging.
- S237: no game probe or filmed comparison; one alternate implementation only for S224.
- S084: no force feedback and no participant. S239: the source section was not read. S217: the prior was not naive (stated by the cell).
- S153: two agents and one practice. S097: one word (the whistle), not four.
- Cell call r1 (the version in the film) has no critic verdict; its four SCION claims rest on the maker's proof alone.
