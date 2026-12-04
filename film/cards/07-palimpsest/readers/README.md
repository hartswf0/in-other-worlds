# Reader material and records (S273), card 07, checkpoint r0

**Reader verdicts: none. The fresh-reader tests were NOT RUN.** The montage editor cannot start a separate reader from its session, and neither could any cell maker. Nothing below is a result; it is the prepared test.

## What is here

| file | what | frames |
|---|---|---|
| `film-lift.jpg`, `film-put-back.jpg`, `film-cover.jpg`, `film-see-through.jpg`, `film-press.jpg` | 32 evenly spaced frames of each cell from the assembled film, silent, textless | `strip_frames.json` |
| `film-cells3to5.jpg` | 48 frames of film frames 576-1391 only (bar B6) | `strip_frames.json` |
| `control-put-back.jpg` ... `control-press.jpg` | the same frame numbers from the control cut: every black line removed after cell 1 | `strip_frames.json` |
| `cell-lift-cause-strip.jpg`, `cell-lift-shot4-strip.jpg`, `cell-put-back-cause-strip.jpg`, `cell-see-through-cause-strip.jpg` | the cells' own cause strips as delivered (cover and press delivered none; the editor's strips stand in) | cells' proofs |

The control film itself is `sources/edit/control.mp4` (not committed; rebuilt by `python3 build/film.py --control`).

## Protocol (frozen in `state/predictions-film.json`, sha in `state/predictions-film.sha256`)

1. A reader sees one arm only (film or control), strips only, no title, no card, no sentence, no file names that give the subject away.
2. **Unprompted recognition** first: "Say what happens." The answer is recorded verbatim before any question is asked.
3. Then the eight plan questions, in order:

   1. In the first ten seconds, what does the woman do, and what is left on the surface when her hand has gone?
   2. The cup comes back down more than once. What is different between the times, and what can you see on the surface after each?
   3. Later something is poured. What does it do to what was already on the surface? Is anything left uncovered, and what is inside it?
   4. After the man looks into his machine, what changes about the poured patch?
   5. Near the end a man closes a heavy lid and a quick run of round things follows. What do all of them have in common?
   6. Was there a moment when the surface looked as if nothing had ever happened on it? What made that possible?
   7. Describe the last image. Where did each of its parts come from in what you saw before?
   8. In one sentence, what is the film saying?

4. **Rule compliance** is a separate table and comes from measurements (cells' proofs, `state/audit.json`), never from the reader. The two are not merged into one score.
5. Scoring and falsifiers: `state/predictions-film.json`.

## Records

| reader | arm | unprompted | q3 | q4 | q5 | q7 | date |
|---|---|---|---|---|---|---|---|
| (none) | | | | | | | |

## Editor's own reading of the strips (not a fresh reader; perceptually judged from frames, knows the plan)

- Cell 1 film strip: a woman stands a cup inside a lumpy outline, bends, takes it away; a small oval stays. The oval is small against the frame in the last shot.
- Cell 2: a cup comes down, stands, is taken up, an arm crosses, a hand brings a cup down, the cup stands in an oval. Both landings look alike; "beside" is not on screen.
- Cell 3: something is poured into an oval outline and nearly fills it. It reads as filling a rim more readily than as covering a trace.
- Cell 4: a man at a machine; a painted case; its X-ray; an ochre patch; a line grows round inside it.
- Cell 5: a man lifts a lid; a disc is laid, lifted, shoved; many round pictures with one ring across each; the mark.
- Control strips: cups, a pour, a patch, round pictures; no line anywhere after cell 1. The older mark's photographic patch (film frames 422-445) survives in the control, since it is a photograph, not a line.

## r1

`r1-film.jpg` (every 12th frame of the whole film), `r1-cell2-with-moves.jpg` (frames 244-516, every 6th) and `r1-tilt-and-press.jpg` (frames 1007-1354, every 6th) are silent, textless strips of checkpoint r1, cut by `build/audit_r1.py`. The control was re-cut for r1 (`sources/edit/control.mp4`, lines removed from frame 244 on). No reader has been shown any r1 material. The `film-*.jpg` and `control-*.jpg` strips above are r0.
