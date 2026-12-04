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
