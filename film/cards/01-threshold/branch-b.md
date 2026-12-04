# Branch B — card 01, The Threshold

Start: checkpoint r1. Output: `branch-b/film.mp4` (960x960, 24 fps, H.264 + AAC, 60.92 s, 1462 frames, 2.80 MB; measured with ffprobe).
Nothing was played in real time with sound. Everything below is from decoded frames, traces and level measurements.

## Hypothesis tested

Explanation B: the r1 readers read the pictures correctly; the staging and the edit told another story (the longest hold was an open palm, the knocks had no rhythm, a car then arrived at the man, the coda stopped on a cocked arm in silence). So the puppet, the mattes and the cells are kept as they are. No piece was re-cut, the fist is the same dark block as in r1, and nothing was foraged.

## What was changed (and only this)

1. **The knock, 0-12 s** (`build/film.py`, `build_track`). One rim point, 118 degrees, for every contact. Three sets of three raps: contact, two exposures of recoil (38 and 66 px off the rim; third set 40, 75, 100 px), contact. Contacts are 6 frames apart (4 a second) in sets one and two and 8 frames apart in set three: film frames 70, 76, 82; 132, 138, 144; 200, 208, 216. Each contact is the identical pose returned by `World.knock()` and carries one handmade knock sound. After each set the fist stays on the rim and the head leans 9 degrees toward it (listening holds of 1.8 s, 2.0 s, 1.2 s). Then the arm falls and he stands.
2. **The open-palm hold is deleted.** No pose in the film uses the flat-hand piece (structurally verified: `profile` is `fist` in every committed pose).
3. **The car is dropped.** The film leaves cell law at its frame 238, after the second dive. The second ring turn and the car are not in the film. The film is 3.1 s shorter than r1.
4. **The coda is completed, 0:50-0:57.** Head lifts, fist rises, three raps at the same rim point (frames 1260, 1266, 1272), fist kept on the rim with the head leaned in for 1.7 s, the arm falls, he stands 1.3 s. The hiss bed, knocks and cloth run to the cut, and the bed continues under the end card (0.5 s fade at the very end). There is no digital silence after the last knock.
5. **The dark woman** (`branch-b/cells/call/build/02_runtime.py`, re-run; the card's cell is untouched). She now waits just behind the light woman, not 90 px short. When the light woman is 462 px along (declared constant) she follows, to 3 px short of the lens line at her feet, and is in state `stop` from tick 64, the tick on which the light woman's photographic pixel count reaches 0 (render_log.json, measured). Three ticks later she steps back 6 poses of 7 px. New events in the trace: `follows_to_edge`, `halt_at_edge`, `body_consequence`. She still declines the joint action by her utilities; the following is one added declared rule, not a new decision procedure.
6. **A mark on the ring line** (`branch-b/cells/law/build/04_render.py`, re-rendered). A handmade black bar, 44 by 12 px, standing outward from the ring line, turned by the same angle as the ring's law. It is wholly outside the ring's interior (so never in the lens). It starts 20 degrees below 3 o'clock, not at 3 o'clock, because the cell's own test measures the ring line on that row; with the mark at 3 o'clock two of the cell's B5 tests failed for that reason, and I moved the mark, not the test.

## Kept as the critic asked

The twin push is byte-for-byte the r1 code (`build/push.py` unchanged): pre-encode difference 0, decoded mean difference 0.04, overlap luminance 26 against 242, hard cut (measured). The child's reach, hand on the edge and look out are the same cell frames in the same order (cell call's child machine is not edited; its transitions fall on the same ticks 12, 40, 100, 104). The lens: 990 lens-open frames, 0 failures (measured). Photograph on black against contour on paper is unchanged. Registration: disc and ring fits within 1 px of ref/geometry.json; no type before the end card (measured); the list of what was not run is in assembly.md.

## Frozen bar, on this branch

| bar | result | label |
|---|---|---|
| B1 no type before the end card | pass | measured |
| B1 a blind reader says "one action twice, two results; someone refused" | NOT TESTED on this branch | unknown |
| B2 | pass (0 / 0.04 / 26 / 242 / hard cut) | measured |
| B3 | pass (0 of 990 lens frames; 0 ring-interior failures) | measured |
| B4 | pass on the ledger; see limits below | structurally verified |
| B5 | pass | measured |
| B6 | pass: 60.92 s, 2.80 MB; cells call and law have branch trace.json and proof.json from re-run code (16 of 16 and 22 of 22 tests pass) | structurally verified / measured |
| A1 | pass (four windows, each over 90 dB) | measured |
| A2 | pass | measured |
| A3 | see below | perceptually judged |
| A4 | pass | structurally verified |

## What the frames show (perceptually judged, by me, not blind)

Strips: `branch-b/frames-branch/knock_set1.jpg`, `knock_rest.jpg`, `coda.jpg`, `woman.jpg`, `ringturn.jpg`, `every1s.jpg`; `branch-b/frames-check/strip_fist.jpg`, `strip_woman_stop.jpg`.

- **Knock.** The arm block comes up from the waist to the lower left of the disc, drops back and returns three times, then stays against the rim with the hat tilted in. This happens three times, then the arm goes down. The open hand is gone, so the longest hold is now the fist on the rim. What I cannot claim: the hand is still a dark block on a dark sleeve, and the recoil is a movement of 40 to 100 px of that block. Whether a reader who has only frames calls this "knocking and not being let in" and not "a man holding a bundle against a disc" is unknown. If a blind reader still fails here, hypothesis B is refuted for the knock and the piece itself has to be re-cut (hypothesis A's repair).
- **Coda.** Same three raps, hold, and the arm visibly falls; the last second is the man standing with his arm down by the unchanged mark.
- **Woman.** The dark woman walks up behind the vanishing one, is against the lens edge at her feet when the other is gone, stands, and backs away. Her upper body is still about 30 to 100 px from the line, because the lens edge leans away from her above the feet. It reads to me as following and stopping at an edge; whether it reads as declining or as being refused I cannot tell from frames.
- **Ring turn.** The bar goes from about 4 o'clock to about 1 o'clock while the contour boy walks, in nine steps, and stays there through the second dive. The boy's contour still tips over with the ring, since he is rigid with it; the mark gives that tipping a cause but does not remove it.
- **Cut to the coda.** The mark and the boy's contour are gone at the hard cut from law to coda, as the child and women are gone at the cut from call to law.

## Cost of this branch, stated

- S217 Emergent Possibility: the unlisted outcome was found and tested in the cell with the car; the film no longer shows it. The cell's clip in `branch-b/cells/law/` still contains it.
- Cell law frames 238-335 (second ring turn) are not in the film.
- The first whistle is still cut off when the light woman enters the lens (unchanged from r1).
- The S198 script reader still reads the man as "unclear" and does not find the untouched region; its internal frame window was not re-tuned.
- Proposed for amendments.md (I did not edit it, being confined to branch-b): accept the ring mark as a handmade element of cell law only; accept the film leaving cell law at frame 238; accept the dark woman's "follows to the edge" rule in cell call.

## Corrections made in the branch copies

- `build/film.py` docstring: "The makers generated no imagery; the origin of the plate (the end-card type) is unknown."
- `index.html` meta description: "archive film found through the Moving Image Archive; rights not verified", and the plate is named.
- Licence wording in all archive credits (credits.json, ledger.json, index.html): "rights status of this film not established; the archive describes its corpus as largely public domain", with the note that only a corpus-level statement is cached and that the archive site was refused by the network proxy, so nothing was re-checked at source. I made no network request.
- `author` is now "not established (producer not recorded in the cache)" with a separate `found_via` field. Producers were not researched.
- Credits carry `times_are`: the cached clip range, not the frames used.
- `index.html`: "in part" added for Rule Invention Lab and Emergent Possibility Lab; the Twins entry says the cell's judge and fork record describe the first staging and were not re-run on the push in the film; call and law are stated to have no critic verdict in this branch.
- `ledger.json` (from `build/proofs.py`): el:diver now records the Lanczos x2.2 enlargement; el:car is removed with the car (Formations is no longer credited: 6 archive credits plus the plate); a note records that cells/twins/ledger.json still describes the stand-in man and the walk-in staging, neither in the film. `branch-b/cells/call/ledger.json` and `cells/law/ledger.json` are copies of the card's cell ledgers and do NOT yet describe the branch changes (the follow rule, the mark); those are recorded in the film ledger's editor_additions and handmade list.
- assembly.md records that the cell critics' outputs are not on disk.

## OPEN DECISION FOR THE USER (unchanged, not resolved here)

The end card (last 96 frames, 4 s) and the right half of side-by-side.jpg use raster pixels from project plate V057. Its author, licence and how it was made are not recorded. Only the user can say where the plate came from. If it is model-generated and the no-generated-imagery rule covers the card's own plate, the end-card type must be set in a free font or dropped. All branch documents say "unknown".

## Not run

No SAM 2 (not installed; cv2.grabCut throughout), no alpha-matting solver, no blind reader on this branch, no critic on the re-run cells, no licence check at source, no real-time playing with sound. Cells knock and twins were not re-run (read through symlinks). Nothing outside `branch-b/` was written; nothing was committed.

## Rebuild

    cd branch-b/cells/call && python3 build/02_runtime.py && python3 build/03_render.py && python3 build/04_tests.py
    cd branch-b/cells/law && python3 build/04_render.py && python3 build/05_tests.py
    cd branch-b && python3 build/film.py && python3 build/proofs.py && python3 build/strips.py   # strips need frames-branch/ from ffmpeg
