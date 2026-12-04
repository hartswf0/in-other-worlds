# Card 03, The Nested World: assembly (checkpoint r0)

film.mp4: 1388 frames, 57.83 s, 960x960, 24 fps, H.264 (crf 19) + AAC, 7.55 MB. Hard cuts only. Built by `build/film.py`; audited by `build/audit.py`; ledger and proofs by `build/ledger.py`.

Evidence labels: measured / structurally verified / perceptually judged / unknown. Nobody played the film in real time or listened to it.

## Sequence

| time | id | cell | on screen (perceptually judged from frames) | ledger ids (ledger.json) | SCIONs enacted there |
|---|---|---|---|---|---|
| 0:00.00-0:02.00 | H1 | house | Source shot, full frame: a woman from behind holds a keypad remote, facing a television. | src:5c34a4f6 | B20 (establish node) |
| 0:02.00-0:04.00 | H2 | house | Hard cut to paper, CLOSE: the set and her two hands with the remote as cut-outs. Presses 1-2: the room in the set changes at each press; set, hands and paper do not. | src:5c34a4f6, d2156bef, 491529e4; layers:house | B20 node network, S093 tour steps 3-4, S061 score |
| 0:04.00-0:06.00 | H3 | house | Editor's closer station (1.4x): presses 3-4. | src:1f03935f, a267fee7; layers:house | B20, S093 steps 5-6 |
| 0:06.00-0:09.50 | H4 | house | Back to CLOSE: presses 5-6 (telephone booth, empty dining table). The next press finds no room: the screen is bare paper for 36 frames; the hand lifts and hovers. | src:575666be, 45ace48f; layers:house | S093 step 9 has no legal move; B20 matte node outputs nothing |
| 0:09.50-0:12.00 | P1 | put | Source shot, full frame: a woman sets a cup on the wheel dish and takes her hand away. | src:163bcd54 | - |
| 0:12.00-0:18.67 | P2 | put | Hard cut to paper, CLOSE: the black disc with its paper hollow. A hand carries the ochre disc in by its rim, lowers it, draws back, returns, opens; the disc drops, strikes the wall left of the bottom, rocks four times. | src:e617813e; layers:put; code:put | B32 rig, S144 runtime (grab, move, release, refusal check), S155 world |
| 0:18.67-0:20.00 | P3 | put | Hard cut to WIDE: the disc at rest; the card figure with nothing else in frame. | code:put; world | S155 world.json written here |
| 0:20.00-0:22.83 | R.A | refuse | Run A, two shots: both discs on the ground; the hand takes the ochre disc, carries it over the black one, lets go; it drops and rocks in the hollow. | src:e617813e; code:refuse; world | S226 replay from world.json, B54 |
| 0:22.83-0:28.00 | R.B | refuse | Hard cut to the identical first frame. Run B, three shots: the hand takes the black disc, sets it on the ochre disc's rim; refused; pressed, lifted and rammed three times; the grip fails, the disc leaves the rim, hits the ground and rolls out left. The ochre disc is left with its middle empty. | src:e617813e; code:refuse | S226 fork at the command tick, S086 instrument, S198 preregistered falsifier |
| 0:28.00-0:32.00 | R.T | refuse | Three trials with real round things: mirror into port ring (fits, drops); record onto ring (refused, slides off); mirror onto teacup (refused, shoved down beside it). | src:983d6d92, 11bb2e14, ce9c888a, 163bcd54; layers:refuse | S086 held-out trials, B54 rebuild |
| 0:32.00-0:34.50 | T.src | turn | Source shot, full frame: a woman cranks a film rewind. | src:77a0080e | - |
| 0:34.50-0:40.75 | T.wide | turn | Hard cut to paper, WIDE: her fist in a paper sleeve cranks a pulley; a chain rolls the black disc along the ground. Gentle crank and brake: the ochre disc lags, rides up the wall, swings back, settles. Hard crank: it goes once round the inside. | src:77a0080e; layers:turn; code:turn | B44 planes, S179 scene.json, S226 retained world at tick 118 |
| 0:40.75-0:43.25 | T.close | turn | Hard cut to CLOSE: the stop; the ochre disc settles at the bottom. | code:turn | S226 same world, other camera |
| 0:43.25-0:44.00 | L.A | look-in | Source shot, full frame: a truck wheel rolls past behind a round port. | src:ce9c888a | - |
| 0:44.00-0:49.00 | L.B | look-in | Hard cut to paper: three port rings nested at the bottom; the camera goes in, the rings leave the frame, a girl's face in a hand mirror comes up from behind the innermost ring and grows. | src:ce9c888a, 983d6d92; layers:look-in | B5 planes and occlusion, S117 spans |
| 0:49.00-0:52.83 | L.C | look-in | Hard cut inside the glass to a wooden box camera's dark lens; a hand comes in with a white cap and puts it on. | src:7102b861 | S122 shot record, S117 |
| 0:52.83-0:54.08 | E1 | end card | Hard cut: the rest figure from world.json where the cap was. Black, paper, ochre, paper; nothing else. | world | S155 (state reused), editor |
| 0:54.08-0:55.08 | E2 | end card | Hard cut: + "03 THE NESTED WORLD" (plate pixels). | plate | editor |
| 0:55.08-0:56.08 | E3 | end card | Hard cut: + "in other worlds" (plate pixels). | plate | editor |
| 0:56.08-0:57.83 | E4 | end card | Hard cut: + "A world within a world." (plate pixels). Hold. Hard out. | plate | editor |

## What the editor changed against the cells' clips

- Assembled from the cells' pre-encode PNG frame stores (house, put, refuse, look-in). Cell turn has no store, so its clip.mp4 is decoded: that segment is second-generation.
- house: a 1.4x punch-in (Lanczos, about stage point 520,420) on presses 3-4, cut in and out. It gives the cell a second and third scale change and breaks the single tableau. It softens an already soft source.
- put: the WIDE rest trimmed from 56 to 32 frames. turn: the last 18 near-still frames cut. look-in: its 10 rest-figure frames replaced by the end card, which starts on the same cut.
- Total 57.83 s, not 60: the cells are cut where they stop moving.
- Sound: one track. Cell mixes cut with the picture and levelled (house 0, put +9, refuse -7, turn -2, look-in -1 dB, then the whole track scaled by 0.56 for peaks). A room-tone bed (All My Babies, 1953, clip 156dc09e, 0.3-9.3 s, forward then backward) runs under everything at about -42 dBFS after scaling and is the only sound under the end card. Hard out.
- Narration risk: three stretches whose voiced-sound proxy was high were replaced by the least voiced stretch of the same clip's own track (house source shot, 0.33 to 0.04; turn source shot after 1.05 s, 0.50 to 0.00, as the turn maker proposed; look-in cap shot, 0.22 to 0.04). Sync is lost in those stretches. The proxy is an autocorrelation measure, not a speech detector: whether any intelligible word remains is unknown. The six one-second room sounds in cell house are kept as the rooms' own sound and may contain speech fragments (voiced proxy up to 0.5).

## Bar, as measured on this assembly (full table in proofs.json)

- **B1** (blocking, perceptually judged): NOT ESTABLISHED: fall and rocking clause met (measured); hand under a third of the frame by area (not met); stranger test not run by anyone (unknown)
- **B2** (blocking, perceptually judged): measured clauses met (first frames identical before encode, two end states, 36 bearing frames, grip failure and roll-off inside one shot); "blind readers describe both outcomes": unknown, no blind reader
- **B3** (blocking, measured): FAIL as written on the mp4 (2 px edge, 6 levels): codec ringing and chroma bleed at flat edges. No object, hand, picture, tint or type is in either zone in any frame audited before encode, except 17 antialiased thumb pixels in one frame. The cap cut lands on the end card (paper); the sixth press shows paper (12 px over 36 frames at the matte edge, 1 per frame).
- **B4** (blocking, structurally verified): pass, with two declared weaknesses: the descent of the hand in cell house is the real lift played backwards, and three sound stretches were replaced by other stretches of the same clips
- **B5** (blocking, perceptually judged): measured part pass (radii within 0.4 px, colours within 2 levels, tangent bottoms within 0.8 px, no other element); "stronger than a still of the card": unknown, for the independent critic
- **B6** (blocking, measured): format pass; silence pass; hard cuts only; FAIL on the distinct-frames clause in the end card only (it is four held images over 5 s, as the task specifies); shot scale changes at least twice in every cell (house only through the editor's punch-in)
- **A1** (advisory, perceptually judged): from frames, non-blind: the ochre disc trails and swings, and under the hard crank goes once round; the round happens at the start of the hard crank in WIDE with the disc small; no blind reader
- **A2** (advisory, perceptually judged): thumb: not met (the act is fingers flat on keys; hands soft at 6.8x); girl's face: legible; capping hand: legible; fist in cell turn: pale and ragged (maker and critic)
- **A3** (advisory, structurally verified): artefacts are under cells/<cell>/ (proof.md, proof_results.json, logs/, world/), not under a folder named proof; failures are listed, not dropped
- **A4** (advisory, measured): size under 50 MB; halo: 101 of 102 layers pass, cells/look-in/layers/ring_R3.png has a 3 px dark edge band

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
| B54 | editor | ledger.json, build/ledger.py | pass (structurally verified here): acyclic True, rebuild end card True, 45/45 sampled frames identical |
| S183 | editor | ledger.json | pass at clip/cell/segment level; layer-level lineage delegated to cell ledgers; nodes without hash: 0 |
| S215 | editor | ledger.json | partial: a loss is written on every edge (123 edges); losses are stated, most are not measured; no alternative chain was built |
| S273 | editor | proofs.json, proof/audit_results.json, build/audit.py | run: table below; blind reader verdicts absent |
| S274 | editor | proofs.json | run: this registry; an entry without an existing artefact is listed as not run |
| S198 | editor | build/prereg.json, proof/cause_strips.json, build/cause_strips.py | run: falsifier preregistered before render and tested (F1 false, F3 false); cause strips read by the editor only, non-blind |

## Cast and backbone SCIONs not enacted, or only in part, and why

- **B30 SAM 2**: not run. No SAM model is installed. All masks are cv2.grabCut with hand-drawn polygons or hulls, thresholds, or analytic circles.
- **B31 Alpha Matting**: not enacted. Nobody ran a matting solver or a decontamination pass; mattes are hard GrabCut masks with a 1 px blur. The editor measured trimap sizes and halo widths (matte_audit.json): an audit, not the operation.
- **B29 GrabCut**: run by the cells; the editor cut no new matte and only audited theirs. Its proof scene (translucent fabric, overlapping fingers) was not made.
- **S215 Chain of Reference**: partly. Every edge of ledger.json carries a stated loss; most losses are described, not measured, and no alternative chain was built.
- **S198**: the falsifier was preregistered and tested; the cause strips were read by the editor, who is not blind. No blind reader.
- **S273**: controls exist for B2, B3, B4; reader verdicts do not exist.
- **B5 Yuri Norstein** (look-in): planes, occlusion and reveal run; diffusion, fog and soft focus not, because the card is flat paper and a blur would be a filter.
- **B44 Multiplane Parallax** (turn): depths and ratios run; fog and focus curves not; the occlusion-order clause is not shown in the film.
- **S179** (turn): composition semantics in local JSON with two consumers; no OpenUSD library; raster agreement fails at 0.5 px.
- **S144, S155, S093, S061, S117, S122, S086, S226**: each run as a small local proof for this film; their historical inquiries and 100x stress tests were not attempted. S086's live personal editing and S226's historical inquiry are not enacted. S226 in cell refuse was failed by the critic verdict the editor received; the maker reports a repair that no critic has checked.
- **B20** (house): node network and matte invariants run; deformers and its three-actor proof scene not.

## Known weaknesses of this assembly

- B3 fails as written on the mp4 (codec ringing at flat edges); B6 fails its distinct-frames clause inside the end-card hold; B1's hand is under a third of the frame.
- Cells refuse and turn reached the editor with failing critic verdicts; the editor re-cut but did not rebuild them.
- Five source shots open five cells in the same way (full-frame source, hard cut to paper): a repeated template.
- The punch-in in house is a digital enlargement of a 320x240 source.
- No blind reader, no independent critic, nobody listening.
