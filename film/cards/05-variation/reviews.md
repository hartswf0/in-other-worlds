# Reviews: card film 05, The Variation

Promoted checkpoint: **r1**. Passed: **no**.

Nobody watched the film in real time or listened to it at any checkpoint. The critic, the rights reviewer and both blind readers worked from still frames, every-frame strips, measurements and spectrograms.

| checkpoint | critic's verdict | holds beside benchmarks | blocking conditions met | attribution ok |
|---|---|---|---|---|
| r0 | reference stronger | no | 3 of 6 | no |
| r1 | reference stronger | no | 4 of 6 | yes |

Note on this file: the review data handed to the checkpoint keeper was cut off part-way through the second r1 reader's answers. Everything received is set down here. The rest of that reader's account and the r1 rights reviewer's detail were not received and are marked as such below; only the r1 rights outcome (attribution ok) is recorded, in review-history.json.

---

## Checkpoint r0

### Critic's verdict

**Reference stronger.** Does not hold beside the benchmarks. 3 of 6 blocking conditions met (B1, B4, B6 met; B2, B3, B5 not met). Of the further conditions, A1 met; A2, A3, A4 not met.

### Unmet conditions

**B2 (perceptually judged, from frames): not met.** First half met: both readers place the parting at about 16.2-16.6 s and say the first dive ended in the disc and the second did not. Second half not met. Every-frame strip of frames 360-431 (frames-critic-r0/strip_part.jpg, strip_part_close.jpg): the close shot of the mast head runs frames 336-383, where the body is about 39% of frame width, but it still lies inside the first dive's outlines when the shot cuts; only the last 3 frames (381-383) show it starting to tip. The actual leaving of the outlines happens after the cut to wide at frame 384, where the body is about 45 px long (about 5% of the frame) and creeps away over about 70 frames. So no close shot holds the body at a third of frame while the change follows it for 24 frames. Within the close the body also steps in about four held poses over 48 frames. In the disc close (480-551) the miss is a small dark shape clipping the bottom-left corner behind the attendant; both readers said it is easy to overlook.

**B3 (measured): not met.** Measured on all 1536 decoded frames (disc located from an ochre mask, ring positions from stage.ring_state mapped through the detected camera; frames where the disc is cut by the frame edge, 648-699 and 772-795, were not sampled). No body, attendant or splash stroke enters the disc or a ring interior: the worst frame has 100 off-colour pixels out of about 79,000 ring-interior pixels. But the bar as written (within 6 levels in every frame) is exceeded: disc worst 15 levels, 46 of 1262 frames with pixels over 6 (670 pixels in total); ring interiors worst 20 levels, 342 of 1074 frames (2712 pixels in total), clustered at the ring births (frames 242-251, 842-855, 1130-1139, 1378-1385) where a dark hairline is drawn round the disc. Separately, from frames: in cell 3 three boys are photographs at once on the plank (about 25.5-31.1 s), which both readers named as an exception to 'only one body is a photograph'; the photographed attendant adds a second photograph throughout. Ring edges stay open on the right in every sheet. From frame 1416 only disc and rings are on the paper (count steady at 49-53k until the type at 1500).

**B5 (measured): not met.** Disc: 769 wide frames, worst centre offset 0.90 px and radius offset 0.44 px from (701.6,409.6) r 112: met. Format: 960x960, 24 fps, H.264 + AAC, 64.0 s, 6.84 MB; cuts are hard: met. Ring count at cell ends 1,1,2,3,4 from frames, matching checks.json: met. Last frame against ref/card.png scaled to 960 (the critic's own least-squares circle fit on stroke centres over 48 rows): leftmost ring centre off by 15.0 px and radius by 10.2 px; second ring centre off by 11.2 px (radius 7.6); third 3.5/0.9; fourth 2.7/2.5. Bar is 8 px, so the two oldest rings fail; the editor's own fit in checks.json also reports 14.5/8.7 for the leftmost. Ring strokes are 5-6 px against the card's 10-12 px. Colours: paper and ochre within 3 levels; ring interior within 3 levels on rings 2-3, but at the leftmost ring the film is (249,239,221) against the card's (250,245,236), 15 levels off in blue (bar 12).

**A2 (perceptually judged, from frames): not met.** Mast, splash and attendant read. The opening close (0-2.5 s) is a blotchy two-tone matte that changes shape every frame; reader 2 recognised a man on a ladder only in retrospect, and cell 1's proof.json records the climb failing its own silhouette test. The second-dive body turns grey and smeared after the parting; reader 1 was unsure it was the same man. In wide the diver is about 45 px.

**A3 (perceptually judged, from frames): not met.** The last frame can be taken for the card at a glance, with lighter strokes and the two outer rings a little small and to the right. But at frame 1416 the mast, attendant and all outlines vanish in one cut and the rings change from heavy parked crescents to thin lines; reader 1 called it a cut to a diagram, and reader 2 needed a moment to accept they were the same objects. The spread reads as rings fanning out from the disc, not from where each dive ended.

**A4 (measured): not met.** Size excluding .gitignore patterns (sources, frames-*, branch-*, superseded, *.wav, __pycache__): 49 MB, just under 50, and it will grow with further cell clips. No wavs outside sources/. Re-render: film_trace.json reports 0 differing frames on a second pass in place, but amendments.md item 7 says a clean checkout cannot re-render until every cell build is re-run, because the film script reads lossless frames and wavs from the ignored sources/. Not re-run by the critic.

Weak points recorded inside conditions that were counted as met: B4, not checked by the critic whether the attendant cut-out loops in under 24 frames (reader 1 saw him flash to a pale ghost at intervals); B6, the bursts are flat band-limited noise with hard on/off edges, and a fifth burst at about 49.2-50.5 s sits on the reversed splash, which made reader 2 briefly miscount entries; A1, in the boys' cell the outer figure flickers through unrelated poses and the swap happens in one frame, and neither reader could say with confidence which boy dives.

### Largest gap

The one moment the film exists for, the second dive parting from the first, is not shown where it can be felt. Falsifiable: in the cut as it stands there is no run of 24 consecutive frames in which the photographed body is at least a third of the frame width and is seen moving out of the open outlines. The only close of the mast head (frames 336-383) cuts 3 frames into the tip, with the body still inside the outline band; the departure then plays in wide with a body of about 45 px, and the miss itself is a small shape clipping the corner of the disc close. The film tells the miss by absence (no splash, no ring) more than it shows it. Beside the benchmarks (le-chant-du-styrene, bang-bang, sampled the same way) the picture is also thinner: tiny bodies on bare paper and flat blocks of noise for sound. It is clearly ahead of two-worlds, which is captioned diagrams.

### Rights and attribution

**Attribution not ok.** Blocking issue: plate V057 (the end-card type on film frames 1500-1535, the right half of side-by-side.jpg, and the measured geometry and colours) was presented as cleared ('the project's own plate', 'project material'). The only origin record is field-atlas/catalogue.json record V057, original 'WhatsApp Image 2026-12-02 at 22.51.37 (3).jpeg', with no author, licence or statement of origin. So an unknown licence was presented as free, and the possibility that the plate is generated imagery was not disclosed. The plate's glyph pixels are on screen.

Also found: 'Rights as listed by movingimagearchive.com (largely public domain)' overstated what is known, since nothing is listed per film and the cached index has no rights field for either clip; the ledger chain for cell 4 was broken (corpus.json pointed to 28 matte files no longer at the stated paths, accounting for 785 of 2576 outline placements on screen); credits.json said the 1933 clip is used in cells 1, 2, 4 and 5 when its mast is also drawn in cell 3; the superseded boys' cut was described only as 'moved, not deleted' although 20 of those mattes are on screen in cell 4. movingimagearchive.com was refused by the network proxy, so no licence was re-checked at source.

### What the two blind readers said they saw

**Reader 1.** What the film claims: "the same act repeated is never the same act: each attempt is its own version, the versions that arrive each leave a permanent mark on the one world they all land in, the one that misses leaves none, and a mark once made stays even if the act is taken back."

Sequence as read: 0:00-0:02.5 close-up of a man climbing a pole. 0:02.5-0:12.5 first dive, wide then close-up of the disc: entry, ink spray, first ring. 0:13-0:24.5 second dive: same launch, departs from the old trail at about 0:16.2-0:16.6, misses the disc, exits the bottom of frame. 0:25-0:36.5 three boys on a board at the top of the pole; one dives into the disc; second ring; the other two are left as outlines. 0:37-0:48.5 third pole dive with a different, tangled set of outlines; lands; third ring. 0:48.9-0:55 that landing runs backwards and the diver returns to the pole. 0:55.4-0:58.5 he dives again and lands; fourth ring. 0:59-1:04 disc plus four rings alone, then title text at 1:02.5. Audio from the spectrogram: a constant low noise bed; hiss bursts at about 0:09-0:11.5, 0:33.6-0:35.2, 0:46-0:48.6, 0:49.2-0:50.5 and 0:56.5-0:59; no hiss burst during the second dive.

Confusions:

- Who dives in the boys' section is not readable. At 0:30.6-0:31.1 the figure at the outer end of the board flickers through several unrelated poses (legs only, a small tumbling figure, a different boy with an arm out), and at 0:31.17 the middle boy's photograph vanishes at the same frame a bent figure appears at the outer end. The reader could not tell whether the middle boy or the outer boy is the diver. The same flicker also appears at 0:26.5-0:26.9, which reads as a glitch rather than a decision.
- The watching man by the disc flashes to a pale washed-out ghost for a few frames at intervals (for example 0:08.33, 0:09.75, 0:20.25, 0:46.75, 0:49.4). Could not tell whether this is meant or is a looping artefact in his cut-out.
- In the miss, the close-up at 0:20-0:22.5 shows only a small dark shape sliding past the bottom-left corner. Without the wide shot at 0:23 the reader would not have known it was the diver; in the close-up alone it reads as "nothing happened".
- The second-dive photograph turns grey and smeared after it leaves the trail (0:16.5 onward), a different look from the black first-dive body. Unsure whether it was the same man.
- After the rewind (0:49-0:51) the third ring stays, so the following dive adds a fourth. Could not tell whether the rewound dive and its repeat are meant to count as one landing or two; the ring count says two.
- The second ring, from the boy's dive, appears while the camera is wide (0:35), so it is small and easy to miss compared with the others.
- At 0:59 there is a hard jump: pole, man and all body outlines vanish at once and the rings are suddenly thin-lined and spread out. It reads as a cut to a diagram rather than a continuation.
- Some early sharp clicks (0:01-0:02) and the long run at 0:25.8-0:31.5 are visible in the spectrogram; assumed footsteps or climbing, but could not be tied to specific picture events from frames alone.

**Reader 2.** What the film claims: "the same act repeated is never the same act: each run is one of many possible versions, only the versions that actually land leave a lasting mark, and those marks accumulate and cannot be taken back even if the act is rewound and done again."

Sequence as read: 0-2.5 s close-up of man climbing pole. 2.5-11 s wide, first dive into disc, splash, ring 1. 13-24.5 s second dive, same start, diverges about 16 s, misses, falls out of frame. 25-36.5 s three boys on a board, hesitation, one dives, splash, ring 2. 37-48.5 s man's third dive through a dense tangle of outlines, splash, ring 3. 49-55 s that dive reversed back to the pole top, held. 55.5-59 s dive again, splash, ring 4. 59.5-64 s disc and four rings alone, rings fan out, title card. On the boys: read the middle boy as the one who dives, not the one who was rehearsing, and said "This is hard to read at speed: it could easily be taken as the third boy finally going."

Confusions:

- Who dives in the boys' section is not legible at speed. The swap happens in one frame (31.04 s): the middle boy's photo teleports to the board end while the hesitating third boy vanishes into outline. Without frame-stepping the reader would have said the hesitating boy finally went.
- The photographed onlooker beside the disc is never explained. He does nothing, and he muddies any 'only one body is a photograph' rule. The three boys being photos at once muddies it further.
- The miss at 20.5-21 s is easy to overlook: in the close view the diver is only a small shape clipping the lower-left corner for about two half-second samples. The absence of splash and ring carries it more than the image does.
- In the reversal the splash burst at 49-50.5 s sounds like another forward splash (same noise burst), so by ear it reads as a fourth entry; only the picture shows it running backwards. The reader briefly miscounted rings because of it.
- Rings are thick dark crescents while attached to the disc and thin-lined circles at the end; it takes a moment to accept they are the same objects.
- What the disc is (pool, sun, target) is never stated; read as the water only because of the splash.
- The opening close-up (0-2.5 s) is very coarse and blotchy; it reads as a man on a ladder only in retrospect.
- The third dive's tangle (40-43.5 s) is too dense to tell whether the outlines are his past positions or alternatives; taken as alternatives.

---

## Checkpoint r1 (promoted)

### Critic's verdict

**Reference stronger.** Does not hold beside the benchmarks. 4 of 6 blocking conditions met (B1, B2, B5, B6 met; B3, B4 not met). Of the further conditions, A3 met; A1, A2, A4 not met.

### Unmet conditions

**B3 (measured): not met.** Literal bar missed by a small margin. The critic's measurement on decoded frames: on all 671 wide frames the disc interior (4 px inside the rim) is within 6 levels of ochre (max 6, zero pixels over). In the close shots 200-311 and 1232-1271, 12 of 152 frames have 3-14 pixels at 8-12 levels off ochre in the band 4-10 px inside the rim where splash strokes or the body touch it; at 10 px inset the maximum is 2. The maker's own checks.json reports the same thing more widely: disc worst 13 levels, 53 frames with a pixel over 6; ring interior worst 21 levels at frame 1136, 146 frames with a pixel over 6 (755 pixels of 25.7 million). These are edge-bleed pixels, not photographs or type inside the absences: no photographic pixel or type was seen inside any ring or the disc on any sheet; rings stay open on the right; never more than one diving body is a photograph (the standing attendant is a second photograph but does not dive, and rings are drawn over him, not him over rings). From frame 1414 on only disc and rings are on the paper (strip_1396.jpg), type from 1500. So the intent holds and the 'every frame within 6 levels' clause does not.

**B4 (structurally verified): not met.** Ledger and proofs are present and candid: two foraged clips with page, clip seconds, sha256 and an unverified-rights tag; all sound handmade; plate type foraged with licence 'unknown'; each cell has a proof.json with named tests and values, and states what was not run (no SAM, climb scale-pop fails, cell 2 prefix bar as written not met). No text-to-speech or generated imagery found in the build scripts. Two failures against the letter. (1) Loop shorter than 24 distinct frames: shot 648-700 (boys close, 27.0-29.1 s) has 14 distinct frames in 52 and visibly rocks the same crouch-and-rise about five times (strip_648.jpg); both blind readers called it a flicker or a freeze; shot 870-888 has 5 distinct frames in 18. (2) Cell 5 has no completed re-dive with weight: frames 1272-1329 are the man hovering at the mast top (24 distinct of 32, then 18 of 26), then a hard cut at 1330 to him already above the disc; the dive 'done once more' is not shown. Also unresolved: plate licence unknown and clip rights unverified, both declared.

**A1 (perceptually judged, from frames): not met.** Cells 1 and 2 are clearly two different things. Cell 3 does not read as 'by other bodies': neither reader could say how many boys there are or whether it is one boy or several, and the only link to the mast dive is the disc. Cell 4 reads as scribble around the diver; readers inferred 'alternatives' but one said the outlines look like tangle at any sampling rate and vanish without cause. Cell 5's rewind reads well, but its second dive is a jump cut. Splash, ring emergence and the close on the disc are the same template four times.

**A2 (perceptually judged, from frames): not met.** The man on the mast in the opening close and the launch pose are unmistakable; the attendant with towel is clear in the disc closes. The mast reads as a ladder or mast. The splash is ink strokes off a flat disc; one reader said nothing in the image says water. In flight the diver is a few pixels in the wide and a grey rod in the closes. Neither reader knew what the attendant is for.

**A4 (measured): not met.** du on the folder excluding everything in .gitignore (sources, frames-*, branch-*, superseded, wavs, __pycache__): 58 MB, over the 50 MB bar (cells 74 MB before exclusions, checkpoints 15 MB, layers about 24 MB). No wavs outside sources. Re-render reproducibility is the maker's claim in film_trace.json (second pass, 0 differing frames); the critic did not re-render.

Weak points recorded inside conditions that were counted as met: B2, once head-down the body is a grey rod with a blob head, barely a man, and from about frame 395 to 420 it hardly changes pose, so the fall reads as a slide rather than a drop with weight; B5, the ring fit numbers against the card are the maker's in checks.json and were not refitted independently by the critic; B6, the spectrogram shows rectangular low-passed noise blocks with hard edges at 9 kHz and 2.5-3 kHz, pure sine glides and identical click impulses: "it is a signal diagram of the events, not water, wood or air"; A3, the attendant simply slides down out of frame at 1398-1413 with no cause, and the rings end far wider than they ever were, so their link to the dives rests on counting.

### Largest gap

After the miss at 24.5 s nothing is at stake again. Falsifiable form: show frames 600-1415 only to a fresh reader; they will not be able to say (a) that the board dive is made by three different boys, (b) what the tangle of outlines in 38.5-44 s is or why it clears, or (c) that the man dives again after the rewind, because that dive is never shown (hover 1272-1329, hard cut to above the disc at 1330). Both blind readers failed all three. Cells 1-2 enact the sentence; cells 3-5 illustrate a rule already understood, with one visible sub-24-frame loop (648-700, 14 distinct frames) and a soundtrack that, by its spectrum, is rectangular noise blocks and sine glides. Beside the benchmarks sampled (a-morning-stroll: a real hen crossing real steps with its shadow; boucle-la), which hold on photographic presence and timing in every shot, this film holds for its first 25 seconds and its last 5. It is far ahead of two-worlds/film.mp4, which is captioned diagrams throughout.

### Rights and attribution

Attribution ok (outcome as recorded in review-history.json). The rights reviewer's detailed r1 notes were not received by the checkpoint keeper and are not reproduced here. The critic records as still unresolved, and declared: plate licence unknown, clip rights unverified.

### What the two blind readers said they saw

**Reader 1.** What the film claims: "The same act is never the same twice, every doing of it is a different world, and only the ones that actually land leave a mark on this one."

Sequence as read: 0:00-0:02 close-up of a man climbing a ladder. 0:02.5-0:09 wide: he dives from the top in an arc, leaving a row of empty outlines behind him, into the ochre disc; watcher photo stands by the disc. 0:09-0:12.5 close: splash strokes, then one crescent ring appears left of the disc. 0:13-0:24.5 the dive again: close-up over the old outlines, diverges at about 0:16, steep fall, misses, exits frame bottom; two outline tracks now hang from the ladder. 0:25-0:36.5 a board with boys; one photo at a time jumping between positions, dive off the board end into the disc at 0:33, splash, second ring. 0:37-0:47.5 ladder dive again, this time amid a spreading tangle of outlines in many directions (0:39-0:42), which thins to a single line by 0:44.5; hits at 0:45-0:46, splash, third ring. 0:49-0:51.3 that splash and entry play in reverse; 0:51.5-0:55 he is back in the air then back at the ladder top (near-static close-up 0:53-0:55). 0:55.5-0:58 dives again, splash, fourth ring. 0:58-0:59 trail, ladder, watcher leave; 0:59-1:02 disc with four crescents spreads out; 1:02 title text. Sound, from the spectrogram, matches picture events each time; the long rising tone at 14-24.5 s ends with no burst (the miss).

Asked which boy dives: "I cannot name one boy." The photograph jumps between places and poses; the dive "reads as one dive assembled from, or handed along, several boys rather than one boy's dive."

Confusions:

- The boys section (0:25-0:36.5) is the least readable. Could not tell how many boys there are or whether the photograph is one boy moving or several boys taking turns as the photograph; the close-up at 0:27-0:29 just flickers between two poses several times and reads as a loop or stutter rather than as an event. The link between this board dive and the ladder dive is only the disc.
- The watcher beside the disc: the reader does not know what he is for. He never reacts, is progressively covered by the rings, and simply slides down and out at 0:58.5.
- 0:53-0:55 is about two seconds of an almost static close-up of the man at the ladder top; at 2 fps and 4 fps it looks frozen, and it was not clear whether it is a held pause before the re-dive or still part of the rewind.
- The final dive (0:55.5-0:58) looks the same as the first one and follows the same track, so it is unclear why it earns its own crescent if the film's point is that each one differs; equally unclear why the rewind does not remove the third crescent.
- In the 0:38-0:44 dive the outlines appear ahead of and around the body, not only behind it, so 'outline = where he was' stops being reliable there; read as alternatives, but that is an inference.
- The second crescent (0:35) flashes pale or filled for a moment (0:35.0) before settling, which briefly looks like the disc itself is shifting.
- The frame re-zooms mid-dive at about 0:39.25 and 0:44.25 without a clear cut, which made scale hard to follow; small dark tick marks appear in the top corners around 0:43.5.
- The crescents at the end are much more widely fanned than they ever were during the film, so their one-to-one link to the dives relies on counting, not on anything the ending shows.

**Reader 2.** Only this reader's first answers were received; the account breaks off part-way through the fifth. What was received:

- First dive: a tiny dark photographic figure climbs a tall thin ladder or mast (close-up 0-2.3 s, three click sounds at about 1-2 s), then in the wide view (from 2.5 s) leaves the top and dives out to the right in a long arc. Each position he passes through stays behind as a thin empty outline, so the arc is drawn as a fan of about 14 silhouettes. The dive ends at about 8.7-9.0 s head-first on the top-left edge of a large flat ochre/gold disc (the 'pool'), with a burst of black ink-stroke splash. His body vanishes into the disc by about 9.8 s. A small grey photographed man seen from behind stands just left of the disc the whole time, watching.
- Second dive: not the same. It starts at 13.0 s from the same perch with the first dive's outline arc still on screen, and for the first moments he retraces it exactly (close-up 14.0-15.0 s). It stops being the same at about 15.3-16.0 s, just past the top of the arc: he tips down early and steeply (clearly off the old path by 16.5 s), dropping a second, thicker branch of outlines that splits away below the first. He falls on a straight steep diagonal, passes to the left of the disc and of the standing man (20-23 s), and goes out of the bottom of the frame at about 24.5 s. No landing, no splash and no burst of sound; the rising tone just stops. "It ends in a miss / in nothing."
- The outlines: the traced contours of bodies in poses the photographed body is not occupying at that moment, mostly positions the diver has just been in, and in places positions not taken at all (the old arc that the second dive abandons; the crouched figure at the board's edge in the boys' section; "the tangle of alternative limbs/poses that swarms around the third dive at 38.5-44 s"). Inside them there is nothing: just the blank cream paper.
- How many bodies are photographs: one. At any moment exactly one moving body is a photograph (the diver, or in the middle section one boy); every other body in the action is an empty outline. The only other photographic thing is the small standing onlooker by the disc, who never moves and is not part of the dive; he is absent during the boys' section 25-36.5 s and drops out of frame at about 58.5-59 s.
- What comes out of the disc: a thin dark circular outline the same size as the disc slides out from behind it to the left, showing as a crescent (the account received ends here).

This reader's remaining answers, timeline and confusions were not received. Per the critic's largest-gap finding, both r1 readers failed to say that the board dive is made by three different boys, what the tangle of outlines is or why it clears, and that the man dives again after the rewind.
