# Reviews: card film 04, The Open World

Promoted checkpoint: **r1**. Passed: **no**.

Nobody watched the film in real time or listened to it at any checkpoint. The critic, the rights reviewer and both blind readers worked from still frames, every-frame strips, measurements and spectrograms.

| checkpoint | critic's verdict | holds beside benchmarks | blocking conditions met | attribution ok |
|---|---|---|---|---|
| r0 | reference stronger | no | 2 of 6 | yes |
| r1 | reference stronger | no | 2 of 6 | yes |

The repair from r0 to r1 did not raise the count of blocking conditions met. r1 is promoted as the stronger of two checkpoints that both failed.

Note on this file: the review data handed to the checkpoint keeper was cut off part-way through the second r1 reader's fifth answer. Everything received is set down here. The rest of that reader's account (answers 5 to 7, what they saw, confusions) and the r1 rights reviewer's detail were not received and are marked as such below; only the r1 rights outcome (attribution ok) is recorded, in review-history.json.

---

## Checkpoint r0

(52.6 s, 1263 frames, 6.57 MB.)

### Critic's verdict

**Reference stronger.** Does not hold beside the benchmarks. 2 of 6 blocking conditions met (B5, B6 met; B1, B2, B3, B4 not met). Of the further conditions, A3 and A4 met; A1 and A2 not met.

### Unmet conditions

**B1 (perceptually judged, from frames): not met.** No text before the end card (my 105 frames at 2 fps: type only from 50.5 s). (a) is carried: both blind readers and I read a man pounding a wall that flexes and stays shut (3-14 s, ring cutaways unchanged at 8.5 and 13 s). (c) is carried: both name three visitors from different films through the gap (28.5-34.5 s). (b) is not carried. Neither reader says the crowd is inside or that the raised arms caused the cut; both read the crowd (14-23 s) as a second outside force that fails, and reader 2 says so explicitly ('force and mass against a single quiet hand'). Only reader 1 writes 'from within', and only of the boy. From my own frames: man, crowd and boy are all seen from behind facing the same green face, so nothing distinguishes inside from outside; the cracks descend from the top with no visible link to the arms. The knocker never goes in (maker's notes: walk-in shot not built). Two readers, not three; at most 1 of 2 gives (b), so the two-of-three bar is not shown met.

**B2 (measured): not met.** Not re-measured by me; the film's own proofs.json records it as not met, and my frames agree. Blows: 22 contacts over 10.5 s, wall never opens (met). Settle within 12 frames holds only for isolated blows, not inside bursts. Panel edge within 6 px of the hands: fails in the first slide before the grip (palm on the panel face; in my every-frame strip 22.5-28 s the cream edge is far left of his outstretched hand), and 69 of 79 frames in the second slide, worst 15 px. Control render cells/c2-show-of-hands/records/shut.mp4 exists, 0 paper pixels in the slit columns. Visitors appear in the opening by one-frame hard cut.

**B3 (measured): not met.** Final 3 s re-measured by me (73 frames from 49.6 s): equatorial band across full frame width 0.0% non-paper, ring interior 0.0%, gap rows 382-443, no removed piece in frame: met. Second opening: empty from 41 s on in my frames, but the boy stands in it while making it (36.5-40.7 s; cell record up to 9.8%). First opening: photographic background travels with the visitors (block of street and bus behind the children at 28.5-29.5 s, dark slab beside the young man at 30.5-32 s, post and door on the toddler at 33-34.5 s). These are plates in an opening. proofs.json also records this as not met.

**B4 (structurally verified): not met.** credits.json (8 entries) and ledger.json exist with sources, ranges and licence status (stated as unverified); no generated picture or speech declared. matte_audit.json's own verdict: 'B4 matte clause NOT MET ... source background survives inside or beside the mattes in every cell'; notes.txt says 'Mattes still carry source background'. I see it in every figure shot: grey blocks beside the knocker's head and hands (3-8 s), residue on the visitors, a pale strut at the boy's waist (26.5-27.4 s). Walker's 24 frames loop 3.6 times (at the minimum); street sound is a 3.2 s clip laid end to end. Cuts are hard (maker's frame-difference table; no dissolves in my strips).

**A1 (perceptually judged, from frames): not met.** Three or more scales are present (plan of the ring, wall-level wide, close-up of fist and of crowd). The boy and knocker are well over 500 px. The static gap framing runs 27.5-36.5 s, about 9 s, over the 8 s limit. The walker at 44.5-47.5 s is roughly 250 px, low-resolution and unreadable as a person. Not measured numerically.

**A2 (measured): not met.** 960x960, 24 fps, H.264 + AAC mono, 52.6 s, 6.57 MB: met. volumedetect mean -20.8 dB, peak -1.1 dB; silencedetect at -50 dB / 0.3 s finds nothing; quietest 100 ms window -40.8 dB. Spectrogram: four knock clusters over a low hall bed, crowd voices 18-23.7 s, a steady bed after; a constant line near 15.7 kHz from 14.5 s to the end and a second near 16.5 kHz from 23.7 s (about -58 dB mean above 15 kHz); no fade at the end. Folder: 2.1 GB on disk; with .gitignore exclusions (sources, frames-*) still about 290 MB (cells alone 275 MB), over 50 MB. Sound never listened to.

### Met conditions, with the critic's caveats

- **B5 (measured): met.** IoU 0.9656 against ref/card.png. Caveat: the end ring was fitted to the card; the ring used in the rest of the film scores 0.84.
- **B6 (structurally verified): met.** The critic did not open every artifact. Three of five cells failed their own critic by the file's own account.
- **A3 (perceptually judged): met.**
- **A4 (perceptually judged): met.** The critic did not view stills of cards 01 and 02, so the comparison with those is unknown.

### Largest gap

The film does not show that the opening is made from inside: nothing tells inside from outside, so the crowd reads as a second outside assault that fails and the boy as a lone agent on no particular side. Falsifiable condition: shown the film without the end card, at least two of three fresh readers, asked "where are the crowd and the boy standing, and what made the wall crack?", answer that they are inside the ring and that the raised arms caused the cut. On the present cut both blind readers fail this (reader 2 states the opposite), and the man who knocked is never seen entering.

### Rights review

Attribution ok; no blocking issues. Open items recorded by the reviewer: the rights source (movingimagearchive.com) could not be reached, so no rights line was re-read there; Space Ship Takeoff is the 1937 German production 'Weltraumschiff I startet' and the status of the underlying German film is not established (it supplies 23.6 s of picture and sound); plate V057 has no author, licence or statement of how it was made and the reviewer could not rule out that it is generated; the beds are called 'hall sound' and 'street' though nobody listened; the reviewer read stills only and did not watch or listen.

### Blind reader 1: what they said they saw

**Summary sentence (answer 7):** A closed world does not open because people outside bang on it or crowd it; it opens when someone small slides a piece of it aside from within, and once open it lets in strangers from quite different worlds and stays open.

**Answers**

1. The green thing is a ring, a thin dark-green letter-O shape on cream paper (0:00-0:01). The camera pushes into its right-hand stroke (0:01.5-0:02.5) until the stroke fills the frame as a flat green wall (0:03 on). At the start the ring is whole and closed. By the end it has two gaps, one on the right side (first seen 0:25.5) and one on the left (opens 0:42-0:44), so it reads as an upper arc and a lower arc with clear paper between them (0:48-0:52). It ends smaller, under the caption '04 THE OPEN WORLD' and above 'in other worlds / A world that invites another.' (0:50.5 on).
2. A man in a hat and dark jacket, cut out of black-and-white footage and seen from behind, stands against the green wall and raps or pounds on it with a raised fist or open hand, over and over (0:03-0:08, again 0:10-0:12.5). Between bouts he lowers his head or brings a hand to his face (0:06, 0:10.5-0:12). The audio has four clusters of sharp clicks at about 0:03.7-0:04.5, 0:06.7-0:08, 0:08.9-0:10.2 and 0:12.7-0:14, which match the knocking. Nothing comes of it. The wall only ripples or darkens briefly under his hand (0:03.5, 0:07), and each cut back to the ring shows it still closed (0:08.5-0:09.5, 0:13-0:13.5). A crowd then masses along the foot of the wall (0:14-0:17.5) and waves arms, hats and papers (0:18-0:23). Two thin white vertical cracks run down the wall from the top over 0:20.5-0:22.5, but nothing opens for them and they never touch it.
3. A boy does it: short hair, striped short-sleeved shirt, dark knee trousers, black-and-white cutout. He uses his hands and arms and leans his weight in. From 0:23.5 he stands at a vertical seam (where a crack was) with an arm stretched out and palms on the panel edge; over 0:24.0-0:27.4 the slab between the two seams slides sideways and a cream strip opens and widens beside it. In the frame-by-frame strip the cream edge moves only while his hands are on the slab, and the slab carries him along with it. The cut to the ring at 0:25.5-0:26.2 shows a notch on the right side with the removed block sitting just outside it. The second time is clearer (0:36.5-0:40.7): he plants both hands on the slab's edge, leans, steps, and the edge retreats left in step with his feet until only a thin strip remains. The ring then shows a left-side block sliding out and off-frame (0:42-0:44). I credit him because no one else is in frame, his hands are on the moving edge, and the motion tracks his steps.
4. Yes, 0:20-0:23. The man's knocking had failed and the crowd was pressing at the base of the wall, arms up, as two cracks ran top to bottom. It looked as if the wall might tear or be broken by a mass from outside. That did not happen. The cracks turned out to be the two edges of one door-sized panel, and the next shot (0:23.5) is a single child calmly sliding that panel aside. The breach became a doorway rather than a rupture. A smaller hinge is at 0:36: with one gap already made and used, the film could have stopped, but the boy returns and opens a second one on the opposite side.
5. Through the first opening, seen close as a cream strip between green: a tight cluster of children in winter coats and caps, black-and-white, appearing small and growing (0:28.5-0:29.8); a young man in a dark jacket and blue shirt, in faded colour, walking and smiling (0:30.5-0:32.2); a toddler in a white shirt with one arm raised, bright black-and-white (0:33-0:34.8). Later, in the ring-scale view, a small colour figure in a blue-grey suit, rotated on its side with a black shape attached, drifts right-to-left through the gap (0:44.5-0:47.5). They do not look like they come from the same place. Film stock, colour, grain, scale, age and cutout style all differ, and the last one is not even upright. They read as visitors from four different sources.
6. The first opening (right side) follows the man's failed knocking, the crowd and the cracks. The boy slides the panel one way and it stays parked just outside the ring (0:25.5-0:26.2). It is then used: all the visitors in answer 5 pass through it. The second opening (left side) is made with no knocking and no crowd. The boy comes back unprompted and shoves the panel the other way with both hands (0:36.5-0:40.7), and the piece slides off and leaves the frame (0:42-0:44). I did not see anyone go through it. At the very end (0:48-0:52.6) both openings hold nothing but bare cream paper. No block, figure or plug is in either; the ring stays open on both sides.

**What I saw**

Film: 52.6 s, 960x960, 24 fps, mono AAC. I extracted 2 fps frames (105) and viewed them as nine timestamped contact sheets. I extracted every frame for 22.75-28.25 s (132 frames, in frames-reader-r0-1/dense/) and viewed them as strips, plus 12 fps strips for 36-44.7 s and 6 fps strips for 28.2-35.2 s and 44.4-47.8 s.

Sequence:
- 0:00-0:02.5: a dark-green ring on cream paper; the camera pushes into its right stroke.
- 0:03-0:14: a man in a hat, black-and-white cutout seen from behind, knocks repeatedly on a green wall. Two cutaways show the ring still closed (0:08.5-0:09.5, 0:13-0:13.5).
- 0:14-0:23: a crowd silhouette gathers along the base of the wall, with a full-frame shot of men in suits reaching upward at 0:18-0:19.5. Two white vertical cracks descend the wall over 0:20.5-0:22.5.
- 0:23.5-0:27.4: a boy in a striped shirt slides a panel sideways and a cream gap opens. Cutaway at 0:25.5-0:26.2 shows the ring with a right-side notch and the block parked outside.
- 0:28.5-0:35: through the gap come a group of children (black-and-white), a young man (colour), then a toddler (black-and-white).
- 0:36.5-0:41: the boy pushes a second panel left.
- 0:42-0:44: the ring's left block slides out and off-frame.
- 0:44.5-0:47.5: close view of a ring gap with a small sideways colour figure drifting through.
- 0:48-0:52.6: the ring with two gaps shrinks; titles '04 THE OPEN WORLD', 'in other worlds', 'A world that invites another.'

Audio: mean -20.8 dB, max -1.1 dB; silencedetect at -45 dB / 0.4 s found no silence. The spectrogram shows a quiet low bed for 0-14.5 s with four clusters of sharp broadband clicks (about 3.7-4.5, 6.7-8, 8.9-10.2, 12.7-14 s) that match the knocking; the second and fourth clusters are band-limited and weaker. Noise texture enters at about 14.5 s. Dense voice-like mid-frequency content runs 18.2-23.7 s (the crowd). From 23.7 s to the end there is a steady, fuller bed with transient clusters around 24-27, 31-32.5, 37-39.5 and 42-44 s. A narrow constant tone sits near 15.7 kHz from about 14.5 s to the end, with a second line near 16.5 kHz from about 23.7 s. The sound runs to the last frame with no fade to silence.

I judged the audio from the measurements and spectrogram only; I could not listen to it.

**Confusions**

- First opening (0:24-0:27.4): the direction of the boy's effort is hard to read. He faces left with his hand on the slab's left edge, yet the slab and he move right, so it looks like dragging or riding rather than pushing. The second push (0:36.5-0:40.7) is unambiguous.
- Geometry between the two views is unclear. In the wall view the opened gap looks like a tall doorway between two cracks; in the ring view it is a small horizontal notch in the stroke. I had to infer they are the same thing from the cutaways.
- The last passer-through (0:44.5-0:47.5) is a tiny, low-resolution colour cutout lying on its side with a black blob attached. I could not tell who or what it is, or whether it was meant to be sideways. It reads close to an error.
- I assumed the gap in that shot is the right-hand (first) one from the curvature, and that the figure is entering the ring; the film does not make either plain.
- No one is seen using the second (left) opening, so any intended difference in use is shown only by absence.
- The cutouts have rough matte edges and stray fragments: a grey block by the man's head at 0:03-0:04, a pale post above the toddler, a dark slab behind the young man.
- The 0:04-0:04.5 extreme close-up of the man's hand is blocky and briefly unreadable.
- A thin white horizontal line crosses the frame at about 0:27.5-0:36; it looks like a seam or artefact.
- The cracks at 0:20.5-0:22.5 appear with no visible cause, so it is unclear whether the crowd, the knocking or nothing made them.
- The crowd and the knocking man simply vanish at 0:23.5 with no reaction to the opening.
- The parked right-hand block seen at 0:25.5-0:26.2 is gone by 0:42 with no shot of it leaving.
- The constant tone near 15.7 kHz from about 14.5 s to the end may be an unintended whine.

### Blind reader 2: what they said they saw

**Summary sentence (answer 7):** A closed world is not opened by one man pounding on it or by a crowd clamouring at it, but by someone small quietly sliding a piece aside, twice, so that strangers from entirely different worlds can pass through and the opening stays there for whoever comes next.

**Answers**

1. The green thing is a ring, a thick-and-thin letter 'O' in dark green on cream paper (0-1s). Closer in, its stroke turns out to be a solid green wall or slab that fills the frame (3-8s, 10-12.5s, 14-23s). It begins as a complete, closed ring (0-1s, again unchanged at 8.5-9.5s and 13-13.5s). At about 25.5s it has a gap cut out of its right side, with the removed block sitting just outside the ring. From 42 to 44s a second block on the left side is slid outward and vanishes, so the ring is left as two separate arcs, top and bottom, with a level slot straight through the middle (44s, 48s). It ends small, as that split ring above the words 'in other worlds / A world that invites another' with the header '04 THE OPEN WORLD' (50.5-52.6s).
2. From 3s to 12.5s a man in a dark suit and brimmed hat, black-and-white and seen from behind, stands at the green wall and beats on it again and again with his fists and open palms. At 3.5s and 7s a dark dent or bruise blooms in the green where he hits, with a faint lighter ripple, then fades. In close-up at 4s his fist is raised. He leans his forehead or shoulder into it at 5s and 10.5-11s, and winds up for another blow at 6.5s and 12.5s. The sound here is bursts of sharp repeated knocks at roughly 3.5-4.5s, 6.5-8s, 9-10.5s and 12.5-14s. Nothing comes of it: each time the film cuts back to the ring (8.5-9.5s, 13-13.5s) it is exactly as whole as before. The wall gives a little and recovers.
3. A boy in a striped short-sleeved shirt and dark knee-length trousers, black-and-white, changes it using his hands and arms. From 23.5s he stands with his back to us against the green, at a fine vertical seam, one arm stretched out flat along the surface. At about 24s (frame 576 onward) cream paper starts to show at the left, and the gap widens frame by frame while his hand sits exactly on the moving edge. By 25s both hands are gripping that edge. The cut to the ring at 25.5-26.2s shows a block now missing from its right side and displaced outward. He does it again at 36.5-40.5s: he is at the right-hand seam, a hairline of cream appears beside him at about 36.7s, and it widens as he first reaches along the slab and then (39-40.5s) puts both hands and his shoulder to its edge and leans his body weight in, walking it leftward. The ring at 42-44s then shows the matching left block sliding out and away. I credit him because the edge only moves while his hands are on it, it moves at his walking pace in the direction he pushes, and each cut to the ring shows a gap on the side he was just working. One caveat: two fine white tear-lines had already run down the green from the top at 20.5-22.5s above the crowd, with nobody touching them, so the lines the boy slides along were not visibly made by him.
4. Yes, the crowd at 14-23s. A mass of men in hats and suits, seen from behind in near-silhouette, stands at the foot of the wall. At 18-19.8s the film cuts in close: they look up, then throw their arms up, wave papers and reach, and the sound swells into a roar. This looks like the moment the wall would be rushed and brought down by numbers, the man's hammering multiplied. At 20-23s the film returns to the wide shot and the hands are still waving, but all that happens is two thin white lines running quietly down from the top of the green; the wall stays standing. Then it cuts to one small boy who slides a piece aside. So the fork I saw was force and mass against a single quiet hand. The film showed the first path gathering and not carrying, and the opening came by the second. A smaller fork: after the first gap at 25.5s the ring could have been left with one opening, and the boy comes back at 36.5s to make a second.
5. Through the first gap (the cream opening between the green slabs), in turn: a huddle of boys in caps and winter jackets in grainy black-and-white, smiling and looking at the camera, shown as a rough-edged cutout that grows as they come closer (28.5-29.5s); a grinning young man in a dark jacket and light trousers carrying something dark, in washed blue-tinted colour, striding through and out to the left (30.5-32s); and a toddler with curly hair in a white shirt, bright high-contrast black-and-white, one arm up, glancing back as he passes (33-34.5s). Much later a fourth figure, a small colour figure in bluish-grey with a touch of red, crosses the gap in the ring from right to left at 44.5-47.5s. This one is drawn lying on its side, turned 90 degrees, with a black ragged shape attached, and I could not identify it properly. They clearly do not come from the same place: each has different film stock, colour, grain, era of clothing, scale and cutout style. They read as people lifted from unrelated films and times.
6. The right-hand opening came first (about 24-25.5s). The boy made it with an outstretched arm and then two hands, fairly easily, and the removed block stays visible beside the ring at 25.5-26s. It is the one people use on screen: the boys, the young man and the toddler come through it at 28.5-34.5s, toward us and exiting to the left. The left-hand opening came second (36.5-44s) and took more effort, with his shoulder and whole body leaning in, and its block slides right out of frame and is gone. Nobody is shown entering by it; it reads as the way out, or the far side. With both open the ring has a straight channel through it, and the sideways figure at 44.5-47.5s travels through that channel from right to left and leaves the frame, so the first works as a way in and the second makes it a way through. At the very end (48-52.6s) both openings are empty, with only bare cream paper in them, and they are left open with no one in them and nothing closing them.

**What I saw**

File: 52.6s, 960x960, 24 fps, mono AAC audio. I extracted 105 frames at 2 fps into frames-reader-r0-2/ and viewed them all as seven 4x4 contact sheets. I also viewed every frame of 17.4-20.4s (crowd close-up) and 23-28s (first opening), every second frame of parts of 36-44.5s (second opening; of four strips made I viewed the first and third), and every third frame of 44-48.2s (the crossing).

Shot by shot:
- 0-1s: whole dark-green ring on cream paper.
- 1.5-2.5s: close on the ring's right-hand stroke.
- 3-8s: a man in hat and suit, from behind, beats on the green wall; dark dents bloom and fade at 3.5s and 7s.
- 8.5-9.5s: ring, unchanged.
- 10-12.5s: the man again, leaning and striking.
- 13-13.5s: ring, unchanged.
- 14-17.5s: green slab with a dark crowd of hatted men along its foot, nearly still.
- 18-19.8s: close on the crowd looking up, arms and papers thrown up.
- 20-23s: wide again, arms waving; two thin white tear-lines run down from the top of the green to the crowd.
- 23.5-25.5s: a boy in a striped shirt at a seam slides the slab, and cream opens at the left.
- 25.5-26.2s: ring with a block removed from its right side and displaced outward.
- 26.3-27.4s: the boy with both hands on the edge.
- 27.5-36s: static view of the cream gap between green slabs. A group of boys in caps comes through (28.5-29.5s), then a young man in tinted colour (30.5-32s), then a toddler (33-34.5s); the gap is empty at 35-36s.
- 36.5-40.5s: the boy opens a second gap on the right of a seamed slab and shoulders the slab leftward.
- 41-41.5s: only two narrow green strips at the frame edges, wide cream between.
- 42-44s: ring with the right gap open; the left block slides out and disappears, leaving two arcs.
- 44.5-47.5s: close on the gap; a small sideways colour figure crosses right to left and exits.
- 48-48.5s: split ring, large.
- 49-50s: split ring, small.
- 50.5-52.6s: text '04 THE OPEN WORLD', 'in other worlds', 'A world that invites another.'

Audio: mean -20.8 dB, peak -1.1 dB. silencedetect at -45 dB / 0.4s reported no silences. The spectrogram shows a quiet low bed for 0-14s with four clusters of sharp broadband knocks (about 3.5-4.5s, 6.5-8s, 9-10.5s, 12.5-14s). A denser noisy texture starts at about 14s and is loudest, with voice-like mid-band energy, at 18-23.5s. A narrow steady tone near 15.5 kHz runs from about 14s to the end. From 23.7s there is a steadier, warmer bed with periodic low-mid events (about 24-27s, 31-32s, 37-39s, 42-45s), and low-frequency energy grows through to the end with no fade to silence. I judged the audio from the spectrogram and levels only; I did not listen to it.

**Confusions**

- The figure at 44.5-47.5s is rotated 90 degrees (lying on its side, head to the left) with a black ragged blob attached above it and a fleck of red. I could not tell whether it is a person, an adult with a child, or something else, and the sideways orientation looks like a mistake rather than a choice. It is also very small and low-resolution compared with the earlier visitors.
- It is not clear who made the two white tear-lines at 20.5-22.5s. They descend from the top with nobody touching them while the crowd waves below. They may be meant as the crowd's doing, as the wall's own seams, or as a set-up for the boy; the film does not say. The crowd then simply vanishes at the cut to the boy (23.5s) with no visible outcome.
- The geometry does not carry across cuts. The tears at 20-23s are vertical lines in a square slab seen face-on, the boy slides panels sideways, and the ring ends up with a horizontal slot at left and right. I had to infer that the slab is the ring's stroke seen close.
- In the first slide (24-25.5s) the boy's hand is on the edge but his posture is closer to gesturing or dancing along the wall than hauling; the effort only reads clearly in the second slide (39-40.5s). At 26.5-27.4s he appears to have an extra pale arm or stick-like shape at his waist, probably a cutout artefact.
- The cutouts are rough throughout: the man at 3-12s has pale blocky patches beside his head and hands (worst at 4s, 5s, 8s), the group of boys arrives as an irregular blob with a chunk of background attached, the toddler has a pale post and a dark slab stuck to his head, and the young man has a dark smear trailing from his jacket at 32s.
- A thin white horizontal line crosses the frame at about 27.5-36s (visible at 29.5s and in the every-frame strip), and it looks like a compositing seam.
- At 36.5s the framing jumps to a slab with several vertical seams and a cream border on the right, which does not match the 27.5-36s view, so for a moment it is unclear whether this is the same wall or another one.
- A constant thin tone near 15.5 kHz from about 14s to the end shows on the spectrogram and looks like an artefact rather than intended sound.
- The audio does not fade out; the low end is at its loudest at the final frame, so the ending may feel cut off.

---

## Checkpoint r1 (promoted)

(47.92 s, 1150 frames, 6.36 MB.)

### Critic's verdict

**Reference stronger.** Does not hold beside the benchmarks. 2 of 6 blocking conditions met (B5, B6 met; B1, B2, B3, B4 not met). Of the further conditions, A1, A2 and A3 met; A4 not met.

### Unmet conditions

**B1 (perceptually judged, from frames): not met.** Not watched or heard; judged from 96 frames at 2 fps, every-frame strips and the two readers' answers. No type before frame ~1078 (45.0 s): met. Reading: (a) outsider knocks, wall stays shut: 2 of 2 readers, and I read it the same way. (b) opened by people inside: reader 2 says so; reader 1 names the boy but writes 'I could not tell which side the boy is on, or whether people are being let in or let out', and their summary says only 'somebody simply pushes a door open'. (c) others come in: reader 2 yes with stated doubt; reader 1 says 'arrive' but cannot say in or out. So one of two fresh readers carries (a)+(b)+(c); a third fresh reader does not exist, so 2 of 3 is not shown. My own (not fresh) look agrees with the hole: the boy is never seen with the crowd, he stands against the same flat green as the knocker, and the visitors drift sideways across a cream strip facing the camera. The intended 'the man goes in' and 'a man seen from above walks through the gap' are not in the film (notes.txt and proofs.json not_enacted confirm the walk-in was not built); the knocker's last appearance (25.3-26.7 s) is head bowed beside the gap, which both readers read as giving up.

**B2 (measured): not met.** Measured on all 1150 frames in frames-critic-r1/all. Blows: luminance-dent spikes in the green at frames 81, 86, 91, 96, 152, 156, 165, 170, 175, 180, 294, 299, 303, 307 = 14 blows over 3.33-12.75 s (9.4 s); each dent is gone within 2-3 frames; ring shown closed at 8.4-9.8 s and 12.8-13.6 s. That part is met, though at 2-3 frames the flex is nearly invisible (readers saw only the one at 12.0 s). Gate: cracks first appear ~18.5 s while arms are up; controls exist (cells/c1-knock/control.mp4, cells/c2-show-of-hands/records/shut.mp4; not re-rendered by me). Failures: (1) the first opening is never seen to begin: frame 592 is the shut wall with cracks, frame 593 (hard cut) already has a 314 px gap (paper x 56-370); the state change happens in the cut. (2) Second slide: the moving edge runs 670 -> 350 px over frames 852-900 while the boy's outstretched hand is 115-256 px from it; contact within ~15 px only from about frame 912; a 7 px sliver opens at frame 852 before any visible push. (3) First slide: the panel retreats 9 px (edge 560 -> 551) over frames 650-656 while he keeps leaning. First-slide grip frames 593-603 are within 3-16 px with the hand straddling the edge. The makers' own proofs.json also records B2 as not met.

**B3 (measured): not met.** Final 3 s (frames 1079-1150): gap band, extended 60 px beyond the ring on both sides, 0.27% non-paper; ring interior 0.05-0.07%; removed blocks out of frame. Met. Second opening: no visitor ever enters it and from frame 934 it is paper only, but while it is being made (frames 852-933) the boy's body stands in it, up to 28.6% non-paper by my measure, so 'no non-paper pixel from the frame it exists' is not met as worded. First opening: photographic background travels with the visitors (dark street/coats slab around the schoolgirls at 29.5-30.3 s, a dark door-like slab beside the young man at 30.5-32.2 s, a striped post above the toddler's head at 32.5-33.4 s; visible in big6.jpg), i.e. plate fragments inside the opening. proofs.json records the same.

**B4 (structurally verified): not met.** credits.json (8 entries) and ledger.json exist with sources, ranges and rights marked 'not independently verified'; no generated picture or TTS found; knocks are hand-made in code (harmonic comb visible in spectrogram). Matte clause fails on sight: frames 89-102 show the knocker's hand with large straight-edged grey slabs of source background (strip_knock.jpg, big6.jpg), also at frames 78-79, 606-607, the toddler and girls; the crowd's top edge is blocky. matte_audit.json's own verdict is 'B4 matte clause NOT MET: source background survives in every cell'. Repeats: makers declare a 24-frame walk cycle repeated 3.6 times with visible seam and a 3.2 s street-sound loop. Cuts are hard cuts (frame diffs jump in one frame at 25, 65, 202, 236, 309, 329, 593, 608, 643, 672).

**A4 (perceptually judged, from frames): not met.** As form it is its own: a flat green wall seen from both sides and a ring plan, not discs. But sampled sheets of cards/01-threshold/film.mp4 show the same hatted man from behind, the same striped-shirt boy and the same toddler; a critic shown stills from 01 and 04 would see one cast and one cut-out manner. Card 02 looks distinct.

### Met conditions, with the critic's caveats

- **B5 (measured): met.** Ring IoU 0.938 with the card when registered by ring bounding box (0.883 if the whole frame is scaled to the card). The critic calls the end card the strongest 3 seconds of the film.
- **B6 (structurally verified): met.** The critic did not re-execute the proofs. Several editor SCIONs are 'audit only', and three of five cells failed their own critic, which the file states.
- **A1 (measured): met.** Hands are the weak point: the fist close-ups are slabs of grey, not readable as a hand.
- **A2 (measured): met.** A constant line near 15.7 kHz remains in the looping street bed after 25 s. Read from measurements, never heard.
- **A3 (perceptually judged): met.** The otherness is kept, but partly as cut-out damage rather than film stock.

### Largest gap

The film never shows which side the opener is on or which way the visitors travel, so 'invites' is not enacted: the boy appears from nowhere against the same flat green as the knocker, the first 314 px of the opening happen inside a cut (frame 592 shut, frame 593 open), the knocker is last seen head bowed beside the gap and never goes in, and nobody is ever seen crossing the ring in plan. Falsifiable condition: shown the film silent with no text, at least two of three fresh readers say unprompted that the boy is one of the people inside and that the knocking man (or another figure first seen outside) ends up inside the ring; and the frame-by-frame record shows the panel edge at rest at the boy's hand before it moves, with no gap wider than 6 px existing before his first grip frame.

### Rights review

Attribution ok (outcome only; the reviewer's detail for r1 was not received by the checkpoint keeper).

### Blind reader 1: what they said they saw

**Summary sentence (answer 7):** Hammering to be let in gets nowhere, but once somebody simply pushes a door open people of all kinds arrive, and then the opening is repeated on the other side so the closed circle becomes a place you can pass through - a world that makes room for other worlds.

**Answers**

1. The green thing is a ring - a dark green letter O on cream paper (0.0-0.9s whole and closed, again at 8.5-9.5s and 12.9-13.5s). Seen close it becomes a flat green wall filling the frame (2.5-8s, 10-12.5s, 15.5-24.5s). By the end it is the same ring but with two gaps cut in it at mid-height, one on the right and one on the left: a small block of the ring slides out to the right at about 28.0-29.2s and another slides out to the left at about 40.1-42.0s, both leaving the frame. From 42s to the end (47.9s) it sits as an O broken into an upper and lower arc with a clear horizontal passage straight through it; it shrinks at 43.5s and a title appears under it at 45s.
2. A man in a dark suit and hat, seen from behind in black and white, stands against the green wall and knocks/pounds on it with his raised fist, over and over (1.0-8.2s, 10-12.7s, 13.6-14.3s); between bouts he leans his head in to the wall as if listening (4.5-5.5s, 10-11s). The soundtrack has matching clusters of sharp raps at about 3.4-4.2s, 6.3-7.7s, 8.5-9.7s and 12.2-13.2s. Nothing comes of it: each time the film cuts back to the ring (8.5s, 12.9s) it is still perfectly closed. At 12.0-12.7s the wall dimples darkly under his fist for a moment and springs back. He drops his arm and bows his head (13.9-14.3s; again 25.3-26.7s).
3. A boy in a striped shirt and dark knickerbockers, seen from behind, opens it. He uses his hand and arm, with his weight behind it: at 24.6-25.3s and 26.7-28.0s his left palm is flat on the vertical edge of the green and he leans his body into it; at 34.6-38.8s he walks leftward with one arm stretched out, then both hands and shoulder against the panel. I can tell it is him because the cream gap begins exactly at his hand and widens frame by frame as he leans (edge creeps right 24.66-25.25s), and in the second case the green panel's edge stays glued to his hands as he walks it off to the left until the wall is gone (35.5-38.8s); straight after each push the ring is shown with a block sliding out on that side (28.0-29.2s right, 40.1-42.0s left). The man used a fist and struck; the boy uses an open hand and pushes steadily. One complication: two wavy white vertical cracks appear in the wall at about 18.5-19.5s while a crowd is throwing its arms up, before the boy touches anything, so the crowd may have loosened it first.
4. Yes, a few. The clearest: after all the knocking the ring is shown intact three times (8.5s, 12.9s) and the man gives up with head bowed (13.9-14.3s) - it could have stayed shut. Then the crowd erupts (18-19s), two cracks appear, and at 19.5-20.5s the crowd drops back to complete stillness with the cracks just hanging there and the sound falling away (quiet dip about 19.8-20.8s) - it looks as if it might stop at that. At 25.3-26.7s the man in the hat is shown again, standing right beside a pale opening strip in the wall with his arm dropping and his head down, not going through or pushing; the film cuts from him back to the boy, who is the one who keeps leaning. I read that as the moment it could have gone the other way: the adult stops, the child carries on.
5. Through the right-hand opening (cream strip between green walls) come, one after another: a tight huddle of several children in coats and caps, black and white, looking out at us (29.5-30.3s); a young man in a dark jacket and pale trousers carrying a camera or bag, smiling, in colour (30.5-32.2s); and a toddler in a white shirt with one arm raised, black and white, very close and soft (32.5-33.4s). They do not look as if they come from the same place: different film stocks (two monochrome, one colour with a bluish cast), different sharpness and scale, different clothes and apparent decades, each a separate cut-out. They also differ from the hatted crowd and the knocking man, who are all dark-suited men of one period.
6. The right opening came first (28.0-29.2s), after the adult's knocking, the crowd's uproar and cracks, and the boy leaning at an edge that was already giving; it is used - three sets of people come through it (29.5-33.4s) and then it stands empty (33.5-34.4s). The left opening came second (boy 34.6-38.8s, block sliding out 40.1-42.0s) and came about differently: no knocking, no crowd, no cracks, just the boy alone walking the whole panel away quietly in one continuous push, apparently from the inside outwards the other way. Nobody is shown coming or going through it. At the very end both openings are empty: nothing in them but the cream paper, a clear line of sight through the ring from one side to the other (42-47.9s).

**What I saw**

Film: 47.9s, 960x960, 24fps, mono AAC audio. Frames at 2fps (96) plus contact sheets and every-frame/8fps strips in frames-reader-r1-1/ (sheet_0..5.png, strip_a..g.png, spectrogram.png).

Sequence: 0-0.9s closed dark-green O on cream paper. 1.0-2.3s zoom: a dark hatted crowd silhouette along the bottom inside the O, a man in suit and hat outside its right edge raising his fist. 2.5-8.2s the man from behind against a green wall, knocking with his fist repeatedly, big close-ups of the fist at 3.5-4.0s, listening pose 4.5-5.5s. 8.5-9.5s O unchanged. 10-12.7s listening, then pounding; wall dimples at 12.0s. 12.9-13.5s O unchanged. 13.6-15.5s man lowers arm, bows head; camera slides left through the ring to the crowd inside. 15.5-24.5s green wall above a row of hatted men seen from behind; still until ~18s, then arms, hats, papers thrown up (18-19s), two wavy white cracks appear and lengthen (18.5-19.5s); crowd still again 19.5-20.5s; 20.8-22.7s cut to the crowd from the front, faces up, arms raised, cheering; 23-24.6s back view, arms up, cracks full height. 24.66-25.25s boy in striped shirt, left palm on edge of green, cream gap to his left widening slightly. 25.3-26.7s man in hat beside a pale strip in the wall, arm dropping, head bowed. 26.75-27.9s boy leaning harder. 28.0-29.2s close on ring's right side: a block of the ring slides out to the right and off frame. 29.2-34.4s cream doorway between green walls: huddle of children (29.5-30.3), young man in colour with camera (30.5-32.2), toddler (32.5-33.4), then empty. 34.6-38.8s boy pushes the green panel away to the left, walking; 39-40s wide cream opening with thin green posts either side. 40.1-42.0s ring with right gap open; left block slides out left. 42-43.4s ring with two gaps; 43.5s shrinks; 45.0s text appears: '04 THE OPEN WORLD', 'in other worlds', 'A world that invites another.' held to end.

Audio: mean -21.0 dB, max -1.0 dB; silencedetect at -45dB/0.4s found no silence. Spectrogram: 0-13.5s low quiet bed with four clusters of sharp broadband clicks (about 3.4-4.2, 6.3-7.7, 8.5-9.7, 12.2-13.2s), matching the knocking; 13.7s onward dense broadband crowd-like sound; a short quiet dip about 19.8-20.8s; loudest roar about 20.8-25s; after 25s a steadier bed with bursts that look like voices around 25.5-28.5, 31-32.5, 35-38, 39.5-41.5s, gradually settling to low-frequency energy by the end. I read the spectrogram only; I did not hear it.

**Confusions**

- Who actually opens it is not fully clean. The cracks appear during the crowd's uproar (18.5-19.5s) before the boy is seen, and in the boy's first shot (24.66s) the gap is already there when the shot begins - I never see the instant of first opening. So it reads as crowd cracks it, boy pushes it, but one could also read the crowd as the cause.
- Inside versus outside is muddled. At 1.0-2.0s the crowd is inside the O and the knocking man outside it; yet the crowd then faces a green wall themselves (15.5s on), and the people who 'come through' arrive towards the camera. I could not tell which side the boy is on, or whether people are being let in or let out.
- The man in the hat at 25.3-26.7s: I cannot tell if this is him giving up next to an opening he does not notice, him having helped open it, or just a reused shot. The pale strip beside him and a second narrow green strip at far right make the geometry hard to read. It is the weakest-reading 2 seconds.
- The cut at 20.8-22.7s to the cheering crowd from the front is a different, brighter, sharper image than the dark back-view crowd; it reads as a different crowd, and what they are looking up at is not shown.
- The young man in colour (30.5-32.2s) has a heavy blue cast and rough cut-out edges; the toddler (32.5-33.4s) is blocky/pixelated at the edges and much larger in scale than the others - both look like cut-out artefacts rather than intent.
- The first two fist close-ups (3.5-4.0s) are so magnified they are nearly unreadable as a hand.
- Nobody uses the second (left) opening and both are empty at the end; I am unsure whether that emptiness is meant as invitation or is just an unfinished beat.
- The boy pushes at the ring's right side first, then moves a panel leftward; whether the left gap is 'his' second act or the consequence of the same push is inferred from cutting, not shown in one shot.
- Spectrogram shows a thin constant line near 15.7 kHz from about 25s to the end - possibly an encoding or source-tone artefact.

### Blind reader 2: what they said they saw

**Answers** (received up to part-way through answer 5)

1. The one green thing is a dark-green ring, a big letter O on cream paper; seen close up, its band fills the frame as a flat green wall. At the start (0.0-0.5s) it is a complete, closed ring with nothing in it. From about 1.0s a dark crowd of hatted men is packed along the bottom inside it. By the end (42-47.9s) the ring has been cut through on both sides at mid-height: it is two arcs, an upper and a lower, with a gap on the left and a gap on the right. The two blocks that used to fill the gaps slid outward and left the frame (right block 28.0-29.0s, left block 40.1-41.9s). It then shrinks and sits above the words '04 THE OPEN WORLD / in other worlds / A world that invites another.'
2. A man in a dark suit and brimmed hat, seen from behind in black-and-white, stands outside the ring on its right side (1.0-2.0s) and beats on the green with his raised fist or open hand. He does this in bouts: about 2.5-4.5s, 6.0-8.0s and 12.0-12.5s. The spectrogram shows four clusters of sharp broadband clicks at roughly 3.3-4.2s, 6.3-7.7s, 8.5-9.8s and 12.2-13.5s, which I read as knocks; I could not listen to them. Nothing comes of it. Each time the film cuts back to the whole ring (8.5-9.5s, 13.0s) it is still closed and unmarked. The most he gets is a dark bruise and a pale glow in the green around his fist at 12.0-12.25s, gone by 13.0s. Between bouts he drops his arms and bows his head (5.5s, 10.0-11.5s), and at about 13.8-14.3s he stands with his hands lowered, holding what looks like a camera, as the view slides past him into the ring.
3. A boy in a striped short-sleeved shirt and dark knee-breeches, black-and-white and seen from behind, opens it. First opening (24.67-25.25s, resumed 26.75-27.9s): he grips the edge of a green panel with his left hand, arm out to the side, and slides it; a second pale hand shape joins lower down at about 27.5s. Second opening (34.6-38.9s): he reaches his left arm out flat against the wall (35.2-37.0s), then turns, puts both hands and his shoulder to the slab and leans his whole weight in, feet walking, until it is off-screen (37.0-38.85s). I can tell it was him because the green edge is under his hand in every frame and moves only when he moves: the cream gap widens frame by frame with his hand in the every-frame strips, stops when the film cuts away from him, and widens again when he is back. The panel he first slides is the strip between two white wavy cracks that climb the inside of the wall above the crowd (appearing about 18.5s, reaching the top by about 24.0s). The man's beating from outside never moved anything.
4. Yes, at 25.3-26.7s. The film cuts to the man in the hat in front of the green wall, which now has a cream gap on its right that the boy has just started. At 25.33s his right arm is stretched out with the hand in the gap. By 25.45s he has pulled the arm back, and for more than a second he stands with his head bowed, hands down by the camera at his waist, not stepping in or pushing wider. The gap stays exactly the same width for that whole shot and grows again only when the boy returns at 26.75s. So there was a held moment with the opening half made, when the man could have forced it, gone in, or left it to close. There is a smaller hesitation earlier: at 19.5-20.5s the crowd inside drops its arms and stands still while the cracks hang half-grown, and the spectrogram shows the sound thinning out at about 19.8-20.6s, before the cheering and the cracks start again.
5. Three lots come through the first (right-hand) opening, moving right to left across the cream gap, one after another. First, a tight clump of [the data received by the checkpoint keeper ends here]

Answers 6 and 7, what this reader saw and this reader's confusions were not received. The critic's B1 evidence above reports of this reader: says the wall is opened by people inside; says others come in, 'with stated doubt'.
