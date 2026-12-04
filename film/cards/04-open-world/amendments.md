# Amendments to plan.json (card 04)

Makers propose changes here and keep working to the bar as written.

## c2-show-of-hands (maker), 4 Dec 2026

1. RIGHTS NOT CHECKED. The plan says to check the archive page for Space Ship Takeoff (1937) before use. The page could not be opened from the build environment (the proxy refused movingimagearchive.com) and no local index has a rights field. The clip was used as planned and is credited "not independently verified". This is a 1937 German production; its status outside the archive's listing is unknown. Someone with access must read the page before release. Fallback (Duck and Cover fa9b10b1, Chicken of Tomorrow 340954b3) was not built.
2. READING RISK. The source is a German crowd in 1937 raising arms toward a screen. In the frames they wave hats, notebooks and both hands at a rocket launch, but a single stiff raised arm in silhouette can be misread as a salute. The close shot was cropped to the lit, waving group to reduce this. The director should look at film frames 129-263 and decide; the fallback clips avoid the problem.
3. Close shot not cut by plain GrabCut. Seeded GrabCut ate the mid-grey suits (sources/c2-show-of-hands/close_test_grabcut.jpg). Used instead: hand-traced head line on f424 + difference from the backdrop + GrabCut only in a band along the contour. Close shot shortened to f423-f479 (the matte fails on the lighting change after f480).
4. Wide row cropped to x150-494 of the source (the part backed by the bright screen), because the luminance matte only works there. Five silhouette peaks are the voters, not the whole hall. Arms-up shot ends at f598 (their screen fades after that and the matte fails).
5. build/timeline.json and build/wall.py did not exist when this cell was built. Knock times are a stand-in (0.5, 1.0, 1.5, 2.9, 3.4, 3.9, 5.6, 6.1 s into the scene); build.py reads build/timeline.json if present and must be rerun then. Wall stand-in: flat at x50-910, y50-880, door cuts at x=310 and x=650 (centred, so the same from both sides). Proposed: cell 1's wall.py adopts or overrides these; rerun `python3 build/build.py && python3 build/prove.py`.
6. Scene timing inside the 11 s: arms down 5.4 s, close 1.9 s, row with arms up 3.7 s. The gate fires at 7.75 s (film 21.75 s); the panel is free at 10.4 s.

## c1-knock, 4 December 2026

1. Timeline: `build/timeline.json` cannot hold the vote trigger frame, which only c2 measures. Proposed: c2 reports it and the editor records it; the field is present and null.
2. Knocks during cell 2: the source clip fades out at 14 s, so there is no footage of knocking after that. `timeline.json` offers the measured pattern of 3-14 s replayed 264 frames later (`knocks_heard_inside_c2`), marked as a replay.
3. Bar B2 and the c1 proof say the wall returns to rest within 12 frames of each blow. He pounds every 3 to 5 frames, so this can only be tested on blows followed by 12 clear frames. Proposed wording: "within 12 frames of the last blow of each burst".
4. Shot order inside the cell differs from the plan's sentence: wide, close on the palm (his clearest hand is in the first second), wide (listening, fist), plan, wide (head down, second attempt). The close shot is 1.0 s.
5. The fist pounding at about film frames 170-200 produced no measured blow events (hand low, side-on, blurred), so the wall does not answer there.
6. The plan ring in c1 is built in the cell from `ref/geometry.json`; `build/ring.py` did not exist when c1 rendered.

## c3-slide (maker), 4 Dec 2026

1. DIRECTION OF THE REAL WALL. In the source the panel slides LEFT (camera left) and the room it uncovers is on the right. The plan says he slides it right. The boy is therefore shown left-right mirrored, which also puts the opening at inside x 79-359 as wall.py has it. Cell 5 uses the same clip and should mirror too, or the two pushes will not agree.
2. WHAT HIS HANDS DO. He does not push the panel from behind for the whole slide. Frames 56-70 he pulls its leading edge toward himself; 71-87 it passes behind him with one palm flat on its face; from 88 he grips the trailing edge and pushes it to the stop (f112), where it rebounds about 1 source px. The 6 px hand-to-edge bar can only hold from f88. It is reported per frame, not claimed for the whole slide.
3. LENGTH. The real slide is 57 frames. Shown one source frame per film frame (0.8 speed) the cell is 5.5 s (132 frames: wide f52-79, close f80-104, plan replay of f56-113, wide f105-125), not 11 s. I did not loop or slow it further. The editor has 5.5 s to give to other cells, or cell 5 can take the boy's "stands and looks" (f126-165) here.
4. SOURCE RANGE. Frames 0-51 are not used: he is spread between two walls and the matte fails there. The plan's "one hand on the panel, then both" is frames 52-56.
5. The camera in the source starts to pan at about f122; frames after 125 need stabilising before cell 5 uses them.
6. Panel width on screen is set equal to the measured full travel (109.4 source px = 280 wall px), so the opening is exactly the panel's width when it meets the stop. The real panel is about 102 source px wide; his leading-edge hand in f56-70 is therefore about 25 screen px inside the paper panel's edge.
7. build/wall.py did not exist at card level; this cell imports an unedited copy of cells/c1-knock/build/wall.py. The knock+vote request is taken as granted (no build/timeline.json yet).
8. Plan cut: the plan view replays the whole stream (f56-113) rather than continuing the action, so that the piece is seen leaving from its place. A reader may take this as a second event.
9. Rights for both clips are as listed by the archive and were not checked from here.

## c4-another-comes-in (maker), 4 Dec 2026

1. OUTSIDE SHOT NOT BUILT. Door to Heaven clip 6a336c56 could not be cut: black suit on a black starred wall, the man carries a child, and he leaves by a dissolve inside the source. GrabCut kept the door frame, not him. The cell starts inside. Proposed: the editor cuts from c3's open wall straight to this cell, or another maker finds a mattable back-view walk-in (light ground, full figure).
2. THIRD CAST is the toddler (Ivan Besse collection 1938, cd47717f), the plan's named alternate. He stands in the opening with a palm at the jamb, turns to us and does not cross. The 1984 clip has no children coming toward the camera.
3. LENGTH. The cell is 8.96 s (215 frames), not 13 s: the girls' shot is 40 frames long and nothing was looped or slowed. Proposed: timeline gives c4 9 s and returns 4 s to c3 or c5.
4. PLATE. The inside camera here is K=1.6 with the slot at screen x 64-512 and the threshold at y 955 (`cells/c4-another-comes-in/build/wallplate.py`), closer than c3's wide. Wall seed, colours and panel position are from build/wall.py.
5. FEET. Two of three visitors are framed at the knee or waist in their footage; "on the threshold" is met by the lowest matte row, not by feet.
6. RIGHTS for the 1949 and 1938 clips are as listed by the archive only; the pages were not opened.

## c5-second-gap (maker), 4 Dec 2026

1. WHAT THE SECOND PUSH IS. In the source (f150-252, static camera) the panel folds: its leading pole, where his hand is, travels 79 source px; its trailing edge travels 154 px and packs against the far jamb. The paper panel is rigid and follows the trailing edge (the edge that uncovers the real opening). The bar "panel edge within 6 px of the boy's hands" cannot be met as written; reported instead: edge within 6 px of his body at arm height on 99 of 103 frames.
2. NOT MIRRORED. c3 shows the boy mirrored. Here he is shown as shot, so the second panel goes the other way on screen (left, toward the middle) and its opening is on the right flank of the inside view (wall x 600-880).
3. TWO PANELS DO NOT FIT. wall.py leaves 241 wall px between the two 280 px slots. Slid fully inward, panel 2 rests on panel 1 and overhangs the first opening by 39 wall px. It is out of frame throughout this cell (frame left edge is at wall x 497), but the editor should not show a wide inside view after this push without lifting the panels away (as the plan view does).
4. HE STANDS IN FRONT OF THE OPENING. Up to 9.8% of the finished opening is covered by the boy, who is inside the room. Away from him the opening is paper on every frame. The frozen sentence "no non-paper pixel lies in it" holds only if the maker of the opening is not counted.
5. HOLD. 1.7 s of real footage with the opening at least half open (3.4 s with it present), not 2 s fully open: the source cuts at f253.
6. LENGTH AND ORDER. 11.2 s: wall 4.3 s, plan replay 2.4 s (both pieces at once, from a whole ring), walker 3.5 s, empty ring 1.0 s.
7. WALKER. Frames 0-23 only (after that he is against dark steps). Repeated 3.5 times and slid 1.38 times faster than his measured walk so that he enters and leaves the frame.
8. build/ring.py is written (copy of cells/c5-second-gap/build/ring.py): pieces(), gap_rect(), draw(). c1 and c3 drew their own rings before it existed.

## c1-knock, repair r1 (4 December 2026)

- `build/wall.py`: FLEX_GAIN 1.3 to 1.8 and stronger dent shading (critic: flex too small). API unchanged. Cells that copied the old file will flex less than c1 for the same blow; re-copy.
- `build/timeline.json`: knock list changed (22 knocks; four at film frames 172, 177, 182, 187 are hand-marked, flagged). c1 takes no blow after film frame 323 and the wall is SHUT from film frame 329 (`c1_wall_SHUT_from_film_frame`), so cell 2 starts from SHUT with a still spring. `knocks_heard_inside_c2` is the same list shifted by 264 frames.
- c1 shots are now: wide 72-95, close 96-119, wide 120-208, plan 209-242, wide 243-315, plan 316-335. The plan asked for one plan insert; there are two, because the source dissolves in its last second.

## c3-slide (maker), repair r1, 4 Dec 2026

1. LENGTH is now 3.9 s (94 frames), not 5.5 or 11. Source frames 70-134 only; cuts overlap in source time. Frames 52-69 were dropped (a telephone table behind him survives any matte I could make). The editor has about 7 s to give to other cells.
2. SECOND EFFORT. The cell now runs to f134: after the pause and spring-back at f112-119 he takes the edge in both hands and pushes on. The real stop is f139 (travel 126.6 source px). Amendment 5 of r0 (a camera pan from f122) was wrong: measured pan is under 0.5 px; the edge moves because he pushes.
3. PANEL AND OPENING WIDTH. Panel width on screen = full track (126.6 source px = 324 wall px); the opening at the cell's last frame is 118 source px = 303 wall px, wider than wall.py's 280 px slot that cell 4's plate uses. Proposed: cell 4's plate takes the opening width from the last frame of streams/push1.json that the editor shows.
4. FRAMED AT THE SOCKS. His shoes are black on a black floor and are not in the matte; no shot shows his feet, and the wall runs off the bottom of the frame (no floor line in this cell).
5. The hand-to-edge bar is restated on the grip frames (f98-134) and reported failed as written.
6. SYNC SOUND may not be the wall: its level does not follow the panel (proof.md, Sound). Someone must listen before it is called the sound of the sliding wall.
7. Stream frames f135-146 exist in streams/push1.json but have no good hand matte; cell 5 or the editor should not show them without re-cutting.

## c5-second-gap, repair r1 (4 December 2026)

1. LENGTH. The cell is now 13.6 s (326 frames): wall 4.3 s, empty hold at wall level 2.2 s, plan 2.5 s, walker 3.6 s, ring 1.0 s. The slot is 10 s. The walker is long because he is slid at his measured walking speed and no faster; the editor may trim the head of the walker shot (he starts fully in frame outside the gap) but should not speed it up.
2. PLAN SHOT NO LONGER REPLAYS PUSH1. plan.json says both captured streams are replayed on the plan ring in this cell. The critic asked that the right gap be already open, as it is in the film by then, and it is: only the left piece moves, on push2. Push1 on the plan ring is c3's shot. A records-only replay of push1 from a hashed copy (streams/push1_pinned.json) is measured in records/proofs.json. Proposed: amend the bar to "push2 replayed here; push1 replay is c3's".
3. HAND BAR. "Panel edge within 6 px of the boy's hands" is now read as: the cut edge of the leaf he holds (drawn at the tracked leading pole) passes within 6 px of his leading hand. Met on 69 of 79 frames from f174; worst 15 px. Proposed wording for the bar: "leaf edge within 6 px of his leading hand on at least 85% of the frames in which he holds it".
4. EMPTINESS BAR. While the boy is in the shot he stands in front of the opening (up to 9.8% of it). The sentence "no non-paper pixel lies in it" is met from the first frame of the empty hold (cell frame 103) to the end of the cell, not from the first frame the opening exists (cell frame 21). Proposed: amend to "from the cut after its maker leaves the shot".
5. WALKER SPEED. The r0 figure for his walk (8.2 source px per frame) was wrong; re-measured on the jacket centre against the pavement it is 6.0 to 6.7. r0 therefore slid him about twice as fast as he walks, not 1.38 times.
6. build/wall.py: this cell still uses its copy of c1's first wall.py (FLEX_GAIN 1.3). Nothing flexes in this cell, so colours and fibre are the same.

## editor (montage), checkpoint r0

Proposals and notices; the bar in plan.json is unchanged and was worked to as written.

1. `ref/geometry.json` is about one card pixel off the card's ring: `build/ring.py` drawn from it has IoU 0.840 with the card (half-level mask). A 12-number fit (`build/fitring.py`, `build/ringfit.json`: outer centre 180.9, 154.4; semi-axes 90.0, 86.0; inner semi-axes 71.5, 81.2; band 143.75-167) reaches 0.967. The fit is used for the last two shots only. Proposal: correct geometry.json, or accept that only the end ring is registered.
2. The film leaves `build/timeline.json` cells_s after 14 s: cell 2 loses its first 34 frames, cells 3 and 4 are short, the film is 52.6 s. The film's own clock is `build/edl.json`. timeline.json was not edited.
3. Cell 2's knock times are still stand-ins, not cell 1's measured pattern; the editor did not re-render the cell.
4. B2's "panel edge within 6 px of the boy's hands on every frame of the slide" cannot be met by this footage (his palm is on the panel face until source f97). Proposal: restate on grip frames.
5. B3's "second opening holds no non-paper pixel from the frame it exists" cannot be met while the boy who makes it is in shot. Proposal: restate from the cut to the empty opening.
6. S198 and the reading halves of S273 need fresh readers the editor could not call. `experiments.json` holds the frozen questions and falsifiers; stimuli regenerate with `build/prove.py` into `frames-editor/`.
7. The El clip is 3.2 s long, not about 25 s; every street bed in the film is that clip laid end to end.
