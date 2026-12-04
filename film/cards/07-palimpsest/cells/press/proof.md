# Cell press (frames 1080-1391): proof, repair r1

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw this in real time or with sound. Numbers: `state/tests.json`, `state/homography.json`, `state/sound.json`, `state/render_log.json`. Rerun: `build/run.sh` (`build/06_test.py` exits 0). r0 is kept: `clip-r0.mp4`, `sheet-r0.jpg`, `build/r0/` (scripts, proof, tests).

**Instructions read:** as in r0, the opening sections of B4, B51, S120 and S131 (theorem, primitives, proof scene, state unit); the later sections were not read. Claims are limited to those parts and to the proof wording in `plan.json`.

## What is in the clip
| frames | shot |
|---|---|
| 1080-1143 | Medium. The man bends to the bench, reaches across, takes a flat round lid and swings it up in both hands. Command Performance (1942) clip frames 380-443, 64 distinct frames on ones. Cut out per frame on bare paper; the press ring and a domed lid on the bench are kept as their own outlines. |
| 1144-1155 | Close. The press opening goes dark as the lid comes over it (clip 448-470 on twos), cut to the opening's rim. |
| 1156-1168 | Close. The lid lands, hand on the handle (clip 472-496 on twos), cut per frame to the lid's own bright body. |
| 1169-1220 | Plan view, the pressing, 52 frames set one by one. The lid lies on the sheet; ring 1 is not visible. The hand lets go, comes back, lifts the lid away: the first pull, an ochre disc lying exactly on its mark, an even line round it, no crescent. The lid comes back down on it. With the hand on the handle the lid is shoved down-left to up-right across the sheet; ring 1 comes out from under it. The lid is lifted: the second pull, with the ring standing across it and a crescent of bare paper beside it. |
| 1221-1319 | The run: 26 photographs of round things and the ochre print, 2 or 3 frames each, two holds of 18 frames; five prints (with the second hold) in a x2 close view of the crescent. |
| 1320-1391 | The mark alone, 72 frames; the ochre stock is re-laid every 8 frames. |

Sound: unvoiced stretches of Men, Steel and Earthquakes (1960) clip 3e715a85, crossfaded; five of its onsets placed at picture events. No sound is caused by what is seen, and none is picture-locked.

## What could go otherwise, and is seen to
The first pull comes out clean (print on its mark). The second does not, and the frames show why: the lid is moved while it is down. Both outcomes are in `state/miss.json`: the registered measurement (0.75 px, below noise, drawn here as zero) and the exploratory first-rest vector (2.75 px). Tests E1-E3 (measured, build PNGs): ring core pixels black in the first 9 plan frames 0 %; first pull at 1184: ring whole, widest paper gap inside the ring 2 px; second pull at 1216: ring whole, crescent 52,116 px, 100 % paper. During the shove the uncovered share of the ring rises 0, 0.22, 0.41, 0.48, 0.50, 0.52, 0.51: it is uncovered by the lid moving, not switched on.
What this is not: the shove is not in the 1942 footage. The lid's path in plan is the maker's animation; only its picture (lid, handle, hand) and the vector it travels are taken from sources. Whether a stranger reads "shoved" from the frames is **unknown** (E4, judgement, not run).

## The miss (repair 2)
Option (b), filed in `../../amendments.md`. Ring 1 minus disc = the exploratory vector of `state/miss.json`, sign reversed, unrotated, through the same affine as the ring: (-74.5, +91.8) px, 118.3 px, 0.49 disc radii (measured; the card has 115.7 px, 0.47). It is exploratory, not preregistered, and counts for nothing as a test. The plan map enlarges y 3.06 times, so 1 sd of the y term is about 55 px and of the x term 9 px: the direction is poorly determined. The r0 offset (21.9 px, rotated 27.58 degrees) is withdrawn.

## B4 Mouris Image Torrent
- Did: a run of 27 images (26 photographs + the ochre print), exactly 2 holds ([18, 18] frames), others 2 or 3 frames; ring 1 on every image (measured: 1 distinct ring pixel set over 27 prints; ring black on the first frame of all 22 card-view entries).
- Perceptual clause (a fresh reader names what recurs): **NOT RUN.** This maker had no means of putting frames before a reader. A machine stand-in is in `state/recurs.png`: the pixels identical across all 27 prints are the two lines (29,109 dark px, 100 % on ring 1 or the wheel line) and the paper; nothing outside the disc varies (structurally verified). That shows what is constant, not what a person would name.
- Not done: B4's voice, transcript and word/image alignment (the film has no speech by rule).

| first frame | frames | kind | print | what (maker's name) | view |
|---|---|---|---|---|---|
| 1221 | 3 | print | P16 | dark mouth of a pot or pipe | card |
| 1224 | 2 | print | P23 | black dish or lamp base | card |
| 1226 | 3 | print | P07 | eye, iris and pupil | card |
| 1229 | 2 | print | P24 | round cells | card |
| 1231 | 3 | print | P15 | record or reel with a speckled centre | card |
| 1234 | 2 | print | P00 | cartoon face on a round badge | card |
| 1236 | 18 | hold | P10 | girl in a round mirror | card |
| 1254 | 3 | print | P17 | face in a round mirror | card |
| 1257 | 2 | print | P06 | diagram of an eyeball | card |
| 1259 | 3 | print | P13 | round mirror or foil | card |
| 1262 | 2 | print | P18 | half moon | card |
| 1264 | 3 | print | P27 | gauge dial | card |
| 1267 | 2 | print | P29 | hubcap and tyre | card |
| 1269 | 3 | print | P28 | tyre | card |
| 1272 | 2 | print | P11 | round field of small white bodies | card |
| 1274 | 3 | print | P21 | duck silhouette on a white disc | close x2 |
| 1277 | 2 | print | P14 | moon, part lit | close x2 |
| 1279 | 18 | hold | P20 | ant under a lens | close x2 |
| 1297 | 3 | print | P12 | round field of white grains | close x2 |
| 1300 | 2 | print | P05 | compass dial | close x2 |
| 1302 | 3 | print | P04 | clock face | card |
| 1305 | 2 | print | P08 | telephone dial | card |
| 1307 | 3 | print | P25 | bowl | card |
| 1310 | 2 | print | P02 | ship in a periscope | card |
| 1312 | 3 | print | P09 | lens in its mount | card |
| 1315 | 2 | print | P01 | car seen through a round sight | card |
| 1317 | 3 | last print | ochre | ochre paper disc (pool stock) | card |

## S131 Variable Media Contracts
- r0 contract `build/contract.json` (sha fa0ef85f...) is untouched. `build/contract-r1.json` (sha e3be7f84...) was written and hashed before `04_render.py` r1 composited anything; it carries P1-P8 verbatim, changes the value of P1 (where the ring stands), and adds E1-E3 (automated) and E4 (judgement). `06_test.py` refuses to run if the build's ring differs from the contract value.
- Result (measured, build PNGs, not the H.264 decode): 27/27 prints pass. Ring core identical and exactly (29,22,7); crescent paper 100 % with the stated 1 px margin, 99.55 % worst case without; disc radius within 2 px; outside the disc 100 % paper; wheel line black. P7 and P8 remain judgements; P7 not run.
- Weak: a contract revised by its own author after a failed review is weaker than one that held. One author, no competing proposals.

## S120 Reconfigurable Image Atlas
- Three versions on disk with image ids, crop circles and adjacencies: `panels/v1-by-source-date` (abandoned, kept), `panels/v2-by-tonal-rhyme` (30 prints, superseded, kept), `panels/v3-tonal-rhyme-26` (chosen: v2 without four prints a stranger could not name; the reasons are in the panel). `state/atlas.json` names each.
- P01's year: the index gives 1943 for a film whose title names an event of 1963; it is now recorded as undated with that note, so v1 dates 22 of 30. (structurally verified)
- Not done: no independent readers compared the panels.

## B51 Academy Mouris Collection
- One primitive enacted: a segment note from a public catalogue description, `state/b51_segment_note.json`, citing the Library of Congress National Film Registry listing entry for Frank Film (fetched in this session; quotation matches the fetched text, structurally verified). Inventory and rights request: not enacted.
- Evidence boundary: nothing from the Academy Film Archive was accessed, requested or viewed; Frank Film was not viewed.
- Differentiation, limited to what the description supports: there, two voice tracks; here no voice. There, photos from magazines; here frames of archive films and one paper stock. There, arranged by theme, each merging into the next; here ordered by tone so that neighbours differ in subject, with the date order tried and abandoned. There the collage ties the soundtracks together; here a fixed ring ties the pictures together. r0's claims about density, colour and frame-filling are withdrawn as unsupported.
- No source film republished: 95 distinct frames of one clip, 26 single stills, fragments of one clip's sound.

## Structural
- Ring 1 under the recorded affine: residual of the stored contour against the circle mean 0.16 px, max 0.49 px (measured).
- Final frame 1391 against `ref/geometry.json` frame_960 (measured): wheel line centre 0.0 %, radius 0.0 %; disc centre 0.0 %, radius 0.02 %; ring B radius 0.0 %; **ring B centre 20.5 % of frame off the card: fails the 3 % bar**, because the vector keeps its own direction.
- **Ring A and the disc circle are card geometry, not traces.** The stored wheel contour under the plan map fits a circle of radius 2103 px (mean residual 245 px); it needs a second scale of 0.149 and a shift to reach the card. Both are recorded; neither is claimed as measured. The lid radius on the sheet (270 px) is chosen.

## Sound (repair 6)
- Test (numpy; no VAD library installed): share of 40 ms windows with a strong 80-300 Hz periodicity, longest such run, syllable-rate modulation. r0 bed (Command Performance): 51 % voiced, runs up to 0.53 s: narration. Dropped.
- Delivered mix: 1.6 % voiced (6.2 % at the looser threshold), longest run 0.15 s; no 10 ms window below -40 dBFS, so no near-silent stretch (measured).
- Weak: the replacement clip is itself 28 % voiced as a whole, so it may carry a voice or music between the stretches used; only 5.2 s of it passes, and it is laid three times in rotated order, so the bed repeats. The test cannot exclude unvoiced speech. It is a building site, not a press room. The five onsets are **placed**, not caused. What any of it is, is **unknown**.

## What failed, was not done, or is weak
- No fresh reader for P7 or E4.
- The scissor line round the man is a loose 14-point polygon traced on 9 key frames and interpolated, so wall shows in a margin round him and the line swims slightly; it is not a pixel matte. GrabCut was tried again from a background difference and ate the face. No SAM.
- Shot 2a's ellipse is cut flat at the top and sides by the source frame. In shot 2b the matte's lower edge is a brightness threshold and is ragged.
- The lid in plan is a circle cut from an oblique close shot: its rim is not the cut edge, and the same 15 frames serve both lifts and both landings (some reversed).
- The lid that the man lifts in shot 1 is a flat lid; the one that lands in the close shot has a handle. The source cuts between them the same way.
- The close view shows mostly bare paper and two arcs: little of each print is in it.
- The run has 26 photographs where the plan asks for 30 to 40. Clock, gauge and telephone prints carry numerals inside the photograph.
- 15 of 30 circles use the kit's stored circle (measure.py disagreed by more than 3 px); residuals are recorded per print.
- The ending is 72 frames of one geometry; only the paper grain changes, by a few px, every 8 frames.
- Tests run on build PNGs at card scale, not on the H.264 decode.
- Deliverable names follow the task text (clip.mp4, proof.md), not plan.json. Layers folder is about 15 MB.
