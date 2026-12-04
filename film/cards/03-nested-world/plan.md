# Card 03 — The Nested World — plan

Director, 2026-12-04. Read `reading.md` first. The frozen bar is `plan.json`; this file is the working description behind it.

## Thesis

A world is within a world because someone put it there and something lets it rest there. Put a small ring inside a big one and let go: it drops to the lowest point, rocks, and lies touching at one place, with a gap all round and its own middle empty. That resting figure is the card. The film gets to it by hands and gravity, never by drawing it: a thumb changes the world in a box while the room stays; a hand lets a disc go inside a disc; the same hand offers the big one to the small one and is refused; the outer world is turned and the inner one arrives late; and a hand caps the innermost opening white, so the film ends, like the card, on paper.

## The defining beat

**About 0:24–0:33 (cell 3, "refuse").** A real hand (cut from a 1965 film, hinged at wrist and knuckles, at least a third of the frame) holds the ochre disc over the black disc's hollow and lets go: it drops, rocks twice, rests at the bottom. **Hard cut to the identical frame.** The same hand, the same reach — but now it holds the black disc over the ochre disc's small hollow. It lowers. The disc lands on the rim and stops. The wrist bends; the hand presses; the disc rocks on the rim, slides, rolls off and out of frame. The small hollow is still empty. The sound of the first run (a knock and a settling rattle, foraged) does not come the second time; there is a dull contact, the hand's pressure, and the roll away.

## Stage contract

- 960×960, 24 fps. Paper (251,243,234); black (30,30,26); ochre (160,114,40). Sampled from `ref/card.png`.
- Mark geometry from `ref/geometry.json` (card ×2.652): tangent point T = (477, 642); radii 240 (black), 190 (hollow), 135 (ochre), 95.5 (middle); all centres on x = 477 at rest.
- Stations: WIDE = card layout; CLOSE = 1.7× about a declared point, rendered at full resolution (not an upscale). Source-footage shots fill the frame, cropped square, on hard cuts.
- Flat cut paper for discs: no shadow, glow, vignette, grain, blur. The only texture is archive film inside cut-outs, in its own greys or its own colour.
- Reserved zones (paper crescent, innermost disc): once the hollow exists in a shot, zero non-paper pixels inside it apart from the inner disc itself; once the middle exists, zero non-paper pixels inside it. A hand holds a disc only by its upper outer edge.
- Hard cuts only. Stepped animation on twos for hands (12 poses/s), ones for falling and rocking discs (24/s). No loop shorter than 24 distinct frames.
- Type: none until the end card; there, only the three lines the card carries, taken as pixels from the plate crop.
- Sound: continuous; foraged clip sound first (optical-track room tone, remote click, projector crank, lens-cap and case handling), handmade synthesis only for disc contacts if no foraged knock fits. No intelligible narration, no music bed imposed from outside the clips.

## Timed shot list (target 60 s)

| t (s) | cell | seen | heard | material |
|---|---|---|---|---|
| 0.0–2.5 | 1 house | Full-frame source: a woman on a sofa, remote in hand, facing a television (Television Remote Control (Tuner), 1961, clip 5c34a4f6). | its own track | FORAGED |
| 2.5–9.5 | 1 house | CLOSE on her hand and the set (cut-outs on paper, hand ≥ 1/3 frame). Thumb presses; the picture in the set changes to another room; presses again; another. Five presses, five rooms, each a different foraged interior with someone doing something in it. The room she sits in never changes. On the sixth press the screen shows nothing: paper. She looks at the remote. | remote click and set hum from the clip; each inner room's own sound, low, cut hard at each press | FORAGED cut-outs, HANDMADE compositing; inner rooms from clips 46874a7c (boy at door), 45ace48f (dining room), d2156bef (kitchen), 6a336c56 (room with telephone), 575666be (telephone booth), a267fee7 (stairs), 1f03935f (living room), 491529e4 (lamp-lit room) — eight rooms, the ninth address has no room |
| 9.5–12.0 | 2 put | Full-frame source: a woman at a potter's wheel sets a cup down on the round dish (POTTERY, ca. 1926, clip 163bcd54). | room tone carried from cell 1 | FORAGED |
| 12.0–21.0 | 2 put | Paper. The black disc with its hollow lies at card position. A hand (Wallops Island launch facility, 1965, clip e617813e; pinching fingers, forearm, hinged) comes in from top left holding the ochre disc by its upper edge, CLOSE (hand ≥ 1/3 frame). It lowers it into the hollow, hesitates, opens. The disc drops, strikes the bottom, rocks left, right, left, and rests touching at T. Hand withdraws. The ochre disc already carries its own paper middle, which hangs and swings inside it with its own lag as the hand moves and after the drop. Hand withdraws upward. Cut WIDE: the card figure, at rest. | foraged knock/rattle for strike and rocking (search the kitchen and coffee-cup clips: 76ebf219, 28329221; else synthesized); hand-on-paper slide | FORAGED hand, HANDMADE discs and world |
| 21.0–33.0 | 3 refuse | The twin (see defining beat). Run A: small into large, rests. Hard cut to the identical first frame. Run B: large onto small: refused, pressed, rolls off. Then three quick trials with real round things cut from the archive (cup from 163bcd54, hand mirror with a face from Going Steady? 1951 983d6d92, record from Have I Told You Lately 1958 11bb2e14, lens ring from Singing Wheels ce9c888a): each offered to another; two go in and rest at the bottom, one is refused. Each trial ≥ 1.2 s, object ≥ 1/3 frame. | knock and rattle when it goes in; dull contact and a long roll when it does not | FORAGED hand and objects, HANDMADE world |
| 33.0–35.5 | 4 turn | Full-frame source: a hand cranks a film reel (Let's Go To The Movies, 1948, clip 77a0080e). | the crank, its own track | FORAGED |
| 35.5–45.0 | 4 turn | Paper, WIDE then CLOSE. The cranking hand cut-out sits at the black disc's edge; as it cranks, the black disc turns and rolls along a ground line. Inside, the ochre disc is carried up the wall, lags, slides back, swings past the bottom and settles — the paper crescent swings round with it and never closes. The crank stops dead: the inner disc overshoots, climbs the other side, comes back, rests. Second time the crank goes hard: the inner disc goes right over the top once before it settles. Planes at different depths (ground, outer, inner, hand) slide against each other as the camera tracks the roll. | crank from the clip, speed-matched to the hand's own frames (no retiming of sound: the picture follows the sound's crank count); rolling rattle | FORAGED hand and sound, HANDMADE world |
| 45.0–55.0 | 5 look in | Full-frame source: a round port with rings inside rings and a truck wheel seen through it (Singing Wheels, clip ce9c888a). The camera moves in through the rings — real ring cut-outs on separate planes passing the frame edge — to a girl's face in a round hand mirror (Going Steady?, 1951, 983d6d92, face ≥ 1/3 frame, alive for ≥ 48 frames); in through the mirror's glass to a wooden box camera with a dark lens (Key to Our Horizons, 1952, 7102b861); a hand comes in with a white cap and puts it on the lens. The lens is a white disc. Hard cut: the white disc is the paper middle of the card figure, at exactly its radius and place. | each layer's own track entering as its plane passes (truck, room, camera room); the cap going on, from the clip; then only room tone | FORAGED, cut onto planes; HANDMADE camera |
| 55.0–60.0 | editor | The card: figure at rest, WIDE, clean; the three lines of type from the plate crop cut in on three hard cuts. Hold. | room tone, ends on a hard out | HANDMADE figure, type FORAGED from the plate |

## What exists in the archive (looked at, not just searched)

Contact sheets under `sources/sheets/` (all0–all3: every clip; k1–k3: frame runs). Searched: `bowl|nest|inside|box|jar|barrel|tub`, `turtle|shell|egg|cage|…|lid|…`, `hoop|wheel|roll|…|cup|pour|ring`; the queries are hints only, so I made sheets of all 405 clips and chose by eye.

| clip | film | what is in the frames | sound |
|---|---|---|---|
| e617813e | Wallops Island launch facility (1965), 640×480 | a hand pinches a cylinder and sets it on a round base beside a nose cone; several distinct reaches, hand fills a third of frame | speech (use only non-speech handling/room tone) |
| 163bcd54 | POTTERY, ca. 1926 | a woman sets a cup on a round wheel dish, lifts it off, sets it again | silent |
| 5c34a4f6 | Television Remote Control (Tuner) (1961) | woman with remote; the picture in the set changes; later a close view of the set | sound |
| 7102b861 | Key to Our Horizons (1952) | a hand puts a white cap over the dark lens of a wooden box; lens becomes a white disc | sound |
| 77a0080e | Let's Go To The Movies (1948) | a woman's hand cranks a reel; later hands close a case | sound |
| 983d6d92 | Going Steady? (1951), 640×480 | a girl's face in a round hand mirror, grimacing, ten seconds | speech (use room tone only) |
| ce9c888a | Singing Wheels | round port, concentric rings, truck wheels inside | none listed |
| 11bb2e14 | Have I Told You Lately That I Love You? (1958) | a hand sets a record on a player; the record turning | none listed |
| rooms | 46874a7c, 45ace48f, d2156bef, 6a336c56, 575666be, a267fee7, 1f03935f, 491529e4 | eight interiors with people | mixed |

All credited "via movingimagearchive.com", licence "Rights as listed by movingimagearchive.com (largely public domain); not independently verified", with page URL and start/end from `sources/clips.json`. Makers may substitute a clip if frames prove unusable, by amendment, keeping the act.

## Aesthetic target

Mostly paper. One black, one ochre, flat, edges clean as a paper cut. Bodies and objects are photographic cut-outs in their own greys (the television shot keeps its own teal and red-brown). Nothing in the gap, nothing in the middle. Movement has weight: a held disc hangs from the fingers, a dropped one accelerates, strikes, and loses energy in decreasing rocks. Cuts are hard. The last image is the card and nothing else.

## The law of this world (handmade, one rule)

Every circle that is inside another — a disc or a hollow — hangs from its host's centre at distance (R_host − r) and behaves as a damped pendulum about it: it seeks the lowest point, lags when the host moves, overshoots, and loses energy. A thing can only be inside a host hollow with a larger radius; otherwise it lies on the rim as a body on a body. Nothing else is animated by hand in the discs: release, strike, rock, lag, overshoot and refusal all come out of this rule running at 24 ticks/s. The hands are the only authored motion.

## Cells (the swarm of swarms)

Five different operations, not one mechanic with new pictures:

1. **house** (0–9.5 s) — a constrained traversal of rooms shown inside a set, driven by a real thumb; the one address the rule cannot reach is shown as paper. Bolas 20 Toon Boom; S093 Constrained Building Narrator; S061 Potential House Score.
2. **put** (9.5–21 s) — a hinged hand carries, lowers and releases; scripted objects with states, events and permissions; the consequence persists into the rest of the film. Bolas 32 Forward Kinematics; S144 Inhabited Script Objects; S155 Domestic Story Simulator.
3. **refuse** (21–33 s) — one recorded event-world, forked at one tick with one live command changed; then the instrument the film has made is applied to held-out real round things. Bolas 54 Provenance Graph; S226 Live Recorded Rendered; S086 Personal Metamedium.
4. **turn** (33–45 s) — layered scene state with a variant set (gentle, hard); parallax planes on a tracking camera; the inner world's time is its own. Bolas 44 Multiplane Parallax; S179 Composable Scene State; S226 (second role: one execution, two camera edits).
5. **look in** (45–55 s) — a multiplane move through real apertures; every inner picture is a transcluded span with its source address; the apparatus is in the picture; the innermost is capped white. Bolas 5 Yuri Norstein; S117 Transclusion State Graph; S122 Cinema of Its Own Apparatus.

Editor (55–60 s and the whole): backbone Bolas 29/30/31/54 and S183, S215, S273, S274, S198; assembly on hard cuts, continuous sound, end card, ledger, matte audit, silent textless cause test.

The exact assignments, proofs and the bar are in `plan.json`, which governs where this file and it differ.
