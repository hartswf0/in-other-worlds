# Card 03, The Nested World: assembly (checkpoint r1, repair round 1)

film.mp4: 1289 frames, 53.71 s, 960x960, 24 fps, H.264 (crf 9.0) + AAC, 7.48 MB. Hard cuts only. Built by `build/film.py` (geometry in `build/geom.py`); audited by `build/audit.py`; ledger and proofs by `build/ledger.py`.

Evidence labels: measured / structurally verified / perceptually judged / unknown. Nobody played the film in real time or listened to it. Checkpoint r0 was read from frames by two blind readers, a critic and a rights reviewer; nobody independent has seen r1.

## Sequence

| time | id | cell | on screen (perceptually judged from frames) | ledger ids (ledger.json) | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00.00-0:02.00 | H1 | house | Source shot, full frame: a woman from behind holds a keypad remote, facing a television in her room. | src:5c34a4f6 | B20 (establish node) |
| 0:02.00-0:05.00 | H2 | house | The same shot and the same room. Her hand lifts to the keys and comes down; at each press the picture in the set is replaced (kitchen, then press 1: curtained room, press 2: living room). Wall, chair, telephone, set and woman do not change. | src:5c34a4f6, d2156bef, 491529e4, 1f03935f; matte:house_screen; code:house | B20 xsheet and inset matte, S093 tour steps 3-5, S061 score |
| 0:05.00-0:07.00 | H3 | house | Hard cut to the cell's paper stage, CLOSE: the set and her two hands with the remote as cut-outs. Presses 3 and 4 (front hall, telephone booth). | src:5c34a4f6, a267fee7, 575666be; layers:house | B20 node network, S093 steps 6-7 |
| 0:07.00-0:09.50 | H4 | house | Hard cut back to her room. Press 5: the empty dining table. The sixth press finds no room: the screen of the set is bare paper for 36 frames, inside the unchanged room; the hand lifts and hovers. | src:5c34a4f6, 45ace48f; matte:house_screen | S093 step 9 has no legal move; B20 matte node outputs nothing |
| 0:09.50-0:12.00 | P1 | put | Source shot, full frame: a woman sets a cup on the wheel dish and takes her hand away. | src:163bcd54 | - |
| 0:12.00-0:18.67 | P2 | put | Hard cut to paper, CLOSE: the black disc with its paper hollow. A hand carries the ochre disc in by its rim, lowers it, draws back, returns, opens; the disc drops, strikes the wall left of the bottom, rocks four times. | src:e617813e; layers:put; code:put | B32 rig, S144 runtime (grab, move, release, refusal check), S155 world |
| 0:18.67-0:20.00 | P3 | put | Hard cut to WIDE: the disc at rest; the card figure with nothing else in frame. | code:put; world | S155 world.json written here |
| 0:20.00-0:22.83 | R.A | refuse | Run A, two shots: both discs on the ground; the hand takes the ochre disc, carries it over the black one, lets go; it drops and rocks in the hollow. | src:e617813e; code:refuse; world | S226, B54 |
| 0:22.83-0:23.42 | R.hold | refuse | Hard cut to the identical first frame, held 14 frames: the two discs side by side again, the hand above. | code:refuse | S198 twin start (mean absolute difference 0 before encode) |
| 0:23.42-0:28.58 | R.B | refuse | Run B, three shots: the hand takes the black disc, sets it on the ochre disc's rim; refused; pressed, lifted and rammed three times; the grip fails, the disc leaves the rim, hits the ground and rolls out left. The ochre disc is left with its middle empty. | src:e617813e; code:refuse | S226 fork at the command tick, S086 instrument, S198 preregistered falsifier |
| 0:28.58-0:29.79 | R.T1 | refuse | One held-out trial with real round things: the hand mirror with a face goes into the port ring; it fits, drops and strikes. (The cell's two refused trials, a record on the ring and the mirror on a teacup, are cut: neither object could be named from frames.) | src:983d6d92, ce9c888a, e617813e; layers:refuse | S086 held-out trial (one of three shown), B54 |
| 0:29.79-0:32.29 | T.src | turn | Source shot, full frame: a woman cranks a film rewind. | src:77a0080e | - |
| 0:32.29-0:37.71 | T.wide | turn | Hard cut to paper, WIDE: her fist in a paper sleeve cranks a pulley; a chain rolls the black disc along the ground. Gentle crank and brake: the ochre disc lags, rides up the wall, swings back, settles. The hard crank begins. | src:77a0080e; layers:turn; code:turn; frames:turn_r1 | B44 planes, S179 scene (derived edit list), S226 retained world at tick 118 |
| 0:37.71-0:41.04 | T.close | turn | Hard cut to CLOSE 12 ticks into the hard crank: the ochre disc, about half the frame wide, goes once round the inside after the brake and settles at the bottom. The hand is out of frame here. | code:turn; frames:turn_r1 | S226 same world, other camera |
| 0:41.04-0:41.79 | L.A | look-in | Source shot, full frame: a truck wheel rolls past behind a round port. | src:ce9c888a | - |
| 0:41.79-0:42.33 | L.B1 | look-in | Hard cut to paper: three port rings nested at the bottom, their openings empty, as the camera goes in (13 frames). | src:ce9c888a; layers:look-in | B5 planes |
| 0:42.33-0:44.88 | L.B2 | look-in | Hard cut: a hand mirror alone on bare paper, a face moving in its glass, approached until the glass is most of the frame. (The cell's reveal of the face from behind the innermost ring is cut: r0 readers took it for something filling the empty centre.) | src:983d6d92; layers:look-in | B5 planes, S117 spans |
| 0:44.88-0:48.71 | L.C | look-in | Hard cut inside the glass to a wooden box camera's dark lens; a hand comes in with a white cap and puts it on. | src:7102b861 | S122 shot record, S117 |
| 0:48.71-0:53.71 | E | end | Hard cut: the rest figure from world.json where the cap was. Black, paper, ochre, paper; nothing else, fixed for the whole 5 s. From 20 frames in, the plate's type is laid piece by piece, one cut piece every 2 frames on a hard step: "03 THE NESTED WORLD", "in other worlds", "A world within a world." Hard out. | world; plate | S155 (state reused), editor |

## What repair round 1 changed

- **End card (B6):** the figure is fixed and clean for all 120 frames; the type is no longer three held cards but 46 cut pieces of plate ink laid one every 2 frames from frame 20, so no 3 s window is static.
- **Reserved zones (B3):** cell turn now comes from lossless frames (its own store, and a re-render of ticks 118-215 with the cell's renderer). The 4:2:0 planes are made in film.py: on paper-stage frames, residue already within 6 levels of paper is written as paper, and chroma is taken from a copy in which paper is grown 4 px into its neighbours. Declared cost: a 2-4 px rim of black, ochre and cut-outs beside paper carries paper chroma. x264 gets most of the bits on the frames that hold the zones (zones b=0.12 on full-frame archive shots, 0.2 on other frames without zones). Result in the bar list below.
- **Thumb tip (refuse A1):** the thumb cut-out is trimmed at the edge of the ochre disc's middle: [{'cell': 'refuse', 'cell_frame': 29, 'px': 17}]. The cell's frames are not changed on disk.
- **House:** her room now stays on screen. Segments H2 and H4 are the source shot itself, whole frames chosen by the cell's hand column (745 pressed to 778 lifted, on twos), with only the set's screen replaced by the scored rooms through a hand-fitted matte. The cell's paper close-up is kept for presses 3 and 4. The enlargement of the hands in her room is 4x, not 6.8x. Still no thumb: the act is the hand lifting to and from the keys.
- **Refuse:** a 14-frame hold of the identical start before run B. Trials 2 and 3 cut. Run B is re-rendered in build/film.py from the cell's stored trace with the cell's own executor; the black ring's paper hollow no longer swings frame to frame: its direction is the law's, low-pass filtered (0.1 per tick) from grab to slip, then turned with the roll. Authored steadying, declared; the trace and its hashes are untouched; ticks 0-17 are checked pixel-identical to the cell's frames.
- **Turn:** the cut to CLOSE is moved from tick 150 to tick 130, before the brake, so the once-round is large. NOT repaired: the ragged fist; the hand is out of frame in CLOSE; the two crank strengths are still one continuous shot pair.
- **Look-in:** the face no longer first appears at the bottom of the empty rings: the rings are cut after 13 frames and the mirror enters alone on paper. NOT repaired: the camera body is not shown, so the lens may still read as a knob; cells/look-in/layers/ring_R3.png keeps its 3 px dark edge band.
- **Sound:** each cell stem is levelled so its floor sits near -43 dBFS before the final scale (house -2.9, put -5.6, refuse -3.0, turn -6.5, look-in -8.9 dB); cell put was +9 dB in r0 and stepped at both cuts. Refuse is 4 dB higher than in r0 so the knocks at each ram carry. The room-tone bed (All My Babies, 1953, clip 156dc09e, 0.3-9.3 s, forward then backward) runs under everything and alone under the end card and the 14-frame hold. Hard out. AAC at 72 kb/s.
- Narration risk, unchanged from r0: three stretches whose voiced-sound proxy was high are replaced by the least voiced stretch of the same clip's own track (house source shot; turn source shot after 1.05 s; look-in cap shot). Sync is lost there. The proxy is an autocorrelation measure, not a speech detector: whether an intelligible word remains is unknown. The one-second room sounds in cell house may contain speech fragments.
- Total 53.71 s. Rights wording, press counting, the turn description and the stale sound lines in credits are corrected as the r0 rights review asked.

## Bar, as measured on this assembly (full table in proofs.json)

- **B1** (blocking, perceptually judged): fall and rocking clause met (measured); hand under a third of the frame by area (not met as written); both blind readers of r0 said without help that a hand carried the small ring into the large one, let go, and it dropped, rocked and came to rest at the bottom (perceptually judged by them from frames). The shot is unchanged in r1
- **B2** (blocking, perceptually judged): measured clauses met (first frames identical before encode, two end states, 36 bearing frames, grip failure and roll-off inside one shot). Blind readers of r0 described both outcomes (small into large rests nested; large onto small fails and the large one leaves), and both found the press passage flickery: the black ring's hanging hollow swings frame to frame under the law. NOT REPAIRED in r1 (it needs a damped re-run of the cell's simulation and its whole proof chain). r1 adds a 14-frame hold of the identical start so the reset reads as a second try; no blind reader has seen r1
- **B3** (blocking, measured): FAIL as written on the mp4 (2 px edge, 6 levels): 108 non-paper px remain. The cap cut lands on the end card (paper). The sixth press shows paper in the set inside her room: 0 non-paper px over 36 frames. Outside the audited geometry and declared: trial 1 puts a mirror with a face inside a photographic ring (not the mark), and the mirror face in cell look-in now appears alone on paper, not at the bottom of the empty rings. Decoded with ffmpeg default swscale; another decoder's chroma upsampling may differ by a level or two.
- **B4** (blocking, structurally verified): pass, with two declared weaknesses: the descent of the hand in cell house is the real lift played backwards, and three sound stretches were replaced by other stretches of the same clips
- **B5** (blocking, perceptually judged): measured part pass (radius errors {'black': -0.39, 'hollow': 0.18, 'ochre': -0.11, 'middle': 0.02} px, black off by 1.0 and ochre by 2.0 levels, no other element; the figure is fixed and clean for the whole end card while the plate type is laid piece by piece). The r0 critic judged the film stronger than a held still of the card; r1 has not been judged
- **B6** (blocking, measured): format pass; silence pass; hard cuts only; distinct-frames clause PASS: minimum 27 distinct frames in any 3 s window by hash, 28 on decoded frames; shot scale changes at least twice in every cell (house: full room, paper close-up, full room)
- **A1** (advisory, perceptually judged): from frames, non-blind: the ochre disc trails and swings, and under the hard crank goes once round; r1 cuts to CLOSE at tick 130, 12 ticks into the hard crank, so the once-round happens with the disc about half the frame wide. Both r0 readers said the inner ring is dragged up the wall and slips back, and is flung higher and turns over under the harder crank; no blind reader has seen r1
- **A2** (advisory, perceptually judged): thumb: not met as a thumb (no thumb press is resolvable in the source; r1 shows the real hand lifting to and from the keys in the whole shot at 4x, and the cut-out close-up for two presses); the face in the mirror: legible (r0 critic); capping hand: legible; the lens was read as a knob or peephole by both r0 readers, NOT REPAIRED; fist in cell turn: pale and ragged, NOT REPAIRED
- **A3** (advisory, structurally verified): artefacts are under cells/<cell>/ (proof.md, proof_results.json, logs/, world/), not under a folder named proof; failures are listed, not dropped
- **A4** (advisory, measured): size under 50 MB; halo: 101 of 102 layers pass, cells/look-in/layers/ring_R3.png has a 3 px dark edge band (NOT REPAIRED in r1: it needs the cell re-rendered; the ring is on screen for 13 frames)

## SCION registry (S274)

| SCION | where | artefact | verdict |
|---|---|---|---|
| B20 | house | cells/house/proof_results.json, cells/house/scene.json | pass (maker, measured) |
| S093 | house | cells/house/tour.json | pass (maker) |
| S061 | house | cells/house/score.json | pass (maker), partial |
| B32 | put | cells/put/logs/tests.json, cells/put/layers/hand_rig.json | pass (maker, measured) |
| S144 | put | cells/put/logs/tests.json, cells/put/logs/events.json | pass (maker, measured) |
| S155 | put | cells/put/world.json, cells/put/world.sha256, cells/put/logs/causal_history.json | pass (maker, measured) |
| B54 | refuse | cells/refuse/graph.json, cells/refuse/rebuild_result.json | pass (maker, measured) |
| S226 | refuse | cells/refuse/world/fork_result.json | pass claimed by maker in r1; failed by the critic verdict handed to the editor |
| S086 | refuse | cells/refuse/world/trials_result.json, cells/refuse/world/instrument_hash_twin.json | partial: instrument edited after held-out looks (maker) |
| B44 | turn | cells/turn/proof_results.json | partial: parallax measured pass; occlusion-order clause not shown in the film (critic: fail) |
| S179 | turn | cells/turn/scene.json, cells/turn/world/consumer_pil.json | partial: transforms agree; raster centroids differ up to 4.1 px (fail at 0.5 px) |
| S226 | turn | cells/turn/world/retained_world_tick118.json, cells/turn/world/run_gentle.trace.json, cells/turn/world/run_hard.trace.json | pass (maker, measured; critic protects it) |
| B5 | look-in | cells/look-in/logs/proof_results.json | partial: planes, occlusion and reveal pass; diffusion and fog declared not enacted |
| S117 | look-in | cells/look-in/logs/proof_results.json, cells/look-in/build/span_index.json | pass (maker, measured) |
| S122 | look-in | cells/look-in/shot_record.json | pass with a caveat: the trace test reads lens parameters from the renderer, not the record (critic) |
| B29 | editor | matte_audit.json, build/matte_audit.py | audit only: the editor cut no new matte; 101 of 102 layers pass the halo check |
| B30 | editor | none | NOT RUN: no SAM model is installed |
| B31 | editor | matte_audit.json | NOT ENACTED, audit only: no matting solver or decontamination pass was run by anyone; trimap statistics and halo widths are measured |
| B54 | editor | ledger.json, build/ledger.py | pass (structurally verified here): acyclic True, rebuild end card True, 65/65 sampled frames identical |
| S183 | editor | ledger.json | pass at clip/cell/segment level; layer-level lineage delegated to cell ledgers; nodes without hash: 0 |
| S215 | editor | ledger.json | partial: a loss is written on every edge (132 edges); losses are stated, most are not measured; no alternative chain was built |
| S273 | editor | proofs.json, proof/audit_results.json, build/audit.py | run: table below; blind reader verdicts absent |
| S274 | editor | proofs.json | run: this registry; an entry without an existing artefact is listed as not run |
| S198 | editor | build/prereg.json, proof/cause_strips.json, build/cause_strips.py | run: falsifier preregistered before render and tested (F1 false, F3 false); cause strips read by the editor only, non-blind |

## Cast and backbone SCIONs not enacted, or only in part, and why

- **B30 SAM 2**: not run. No SAM model is installed. All masks are cv2.grabCut with hand-drawn polygons or hulls, thresholds, or analytic circles.
- **B31 Alpha Matting**: not enacted. Nobody ran a matting solver or a decontamination pass; mattes are hard GrabCut masks with a 1 px blur. The editor measured trimap sizes and halo widths (matte_audit.json): an audit, not the operation.
- **B29 GrabCut**: run by the cells. The editor audited their mattes, fitted one new matte by hand (the set screen, a superellipse, not GrabCut) and trimmed one cut-out at a zone edge. Its proof scene (translucent fabric, overlapping fingers) was not made.
- **S215 Chain of Reference**: partly. Every edge of ledger.json carries a stated loss; most losses are described, not measured, and no alternative chain was built.
- **S198**: the falsifier was preregistered and tested; the cause strips were read by the editor, who is not blind. Two blind readers read r0; none has read r1.
- **S273**: controls exist for B2, B3, B4; reader verdicts exist for r0 only.
- **B5 Yuri Norstein** (look-in): planes, occlusion and reveal run; diffusion, fog and soft focus not, because the card is flat paper and a blur would be a filter.
- **B44 Multiplane Parallax** (turn): depths and ratios run; fog and focus curves not; the occlusion-order clause is not shown in the film.
- **S179** (turn): composition semantics in local JSON with two consumers; no OpenUSD library; raster agreement fails at 0.5 px.
- **S144, S155, S093, S061, S117, S122, S086, S226**: each run as a small local proof for this film; their historical inquiries and 100x stress tests were not attempted. S086's live personal editing and S226's historical inquiry are not enacted. S226 in cell refuse was failed by the critic verdict the editor received; the maker reports a repair that no critic has checked.
- **B20** (house): node network and matte invariants run; deformers and its three-actor proof scene not.

## Known weaknesses of this assembly

- B3 still fails as written on the mp4: 108 px. B1's hand is under a third of the frame by area.
- Refusal press: the black ring's hollow is steadied by the editor (law direction low-pass filtered while held and pressed, turning with the roll afterwards; build/film.py refuse_b). This is authored, not the law, and is declared. No reader has seen it.
- The mirror face is unexplained to a stranger, and trial 1 puts it inside a photographic ring; the lens may read as a knob; the fist in cell turn is ragged.
- House: her head nods as the whole frame is substituted back and forth on twos; the set screen matte is fitted by eye; the cut H1 to H2 changes the set's picture without a press.
- Cells refuse and turn reached the editor with failing critic verdicts; the editor re-cut them, re-rendered turn ticks 118-215 and refuse run B, but did not re-run their simulations.
- Four source shots open four cells in the same way (full-frame source, hard cut to paper): a repeated template.
- A 2-4 px rim beside paper is slightly desaturated by the chroma handling; the end card's type arrives in 4 s, which may read as a typewriter effect.
- Nobody has listened to the film. No blind reader or critic has seen r1.
