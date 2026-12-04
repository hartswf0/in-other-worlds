#!/usr/bin/env python3
"""Card 03: writes assembly.md and index.html from build/edl.json, credits.json, proofs.json. No claim that anything was played or listened to."""
import os, json, html
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = lambda *p: os.path.join(CARD, *p)
edl = json.load(open(C('build', 'edl.json'))); cred = json.load(open(C('credits.json'))); pr = json.load(open(C('proofs.json'))); S = {s['id']: s for s in edl['segments']}
tc = lambda t: '%d:%05.2f' % (int(t // 60), t % 60)
R0 = S['R']['t'][0]; T0 = S['T']['t'][0]; L0 = S['L']['t'][0]; f = lambda n: n / 24.0
rows = [
 (S['H1']['t'], 'H1', 'house', 'Source shot, full frame: a woman from behind holds a keypad remote, facing a television.', 'src:5c34a4f6', 'B20 (establish node)'),
 (S['H2']['t'], 'H2', 'house', 'Hard cut to paper, CLOSE: the set and her two hands with the remote as cut-outs. Presses 1-2: the room in the set changes at each press; set, hands and paper do not.', 'src:5c34a4f6, d2156bef, 491529e4; layers:house', 'B20 node network, S093 tour steps 3-4, S061 score'),
 (S['H3']['t'], 'H3', 'house', 'Editor\'s closer station (1.4x): presses 3-4.', 'src:1f03935f, a267fee7; layers:house', 'B20, S093 steps 5-6'),
 (S['H4']['t'], 'H4', 'house', 'Back to CLOSE: presses 5-6 (telephone booth, empty dining table). The next press finds no room: the screen is bare paper for 36 frames; the hand lifts and hovers.', 'src:575666be, 45ace48f; layers:house', 'S093 step 9 has no legal move; B20 matte node outputs nothing'),
 (S['P1']['t'], 'P1', 'put', 'Source shot, full frame: a woman sets a cup on the wheel dish and takes her hand away.', 'src:163bcd54', '-'),
 (S['P2']['t'], 'P2', 'put', 'Hard cut to paper, CLOSE: the black disc with its paper hollow. A hand carries the ochre disc in by its rim, lowers it, draws back, returns, opens; the disc drops, strikes the wall left of the bottom, rocks four times.', 'src:e617813e; layers:put; code:put', 'B32 rig, S144 runtime (grab, move, release, refusal check), S155 world'),
 (S['P3']['t'], 'P3', 'put', 'Hard cut to WIDE: the disc at rest; the card figure with nothing else in frame.', 'code:put; world', 'S155 world.json written here'),
 ([R0, R0 + f(68)], 'R.A', 'refuse', 'Run A, two shots: both discs on the ground; the hand takes the ochre disc, carries it over the black one, lets go; it drops and rocks in the hollow.', 'src:e617813e; code:refuse; world', 'S226 replay from world.json, B54'),
 ([R0 + f(68), R0 + f(192)], 'R.B', 'refuse', 'Hard cut to the identical first frame. Run B, three shots: the hand takes the black disc, sets it on the ochre disc\'s rim; refused; pressed, lifted and rammed three times; the grip fails, the disc leaves the rim, hits the ground and rolls out left. The ochre disc is left with its middle empty.', 'src:e617813e; code:refuse', 'S226 fork at the command tick, S086 instrument, S198 preregistered falsifier'),
 ([R0 + f(192), S['R']['t'][1]], 'R.T', 'refuse', 'Three trials with real round things: mirror into port ring (fits, drops); record onto ring (refused, slides off); mirror onto teacup (refused, shoved down beside it).', 'src:983d6d92, 11bb2e14, ce9c888a, 163bcd54; layers:refuse', 'S086 held-out trials, B54 rebuild'),
 ([T0, T0 + 2.5], 'T.src', 'turn', 'Source shot, full frame: a woman cranks a film rewind.', 'src:77a0080e', '-'),
 ([T0 + 2.5, T0 + 2.5 + f(150)], 'T.wide', 'turn', 'Hard cut to paper, WIDE: her fist in a paper sleeve cranks a pulley; a chain rolls the black disc along the ground. Gentle crank and brake: the ochre disc lags, rides up the wall, swings back, settles. Hard crank: it goes once round the inside.', 'src:77a0080e; layers:turn; code:turn', 'B44 planes, S179 scene.json, S226 retained world at tick 118'),
 ([T0 + 2.5 + f(150), S['T']['t'][1]], 'T.close', 'turn', 'Hard cut to CLOSE: the stop; the ochre disc settles at the bottom.', 'code:turn', 'S226 same world, other camera'),
 ([L0, L0 + f(18)], 'L.A', 'look-in', 'Source shot, full frame: a truck wheel rolls past behind a round port.', 'src:ce9c888a', '-'),
 ([L0 + f(18), L0 + f(138)], 'L.B', 'look-in', 'Hard cut to paper: three port rings nested at the bottom; the camera goes in, the rings leave the frame, a girl\'s face in a hand mirror comes up from behind the innermost ring and grows.', 'src:ce9c888a, 983d6d92; layers:look-in', 'B5 planes and occlusion, S117 spans'),
 ([L0 + f(138), S['L']['t'][1]], 'L.C', 'look-in', 'Hard cut inside the glass to a wooden box camera\'s dark lens; a hand comes in with a white cap and puts it on.', 'src:7102b861', 'S122 shot record, S117'),
 (S['E1']['t'], 'E1', 'end card', 'Hard cut: the rest figure from world.json where the cap was. Black, paper, ochre, paper; nothing else.', 'world', 'S155 (state reused), editor'),
 (S['E2']['t'], 'E2', 'end card', 'Hard cut: + "03 THE NESTED WORLD" (plate pixels).', 'plate', 'editor'),
 (S['E3']['t'], 'E3', 'end card', 'Hard cut: + "in other worlds" (plate pixels).', 'plate', 'editor'),
 (S['E4']['t'], 'E4', 'end card', 'Hard cut: + "A world within a world." (plate pixels). Hold. Hard out.', 'plate', 'editor'),
]
B = pr['constraint_proof_table']; reg = pr['scion_registry']
md = ['# Card 03, The Nested World: assembly (checkpoint r0)', '',
      'film.mp4: %d frames, %.2f s, 960x960, 24 fps, H.264 (crf %s) + AAC, %.2f MB. Hard cuts only. Built by `build/film.py`; audited by `build/audit.py`; ledger and proofs by `build/ledger.py`.' % (edl['frames'], edl['duration_s'], edl['encode']['crf'], edl['encode']['bytes'] / 1e6), '',
      'Evidence labels: measured / structurally verified / perceptually judged / unknown. Nobody played the film in real time or listened to it.', '',
      '## Sequence', '', '| time | id | cell | on screen (perceptually judged from frames) | ledger ids (ledger.json) | SCIONs enacted there |', '|---|---|---|---|---|---|']
md += ['| %s-%s | %s | %s | %s | %s | %s |' % (tc(t[0]), tc(t[1]), i, c, d, l, s) for t, i, c, d, l, s in rows]
md += ['', '## What the editor changed against the cells\' clips', '',
       '- Assembled from the cells\' pre-encode PNG frame stores (house, put, refuse, look-in). Cell turn has no store, so its clip.mp4 is decoded: that segment is second-generation.',
       '- house: a 1.4x punch-in (Lanczos, about stage point 520,420) on presses 3-4, cut in and out. It gives the cell a second and third scale change and breaks the single tableau. It softens an already soft source.',
       '- put: the WIDE rest trimmed from 56 to 32 frames. turn: the last 18 near-still frames cut. look-in: its 10 rest-figure frames replaced by the end card, which starts on the same cut.',
       '- Total 57.83 s, not 60: the cells are cut where they stop moving.',
       '- Sound: one track. Cell mixes cut with the picture and levelled (house 0, put +9, refuse -7, turn -2, look-in -1 dB, then the whole track scaled by %.2f for peaks). A room-tone bed (All My Babies, 1953, clip 156dc09e, 0.3-9.3 s, forward then backward) runs under everything at about -42 dBFS after scaling and is the only sound under the end card. Hard out.' % (0.89 / pr['sound']['peak_before_scale']),
       '- Narration risk: three stretches whose voiced-sound proxy was high were replaced by the least voiced stretch of the same clip\'s own track (house source shot, 0.33 to 0.04; turn source shot after 1.05 s, 0.50 to 0.00, as the turn maker proposed; look-in cap shot, 0.22 to 0.04). Sync is lost in those stretches. The proxy is an autocorrelation measure, not a speech detector: whether any intelligible word remains is unknown. The six one-second room sounds in cell house are kept as the rooms\' own sound and may contain speech fragments (voiced proxy up to 0.5).', '',
       '## Bar, as measured on this assembly (full table in proofs.json)', '']
md += ['- **%s** (%s, %s): %s' % (b['id'], b['kind'], b['label'], b['verdict']) for b in B]
md += ['', '## SCION registry (S274)', '', '| SCION | where | artefact | verdict |', '|---|---|---|---|']
md += ['| %s | %s | %s | %s |' % (r['scion'], r['where'], ', '.join(a['file'] for a in r['artefacts']) or 'none', r['verdict']) for r in reg]
md += ['', '## Cast and backbone SCIONs not enacted, or only in part, and why', '',
       '- **B30 SAM 2**: not run. No SAM model is installed. All masks are cv2.grabCut with hand-drawn polygons or hulls, thresholds, or analytic circles.',
       '- **B31 Alpha Matting**: not enacted. Nobody ran a matting solver or a decontamination pass; mattes are hard GrabCut masks with a 1 px blur. The editor measured trimap sizes and halo widths (matte_audit.json): an audit, not the operation.',
       '- **B29 GrabCut**: run by the cells; the editor cut no new matte and only audited theirs. Its proof scene (translucent fabric, overlapping fingers) was not made.',
       '- **S215 Chain of Reference**: partly. Every edge of ledger.json carries a stated loss; most losses are described, not measured, and no alternative chain was built.',
       '- **S198**: the falsifier was preregistered and tested; the cause strips were read by the editor, who is not blind. No blind reader.',
       '- **S273**: controls exist for B2, B3, B4; reader verdicts do not exist.',
       '- **B5 Yuri Norstein** (look-in): planes, occlusion and reveal run; diffusion, fog and soft focus not, because the card is flat paper and a blur would be a filter.',
       '- **B44 Multiplane Parallax** (turn): depths and ratios run; fog and focus curves not; the occlusion-order clause is not shown in the film.',
       '- **S179** (turn): composition semantics in local JSON with two consumers; no OpenUSD library; raster agreement fails at 0.5 px.',
       '- **S144, S155, S093, S061, S117, S122, S086, S226**: each run as a small local proof for this film; their historical inquiries and 100x stress tests were not attempted. S086\'s live personal editing and S226\'s historical inquiry are not enacted. S226 in cell refuse was failed by the critic verdict the editor received; the maker reports a repair that no critic has checked.',
       '- **B20** (house): node network and matte invariants run; deformers and its three-actor proof scene not.', '',
       '## Known weaknesses of this assembly', '',
       '- B3 fails as written on the mp4 (codec ringing at flat edges); B6 fails its distinct-frames clause inside the end-card hold; B1\'s hand is under a third of the frame.',
       '- Cells refuse and turn reached the editor with failing critic verdicts; the editor re-cut but did not rebuild them.',
       '- Five source shots open five cells in the same way (full-frame source, hard cut to paper): a repeated template.',
       '- The punch-in in house is a digital enlargement of a 320x240 source.',
       '- No blind reader, no independent critic, nobody listening.']
open(C('assembly.md'), 'w').write('\n'.join(md) + '\n')

e = html.escape
cells = [('house', '0:00', 'B20 node network · S093 knight-move tour · S061 seeded score', 'A hand on a remote changes the room inside a television six times; her own room never changes. The seventh press finds no room and the screen is bare paper.'),
         ('put', tc(S['P1']['t'][0]), 'B32 forward-kinematic hand · S144 script objects · S155 retained world', 'A hand lowers the ochre disc into the black disc\'s hollow, hesitates, lets go. It drops, strikes, rocks and rests at the bottom, touching at one place.'),
         ('refuse', tc(R0), 'B54 provenance graph · S226 live / recorded / rendered · S086 instrument', 'The same hand, from the identical frame, offers the big disc to the small hollow. It will not go in; pressed and rammed, it rolls away. A mirror, a record and a cup behave the same way.'),
         ('turn', tc(T0), 'B44 planes · S179 composed scene · S226 retained world', 'A fist cranks the outer disc along the ground. The inner one lags, swings and settles; cranked hard, it goes once round.'),
         ('look-in', tc(L0), 'B5 planes and occlusion · S117 source-linked spans · S122 shot record', 'In through three rings to a face in a mirror, to a camera\'s lens. A hand caps the lens white.'),
         ('end card', tc(S['E1']['t'][0]), 'editor: B54 · S183 · S215 · S273 · S274 · S198; B29 and B31 audited only; B30 not run', 'The figure at rest where the cap was, then the card\'s three lines of type, cut from the plate.')]
h = ['<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#faf2e7">',
     '<link rel="icon" href="../../../favicon.svg" type="image/svg+xml"><title>03 The Nested World · a card film · In Other Worlds</title>',
     '<meta name="description" content="A 58-second film for card 03, The Nested World: a world within a world. Archive footage cut out and animated in code; discs moved by a pendulum law.">',
     '<style>*{box-sizing:border-box}body{margin:0;background:#faf2e7;color:#1d1c1a;font:16.5px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}a{color:inherit;text-underline-offset:.18em}a:focus-visible{outline:3px solid #c49133;outline-offset:2px}h1,h2,h3,p,ul{margin:0}img{max-width:100%;display:block}',
     '.wrap{max-width:900px;margin:auto;padding:0 clamp(16px,4vw,40px)}.top{display:flex;flex-wrap:wrap;gap:0 16px;padding:2px clamp(16px,4vw,40px);border-bottom:1.6px solid #1d1c1a;font:700 12px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}.top a{display:inline-flex;align-items:center;min-height:44px}',
     '.kick{font:700 12px/1.4 ui-monospace,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#6b655c;margin-top:28px}h1{font:400 clamp(38px,9vw,78px)/.98 Georgia,"Times New Roman",serif;letter-spacing:-.02em;margin:.25em 0 .3em}',
     'h2{font:400 clamp(26px,5.4vw,38px)/1.1 Georgia,serif;margin:56px 0 12px}.lede{font-size:clamp(17px,2.6vw,20px);max-width:38em}p{max-width:40em}p+p{margin-top:.7em}',
     'video{width:100%;max-width:720px;aspect-ratio:1;background:#faf2e7;border:1.6px solid #1d1c1a;display:block;margin:22px 0 8px}.status{border:1.6px solid #1d1c1a;padding:14px 16px;margin:18px 0;max-width:720px;background:#fffaf1}.status dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 14px}.status dt{font:700 12px/1.7 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:#6b655c}.status dd{margin:0}',
     'table{border-collapse:collapse;width:100%;font-size:14.5px;margin-top:8px}th,td{text-align:left;vertical-align:top;padding:8px 10px 8px 0;border-top:1px solid #1d1c1a55}.scroll{overflow-x:auto}ul.plain{padding-left:1.1em;max-width:40em}ul.plain li{margin:.35em 0}.led{padding:0;list-style:none;font-size:14.5px}.led li{padding:8px 0;border-top:1px solid #1d1c1a33}.side{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-start}.side img{border:1.6px solid #1d1c1a;width:min(46%,340px)}code{font:13.5px ui-monospace,Consolas,monospace;background:#1d1c1a12;padding:1px 4px}footer{margin:60px 0 40px;font-size:14px;color:#6b655c}</style></head><body>',
     '<nav class="top" aria-label="Site"><a href="../../../index.html">In Other Worlds</a><a href="../../index.html">Film</a><a href="#cells">Cells</a><a href="#credits">Credits</a><a href="#review">Review</a></nav><main class="wrap">',
     '<p class="kick">Card 03 of ten · %.0f seconds · archive footage cut out and animated in code</p><h1>The Nested World</h1>' % edl['duration_s'],
     '<p class="lede">“A world within a world.” A hand puts a small ring inside a big one and lets go. It drops to the lowest point, rocks, and lies there touching at one place, with a gap all round it and its own middle empty. Offered the other way round, it will not go in.</p>',
     '<video controls playsinline preload="metadata" poster="poster.jpg" src="film.mp4"></video><p style="font-size:14px;color:#6b655c">960 × 960, 24 frames a second, mono sound, %.1f MB. <a href="film.mp4">Open the file</a>.</p>' % (edl['encode']['bytes'] / 1e6),
     '<div class="status"><dl><dt>Checkpoint</dt><dd>r0, first assembly</dd><dt>Verdict</dt><dd><b>Not yet reviewed.</b> No independent critic or blind reader has seen this assembly. Two of its five cells (refuse, turn) reached the edit with failing critic verdicts.</dd>',
     '<dt>Measured</dt><dd>Format holds. The two reserved paper zones hold nothing but paper in the frames before encoding, apart from 17 edge pixels of a thumb in one frame; on the encoded file the check fails as written, through compression ringing at the disc edges. The end card is four held images, so the “24 distinct frames in any 3 s” check fails there.</dd>',
     '<dt>Not known</dt><dd>How it plays. Nobody in the swarm could play the film in real time or listen to it. Picture statements come from frames; sound statements are level measurements.</dd></dl></div>',
     '<h2>The reading, in short</h2><p>The card is not two concentric circles. It is four circles that all touch at one point at the bottom: a black disc, a disc of bare paper cut out of it, an ochre disc lying in that paper, and a disc of bare paper cut out of the ochre. The inner world is not centred. It has settled, where a ring comes to rest if you let it go inside a bigger ring.</p>',
     '<p>So the film has three things to show that the sentence does not say: “within” has a direction and cannot be reversed; the inner world rests on the outer one at one point and keeps its distance everywhere else; and the innermost place is left empty. The paper gap and the paper middle are never filled with anything.</p>',
     '<h2 id="cells">The cells and their SCIONs</h2><div class="scroll"><table><tr><th>From</th><th>Cell</th><th>What happens</th><th>SCION instructions run there</th></tr>']
h += ['<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (t, e(n), e(d), e(s)) for n, t, s, d in cells]
h += ['</table></div><p style="margin-top:12px">Not run: SAM 2 (no model installed; masks are GrabCut, thresholds and drawn circles) and any alpha-matting solver. Each SCION above was run as a small local proof with its own test; which passed, which failed and which were only partly enacted is listed in <a href="assembly.md">assembly.md</a> and <a href="proofs.json">proofs.json</a>. The derivation of every element from archive file to final frame is in <a href="ledger.json">ledger.json</a>.</p>',
      '<h2>Beside the card</h2><div class="side"><img src="ref/card.png" alt="Card 03 as printed on the plate: four circles touching at the bottom, black, paper, ochre, paper, with three lines of type"><img src="poster.jpg" alt="A frame of the film: the ochre disc rocking inside the black disc\'s hollow just after the hand has let go"></div>',
      '<p style="margin-top:10px">Left, the card. Right, a frame from the film a moment after the hand lets go. The film ends on the card’s own figure and its three lines of type, taken from the plate as pixels.</p>',
      '<h2 id="credits">Credits</h2><p>Foraged footage and sound, all found via movingimagearchive.com. Licence for every item: %s.</p><ul class="led">' % e(cred['foraged'][0]['license'])]
h += ['<li><b>%s</b> · <a href="%s">source page</a> · clip %.1f–%.1f s<br>%s</li>' % (e(c['title']), e(c['source_url']), c['start'], c['end'], e(c['used_as'])) for c in cred['foraged']]
h += ['</ul><p style="margin-top:12px"><b>Handmade in code:</b> %s.</p><p><b>From the plate:</b> %s.</p><p>No generated imagery and no text-to-speech.</p>' % (e('; '.join(cred['handmade'])), e('; '.join(cred['from_the_plate']))),
      '<h2 id="review">Review</h2><p><b>Not yet reviewed.</b> The numbers the editor measured on this file, with their controls, are in <a href="proofs.json">proofs.json</a>; they test the file, not how it looks or sounds.</p>',
      '<footer>Card 03 of the In Other Worlds sign system. Built by a swarm of makers and critics working to a frozen bar (<a href="plan.md">plan.md</a>, <a href="reading.md">reading.md</a>); deviations are in <a href="amendments.md">amendments.md</a>.</footer></main></body></html>']
open(C('index.html'), 'w').write('\n'.join(h) + '\n'); print('ok')
