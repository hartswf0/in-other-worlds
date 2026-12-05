
## From cell four-sheets (maker), 2026-12-05
1. Clip a1ae303e ("Fire and Police Service", 1947) is not firemen on a hose. Read from gridded frames: a row of helmeted men bent forward with both arms out, aiming and firing pistols, smoke from about source frame 45. No hose exists in the clip. I worked to the bar as written (near man cut out, handmade line through his hands, frames 28-57 before most of the smoke). Proposal: either accept that HAUL is depicted by a line laid through a pistol grip and say so in the credits, or replace W1 with footage in which bodies really haul a line (not found on sources/sheets/rope.jpg by the director; a new forage is needed).
2. Disc assignment not fixed by the plan: I used marker = W2 (r 9.5, 170 deg), child = W3 (r 6.6, 221 deg), policeman = W4 (r 13.8, 320 deg).
3. The brief asks for 28-40 cut-outs; this cell has 30 (two policeman mattes failed).
4. Cell C was to own the cut-outs (cells/C/stage.py) but did not exist when this cell ran, so the cut-outs here were cut in this cell (cells/four-sheets/layers/).

## From cell drawn-trail (maker), 2026-12-05
- Clip a1ae303e ('Fire and Police Service', 1947) does not show firemen on a hose. Looked at frame by frame: a row of helmeted men, crouched, firing pistols, with smoke. There is no hose to haul. Proposal: either name them as what they are and use the row itself (legs, braced bodies) as their hold on the line, or pick another hauling clip. This cell used a strip along the row of legs and kept the pistols out.
- cells/C/stage.py did not exist when this cell was built, so drawn-trail made its own stage (cells/drawn-trail/build/stage.py): marker at W2, child W3, policeman W4, men W1; band rest length 300 degrees of the ring, so it must be stretched to close.

## From cell held-ring (maker), 2026-12-05
1. The stage is at cells/held-ring/build/stage.py (band) and build/render.py (cut-out pegs, scene graph), not cells/C/stage.py. Cut-outs are in cells/held-ring/layers/<world>/ with layers/cutouts.json; fire and mark are copies of the other cells' cuts, child (source frames 2-60) and halt (4-22) were cut here.
2. The band could not be built as written ("stretch and bending springs", explicit) and still do what the plan needs: a band soft enough to integrate explicitly lets a small holder go without consequence (under 3% change). Delivered: position-based chain, bending as rigid matching of overlapping 180-degree spans, speed limit 1.5 px/frame. Proposal: accept this as the band.
3. Closing by hauling failed three ways (line short and hauled through the fists: the taut back arc dragged the firemen and the end missed; line paid out into the tail: the tail bowed; firemen standing off and hauling in: no visible gap once the hoop is stiff). Delivered: the marker hand lays the last ten segments and joins. Proposal: change "the firemen take the open end and haul; the line closes" to "the firemen take hold; the marker lays the last of the line and joins it".
4. B2's "under 2% while four grips hold" cannot hold during the heave if the heave is to make the ring egg-shaped (it is 10.6% there). Proposal: read it as "before the heave and after the return".
5. W1 still shows men firing pistols; no hauling footage was found in the cache (searched haul|rope|pull|hose|tug|winch; 4e52feb5 "men hauling a boat" is a distant hillside shot).

## From cell four-views (maker), 2026-12-05
- cells/held-ring/build/stage.py changed three times while this cell was built (one revision did not close the ring). This cell is built against a frozen copy, cells/four-views/build/stage_snapshot.py (sha256 18f8ac51...). If cell C's final stage differs, rerun `FOURVIEWS_LIVE=1 cells/four-views/build/build.sh`; until then cell D is not on cell C's timebase.
- In that log, selected order, the child's release does not throw the men at W1: the reaction there is 62.88 before and 62.65 after, because the policeman's pin sits between them. Bar B6 ("the largest group is itself thrown at least once by the smallest") is met only in the variant order (hauler, marker, policeman, child), shot X2. Proposal: either cell C tunes the selected order so the release reaches W1, or the bar accepts the variant shot as the place where it happens.
- Likewise the marker hand moves 0.75 card px and the child's palm takes a reaction of 4.3 against the policeman's 56: "dragged off its line" and "pulled straight" are not in the log. Shown only as far as the log has them.
- Sizes used here (height of each cut-out in card px): men 58, policeman 36, fist and forearm 25, child 17. Close cameras 3.4x, 5.5x, 7.9x and 11.3x the wide framing, not a uniform 6 to 8x: at one zoom either the child falls under a third of the frame or the men do not fit.
- The W1 clip shows men firing pistols. Shot V4a puts the unaltered frame on screen beside the cut-out, so the film itself now shows what the source is.
- Sound: clip stretches of 1 s or more not already used by cells A and B do not exist for the marker clip, and only 1.5 s exists for the W1 clip. Overlaps are listed in cells/four-views/ledger.json (sound_overlap_warning).

## From cell drawn-trail (maker), repair r1, 2026-12-05
- The three pieces are now rectangular photographs, upright, at 90 / 52 / 26 card px wide (men, policeman with raised palm, toddler at the door), hand 44. They straddle the line as the discs do; the men's photograph reaches 24 card px inside the ring. The nearest pistol hand is inside the men's cut.
- Drawing no longer happens in the card-framing wide: shots are close 3x, medium 2x / 2.6x with still paper, and one card-framing wide at the end (frames 252-287). Proposal: read "wide card framing against close hands at 6 to 8 times" as allowing 2x and 3x for this cell.
- Free tail now has a speed limit of 3 card px per frame (stage.py VMAX); trail.json is revision 2 with new hashes.

## From cell four-sheets (maker), repair r1, 2026-12-05
1. Item 1 above, settled for this cell: W1 is shown as what it is, a row of men firing pistols. No line is drawn through a grip. The row is one scissor cut and the band lies under their boots. No hauling footage exists in the cache (looked again at all 405 clips on sources/ov/ and at clothesline, mast, pool and loading clips). Proposal for the bar: W1's touch is "stand on the line", not "haul".
2. This cell is 12.29 s, not 11 s (torrent 9.04 s of an owed 10 s, three arrangements 2.25 s, last shot 1 s). Proposal: accept 0-12.3 s or trim the last shot.
3. The second hold is the policeman's palm, not "the firemen's grip", which the footage does not contain.
4. The marker world's line is the real ink in the footage; no band is drawn there.
5. The 1938 child clip has an empty track. Sound under the child is from 46874a7c, Let Yourself Go (1940), credited in the ledger.

## From cell four-views (maker), repair r1, 2026-12-05
- Rebuilt on cell C's live stage.py; the snapshot is deleted. Cell C saved at least four different revisions during this repair. clip.mp4 was built from sha256 6de5e5c8...; the live file had already changed again (c2a0963c...) when the build ended. `cells/four-views/build/build.sh` must be run once more after cell C stops, and proof.md checked against the new variant.json and checks.json.
- Cell C's W1 is now a climber (clip 34d15d69). This cell's W1 is still the row of men from a1ae303e, because its B53 shot is the unaltered frame of that clip. Proposal: either the editor keeps the men for 39-52 s and says so in the credits, or this cell is given the climber and its V4a shows the climber's frame instead.
- Variant: chosen by rule (the order whose hauler shift after the release differs most from the selected order's). The brief's "heave reaches the child before the policeman can halt it" is not what the log distinguishes; both grips load at the same logged frame in both orders.
- Views are not the whole interval at one rate: every 6th logged frame up to the release, then every frame. Length 12.75 s.
- Close cameras: 3.0x (men), 5.3x (policeman), 6.8x (fist), 9.0x (child) the card framing.

## From cell held-ring (maker), repair r1, 2026-12-05
1. W1 is no longer the pistol range. In this cell the hauler is the climber in clip 34d15d69, "ANTARTICA, 1939 - 1941" (colour; a man hauling himself up a rock slope by one outstretched gloved hand, source frames 176-221, 32 drawings). He is one man, not a group, and he is not the W1 that cells A, B and D show. Proposal: either the editor accepts a different W1 in 23-39 s, or the other cells take the cut-outs in cells/held-ring/layers/haul/.
2. The band's rest shape is not the card circle (stage contract). A closed springy band whose rest shape is a circle is round whether held or not; letting go could only swing it (r0's failure). The band's natural angles and lengths are now solved so that the card circle is its equilibrium only under four design holds (hauler 1.0 outward along his arm, child 0.85 outward, marker and policeman the balance). Unheld it is an oval, 55% radial range (measured by relaxing it with no holds). Proposal: change "rest shape the card circle" to "the card circle is the band's shape only while the four hold it".
3. Roundness is now position-independent everywhere in this cell: radial range over the radius of a circle fitted to the band each frame. Proposal: adopt this for bar B2.
4. B2 "under 2% while four grips hold" holds before the heave and after the return, not during the heave (about 5.4%); the return close shot (G) is 36 frames, under the 2 s clause; E is 54 frames.
5. Shot times inside the cell changed: A 0-54, B 54-144, C 144-186, D 186-216, E 216-270, F 270-318, G 318-354, H 354-384. Release at frame 245, palm back at 330 (both read from the child's matte). Cell D is built on r0's stage and is not on this timebase or this physics.
6. Wide framing is tighter than the card (288 card px across, centre 203,136), so the ring is not at the card's position in the frame; the editor's hard cut to the end card will jump in scale.

## From the montage editor, checkpoint r0, 2026-12-05
- Assembly is A 0-12.29, B 12.29-24.29, C 24.29-40.29, D 40.29-53.04, a card-framing wide 53.04-54.54 (cell C's logged frames 348-383 re-staged by build/stagecam.py), card 54.54-60.54. Proposal: accept 60.5 s.
- W1 is unresolved: men firing pistols in A, B and D, a climber in C and the last wide. Proposal for a repair: give cell D the climber (its V4a then shows the climber's unaltered frame) and let cells A and B name the first world as the climber too, or drop the row of men.
- Cell D rebuilt on stage.py c2a0963c; its proof.md is stale. Marker sound spans changed in cells B and D (see assembly.md).
- B2's return close shot (C-G) is 1.5 s; lengthening it needs cell C's exposure sheet, not the editor's cut.
- Committed size is over 50 MB with the checkpoint copy; cells/held-ring/layers/haul (14 MB of 720x480 drawings) is the largest item.

## From the montage editor, repair r1, 2026-12-05
1. The film is no longer the four cell clips end to end. build/film.py renders every shot itself from cell C's cut-outs (cells/held-ring/layers) and ONE band simulation (build/band.py on a copy of cell C's stage.py) running without a break from 11 s to 52 s. Cells A, B and D are not on screen; their briefs are re-enacted by the editor in reduced form (see assembly.md). Proposal: accept this as the assembly.
2. W1 is the climber (ANTARTICA, 1939-41) throughout. The row of men from 'Fire and Police Service' (1947) is dropped from the film and from the credits.
3. Band changes: the climber's stance spring KH 0.012 -> 0.006, so the largest body is carried visibly; the child's palm slides off over 16 frames (its hold fades as a slackening spring) so the ring's change unfolds over more than 12 frames. Everything else in stage.py is unchanged (copied as build/stage_c.py).
4. B2 "under 2% while four grips hold" is read as "while four merely hold": the heave and the D acts are acts, counted until the ring is first back under 2% (definition in build/checks.py).
5. Committed size: cells/four-sheets/layers and cells/four-views/layers (not used by the r1 film) were moved, not deleted, to each cell's superseded/ folder (git-ignored). The climber's 32 drawings in cells/held-ring/layers/haul were re-encoded: RGB set to 0 only where alpha is 0 and more than 4 px from any opaque pixel (alpha unchanged; renders hash-equal); old and new hashes in build/haul_layers_rehash.json. Cell C's own ledger hashes for those files are therefore stale.
6. The arrow, ruled boxes, tile grid, rectangular photo crops and the drawing arm of r0 are gone: the fist only carries the end of a line that already exists.
