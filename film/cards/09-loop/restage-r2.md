# Card 09, The Loop: branch A (staging fault), from checkpoint r1

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nothing was viewed at speed or listened to. No blind reader saw this branch.

film.mp4: 960x960, 24 fps, 1440 frames, 60.0 s, H.264 + mono AAC, 6.66 MB, sha256 prefix 287979cca359a35e (measured). Frames 0-404, 600-857 and 960-1439 are r1's frames unchanged (hard links; the poster equals r1's, measured). Changed: film 405-599 (cell 2 from the hand's entry) and 858-959 (cell 3's second return and last wide shot).

## Hypothesis applied

A: the material is adequate; the consequence was given no screen time or scale. Same clips, same cut-outs, same simulations, same ink. Only when things happen and how large they are was changed.

## What was changed

Cell 2 (`build/stuck_render.py`, a patched copy of cells/stuck/build/render.py; writes only under branch-a/):

| item | r1 | branch A | label |
|---|---|---|---|
| hammer matte through the blows | per-frame mattes 281-304 that fragment (head detached or missing at 546-551) | one whole matte (source frame 304) carried rigidly; the swing is a rotation about the fist | structurally verified |
| hammer scale in the locked close shot | 3.0x, head about 60 px | 4.2x; hammer-and-fist matte median 607 px wide (max 683) of 960; head about 95 px | measured (b47), head size from frames |
| wind-ups | not distinguishable | soft: head lifted 13 degrees (about 120 px above the arm); hard: 38 degrees (about 330 px, head near the top of the frame) | structurally verified, from frames |
| contact | 1 frame | soft held 474-476 with the arm pressed down; hard held on the arm 550-564 | structurally verified |
| after the soft blow | arm tips for 474-478 | needle leaves the line by up to about 95 px on screen and comes back down on the same line over 16 frames (477-492), small second bounce to 499; ring keeps turning and darkening | structurally verified; gap visible in frames 483, 487 |
| soft blow's sound | knock at gain 0.22 | knock at 0.42 at frame 474 (19.75 s) plus two small landing ticks; high-passed level rises 9.6 dB across frame 474, 19.7 dB across 550 | measured on the decoded track |
| after the hard blow | 200 px of stroke present at frame 550 | the frozen run-out path is laid by arc length, eased: first step 22 sheet px instead of 46 plus a jump; the hammer stays on the arm and travels with it for 14 frames while the stroke grows | structurally verified; from frames 550-564 |
| hover | hand raised and still 409-469 and 479-542 | hand enters 14 frames later (423); in the close shot the hammer is never still: it lowers, taps, lifts and draws up continuously | from frames |

The run-out ink is the same 50 frozen samples with the same widths, stamped segment by segment; only each sample's contact frame changed (`out/stuck/line_stuck.json`, r1 frame kept as `frame_r1`). The needle ends at the same point (1787.3, 685.6). The capture rule, theta_c 17.75, both blow angles (10.9 capture, 46.0 cross) and the lamp are unchanged.

Cell 3 (`build/cross_restage.py`; imports the cell's own sim.py and render.py, edits neither): display frame D shows simulation frame g(D). 24 frames are inserted at the change of foot and taken from the end of the last whole-sheet shot, where the blade is already off the paper.

| film frames | on screen | label |
|---|---|---|
| 858-883 | first boot comes in on the old line, as r1 | unchanged |
| 884-891 | it stands; the other foot comes down turned 29.2 degrees, lands 892 with the knock | structurally verified |
| 892-907 | the new blade is held on the old line 16 frames; no ink is laid (ink pixel count constant 884-907); the first boot lifts away and is last in view at 902 | measured (`out/cross/restage.json`) |
| 908-935 | only then the blade moves: first new ink at 908, across the old stroke at 912, the lamp comes up; one boot in frame | measured |
| 936-959 | whole sheet: boot lifts and leaves; figure alone from about 947 | from frames |

Final ink mask after this cell: 0 pixels different from r1's (measured), so cell 4 and the coda are untouched. Boot width in the junction framing: median 481 px, minimum 301.

## Against the bar

- B2 sizes: hammer matte 607 px median, skate 481 px, both over a third of the frame (measured). Failed outcomes: 76 frames between blows, 151 frames on the captured lap (unchanged). No state change with the body out of contact: the stroke starts under the hammer; the crossing starts under the held blade (structurally verified).
- B2 reading: **unknown**. I judged the frames myself, which is weak: the soft tap now shows a needle that jumps off the line and falls back, the hard blow a higher swing and a stroke growing under the hammer; the change of foot shows one boot leaving before the other moves.
- B3: 0 photographic pixels over the ring interior in cell 2 (289 frames, measured). Cell 3's whole-sheet frames show the same simulation frames as r1; not re-measured.
- B4, worse than r1 on one count: the blows use ONE matte carried rigidly. On-screen hammer mattes are 9 frame-by-frame (source 271-279, film 421-451) plus that one, not 24. `b47.json`'s "33 distinct" counts a pose table the close shot no longer draws. This is what the hypothesis asked for and it breaks the letter of B4 for that sequence.
- B4 stills in 264-959: 903-907 (5 frames, the held blade alone) and 950-959 (figure alone). Sound: quietest half second -35.3 dBFS at 22.4 s; no silence (measured).
- B5, B6, A1-A4: as r1. The final figure is still not a plain X (not in this hypothesis's scope).

## Not done, or weak

- "Hammer head at a third of the frame" was not reached. The source is 320x240 and the head is about 22 px there; a 320 px head would be a 14x enlargement of nothing. It is about 95 px, soft-edged, and may still be named "mallet" or "stick with a knob". The fist is only partly in frame at the upper right.
- The medium shot before the blows (421-451) still shows the old small per-frame mattes, so the hammer changes look across the cut at 452.
- The needle's hop is a display mapping: the lateral model's own peak excursion for the soft blow, enlarged 3.5 times and given a ballistic fall. The model decides that it returns; the height is staged.
- The second foot is still the first boot mirrored. A reader may still say "two copies"; they are now together for 18 frames and the crossing is made by one.
- The entry click now sounds about 4 frames before the hand is first large (sync entry -4.3 frames); the two blows are within 0.1 frame.
- build/measure.py, docs.py, ledgers.py, pages.py were copied but not re-pointed or run; `build/branch_measures.json` holds what I measured instead. ledger.json was not regenerated for this branch.
- Cell proofs, cell ledgers (stale licence wording, "r2" labels) and clip.mp4 files under cells/ are outside the branch and untouched.

## Branch copies corrected

credits.json: "r2" labels read r1; F-stuck-e3bb83b5 start/end now the stretch used, with the whole-clip 40 percent voiced finding and the unchecked 4.6 s stretch stated; hammer credit states the true matte count; coda spider credit explains 27 against 15; Winter in Den Haag risk stated. assembly.md, index.html, notes.txt carry a branch note, including that S015 in the coda was measured, not run.

## Rerun

python3 branch-a/build/stuck_render.py; python3 branch-a/build/cross_restage.py; python3 branch-a/build/film.py (needs the card's sources/ for cells 1 and 4 and r1's cell 3 frames).
