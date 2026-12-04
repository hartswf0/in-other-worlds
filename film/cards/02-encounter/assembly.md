# Assembly — card 02, The Encounter — r2 (branch A promoted over r1)

Editor, 2026-12-04. Built by `build/film.py` (picture, encode, sound, mux) with `build/shots.py` (the camera), checked by `build/records.py`, page by `build/page.py`.
Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody played the film in real time with sound.

r2 is branch A, promoted by the promotion editor on 2026-12-04 after it beat checkpoint r1 in independent review (see `branches.md`; the reviewers' written verdicts are not stored in this folder). The picture and sound code is the branch's; only output paths were changed, and the film was rendered again from `build/` in the card folder (comparison with the branch render: `branches.md`). Where the text below says "the branch" or "branch A" it means this revision.

Branch A tests one explanation of the gap that persisted through r0 and r1 (the two acts of letting go could not be seen as acts or causes): **dosage**. Nothing was re-made; time was moved. 60 frames were taken out of the BLACK deadlock and given to the two yields, each of which now has its own close shot (52 and 56 frames) with a held hesitation before the step and a hold after the flip. The cell boundary between cells 2 and 3 moves from F 600 to F 540 (appended to `amendments.md` at promotion; plan.json is not touched). The film is still 58.0 s, 1392 frames, and every frame from F 708 on is byte-identical to r1 before encoding (measured, `checks.json`). Branch files: `build/film.py`, `build/shots.py`, `build/check.py`, `build/docs.py`, `trace.json`, `checks.json`; as a branch it wrote only in `branch-a/`; as r2 the same scripts write `film.mp4`, `poster.jpg`, `trace.json`, `checks.json` in the card folder and intermediates in `sources/film/`. `build/docs.py` is the one-time patch that made these documents from r1's and was not run again. `build/records.py` and `build/page.py` were not re-run for r2: `proofs.json` and `records/` in the card folder still describe r1 (copies also in `superseded/r1/`, with r1's `trace.json`; r1's render intermediates are in `sources/superseded-r1/film/`).

r1 repaired r0 after an independent review that did not pass it. The film is assembled from the cells' layers, renderers and traces, not from their mp4s. The film is assembled from the cells' layers, renderers and traces, not from their mp4s. Frame numbers are film frames (F) at 24 fps. Ledger ids: `SRC-*` and `A-*` are in `records/ledger.json`; `F1…`, `H1…`, `CLIP-*` are rows of the named cell's `ledger.json`. "close O" and "close G" are camera shots at scale 2.2 on the ochre or the green crescent with its arc and the lens; they are rendered again from the source cut-outs, not enlarged from frames.

## Sequence

| time | F | shot | what is on screen | made from (ledger ids) | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00–0:07 | 0–167 | four close shots, hard cuts at 60, 108, 144 | A1 the man walks right with camera and tripod; B1 the boy pushes the mower left; A2 he sets the tripod down; B2 the boy stops, head tips back | A-PIC-1; two-shots CLIP-MAN, CLIP-BOY, CLIP-BEDG | B29, B31 (in part), S127, S123 |
| 0:07–0:11 | 168–263 | wide | both discs at card scale, each moving only with its inhabitant; they touch at one point on F 248 | A-PIC-1; A-SND | S127, S123 |
| 0:11–0:11.5 | 264–275 | wide | cut between cells (jump in the figures) | A-PIC-2 | S220 (interval record) |
| 0:11.5–0:12.5 | 276–299 | close O | he winds up and shoves; the overlap goes OCHRE on the impact (F 288) | A-PIC-2; who-is-in-front F1 | B45, S013 |
| 0:12.5–0:15.25 | 300–365 | wide | he shoves five more times; the boy is driven back | A-PIC-2 | B45, S013, S214 |
| 0:15.25–0:16.25 | 366–389 | close G | the boy shoves; GREEN on the impact (F 372) | A-PIC-2; who-is-in-front F2 | B45, S013 |
| 0:16.25–0:19.8 | 390–475 | wide | the boy's advance; four exchanges (F 444, 452, 458, 462); both shove on one frame: BLACK (F 466), held 10 frames | A-PIC-2; SRC-CARD-B | B45, S013, S214, S210 |
| 0:19.8–0:20.7 | 476–495 | close O | the man strains; slips (F 480) and recovers (F 490) | A-PIC-2; editor slips | S013 (state edited by the editor, logged) |
| 0:20.7–0:21.5 | 496–515 | close G | the boy strains; slips (F 500) and recovers (F 510) | A-PIC-2 | — |
| 0:21.5–0:22.5 | 516–539 | wide | both slip once more (F 518, F 528) | A-PIC-2 | — |
| 0:22.5–0:24.5 | 540–587 | wide | cut between cells, state continuity. He straightens (24 frame-by-frame mattes) | A-PIC-3; the-third-opens F1; SRC-CARD-B (BLACK fill to F 621) | B1 (Gilliam) |
| 0:24.5–0:26.7 | 588–639 | close on the whole ochre disc and the lens (scale 2.0) | **the man's yield.** He lowers the camera onto the tripod (blow F 592) with his hand on it; the hand comes off and drops to his side (F 596–601); he lifts his head and stands, 8 frames with no key of his changing (F 602–609); one step back of 48 px, 96 px on screen, leaving the camera standing (F 610–622); on his footfall the overlap goes GREEN (F 622); he looks up; the shot holds 18 frames after the flip | A-PIC-3; branch keys `YM` in build/film.py | B1, S229 |
| 0:26.7–0:29 | 640–695 | close G | **the boy's yield.** Still pushing (strain F 640); he lifts his head (F 648–653); stops and stands, 10 identical frames (F 654–663); walks back 35 px, 77 px on screen, taking the mower off the arc (F 664–676); on his footfall the overlap is PAPER (F 676) and stays; the shot holds 20 frames after the flip; the third sound starts | A-PIC-3; branch keys `YB`; A-SND | B1, S229, S230 |
| 0:29–0:29.7 | 696–711 | wide | the empty lens between the two, 12 frames; he steps up and grips the tripod (F 708) | A-PIC-3 | S229 |
| 0:29.7–0:32.7 | 712–783 | close O | he thrusts the tripod at the lens: cut at the arc, back whole. He reaches: arm cut at the arc, back whole | A-PIC-3 | B1 |
| 0:32.7–0:33.8 | 784–811 | close G | the boy drives the mower in: its front is cut at the arc; he pulls it back whole | A-PIC-3 | B1 |
| 0:33.8–0:35.5 | 812–851 | close O, wide, close G | he knocks alone (F 816); the boy knocks alone (F 840): no burst | A-PIC-3 | S229, S230 |
| 0:35.5–0:38 | 852–911 | wide | both knock on one frame (F 864): the burst; both freeze; heads turn | A-PIC-3 | S229, S230 |
| 0:38–0:39 | 912–935 | wide | cut between cells. Re-staged bridge; the boy lifts and turns the mower | A-PIC-4; trace.json bridge | S220 |
| 0:39–0:40.7 | 936–975 | close G | he pushes the mower in, hesitates (F 954), lets go (F 960); gone at F 968; empty hands | A-PIC-4; passage F2 | B43, S220 |
| 0:40.7–0:41 | 976–983 | wide | nothing drawn in the lens (the 18-frame interval runs F 968–985) | A-PIC-4 | S220 |
| 0:41–0:43 | 984–1031 | close O | the crane leaves the arc on his side (F 986), he recoils, it reaches him and hovers (F 1024); the wordmark starts out under the cusp | A-PIC-4; passage F5, F7 | B43, B3 (Ernst), S241 |
| 0:43–0:44.5 | 1032–1067 | wide | the wordmark lands at its card position; he grips and lifts the camera | A-PIC-4 | S241 |
| 0:44.5–0:46.7 | 1068–1119 | close O | he pushes the camera part-way in, stops, takes it back, sets it down: nothing. He looks at the paper and waits (F 1112–1119) | A-PIC-4 | B43 (partial rule) |
| 0:46.7–0:47.2 | 1120–1131 | wide | he folds the camera down | A-PIC-4 | — |
| 0:47.2–0:49 | 1132–1175 | close O | he carries the folded camera in front of himself to the rim, hesitates (F 1158), lets go (F 1162) with open hands held; gone at F 1170 | A-PIC-4 | B43, S220 |
| 0:49–0:49.5 | 1176–1187 | wide | nothing drawn in the lens | A-PIC-4 | S220 |
| 0:49.5–0:51.3 | 1188–1231 | close G | the sheet comes out of the arc torn edge first; the boy backs off and takes it (F 1224); the sentence starts out under the cusp | A-PIC-4; passage F2 (sheet), F7 | B43, B3, S241 |
| 0:51.3–0:52 | 1232–1247 | wide | the sentence lands at its card position; the crane has landed on his held-out arm (F 1204) | A-PIC-4 | S241 |
| 0:52–0:53 | 1248–1271 | close G, close O | the boy with the sheet; the man with the crane on his arm | A-PIC-4 | — |
| 0:53–0:55 | 1272–1319 | wide | hard cut from the close shot: the header is in place. The crane beats its wings on his arm; the sheet runs through its cut frames | A-PIC-5; SRC-CARD, SRC-BOSQUE | editor: B54 (rebuild of F 1391), S215 (chain c) |
| 0:55–0:58 | 1320–1391 | wide | everything holds in the card's arrangement; 12-frame sound fade | A-PIC-5 | S273 (B5 measured here) |

Sound, one mix (A-SND): 0:00–0:07 each world's own sound only (cell 1 stems). From 0:07 the two foraged beds are laid once to the end; covered world −12 dB, both −6 dB under PAPER. Blows: cell 2's act stems re-laid in the runs of rows the branch keeps; cell 3's blows laid from the film trace by the cell's own rule, so each sits on the logged act as re-timed (camera set down F 592, footfalls F 622 and F 676); one foraged blow on each of the four logged slips. Cell 4's blows are the cell's stems as built for its first staging and are NOT all on logged acts: the blow at F 1068 falls on a camera cut, the blow at F 1024 on the crane reaching the man (not a landing), and the cell's handmade stem has a wing burst at F 1060. The third sound is the product of the two beds (plus, before 0:38, the product of the two blow tracks), gated by the trace, from F 677. Handmade wing bursts follow the crane's down-strokes. Longest gain ramp 4 frames; last fade 12 frames. Measured for the branch: mix -26.0 dBFS RMS, peak -2.0; quietest half second of the decoded film -33.4 dBFS; third -240.0 dBFS with either bed muted.

## What branch A changed, against the gap that persisted in r0 and r1

| in r1 | in branch A | evidence |
|---|---|---|
| BLACK held 194 frames (F 466–659) | 156 frames (F 466–621); cell 2 rows 212–227, 248–263, 284–301 and 326–335 are not in the film; two short slips that fell in them are gone | structurally verified (trace.json `cell2_rows_kept`) |
| man: 12 frames from the cut to the flip, 6-frame slide of 40 px, cut away 6 frames after | 52-frame shot; hand on the camera, hand off, 8 held frames, 12-frame step of 48 px (96 px on screen), flip on the footfall, 18 frames after it in the shot (the last 12 identical) | measured (trace keys, frame hashes) |
| the close shot cropped him at the frame edge when he stepped back | camera OY: scale 2.0, the whole ochre disc and the whole lens in frame; the camera stays on the tripod and he is seen to leave it | perceptually judged (from frames) |
| boy: 36 px slide in the wide shot | 56-frame close G shot; head lifts, 10 identical frames, 12-frame walk back of 35 px (77 px on screen) with the mower coming off the arc, flip on the footfall, 20 frames after it (the last 8 identical) | measured; perceptually judged (from frames) |
| one-frame fill swap on FOOTFALL_YIELD | kept | structurally verified: every overlap change has a figure's act within 2 frames |
| pieces and mattes | kept: the man is still the one bent source frame m050 with hinged head and arm; the boy is still b067–b070, all pushing poses | declared: this branch tests timing only |
| everything from the tripod thrust on | unchanged: 1160 of 1392 frames byte-identical to r1 before encoding; the first differing frame is F 476, the last F 707 | measured (sha1 of pre-encode frames) |

Not repaired by this branch (outside its hypothesis): the flips at F 420–466 that read as stacking order; the man's pose, which a reader took for leaning into his camera.

## What r1 changed, against the review of r0

| asked | done | evidence |
|---|---|---|
| close shots for the releases and arrivals; figures to 480 px | 28 camera cuts; close shots in cells 2, 3 and 4 | measured: in close shots the man is 652–792 px and the boy 761–815 px; in wide shots the man is at least 325 px and the boy 320 px (man's hinged rig 6 % larger from F 648, entered across a cut) |
| the crane must read as a bird; no smears; off hat and camera | scale 1.7 (was 2.4); never folded; hovers in open ochre, then low before his legs; lands on the held-out arm; at rest its wings are as in the source frame | perceptually judged from frames. No other bird found (one forage query, 39 clips looked at). Still one freeze frame with a handmade beat |
| the sheet must read as a sheet, enter along the arc, clear of the shirt | turned over so the torn edge leads; 35 % larger; boy 20 px further back | perceptually judged from frames |
| camera seen to cross the rim; open hands | the folded camera is drawn in front of him from F 1132; three held poses with the arm open | perceptually judged from frames; entry precondition re-measured (0 px outside the lens) |
| pause and look between partial and complete entry | he looks at the paper with his arm down, F 1112–1119, in close shot; then a wide shot of the folding | perceptually judged; short (8 frames) |
| break the 5.5 s loop | six logged slips and recoveries; two close shots | measured: 41 distinct frames in F 466–599 (r0: 3); longest run of identical frames before the end hold is 34 (F 878–911) |
| each flip tied to a readable shove; slow the last four | first shove of each figure now in close shot. The four fast flips were NOT slowed | declared: the cell's accelerating exchange is what causes BLACK and its critic asked to keep it |
| boy's mower vanishing at 11.0 s and 17.5 s | NOT repaired | declared: the mower is hidden where it lies under O∩G (the hold-out that keeps the lens clean) |
| header needs a cause | it arrives on a cut from a close shot back to the wide stage | structurally verified (trace.json) |
| delete duplicates | `scene.mp4` (copies of `clip.mp4`) and `clip-r0.mp4` removed from cells/ | checkpoints are kept, as the task requires |
| rights slips | credits: separate sound interval for THE PHOTOGRAPHER; third-sound use of the blows listed; three music sources and the impact named on the page; partial SCIONs marked on the page; hash kinds named in chain.json | Broadway Limited (1941) remains the least supported rights item: unknown |

## Editor's SCIONs

| SCION | run as | where | result |
|---|---|---|---|
| B54 Provenance Graph | file hashes, used/generated edges, crop boxes, rights; one shot rebuilt from records | `records/provenance.json` | frames F 1391 and F 918 (both wide) rebuilt from layers, traces and the card only: byte-identical to the build (measured). No independent audit critic: unknown |
| S183 Derivation Ledger | entities, activities, handmade, rejected | `records/ledger.json` | written by the build, not after it |
| S215 Chain of Reference | three frames (F 24 man, F 300 boy, F 1300 crane), each link checked, losses recorded | `records/chain.json` | archive pages recorded but not fetched |
| S273 Constraint Proof Studio | each bar condition as constraint, check, measured result | `proofs.json` | see below |
| S274 Instruction Foundry | briefs as issued beside what was delivered | `records/briefs.json` | two of four cells failed their critic; nothing promoted |
| S198 Discriminating Experiment Engine | seven experiments with falsifier and outcome | `records/experiments.json` | one stronger wording falsified (replay leaves BLACK); cut continuity falsified at 0:11 |
| S127, S123 | film-level edit register; one interval record per cut between cells | `records/edit_register.json` | shot-level rows stay in `cells/two-shots/register.json` |
| S220 | the cuts between cells checked as intervals with state continuity | `records/edit_register.json` | discs continuous at all four; figures not at 0:11 |

## Cast SCIONs not enacted, or enacted only in part

- **B29 GrabCut, B43 Collage Graph Rewriting**: run, but with no independent critic (cells/two-shots/proof.md, cells/passage/proof.md); for B43 there is also no gallery of rejected alternatives and no operator page.
- **B30 SAM 2**: not enacted. No SAM model is installed; all cut-outs are cv2.grabCut, thresholds and hand polygons.
- **B31 Alpha Matting**: in part. No matting solver; alpha is a trimap ramp. Its literal edge-band test fails in cell 1 (87 of 117 rows).
- **B45**: contact shadows not enacted (the card has none).
- **B1 Gilliam, B3 Ernst**: the independent gag critic and the alternate final beats were not done.
- **S013**: a simulated two-object graph; no physical objects, no spectator.
- **S210, S214, S229, S230**: no independent paths or critic; the same builder ran the code and the render. Whether the third sound is perceived as belonging to the empty lens is unknown.
- **S123, S220, S241, S127**: their historical inquiries (Kino-Fot pages, Deleuze's examples, Mitchell's distinctions, source contexts) were not carried out; only the operative parts were run.
- **Editor**: I read the editor SCIONs' instruction files for their state units and proof rules, not every section in full. None had the independent critic it asks for.

## Declared missing or weak

- The crane is one archive frame; wing beat, flight and hover are made by hand. It is grey on ochre (63/255).
- The mower: hidden under the overlap in cell 2; its own contrast on green is 10–13/255; mostly eaten by the arc when it is let go.
- The four fastest flips (4–8 frames each, 0:18.5–0:19.4) will read as flicker.
- The figures jump at the 0:11 cut. The man's rig changes scale by 6 % at the cut into his close shot (F 588).
- Close shots enlarge cut-outs taken from small archive frames: edges are soft and blocky at 2.2×.
- In close G shots the falling sentence is cropped by the bottom of the frame.
- The pause between the partial and the complete entry is 8 frames in close shot plus 12 wide; it may still be short.
- Cells 3 and 4 still share one mechanic at the arc.
- Cell proofs (proof.json) describe the cells as delivered, not the editor's re-staging; film-level checks are in proofs.json.
- `cells/*/scene.mp4` named in plan.json no longer exists; `clip.mp4` is the same file.
- Unknown: whether the 11 s of THE PHOTOGRAPHER's own soundtrack used in 0:00–0:11 contain narration (cache index speech_band 0.293). Nobody has listened to it.
- Licence evidence is the cache only: its index has no rights field and the archive's site could not be reached from this session. Producers of the seven films are not named in the credits because the cache does not give them.
- Stale records (not edited by the branch or at promotion): cells/two-shots/ledger.json still lists scene.mp4 and clip-r0.mp4 and omits the sound interval 615.747–626.747; cells/passage/ledger.json still gives crane scale 2.4 and an unmirrored sheet at 0.46; records/ledger.json A-PIC-3 omits SRC-CARD-B and A-SND does not list the cell stems.
- In the man's close shot the camera is hidden behind his body until he steps back; it is uncovered, not placed.
- Independent review compared this revision (as branch A) with r1 and with branch B and preferred it to r1; the written verdicts were not given to the promotion editor and are not in this folder, so what the readers did and did not see is not recorded here. Whether the sound is perceived as intended is unknown.
