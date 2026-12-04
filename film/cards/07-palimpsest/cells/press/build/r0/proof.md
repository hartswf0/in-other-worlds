# Cell press (frames 1080-1391): proof

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here saw this in real time or with sound. Numbers: `state/tests.json`, `state/homography.json`, `state/sound.json`, `state/render_log.json`. Rerun: `build/run.sh` (exit code of `build/06_test.py` is 0).

**Instructions read:** the opening sections of B4, B51, S120 and S131 (theorem, primitives, swarm, proof scene; state unit and collision protocol) were read; the later sections of each were not read in this session. What is claimed below is limited to the parts read and to the proof wording in `plan.json`.

## What is in the clip
| frames | shot |
|---|---|
| 1080-1151 | Medium. The man bends to the bench, takes the round lid by its handle, lifts it and swings it across his body. Command Performance (1942) clip frames 362-443, 72 distinct frames on ones. Cut-out on paper with one fixed scissor line. |
| 1152-1175 | Close. The disc goes dark as the lid comes over it (clip 448-468), then the lid, its handle and the hand setting it down (472-496). 24 distinct frames. |
| 1176-1319 | Plan view, card scale. The ochre pool as a disc with ring 1 and the wheel line (6 frames), then 30 photographs of round things, each cut to its own circle and sitting in the disc area only, 3 or 4 frames each, two holds of 20 frames (the second in a x2 close view of the right edge), then the plain ochre disc. Ring 1 and the wheel line are over every one, full black, at the same sheet position. |
| 1320-1391 | The mark alone: wheel line, ochre disc, ring 1. 72 frames. |

Sound: Command Performance clip audio only. Clip 12.05-16.05 s under shots 1-2 (picture-locked at the head of shot 1), then 16.05-17.95 s, then 4.0-12.0 s of the same clip, joined with 10 ms ramps, no other processing. The clip's own loudest transient near the lid frames (clip t 16.442 s, peak -12.6 dBFS) is laid again at each hold (screen frames 1204 and 1262). Longest stretch under -60 dBFS: 0.0 s (measured). What the transient is, and whether the track carries narration, is **unknown**.

## B4 Mouris Image Torrent
- Did: a run of 31 images (30 photographs + the ochre print) with exactly 2 holds ([20, 20] frames), other images [3, 4] frames; the recurring motif (ring 1) is on every image. Corpus, rhythmic slots and motif are kept as data (`state/prints.json`, `state/render_log.json` pulse, `build/contract.json`).
- Numerical invariant (measured): ring-1 core pixel set identical on all 31 prints (1 distinct set) and full black on the first frame of all 31 card-view pulse entries.
- Perceptual (judged by the maker from `sheet.jpg`, not by a fresh reader): what recurs is "two black circles round every picture"; that the inner one is the ring left by the cup depends on the earlier cells. No fresh reader was run by this cell.
- Not done: B4's proof scene is a memory told by a voice pivoting on one word. There is no voice, no transcript, no word/image alignment here (the film has no speech by rule). Only the image-rhythm half of B4 is enacted.

Pulse table:

| first frame | frames | kind | print | what (maker's name for it) | view |
|---|---|---|---|---|---|
| 1176 | 6 | pool | ochre | ochre paper disc (pool stock) | card |
| 1182 | 3 | print | P16 | dark mouth of a pot or pipe | card |
| 1185 | 3 | print | P23 | black dish or lamp base | card |
| 1188 | 4 | print | P07 | eye, iris and pupil | card |
| 1192 | 3 | print | P24 | round cells | card |
| 1195 | 3 | print | P15 | record or reel with a speckled centre | card |
| 1198 | 3 | print | P00 | cartoon face on a round badge | card |
| 1201 | 3 | print | P10 | girl in a round mirror | card |
| 1204 | 20 | hold | P17 | face in a round mirror | card |
| 1224 | 3 | print | P06 | diagram of an eyeball | card |
| 1227 | 3 | print | P13 | round mirror or foil | card |
| 1230 | 3 | print | P19 | landscape in a round opening | card |
| 1233 | 3 | print | P18 | half moon | card |
| 1236 | 4 | print | P27 | gauge dial | card |
| 1240 | 3 | print | P29 | hubcap and tyre | card |
| 1243 | 3 | print | P28 | tyre | card |
| 1246 | 3 | print | P11 | round field of small white bodies | card |
| 1249 | 3 | print | P21 | duck silhouette on a white disc | card |
| 1252 | 4 | print | P14 | moon, part lit | card |
| 1256 | 3 | print | P20 | ant under a lens | card |
| 1259 | 3 | print | P12 | round field of white grains | card |
| 1262 | 20 | hold | P05 | compass dial | close x2 |
| 1282 | 3 | print | P26 | white disc of light | card |
| 1285 | 4 | print | P03 | white glare in a round opening | card |
| 1289 | 3 | print | P04 | clock face | card |
| 1292 | 3 | print | P08 | telephone dial | card |
| 1295 | 3 | print | P22 | round pale field with a crack | card |
| 1298 | 3 | print | P25 | bowl | card |
| 1301 | 4 | print | P02 | ship in a periscope | card |
| 1305 | 3 | print | P09 | lens in its mount | card |
| 1308 | 3 | print | P01 | car seen through a round sight | card |
| 1311 | 9 | last print | ochre | ochre paper disc (pool stock) | card |

## S131 Variable Media Contracts
- Did: `build/contract.json` written and hashed (`contract.sha256` fa0ef85f8951616c...) before any print was built; `02_prints.py` refuses to run without it. Six automated clauses, two marked as judgements (P7 fresh reader, P8 nameability), four permitted variations, four prohibitions.
- Result (measured, build PNGs): 31/31 prints pass. P1/P2 ring core identical and exactly (29,22,7); P3 crescent paper 100.0 % worst case with the 1 px margin the contract states, 97.3 % worst case without it; P4 fitted disc radius within 0.32 px of 241; P5 outside the disc and off the lines 100.00 % paper; P6 wheel line black.
- Honest notes: the first version of the P4 test failed three prints by 0.1 px of centre because it fitted an enclosing circle to a region with the line pixels cut out; the test was rewritten (least squares on the print's own edge away from the lines) after seeing that failure. The contract text itself was not changed. Tests run at card scale and on PNGs, not on the H.264 decode. No artist statement or competing migration proposals exist (S131 asks for them): one author, one contract.

## S120 Reconfigurable Image Atlas
- Did: two panels over the same 30 prints with image id, crop circle and adjacency records: `panels/v1-by-source-date.json` (+ .jpg) and `panels/v2-by-tonal-rhyme.json` (+ .jpg); `state/atlas.json` names the chosen (v2-by-tonal-rhyme) and the abandoned (v1-by-source-date), which is kept.
- Why v2: In v2 tone changes least from print to print, so across a cut the picture changes and the ring does not; and the date order can only place 23 of 30. v1 is kept on disk and as a contact panel, not deleted.
- Limits: 7 of 30 source films have no year in the cache index, so v1 orders only the dated ones and sets the rest apart. No independent readers compared what each panel makes findable (S120 asks for that). (structurally verified)

## B51 Academy Mouris Collection
- Evidence boundary: no holding of the Academy Film Archive's Caroline and Frank Mouris Collection was accessed, requested or viewed. Frank Film (1973) was not viewed in this session. What is used is public description only, as carried in the B4/B51 instruction text: a fast-moving collage of images with spoken autobiographical narration. No collection inventory, segment notes or rights request were made; those B51 primitives are not enacted.
- Differentiation, by composition: (1) the public description of Frank Film is of images accumulating and filling the frame; here one image at a time occupies one fixed disc, and most of the frame is bare paper that must stay bare; (2) there the images are colour magazine cut-outs of consumer goods; here they are frames of public-domain educational and industrial film, each cut to a circle measured in the image; (3) there the continuity is a voice; here it is a black ring at fixed coordinates, under an automated contract, and there is no voice; (4) there density is the subject; here the run is 30 images and exists to show that the ring is on each. These contrasts rest on description, not on viewing, and may be wrong in detail.
- No source film is republished: 82 and 24 frames of one clip, and single stills, cut and recomposed.

## Structural: plan view and final frame
- One recorded affine (`state/homography.json`) takes the stored ring-1 ellipse (semi-axes 259.5 x 95.7 sheet px) to the ring circle. Residual of the stored contour against the circle: mean 8.4 px, max 22.9 px (the stored contour has a flat inferred top). From the landing on, lines are circle-fitted.
- Under the same map, cell cover's pool stock lands 3.0 px left and 2.8 px above the disc position, IoU 0.937 with the disc circle (measured). The disc is that stock cut to the circle; the missing sliver is continued by inpainting from the stock.
- Final frame measured from frame 1391 against `ref/geometry.json` frame_960: wheel line centre 0.0 %, radius 0.0 %; disc centre 0.01 %, radius 0.01 %; ring 1 radius 0.0 %. Ring 1 centre is 9.77 % of frame from the card's ring B: the measured miss is 21.87 sheet px (0.09 disc radii, measured in the frame as 22.0 px) against the card's 115.7 px (0.47 radii). Its length is not altered; its direction is rotated once by 27.58 degrees to the card's direction. I held the wheel line and the disc at the card positions and let ring 1 stand at disc + measured miss. So the final image has the card's topology (ring crosses the wheel line and the disc, a crescent outside both holds paper) but the crescent is at most about 24 px wide, not the card's bold offset.

## What failed, was not done, or is weak
- The wheel line in plan (ring A) is placed at the card's geometry. It is not derived from the stored wheel contour, which at the shared scale is larger than the sheet (cell lift's amendment). Acceptance B4 ("every line is a measured contour") is therefore not met by ring A in this cell.
- With the measured miss, ring 1 nearly coincides with the disc edge: on the left it runs 14 px inside the photograph, on the right it stands up to 29 px outside. "Ring across every print" reads as "a second outline slightly off the picture". The x2 close hold exists to make the crescent large.
- The man is cut by one fixed polygon, not a per-frame matte: wall and cabinet edge remain. GrabCut was tried and rejected (`sources/press/mat_try.jpg`). No SAM. No frame-by-frame hand-timed puppet sequence exists in this cell; shot 1 and 2 are the source's own motion on ones and twos, the run is timed image by image.
- Shot 2 is the source frame nearly full, 4 px trimmed: a rectangle of footage on paper, not a cut-out. It is 1 s long.
- 15 of 30 circles use the kit's stored circle because measure.py's re-measurement disagreed by more than 3 px (it locked onto another circle); residuals are recorded per print, not hidden. Several prints are weakly nameable ("white glare in a round opening", "landscape in a round opening", "round pale field with a crack"). The clock and gauge faces carry numerals inside the photograph.
- Nothing in this scene could visibly go otherwise at the moment of pressing: the ring is on every print by construction (a contract), not by an event that might have failed. The stake is carried only by sequence: the lid closes, and what comes out still has the ring.
- The last print and the final 72 frames are the same image (80 identical frames in all), by the plan.
- Deliverable names follow the task text (clip.mp4, proof.md, build/), not plan.json (scene.mp4, proof.json, cause-strip.png). No cause-strip was put to a fresh reader by this cell.
- Layers folder is 15 MB (30 print cut-outs at 482 px with alpha).

## Proposed amendment (for the editor to copy to ../../amendments.md)
1. Final-frame placement under H-hit: wheel line and disc at card geometry, ring 1 at disc + measured miss (21.9 px, card direction). Ring B's centre then misses the 3 % bar by construction. If the director prefers ring B at the card position and the disc displaced, change `RING`/`DISC` in `build/common.py` and rerun; the disc would then cross outside the wheel line.
2. Ring A in plan is not a measured contour. Either accept it as the card's own geometry from the landing frame on, or re-scale the wheel contour by a second recorded factor.
