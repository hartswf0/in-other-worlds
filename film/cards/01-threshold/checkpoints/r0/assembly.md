# Assembly — card 01, The Threshold

film.mp4: 960x960, 24 fps, H.264 + AAC, 64.0 s, 1536 frames. Built by `build/film.py`; proofs by `build/proofs.py` (results in `proofs.json`).
Nothing was played in real time with sound. Picture statements are from decoded frames; sound statements are level measurements.

## Sequence

| time | frames | what happens | ledger ids | SCIONs enacted there |
|---|---|---|---|---|
| 0:00-0:12 | 0-287 | KNOCK. The man knocks three times on the disc's rim (fist, fist at the close station, flat hand), leans his hat to it, gives up. Hard cuts at 94 and 134. | el:man, el:bed, hm:stage, hm:knocks, hm:cloth | B2 Reiniger (hinged rig), S237 Boundary Atlas (collision records), S224 Mechanic Contract (knock, enter) |
| 0:12-0:15 | 288-359 | The boy walks in, becomes a contour as he crosses the ring line, sets his hands on the rim. The man stands. | el:boy, el:man, el:bed, hm:steps | B114 (the disc never transformed), B45 |
| 0:15-0:20.5 | 360-491 | RUN A. He pushes; the ring goes under the black; nothing opens. The man knocks once (frame 468), stopped. | el:boy, el:man, hm:knocks, hm:steps | S054 Twin Bench, S091 Forking History, B45 Occlusion (disc in front), B2 + S224 (man's knock) |
| 0:20.5 | 492 | HARD CUT BACK to the identical frame (0 difference before encoding). | | S091 (both histories kept in the cut) |
| 0:20.5-0:26 | 492-623 | RUN B. The same push; the lens opens as bare paper; 12 frames of silence from frame 531; the boy goes into the lens and is not shown. The man knocks at the same frame of the run (600), stopped, with the opening behind the disc. | el:boy, el:man, hm:knocks | S054, S091, B45 (ring in front, lens holdout) |
| 0:26-0:40 | 624-959 | CALL. Whistle; child puts a hand on the edge; two women come; one stops and steps back, one walks into the lens, is absent, comes out as a contour; whistle again; child looks at us. The man takes his fist off, lifts his head at the first whistle, lets it sink. | el:child, el:women, el:whistle, el:man, hm:steps | B48 State Machines, B25 (typed inputs, replayable trace), S153 Practice Based Drama, S097 Builder Language Game |
| 0:40-0:54 | 960-1295 | LAW. The dive, twice, the ring turned in between by the boy; then the car crosses the lens from the ring side. The man stands. | el:diver, el:boy, el:car, el:man, hm:steps | S084 Force Display, S239 Rule Invention, S217 Emergent Possibility, B5 Norstein (planes, parallax) |
| 0:54-1:00 | 1296-1439 | CODA. The registered mark, lens and ring side empty. The man lifts his head, raises his fist, knocks at the same rim point (118 degrees), is stopped at frame 1366, and holds on the edge. One knock, then no sound. | el:man, hm:stage, hm:knocks, hm:cloth | B2 Reiniger (same puppet), S224/S237 (knock() recomputed: stopped at edge, enter() refused), mark 71 |
| 1:00-1:04 | 1440-1535 | Hard cut. The mark alone with the card's own type (matte of the plate crop, Lanczos). | hm:stage, hm:type | S273 (final hold measured against ref/geometry.json) |

## What the editor changed in the cells' pictures (and why)

- One man through the whole film. Cell twins used a held still as a stand-in and cells call and law had no man. The stand-in is removed and the knock cell's puppet is posed through frames 288-1439 by `build/film.py`. All 42 distinct poses were committed through `World.move()` (0 rejected, 0 matte pixels inside the disc, joint gap 0); the contact pose is the result of a fresh `World.knock()` call (measured).
- He knocks once in each run of the push, on the same schedule (pose lists identical in A and B; first frames still identical). This puts a figure in run B's last hold, which the twins critic found empty.
- Nothing else in the cells' frames is altered: no re-timing, no grading, no blend frames. Sound is the four cell tracks end to end plus three handmade knocks and coda cloth.

## Backbone results (details and labels in proofs.json)

- Lens holdout on the decoded file: 1005 lens-open frames, 0 failures, worst deviation 10 (measured). Ring interior: 0 failing frames (measured).
- Push twice: decoded first frames differ by 0.08 mean; overlap luminance 31.6 after run A, 241.9 after run B (measured).
- Final hold: disc and ring fits within 1 px of ref/geometry.json; disc IoU 0.999 on the part outside the ring (measured). Against the plate itself the lens of the film is wider than the drawn lens: the plate's lens is narrower than the overlap of the two fitted circles (measured, recorded in amendments.md).
- Cuts: no run of three blend-like frames (measured).
- A1 (advisory) FAILS in one window: while the light woman is in the lens the first whistle is still sounding (drop 6 dB); after the whistle ends that window is digital silence. The other four windows drop by more than 99 dB (measured, not listened to).
- A3 (advisory, perceptually judged by the editor from 240 px strips, not blind): the stopped fist reads as a dark block brought up to the rim and held there; the dark woman's stop is barely legible at that size (dark on black); the child strip was produced but not looked at by the editor: unknown.
- S198: a frames-only reader script (last six seconds removed) found the returning frame (360 and 492), the same motion for 45 frames and opposite ends, a region that nothing occupies (the lens, centroid 523,397), and photographic area on the black side only. It did NOT confirm "someone is refused": it found the man's reaches to the edge at frames 66, 94, 164, 468, 600 and 1366 but could not separate him cleanly from other figures. Questions 5-7 were not answered. No blind person or model read the frames in this step: that half of B1 is unknown.
- Matte audit (B29, B31): figures in matte_audit.json. Worst: cell call child, 21 of 154 mattes have detached pieces. The editor re-cut nothing. No alpha-matting solver was run. SAM 2 is not installed (B30).

## Cast SCIONs not enacted, or only partly, and why

- B30 SAM 2: no model installed; GrabCut and hand masks used.
- B31 Alpha Matting: edge check only; no matting solver run.
- S274 Instruction Foundry: instructions and returns recorded with hashes; no instruction was authored or tested by the editor.
- S198: one experiment with a script reader; no independent blind reader.
- B25 Rive: no touch input or hit areas (a film); typed-input state machine and replay only (cell call).
- B48: no live player; circumstances change by the second whistle and the alternative profile.
- B114 Niu Lai: no primitive-built animals or voice; the fixed gate, stepped operations and locked stations only.
- B5 Norstein: no diffusion or fog (would be a filter); planes, parallax, occlusion only.
- B2 Reiniger: photographic hinged cut-out, not a backlit silhouette; no operator page.
- S054: one twin pair, not a benchmark; the judge is the maker's script.
- S237: no game probe or filmed comparison. S217: prior not naive (stated by the cell).
- Cell call r1 has no critic verdict in the record given to the editor; the verdict on file is for r0 (fail).
