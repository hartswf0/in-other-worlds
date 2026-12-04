# Reviews: card film 03, The Nested World

Promoted checkpoint: **r1**. Passed: **no**. Both checkpoints were judged "inconclusive": neither is a pass, and in neither did the critic find the references stronger. Nobody watched the film at speed or listened to it: critics and readers worked from extracted frames and from audio measurements (levels, silence detection, spectrogram).

| Checkpoint | Critic's verdict | Holds beside benchmarks | Blocking conditions met | Attribution |
|---|---|---|---|---|
| r0 | inconclusive | yes | 4 of 6 | ok |
| r1 (promoted) | inconclusive | yes | 5 of 6 | ok |

Limits of this record. The keeper received the review data cut off part-way through r1's first blind reader. So: r0 is complete (critic, both readers, rights notes); r1 has the critic in full, reader 1 only as far as answer 1 and the opening of answer 2, nothing direct from reader 2, and no rights notes beyond the summary flag "attribution ok". What r1's readers said beyond that is known here only through the critic's quotations of them, and is marked as such.

The files in the card folder (assembly.md, credits.json, film.mp4, index.html before this keeper's verdict edit, ledger.json, notes.txt, poster.jpg, proofs.json, build/) are byte-identical to checkpoints/r1/. film.mp4 by ffprobe: 960x960, 24 fps, H.264 + AAC mono 48 kHz, 53.708 s, 7,484,109 bytes.

---

## r0

**Critic: inconclusive. Holds beside the benchmarks sampled (anemic-cinema, cercle-vicieux). Blocking 4 of 6 (B3 and B6 unmet).** Film: 57.83 s, 7,546,855 bytes.

### Unmet conditions

- **B3 (measured), blocking, NOT MET.** Not met as written. The critic's own decode of film.mp4, zones built from the event-log geometry, 6-level tolerance and 2 px edge: 178,090 non-paper pixels across 714 audited frames, and every audited frame has at least one. Per shot (middle / crescent bad px): P2 10,057 / 21,389; P3 661 / 2,167; R.A1 1,008 / 0; R.A2 2,608 / 4,719; R.B1 186; R.B2 137; R.B3 704; T.WIDE 21,984 / 53,882; T.CLOSE 15,801 / 39,719; E1-E4 552 / 2,516 in total. At a 4 px edge 19,959 remain. Maximum deviation is 79 levels in R.A1 (the thumb tip inside the middle while carrying) and 70 in T.CLOSE. The offending pixels are specks hugging the black and ochre edges, consistent with codec ringing and chroma bleed; no object, picture or type sits in a zone in the frames the critic looked at. This matches the maker's proofs.json figure exactly. Outside the audited geometry, a face disc is dropped into a photographic ring (28 s) and a face appears at the bottom centre of the rings at 44.5-46 s; reader 2 noted this as contradicting "kept empty".
- **B6 (measured), blocking, NOT MET.** Format, hard cuts, continuous audio and scale changes are met. Not met: the distinct-frames clause. On decoded frames, 64 three-second windows hold fewer than 24 distinct frames, the first starting at 52.2 s, minimum 8 at frame 1268. All lie in the end card, which is four held images with static runs of 22, 17, 17, 17 and 22 frames. Never listened to.
- **A2 (judged from frames), NOT MET.** The girl's face is clearly legible. The capping hand is legible as a hand over a round thing. The woman's thumb is not: the remote hands are a soft, teal, heavily enlarged blur in which fingers lie flat on the keys and no thumb press can be picked out. Readers also could not identify the lens (called a knob or peephole).
- **A4 (measured), NOT MET.** Taken from the maker's figures, not re-measured by the critic. Committed size reported as 47.3 MB (the folder on disk is 2.8 GB with sources and frame folders ignored). Halo audit: 101 of 102 layers pass; cells/look-in/layers/ring_R3.png has a 3 px dark edge band, which fails the 2 px clause. From the spectrogram: the put cell (9.5-20 s) carries a broadband hiss wall about 10 dB above its neighbours with hard edges at both cuts, and the pressing stretch (20-25.8 s) shows almost no events. Never listened to.

Weak points inside conditions counted as met:

- B1: the "third of the frame" clause is met by extent and not by area (hand and ring each about 0.09 of the frame by area; the maker's own proofs.json calls it not met by area). The hand changes from pinch to open in one frame (369 to 370), a pose swap rather than an animated opening. Judged from strips, never watched in motion.
- B2: the twin starts are identical at source but not bit-identical in the delivered file (mean absolute difference 0.086, max single-pixel difference 62). The black ring's thick side jumps to a different angle on almost every frame from 566 to 650 (reads as strobing, flagged by both readers); the rim visibly opens to a gap at frames 612 and 626; one reader took the 548 reset cut for a glitch.
- B4: not independently rebuilt. Four segments are full-frame archive shots, not cut-outs; the hand descent in cell house is the lift played backwards; three sound stretches replaced; cell turn's only store is its own H.264 clip, so it is encoded twice.
- B5: all three type lines are on screen together only for the last 1.75 s.
- A1: partial. The over-the-top happens in the wide shot with the ring small; neither reader named two crank strengths with two different endings. The cranking fist is small and ragged, and the paper in this cell is (249,239,233) against (251,242,233) elsewhere, a visible tint step at the cuts.
- A3: the artefacts sit in cells/<cell>/, not in a folder named proof as the bar words it. The critic did not open each artefact.

### Largest gap

Not a pass: two measured blocking conditions fail as written on the delivered mp4, while the film itself is stronger than a held still of the card, far stronger than two-worlds, and holds beside the two benchmarks sampled (anemic-cinema, cercle-vicieux). The critic chose "inconclusive" because neither other verdict is true: it is not a pass and the references are not stronger.

Falsifiable condition for the largest gap: decode film.mp4 and (a) count distinct frames in every 72-frame window; at r0, 64 windows starting from 52.2 s hold fewer than 24 (minimum 8), all in the end card; (b) run the reserved-zone audit at 6 levels and a 2 px edge; at r0, 178,090 pixels fail across all 714 audited frames, 131,386 of them in cell turn. Both counts must be zero.

The largest perceptual gap is the house cell: the intended reading is that the woman's room stays the same while the room in the set changes, but both readers saw her room cut away at 2.0 s and read the outer world as removed. Second is the refusal branch, where the black ring's orientation strobes frame to frame during the press, so the one beat where something goes otherwise is the least legible passage. Third is look-in: neither reader read rings, mirror, lens; they saw a face appear at the centre the film says stays empty, and an unidentified knob.

### Repairs the critic asked for

1. End card: keep the figure fixed but make the type arrive as frame-by-frame cut work so every 72-frame window holds at least 24 distinct frames; re-measure on the decoded mp4.
2. Reserved zones: re-render cell turn from lossless frames instead of its own H.264 clip, re-encode paper-stage segments with more bits at flat edges, re-run the audit. If zero cannot be reached under 8 MB, report that with the numbers; do not relax the bar.
3. Keep the thumb tip out of the ochre middle while carrying in refuse A1 (a real object in the zone, not codec).
4. House: keep the woman's room on screen while the set's picture changes; use a frame where a thumb press is actually visible.
5. Refuse branch B: stop the frame-to-frame strobing of the black ring between frames 566 and 650; remove the rim gaps at 612 and 626; give the press a sound.
6. Mark the 548 reset so it reads as "again" and not as a glitch.
7. Trials 28-32 s: the record reads as an unidentified lid and the cup as a grey blob; make each unmistakable or cut to the one that reads.
8. Look-in: do not let the face first appear at the bottom centre of the empty rings; show enough camera body that the lens reads as a lens.
9. Turn: cut to close before the hard crank; separate gentle and hard cranks; replace or enlarge the ragged fist.
10. Level the put cell's bed; fix the 3 px dark band on ring_R3.png. Someone should listen to the film; nobody has.

Protect: the put shot, 12.0-18.7 s (carry, release at frame 370, drop, strike, decaying rock to the tangent point), which both readers read without help; the twin structure of the refusal; the sixth press that finds a paper screen; the card geometry and colours; hard cuts and no type before the end card; the continuous foraged sound bed; and the proofs.json that already reports B3 and the distinct-frames clause as failing.

### What the two blind readers said they saw

Both readers worked from 116 frames at 2 fps plus every-frame strips of the busiest stretches, and from audio levels and a spectrogram. Neither could listen.

**Reader 1**

- Hands: a seated woman's hands hold a push-button remote facing a console TV (0:00-0:02); the same hands, cut out on blank cream and tinted teal, keep pressing and each press changes the picture, until at 8.0 s the screen goes blank and the hand keeps pressing with nothing coming. A b/w woman's hands set a teacup on a round stand or turntable. A grey photographic hand carries a small gold ring into a big black ring and lets go at about 0:15.4; repeats it smaller at 0:20-0:23; then picks up the big black ring and presses or taps it down on the small one several times, tries from the side, lets go. Then drops a frowning woman's face disc into a photographic ring; holds a big dark disc or lid on a ring too small for it; holds the face disc above a tiny cup-like shape. A woman's arm at a spinning wheel; a cut-out sleeved hand turns a crank that drives the big ring by a dashed belt; finally a hand pushes a pale round cap onto "a dark glassy lens/knob set in a wood panel".
- Tried twice: "put one ring into the other". Small into large ends settled and nested; large into small ends in failure, the big ring rolling or sliding off the left edge, leaving the small gold ring alone and unchanged.
- On release: the gold ring slides down the inner left wall, overshoots, rocks side to side like a pendulum with shrinking swings, and comes upright and still by about 0:17-0:18, its thin point touching the large ring's thin point at the bottom centre.
- Kept empty: the hole of the smallest (gold) ring, always blank cream; echoed by the TV screen cut out to bare background 0:08-0:09.5 and the empty centres of the photographic rings.
- Under the crank: the gold ring is dragged up the inner wall, slips back, again and again; flung higher and tumbling as the cranking gets harder; never leaves the big ring; settles at the bottom where it was.
- House: "The room she sits in vanishes first: after the opening shot (0:00-0:02) the wall, chair, telephone and the woman herself are cut away ... So the room (the outer world) is removed while the box's inner worlds flick past, and then the inner world empties out too."
- End: a hand presses a pale cap over "a dark glass lens/eye-like knob"; then the emblem with the three lines of type (the reader says the text "fades in").
- In one sentence: "A smaller world can sit inside a larger one - carried, shaken and turned by it yet always coming back to rest at its base - but the larger can never be fitted into the smaller, and at the very centre there is a space that stays open."

Reader 1's confusions: could not hear the audio. The second attempt (0:23-0:27) is cut with several abrupt scale and position jumps; the ring flips between crescent and plain-annulus appearance frame to frame, "a bit flickery". Ambiguous what "tried twice" refers to. The teacup shot is soft and dark; could not be sure what the stand is or why it follows the blank TV. Could not identify the large dark object at 0:29-0:30 (a lid, a record, a pan); the small grey shape at 0:30.5-0:31.5 is rough-edged and unclear. Unclear what the woman is doing at the spinning wheel. The truck tyres at 0:43.5 link to the rings by shape only; not sure whether the small face disc at the bottom rim is meant to be sitting inside the rings. "I am not certain what the object is (camera lens, peephole, speaker knob) or what the capping means"; the frowning face before it is unexplained.

**Reader 2**

- Hands: the same sequence; reads the cup shot as "a woman at a potter's wheel takes her hands off a finished cup and the cup is left turning"; at 8.0 s "a press leaves the screen as an empty cream hole and the fingers keep working over it"; the last hand "closes over a dark knob on a wooden panel and withdraws".
- Tried twice: putting one ring inside the other from a side-by-side start. Small into large works; "large onto small fails and the large one is lost" (rolls away off the left edge, gone by about 27.8 s).
- On release: the ochre ring drops, its thick side swings round, it rocks a little left-right (frames 372-411) and stops at the bottom of the big ring's opening with its thin edge down.
- Kept empty: the round hole inside the small ochre ring, bare cream in every shot of the rings. "At 44-46s that centre is where a tiny face appears and grows, but in the ring emblem itself it is never filled."
- Under the crank: the ochre ring rides up the inner wall, circles round the inside and tumbles back, never leaves, settles by about 43 s.
- House: "Her room disappears at the 2.0s cut: the wall, lamp/candlestick, telephone, chair and the woman's body are all cut away, leaving only the TV set and her two hands with the remote floating on plain cream paper."
- End: the hand closes over "the dark glossy knob/lens", leaving a flat pale blank disc; then the emblem and the three lines.
- In one sentence: "A world you can hold and switch at will always sits inside a bigger one that holds it - the small fits into the large and goes wherever the large is turned, never the other way round - and the innermost centre stays empty."

Reader 2's confusions: question 2 is ambiguous from the film. "The 22.8s reset is a hard cut with no transition; for a moment it reads as a glitch or loop." During the second attempt the big ring's thick side flips around almost every frame (566-650), "so it looks like flicker/jitter more than deliberate rolling"; the framing jumps scale several times. 28-31.9 s was the hardest passage: the dark flat object is hard to identify (lid? record? plate?) and the grey blob only reads as a teacup on close inspection. The photo discs and black flecks under the line in the crank section are unclear. The truck tyres last about half a second and their purpose could not be placed. "I cannot tell what the dark knob is (lens, peephole, doorknob, TV dial) or exactly what the hand does to it." Not certain which empty place is intended; the face appearing at the centre of concentric rings at 44-46 s "partly contradicts 'kept empty throughout'". "The frowning woman's face is never introduced; I do not know who she is or why she is the thing nested." Audio not heard.

### Rights and attribution (r0)

Attribution ok; no blocking issues. Every archive clip id referenced is one of the 17 credits.json entries or one of the 2 "cut but not in the film" entries; no uncredited source found. Hashes of all 17 cached clips match the ledger; three source shots confirmed by pixel correlation. No generated imagery or text-to-speech found in the film's own build; how the plate behind the end-card type was made is not recorded. Non-blocking notes the reviewer raised:

- movingimagearchive.com was unreachable (proxy 403), so "rights as listed" could not be checked at the source. archive.org search found public-domain-dedicated Prelinger copies for twelve titles, an NFPF Public Domain Mark copy for All My Babies and an uploader CC0 for Toute La Bande; POTTERY ca. 1926 and Wallops Island (1965) were not found. These are uploader assertions, not legal determinations.
- The wording "Rights as listed by movingimagearchive.com (largely public domain)" implies someone read a listing; the cache index has no rights field at all.
- Risks worth naming: one archive.org copy of Key to Our Horizons carries a 1952 Chevrolet copyright notice (renewal unknown); Toute La Bande (1970) is free only by an uploader's CC0; Let's Go To The Movies (RKO/Academy, 1948) already flagged.
- Stale or wrong documentation at r0: sound "used_as" lines in credits.json and index.html after the editor's replacements; press counting in index.html and assembly.md (six presses, the sixth finds paper, not "the seventh"); assembly.md describing the turn cell's r0 behaviour; the refuse row claiming mirror, record and cup "behave the same way"; "kitchen knocks" in notes.txt only half right; the mirror face called "a girl's face" where the forage index says a boy (not decidable from frames; use "a face").
- Ledger: cells/refuse/ledger.json gives whole-clip ranges, not used time; cells/house/ledger.json has no per-clip sha256; ledger.json over-links picture-only clips to stems and sound-only clips to layers.
- No cell-critic verdict file exists on disk; the only record is the editor's transcription in proofs.json (pass for house, put, look-in; fail for refuse and turn, given on r0, with no critic verdict on the r1 repairs). The index.html rows for refuse and turn should be marked.
- No document claims anything was watched or listened to.

---

## r1 (promoted)

**Critic: inconclusive. Holds beside the benchmarks. Blocking 5 of 6 (B3 unmet).** Film: 53.708 s, 7,484,109 bytes. Never watched in real time; never listened to.

### Unmet conditions

- **B3 (measured), blocking, NOT MET.** Independent audit on the decoded final mp4 (1289 frames, 728 with zone geometry from the event logs, paper 251/243/234, 6 levels, 2 px edge). Under the maker's rule the critic reproduces exactly 108 non-paper pixels: P.CLOSE 9 (4 frames), R.A1 1, T.WIDE 85 (71 crescent + 14 middle, 10 frames), T.CLOSE 7, END 6 (5 middle + 1 crescent); P.WIDE, R.A2 and all R.B middles are 0. Pre-encode frames are reported 0 by the maker (not re-run by the critic). The condition fails as written, by an amount invisible to the eye. Two further gaps in the audit itself: (a) the crescent is only audited once the ochre ring is falling, rocking or resting, and before release in run A the thumb tip lies inside the hollow (334 px over 10 frames, R.A1/R.A2), which the literal wording "every frame where the hollow exists" does not excuse; (b) in run B the logged black.hollow geometry does not coincide with the drawn hollow (up to 52,323 non-paper px inside the logged hollow at frame 626), consistent with the EDL note that the hollow was "steadied" at re-render, so the black ring's hollow in R.B is not verified from the event log at all. By eye it is paper in every R.B frame.
- **A2 (judged from frames), NOT MET.** The girl's face is legible in any single frame from about 1035 on; the capping hand is legible. The thumb is not: in the room shots the hands on the key box are small and soft, and in the paper close-up (5.0-6.9 s) the cut-out hands are blurred enough that no single frame shows a thumb pressing. The lens was read by both readers as a knob or eye, and the mirror as a round photo.
- **A4 (measured), NOT MET.** The card folder is 2.7 GB on disk; the critic could not check the 47.4 MB committed figure: unknown. Foraged sound share rests on the maker's statement; not verifiable by listening. Halo audit by the maker: 101 of 102 layers pass; cells/look-in/layers/ring_R3.png has a 3 px dark band (on screen 13 frames, 1003-1015), so the clause fails as written. Separately the critic sees a roughly 3 px grey rim on the ochre crescent in decoded frames.

Weak points inside conditions counted as met:

- B1: met on linear extent, not on area (hand only 7-8 percent of frame area). The hand's opening is a single-frame pose swap (369 to 370), the hand is cropped by the top-left corner, and reader 2 saw the ring enter frame before the hand (12.4 s versus 13.1 s) so it briefly moves by itself.
- B2: twin starts identical at source, not exactly 0 in the delivered file (0.0092 mean, max 5 levels). The "press" (frames 606-650) reads as the big ring sitting on top of the small one with a hand at its far upper rim, not as a body bearing down; the hand flips between three poses and the view jumps scale four times, and reader 2 could not tell pressing from holding above. The empty outcome is held only 4 frames before the cut. The black ring's hollow is visibly wider than the ochre ring, so "will not go in" rests on the staging rather than on anything the viewer can see is impossible. The reset at 22.8 s read to both readers as a rewind or glitch even with the 14-frame hold.
- B4: partly re-checked, not fully re-derived; the maker's ledger rebuild figures were not re-run. The hand's descent in house is the real lift played backwards; three sound stretches were swapped (sync lost); the R.B black hollow was steadied outside the declared law; no matting solver or SAM pass was run. No generated imagery or speech found; not exhaustively proven.
- B5: a grey rim about 3 px wide runs round both edges of the ochre crescent, visible on every paper-stage shot and absent on the card; and the complete card with the sentence is on screen for 9 frames (0.375 s) before the film stops, too short to read at rest.
- B6: met (minimum 28 distinct frames in any 3 s window). Never listened to.
- A1: neither reader named two different crank strengths; the difference is carried by the cut to close-up rather than by anything seen in the cranking hand.
- A3: artefacts sit under cells/<cell>/, not under a folder named proof. Failures and partials are stated, not dropped: S226 refuse failed by the critic, S086 partial, B44 partial, S179 fail at 0.5 px, B5 partial, B30 not run, B31 not enacted.

### Largest gap

Not a pass because a blocking measured condition fails on the delivered file, not because the card or the benchmarks carry more. Falsifiable form: decode the final film.mp4 with ffmpeg, take hollow, ochre and middle geometry per frame from the event logs, and count pixels more than 6 levels from paper inside the crescent and the middle with a 2 px edge. The count must be 0 in every shot. It is 108 today (85 of them in the wide crank shot, frames 775-904), and the black ring's hollow in run B cannot be counted at all because the logged hollow no longer matches the drawn one.

Behind that, the largest gap in the experience is the last stretch before the end card (41.0-48.4 s): shown frames 985-1168 with no sound and no type, a stranger should say "the view goes inward, ring inside ring, to a face in a mirror, to a camera lens, and a hand covers the lens". Neither reader did; both saw unrelated round pictures, read the lens as a knob or eye, and guessed at the cap.

### Repairs the critic asked for

1. Wide crank shot (frames 775-904): find the 85 offending pixels and either give that span more bits or keep the belt and marks 3 px clear of the zones; re-run the audit until every shot reads 0.
2. Run B: render the black hollow from the logged trace again, or log the steadied hollow as its own event stream and audit against that.
3. Run A before release (frames 480-530): keep the thumb tip out of the hollow, or state in the audit rule that the carrying hand is exempt; as written it is not.
4. Remove the grey rim round the ochre crescent.
5. End card: finish the type by about 52.0 s and hold the complete card at least 1.5 s; today the sentence is complete for 9 frames.
6. Refusal press (frames 606-650): one scale, one hand pose, show the consequence of force; hold the lone ochre ring at least 12 frames before cutting.
7. Make the refusal visibly impossible rather than staged: the black hollow is wider than the ochre ring, so a viewer can see it would simply drop over it.
8. Reset at 22.8 s: both readers took the cut for a rewind or a glitch.
9. Look-in (41.0-48.4 s): chain the shots by containment; show enough of the box camera that the lens is a lens before the hand caps it.
10. House (5.0-6.9 s): reader 2 read the paper close-up as her room being taken away, the opposite of "her room stays the same".
11. Cup shot (9.5-12.0 s): neither reader could say what the hands do or why it is there.
12. Put shot: bring the hand into frame before or with the ochre ring; give the release two or three in-between hand frames.

Protect: the put shot from release to rest (frames 370-447); the twin structure with identical starts and two different ends; the sixth press that finds bare paper in the set, which both readers linked unprompted to the empty centre; the crank section's lag and over-the-top, especially in close-up (905-984); the empty middle held as paper through every shot; the end figure's geometry and colours and the plate's own type; the foraged room-tone bed with key clicks on the presses; hard cuts only; the maker's habit of reporting its own failures in proofs.json.

### What the two blind readers said they saw

The keeper's copy of the readers' own reports stops inside reader 1's second answer. What follows is all that was received, then what the critic reports of them.

**Reader 1 (received directly, incomplete)**

- Hands, in order: 0.0-4.9 s a seated woman's hands hold a push-button box on her lap and press it; each press (about 2.0, 3.0, 4.0 s) changes the picture in the box in front of her. 5.0-6.9 s the same hands and button box, cut out against plain cream beside the cabinet, press again. 7.0-9.4 s back in the room, a press at 8.0 s leaves the screen blank. 9.5-11.9 s (black-and-white) a woman reaches across, sets a cup on a small round stand, steadies the stand from below and bends over the cup. 12.5-15.4 s a cut-out grey hand brings a gold ring down from the top edge into the hollow of a large black ring, holds it against the upper-left inside wall, opens and lets go at about 15.4 s; hovers until about 16.4 s and leaves. 20.0-22.8 s the hand pinches the gold ring where it sits beside the black one, lifts it over the rim, holds it inside, releases (22.2 s). 23.8-27.8 s the hand picks up the large black ring instead, carries it up and over the gold one, lowers it onto the gold twice (about 25.6-26.3 s and 26.8-27.0 s), then opens (27.4 s) and withdraws. 28.5-29.7 s the hand drops a round photo of a frowning girl's face into a photographed ring. 30.0-32.4 s (black-and-white) a hand and forearm crank a handle on a spinning wheel. 32.5-37.3 s a cut-out sleeved hand turns a small crank whose belt drives the large black ring. 46.0-47.4 s a hand reaches in from the right and presses a pale cap over a round glass lens, then withdraws.
- Tried twice: putting one ring inside the other. First try (20.0-22.8 s; also shown earlier at 12.5-16.5 s): the hand takes the smaller gold ring and puts it into the larger black ring. It goes in easily ... (the record received ends here).

**Reader 2:** no direct report received.

**As reported by the critic (both readers):**

- Both described the put, the letting go, the drop, the rocking and the rest at the bottom unaided.
- Both described both outcomes of the refusal and the rolling away. Reader 2 could not tell pressing from holding above. The reset at 22.8 s read to both as a rewind or a glitch.
- Under the crank, reader 2 said the ring "lags, rides up one side, drops back, rocking like a pendulum"; reader 1 said "dragged up the inner wall, tumbles". Neither named two different crank strengths.
- Both linked the sixth press that finds bare paper to the empty centre, unprompted.
- Reader 2 read the paper close-up in house (5.0-6.9 s) as her room being taken away.
- Neither could say what the hands do in the cup shot or why it is there.
- Reader 2 saw the ochre ring enter frame before the hand.
- Both read the lens as a knob or eye and the mirror as a round photo; in the last stretch before the end card both saw unrelated round pictures and guessed at the cap.

### Rights and attribution (r1)

Summary flag only: attribution ok. The r1 rights reviewer's notes did not reach the keeper.
