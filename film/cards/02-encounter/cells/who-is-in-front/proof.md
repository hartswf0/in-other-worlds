# Proof — cell 2, who-is-in-front (0:11–0:25, 336 frames)

Maker, 2026-12-04. Numbers are in `proof.json` (written by `build/verify.py`); this file says what was done, the test, the result and what was not done. Labels: measured / structurally verified / perceptually judged (from frames) / unknown. Nobody here played the clip in real time with sound.

## B45 Occlusion Compositing — Who Is In Front?
**Done.** `build/render.py` keeps seven RGBA layers per frame (paper, ochre crescent, green crescent, man, mower, boy, overlap) and an explicit order per frame in `trace.json` (`order`). The naive stack needs ochre-disc-over-green-disc in some frames and the reverse in others, and both at once in BLACK: a cycle. It is resolved as the SCION prescribes, by splitting the overlap off as its own sublayer with a holdout mask against both discs and all three figure layers. Overlap events are the frames where the fill changes.
**Tests and results.**
- Overlap fill equals the trace state and is one flat value in the lens interior in 336/336 frames (measured, pre-encode).
- The fill changes on frames 24, 108, 180, 188, 194, 198, 202; each has a logged SHOVE on the same frame; 0 changes without one (structurally verified).
- Naive two-disc graph has a cycle: true. Split layer graph has a cycle: false (structurally verified, topological sort).
- Alpha valid (finite, within 0–1) in every layer of every frame (measured).
- Figure or photographic pixels inside O∩G: 0 in 336 frames (measured on layer masks). The holdout was doing work in 252 frames: it removed 73,011 mower pixels and 466 man pixels in total.
- Encoded clip: lens interior deviates from its fill by at most 11/255 (measured on decoded frames).
- Figure heights: man 328–368 px, boy 320–364 px. Mean luminance: man 41.5 on ochre 150.1; boy 151.0 on green 60.3 (measured).
**Failed or not done.** The mower fails the 60/255 contrast rule on its own (70.4 against 60.3) and in some frames is entirely held out (height 0): after the discs register, its body lies where the overlap is and only the handle shows. Contact shadows are not enacted (flat card). No independent spatial critic inside the cell. "No pop at crossings" is not claimed: the order flips are meant to pop.

## S013 Colloquy of Responsive Objects
**Done.** `build/sim.py` is a two-object control graph (M: man/ochre, B: boy/green). Typed per-frame records: object id, events, phase, push flag, fatigue, latency countdown, disc position, figure front, pose, offset; shared coupling weight, tempo and overlap state. Rules: a shove sets the shover's push flag and clears the other's unless both land on one frame; every hit restarts the other's latency (24 frames while a disc is still advancing, then a shared tempo 12 × 0.7ⁿ, floor 4); each flip adds 0.25 to the coupling, and at 1.0 the holder strikes on the frame it predicts, which gives the same-frame shove. The renderer and the sound read only the trace.
**Tests and results.**
- Response timing (measured from the trace): boy's first shove 24 frames after the man's last; man's 12 frames after the boy's last; then 8, 6, 4, 4 (the last is the same-frame shove at 202).
- Cross-object effect: each shove moves the other figure's front by 12.4–19.5 px on the impact frame and 16.1–23.3 px after 5 frames during the advances; in the fast exchanges 12.2–15.5 px on impact.
- Intervention (boy's fatigue rate 0, nothing else changed): traces differ from frame 203; overlap states differ from frame 409, where the baseline reaches PAPER. Replay over 672 frames: PAPER frames 0; final state BLACK. Over 4,800 frames: PAPER frames 0 (structurally verified). Strips: `sources/who-is-in-front/replay_strip.jpg`, `baseline_ext_strip.jpg`.
**Failed or not done.** The replay does leave BLACK: the man tires, rests (GREEN) and returns. It never reaches PAPER. Its final state depends on where the horizon falls; 672 frames (two cell lengths) ends in BLACK, 600 would end in GREEN. The timings are parameters set to meet the plan, not findings. One simulator, no second model, no physical objects or spectator. Frames 336 onward of the baseline exist only as a trace and a strip; cell 3 stages them its own way.

## S214 Multiple Object Coordinator
**Done.** `coordination.json`: one object hypothesis (the overlap), three enactments by three practices, with frame ranges, the seven coordination edges (who displaced whom, by which act) and the authority statement.
**Tests and results.**
- E_man (ochre over green): frames 24–107, 180–187, 194–197. E_boy (green over ochre): 108–179, 188–193, 198–201. E_printer (the counterpart card's overprint): 202–335.
- Three distinct overlap values measured pre-encode: (196,146,51), (30,75,64), (32,29,23); in the encoded clip (196,145,51), (29,74,64), (32,28,22).
- The counterpart card's black re-sampled from `ref/card-b.png`: (30,27,22), within 2/255 of the contract value (measured).
- None has authority: each of the first two is ended by the other's act six times in all; the third holds only while both keep pushing (structurally verified from the trace).
**Failed or not done.** The realisations are not independent (one builder, one renderer). It is a film analogue, not ethnography. The open question, which version has authority, is not answered in this cell.

## S210 Double Description Engine
**Done.** For every third frame with an overlap (104 frames), the same trace row is rendered twice without figures: D_O (ochre disc over green) and D_G (green over ochre). The set of pixels where they differ by more than half the ochre/green difference is compared with the geometric overlap.
**Tests and results.**
- IoU of the difference set with O∩G: minimum 0.9855 (frame 24, a 410 px sliver); minimum 0.9962 for overlaps above 2,000 px (measured). Bar: 0.98.
- Intervention control: with the green disc moved 20 px at frame 240 the difference set follows it (IoU 0.9986 with the new overlap, 0.8448 with the old one).
- In neither: at frame 240 D_O gives (196,146,51), D_G gives (30,75,64), and the film shows (32,29,23).
- Picture: `sources/who-is-in-front/double_description.png`.
**Failed or not done.** A first run measured 0.83–0.98 on thin overlaps. The cause was a half-pixel offset between the antialiased discs and the geometric mask; it was fixed in the renderer and the test rerun. Both descriptions come from one renderer; there is no independent film or perceptual path.

## Backbone
- B29: `build/cut.py`, cv2.grabCut seeded by a luminance key (man) and a temporal-median background difference (boy, mower). 25 + 36 + 36 mattes, each checked on contact sheets (`sources/who-is-in-front/cut_man.jpg`, `cut_boy.jpg`); seed/result comparisons in `sources/who-is-in-front/fail/`.
- B30: not enacted. No SAM model is installed.
- B31: partial. Alpha is a key ramp in a one-pixel boundary band; no matting solver.
- Sound (measured, `sources/who-is-in-front/sound_report.json`): mix −18.3 dBFS RMS; quietest half second −21.0 dBFS; covered bed −31 dBFS against −20 dBFS for the bed in front; both about −20 dBFS in BLACK.
