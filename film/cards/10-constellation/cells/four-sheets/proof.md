# Cell four-sheets: proof (repair r1)

Evidence labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody viewed the clip in real time or listened to it.
Rebuild: `build/extract.sh && python3 build/cut.py && python3 build/render.py` (extract.sh makes the frames and wavs in ../../sources/four-sheets/ from the cache clips). r0 is kept as clip-r0.mp4, its scripts in r0/.

## What changed from r0
- The pistol clip is shown as what it is. No line is laid through a grip. The whole row of men is one straight scissor cut (no matte, so no foliage wedge on a face), and the handmade band lies on the ground under their boots. In this world no hand is on a line, and the film does not pretend otherwise.
- The fire hold is gone. The second hold is now the policeman: 24 consecutive source frames (4-27) in which his arm comes up.
- The marker world has no drawn line: its line is the real ink in the footage, cut out with the arm; the ink left on the board at source frame 100 is its piece in the last shot.
- The band is no longer a uniform stroke: an uneven filled ribbon, the same uneven object in every frame (made in code; not scanned, not drawn by a hand).
- Nothing is enlarged more than 4x from a 320x240 source (was 6.6x). The policeman is cut at 720x540 from the 1440x1080 source.
- Wide shot: three arrangements by hard cut, pieces 56 to 200 px high (were 20 to 60), sheets present only in by-film, by-size drawn at a different size rule so it is visibly a different picture.
- Sound: nothing from the silent child clip (r0 amplified its noise floor and logged nine spans; removed). A 1940 clip of a boy at a door is laid under the child.

## What is on screen (295 frames, 12.29 s; the plan says 0-11 s, see amendments.md)
- f0-216: torrent, 9.04 s. 36 cut-outs, 4 frames each (5 for close pieces), hard cuts, each world on its own sheet. Order by touch: hand off the line, on and still, on and moving.
- f20-43: policeman hold. The band's end comes in from the right at 20 px a frame; the arm rises; at source frame 10 the end meets the palm and from then on sits on the palm every frame, gathered in a wave behind it (the palm moves 125 px left and 60 px back right; the end goes with it).
- f44-57: the same sheet with the policeman lifted off. Nothing stops the band; it runs across and off the sheet.
- f130-159: child hold (kept from r0, re-cut): 30 consecutive source frames, the palm slides down the upright band, which travels with it 36 px across and 87 px down.
- f217-270: three arrangements of the same 36 cut-outs, 18 frames each, by film / by touch / by size.
- f271-294: four pieces of line lying apart on bare paper: the ground band, the real ink, the upright, the stopped band still gathered at its end. No ring, disc, centre or type.

## B4 Mouris Image Torrent
Did: 36 images plus two holds in 9.04 s, source reference for every image (atlas/fragments.json), clip sound cut with picture.
- 36 images in 9.04 s, inside 25-50: measured. Owed figure was 10 s: short by 0.96 s.
- Every image has clip id, source frame, time span: structurally verified (91 fragments, 0 without a span).
- "A silent viewer names the recurring thing after one pass": NOT TESTED, again. This maker has no way to start a fresh agent or ask a person. A silent, textless frame run is prepared for the reader who is run separately (sources/four-sheets/frames-reader/run_*.jpg, every 2nd frame in order, no numbers). My own judgment from frames is worth little here and I expect a mixed answer: a hand meets a line in three worlds (marker tip on ink, palm on the upright, palm stopping the band); in the fourth, boots stand on a line and the hands hold pistols. A reader may well say "people and a black line", not "hands on a line".
- Spoken-word pivot: not enacted.
- Sound: no gap of 0.5 s under -50 dBFS, mean -18.4 dBFS, peak -1.8: measured. No clip stretch of 1 s or more used twice: measured (43 spans). Speech may be intelligible in the 1.0 s policeman hold, the 1.25 s under the child hold and the 0.75 s under each wide arrangement: unknown. What the door clip's sound contains: unknown.

## S120 Reconfigurable Image Atlas
Did: image-ID table with content hash (atlas/images.json); three arrangements of the same 36 IDs, all on screen; position and drawn size of each ID in each (atlas/arrangements.json).
- 36 IDs in each arrangement, identical sets: structurally verified. 72 abandoned placements with old and new position and distance; 6 placements rejected during layout: structurally verified.
- Movement is tracked by ID across hard cuts, not shown as sliding (r0's slides read as the film-maker pushing pieces).
- Weak: pieces overlap each other in fans in all three; in by-size the policeman and child pieces interleave untidily. No readers compared what each arrangement makes findable.

## S121 Quotation Constellation
Did: fragment records (clip, source frame, span, box, cut method) in atlas/fragments.json; arrangements hold IDs, positions, sizes only.
- 91 fragments, 0 without a source span; 55 unassigned to any arrangement (54 hold frames and the ink), listed: structurally verified. Touch tags are stored as tags and marked as judged by eye.
- Not done: no critic traced counterexamples; no fragment moved between groupings except by the three rules.

## S046 Immersive Montage Archive
Did: the same 36 clip intervals under two taggings, touch (by eye) and scale (cut-out height over source frame height, measured), give two cutting orders by explicit rule (atlas/montage_audit.json). clip.mp4 uses touch; alt_scale_order.mp4 is the scale order (silent, torrent only).
- Same set of 36; 35 of 36 positions differ: measured.
- Not done: nothing is navigable; no retrieval comparison.

## What could go otherwise, and is seen to
The policeman's palm. While his arm is down (source frames 4-9) the band's end comes on; when the palm is up the end stops on it and follows it; with him off the sheet the band runs straight through. Whether the line is stopped depends on the palm: measured in atlas/timeline.json (halt_hold_state: stopped false for 6 frames, true for 18; band end 16 px from the tracked palm in every stopped frame; then 14 frames running to x=22). Honest limits: the rise of the arm is real footage, the stop is a rule in code that reads the tracked palm; and the "otherwise" case is made by removing the cut-out, not by the man lowering his arm (the source cuts away before he does).

## Mattes (perceptually judged from layers and frames)
- Fire: none, by choice. Marker: clean; small bits of the pre-existing loop come with the ink.
- Child: head keyed, no bites in the frames used; the two early frames (10, 26) show the back of the head. The close piece at source frame 40 is a blocky hand with a slab of door.
- Policeman: head and hand now tracked. From about source frame 22 the forearm is a straight bar (the keyed sleeve line) and in a few hold frames the hand is missing, so the band ends just off the sleeve. The close piece is soft.
- B29 GrabCut used; B30 SAM 2 not installed; B31 alpha matting not run.

## Frame-by-frame
54 frames re-cut from consecutive source frames (24 + 30) with the band redrawn against the tracked palm each frame, plus 14 frames of the band running. 108 distinct frames of 295: measured.
