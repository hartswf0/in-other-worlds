# proof — cell 4, passage (film 0:38-0:53, 360 frames)

Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody has seen this in real time with sound. Numbers are in `proof.json` (written by `build/verify.py`); the graph and its log are in `trace.json`.

## B43 Collage Graph Rewriting
**What was done that is this SCION.** A typed entity graph (`trace.json: entities`: MOWER tool/G, KIT tool/O, CRANE animal/O, SHEET cloth/G, WORDMARK and SENTENCE type/PAPER, each with source, motif tags, `rewritten_from` or `remainder_of`) and five rules with preconditions and effects (`rules`: enter, replace, exit, remainder, partial). `build/scene.py make_trace` runs them per frame against the rendered masks and asserts the enter precondition (the build stops if a released object is not wholly inside: it did stop once, on the tripod, 129 px outside, and the entry pose was corrected).
**Tests and results.**
- Every rewrite meets its preconditions: 11 graph events, all `pre_met` true. MOWER enter at f56: released true, 0 of 10,674 px outside the lens (2 px margin); replace at f74 after 18 frames; KIT enter at f258: released, 0 of 8,716 px outside; replace at f276. **structurally verified** (pixel counts **measured**).
- Partial entry (f160-200): at most 3,619 of 10,069 px inside (36 %); zero graph events other than `partial`; no new type; the kit is set down with the same parameters as before; graph before and after identical. **structurally verified**.
- Source and identity kept for each entity (`proof.json: rewrites.identity`). **structurally verified**.
- "A viewer of the contact sheet can say what went in and what came out": from `sheet.jpg` I can see the mower leave the boy's hands and a bird appear on the man's side, and the camera leave the man and a white shape appear at the boy's hands. The mower is mostly eaten by the arc from f30, so what goes in is clear at f0-f30 only; the bird is small when it first appears (f74-f84). **perceptually judged**, by the maker; the independent critic named by the SCION is not available in the cell.
**Failed or not done.** No rejected-alternative gallery beyond the list in `ledger.json: rejected`; no operator page; no independent critic.

## B3 Max Ernst — Surreal Collage Grammar
**What was done.** Two hybrid substitutions chosen by rhyme between different films: reel-and-handle (Health: Your Posture, 1953) to wings-and-legs (Bosque del Apache, 2005): a long handle with a spoked wheel becomes long wings on thin legs; cloth-and-legs (the camera's dark cloth on a tripod, THE PHOTOGRAPHER, 1948) to a white cloth (Health: Your Posture): dark cloth goes in, white cloth comes out. Seams are emphasised, not hidden: every object is cut hard at the arc. Recurring motif in changed function: the perch (camera, then hat, then the man's arm); the cloth (focusing cloth, then sheet).
**Tests and results.**
- Seam is the arc within 2 px on every transit frame: 232 object-frames measured, max 1.92 px (MOWER 1.35, KIT 1.39, CRANE 1.92, SHEET 1.31). **measured**. (It failed at 2.80 px with cell 3's 1 px margin; this cell cuts at the lens itself.)
- The arrival is still in the far world at the end and is used: at f359 the crane (4.9k px) stands on the man's held-out arm and the sheet (4.8k px) is held by the boy. **perceptually judged** from `sheet.jpg` f330-f359; the bird overlaps the man's hat and is clipped by the top of the disc.
- Each fragment has a rights row: `ledger.json` F1, F2, F5 (pictures), F3, F4, F6 (sound), F7 (plate). Rights are as listed by the archive, not cleared.
**Failed or not done.** The reel-to-wings rhyme rests on a hand-animated wing beat (the source is a freeze frame), so the "motion rhyme" is made, not found. The sheet cut-out keeps two straight scissor edges and reads as a white paper shape more than as cloth. No independent critic.

## S220 Interstice Cinema Lab
**What was done.** The interval is an operation with a record: `interval_frames: 18`, entry and exit frames logged, nothing of the object drawn during it, the third sound raised (-16.6 dBFS inside the intervals against -26.8 outside, **measured**). Fixed control: the same entry rendered with a continuous visible crossing (`build/scene.py control`): the mower slides on through the lens and is swapped for the crane at mid-lens.
**Tests and results.**
- Control puts a picture in the lens: 34 of 64 control frames have non-paper pixels in the lens, up to 12,679 px. Kept in `sources/passage/control/` only. **measured**.
- Film version: 0 pixels of O∩G differ from the empty stage on all 360 pre-encode frames; in the encoded clip every lens pixel more than 3 px from the arcs is within 10/255 of paper (limit 12). **measured**.
- Side by side on one strip: `strip_interval_vs_crossing.jpg` (top: interval; bottom: visible crossing).
**What the interval makes possible that the crossing does not (perceptually judged from the strip):** with the crossing there is one object that turns into another at a point in a place; with the interval there are two events and no place where the change happened. That is a reading of ten frames, not a viewing test.
**Not done.** No reading or screening of Deleuze's examples (declared in plan.json `not_enacted`); no independent viewer; one control only.

## S241 Imagetext Transformation Lab
**Records** (text span / image region / juxtaposition / operation):
- T1: "in other worlds" (ink mask of `ref/card.png` box 39,247-328,285) / the lens O∩G / the line lies on the paper under the place it names, which holds nothing / leaves from under the lower cusp on f112, the frame the crane touches the camera, falls 2.4 px/frame², rests at f124 at the card position (y 657 stage px).
- T2: "Two worlds make a third." (box 58,302-305,324) / the same lens / lies below T1 / leaves the cusp on f312 when the boy has the sheet, passes behind T1, rests at f327 (y 803).
**Tests and results.**
- No type pixel inside O∩G or over a disc: 0 on every frame (type is clipped against both discs dilated 5 px). **measured**.
- Each line appears within 2 frames of a logged landing: wordmark first visible f112 (landing f112), sentence f313 (catch f312). **measured**. First type at film 42.67 s (after 0:41).
- Three matched endings exist: `endings/image_only.png`, `type_only.png`, `both.png` (last frame, 640 px), with pixel counts in `endings/endings.json`.
**What the combined version does that neither does alone (perceptually judged from the three frames).** Image only: two people each holding something that is not theirs beside an empty shape; nothing says the empty shape is a thing. Type only: a sentence claiming a third with two discs and a hole; the claim has no instance. Both: the sentence's "third" has only one candidate on the page, the empty lens, and the words lie outside it, so the text points at a place the image refuses to depict. This is not a translation of one into the other: the image does not say "third", and the sentence does not show the bird or the sheet. What is lost in each direction is left as stated.
**Not done.** Mitchell's distinctions were not retrieved (declared). Whether a reader takes the lines as "dropped by the lens" and not as a caption is **unknown** until the blind readers answer question 6.

## Backbone
- B29 GrabCut: sheet (24 frames) and first crane attempt; B30 SAM 2: not enacted, no model installed; B31: 1 px Gaussian feather on hard mattes only, no matting solver.
- Contrast: crane 63.2, sheet 153.0, man 119.4, boy 98.9 against their discs (limit 60). **measured**.
- Figure height: boy at least 349 px; **man fails**: 287-317 px on 296 of 360 frames (limit 320). **measured**.
- Continuity: frame 0 equals cell 3's last trace row on all shared parameters (read at build time). **structurally verified**.
- Sound: no 0.5 s window under -25.9 dBFS; third is -240 dBFS with either bed muted. **measured**.
- Format: 960x960, 24 fps, H.264 + AAC, 15.0 s, 1.16 MB. **measured**.
- 165 distinct frames of 360; the 24 sheet mattes were looked at on one contact sheet, not corrected by hand one by one.
