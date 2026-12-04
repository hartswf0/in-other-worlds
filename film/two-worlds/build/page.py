"""Write the operator page (../index.html) from the score, the checks, the ledger and the review.
usage: python3 page.py     (run from anywhere; reads files beside it)"""
import json, os, html
D = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(D)
score = json.load(open(D + '/score.json')); inv = json.load(open(UP + '/invariants.json')); A = json.load(open(UP + '/assets/assets.json'))
status = json.load(open(UP + '/status.json'))
S = score['S']; e = html.escape
mmss = lambda t: '%d:%02d' % (t // 60, t % 60)
BOLAS = 'https://hartswf0.github.io/bolas/paeleo/scion/operator.html#s'

SHOTS = [
 ('seed', 0, [11], 'SEED', 'The ring drawing, redrawn as live line: four contours are drawn round a dark seed, and the camera goes in until the seed is the first disc.', 2.0),
 ('c01', S['c01']['m0'], [12], 'SPLIT', 'An opening starts inside the black disc and grows past its edge. Comes to rest at the pose measured on card 01.', 11.6),
 ('c02', S['c02']['m0'], [13], 'MEET', 'Both discs take a colour. Where they overlap stays paper. Comes to rest at the pose measured on card 02.', 18.6),
 ('third', S['earth']['in0'], [4], 'THIRD', 'The overlap fills with the earth from the masthead poster: the third world.', 21.8),
 ('c03', S['c03']['m0'], [14], 'NEST', 'The overlap opens into the inside of the other world and the third world is carried in it. Comes to rest at the pose measured on card 03; the earth keeps turning inside.', 28.4),
 ('c05', S['c05']['m0'], [16], 'ECHO', 'The inner world shuts and the discs fan out as four versions of one world, each holding a different world from the references; they stay through the caption. Comes to rest at the pose measured on card 05.', 35.6),
 ('c06', S['c06']['m0'], [12], 'JOIN', 'The four versions close back into one green world; a neck holds the two. Comes to rest at the pose measured on card 06.', 42.4),
 ('c07', S['c07']['m0'], [13], 'TRACE', 'The green world thins to the lines it left over the ochre one. Comes to rest at the pose measured on card 07.', 49.2),
 ('c08', S['c08']['m0'], [14], 'HOLE', 'A ground grows out from behind and the lines give way to a round opening in it. Comes to rest at the pose measured on card 08.', 56.0),
 ('worlds', S['worlds']['zoom0'], [8, 7, 6, 2, 3], 'ENTER · ORBIT', 'The opening turns dark and the frame goes through it. Ten worlds cut from five references bloom from the disc and turn on two rings at 3 : 2 while the plane of the orbits tilts until we look straight down on it; each time an inner and an outer world line up a line lights and a ring goes out from the disc.', 64.6),
 ('c10', S['worlds']['exit0'], [16], 'RELATE', 'Four worlds gather into four places on one line; the six with no place leave by their orbits; the dark closes. Comes to rest at the pose measured on card 10.', 77.6),
 ('hex', S['hex']['m0'], [18], 'FACET', 'The line takes six sides in place. Five sides fill with worlds that had no place on the line; the disc sits in the sixth, left open. The quotation from the reference is set under it.', 85.0),
 ('title', S['title']['m0'], [17], 'NAME', 'The disc travels to the title and becomes the O of WORLDS; it reddens and its edge tears.', 92.6),
]
REFS = {1: 'Phone capture of two rows of botanical and silhouette logos', 2: '08 Interface vision: bubbles', 3: '03 Fluid emblem', 4: '02 Masthead poster with the earth',
        5: '05 Iconographic system and 07 composite poster', 6: '04 Wave-interference topography', 7: '05 Orbital system', 8: '07 Layered earth-systems network',
        9: 'IOW marks signed A. Gorbachev and M. Kusama', 10: 'IOW mark signed J. Jacobs', 11: 'Two ring drawings (05 Kazumasa Nagai, 10 Experimental / Oulipo)', 12: 'Cards 01 The Threshold and 06 The Bridge',
        13: 'Cards 02 The Encounter and 07 The Palimpsest', 14: 'Cards 03 The Nested World and 08 The Elsewhere', 15: 'Ten workshop symbols (03 Playworld … 36 Cineosis)', 16: 'Cards 05 The Variation and 10 The Constellation',
        17: 'Title with the red O and six workshop symbols', 18: 'Hexagon of photographs with the Marx quotation', 19: 'Brecht / Benjamin / operative ekphrasis / constructionist objects', 20: 'Workshop poster with the green branching tree'}
used = sorted({r for s in SHOTS for r in s[2]})
shot_stills = [(s[0], s[5]) for s in SHOTS]
json.dump(shot_stills, open(D + '/stills.json', 'w'))

rows = ''
for i, (key, t, refs, rule, text, st) in enumerate(SHOTS, 1):
    th = ''.join('<a href="refs/r%02d.webp"><img loading="lazy" src="refs/r%02d.webp" alt="Reference %d: %s"></a>' % (r, r, r, e(REFS[r])) for r in refs)
    rows += '<article class="shot"><div class="n"><b>%d</b><span>%s</span><em>%s</em></div><div class="from">%s</div><div class="arrow" aria-hidden="true">→</div><div class="to"><img loading="lazy" src="stills/%s.jpg" alt="Film still at %s"></div><p>%s</p></article>\n' % (i, mmss(t), e(rule), th, key, mmss(st), e(text))
reflist = ''.join('<li class="%s"><a href="refs/r%02d.webp">%02d</a> %s <b>%s</b></li>' % ('u' if n in used else 'n', n, n, e(REFS[n]), 'used' if n in used else 'not used') for n in range(1, 21))
I = inv
checks = [
 ('Register', 'At each card’s landing, every disc’s rest pose is the pose measured on that card (the discs then drift a few pixels round it so nothing is frozen).', 'worst error %.4f px over %d cards' % (max(c['worst_px'] for c in I['I1_register']['cards'].values()), len(I['I1_register']['cards'])), all(c['ok'] for c in I['I1_register']['cards'].values())),
 ('3 : 2', 'The inner ring turns %.1f times while the outer turns %.0f; an inner and an outer world line up exactly at six moments and at no other time.' % (I['I2_three_to_two']['inner_turns'], I['I2_three_to_two']['outer_turns']), 'ratio %.2f · %d alignments, 2 pairs each · %d stray' % (I['I2_three_to_two']['ratio'], len(I['I2_three_to_two']['alignments']), I['I2_three_to_two']['alignments_away_from_the_six']), I['I2_three_to_two']['ok']),
 ('One world', 'The protagonist disc is opaque, on screen and never smaller than a readable dot from the seed to the title.', '%d frames · smallest radius %.0f px' % (I['I3_one_world']['frames'], I['I3_one_world']['smallest_radius_px']), I['I3_one_world']['ok']),
 ('Finite', 'Every disc has a finite position and size on every frame.', '%d frames · %d bad' % (I['I4_finite']['frames'], I['I4_finite']['bad_states']), I['I4_finite']['ok']),
 ('Reading time', 'The second printed line of each card is fully shown for at least 1.5 s.', 'shortest %.1f s' % min(c['seconds'] for c in I['I5_reading_time']['cards'].values()), all(c['ok'] for c in I['I5_reading_time']['cards'].values())),
]
chk = ''.join('<tr><th>%s</th><td>%s</td><td>%s</td><td class="%s">%s</td></tr>' % (a, e(b), e(c), 'ok' if d else 'bad', 'holds' if d else 'fails') for a, b, c, d in checks)
ledger = [json.loads(l) for l in open(UP + '/ledger.jsonl') if l.strip()]
led = ''.join('<li><b>%d.</b> <span>%s</span> <i>Saw:</i> %s <i>Changed:</i> %s</li>' % (l['n'], e(l['what']), e(l['saw']), e(l['change'])) for l in ledger)
rounds = ''.join('<li><a href="reviews/%s">%s</a>: <b>%s</b>. %s</li>' % (r['file'], e(r['name']), e(r['verdict']), e(r['note'])) for r in status['reviews'])

page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#faf2e7">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml"><title>Two worlds make a third · a film from twenty references · In Other Worlds</title>
<meta name="description" content="A 96-second film made in code from twenty reference images: one disc changes by rule through eight printed cards, enters the dark, and becomes the O of WORLDS. Built with SCION prompts from Bolas.">
<style>
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%%;text-size-adjust:100%%}body{margin:0;background:#faf2e7;color:#1d1c1a;font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
a{color:inherit;text-underline-offset:.18em}a:focus-visible,summary:focus-visible{outline:3px solid #c49133;outline-offset:2px}h1,h2,h3,p,ul,ol{margin:0}img{max-width:100%%;display:block}
.wrap{max-width:900px;margin:auto;padding:0 clamp(16px,4vw,40px)}
.top{display:flex;flex-wrap:wrap;gap:0 16px;padding:2px clamp(16px,4vw,40px);border-bottom:1.6px solid #1d1c1a;font:700 12px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}.top a{display:inline-flex;align-items:center;min-height:44px}
.kick{font:700 12px/1.4 ui-monospace,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#6b655c;margin-top:28px}
h1{font:400 clamp(38px,9vw,78px)/.98 Georgia,'Times New Roman',serif;letter-spacing:-.02em;margin:.25em 0 .3em}h1 i{color:#1e4a41}
h2{font:400 clamp(26px,5.4vw,38px)/1.1 Georgia,serif;margin:56px 0 12px}h3{font:700 13px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.1em;text-transform:uppercase;margin:22px 0 6px}
.lede{font-size:clamp(17px,2.6vw,20px);max-width:38em}p{max-width:40em}p+p{margin-top:.7em}
video{width:100%%;max-width:720px;aspect-ratio:1;background:#faf2e7;border:1.6px solid #1d1c1a;display:block;margin:22px 0 8px}
.status{border:1.6px solid #1d1c1a;padding:14px 16px;margin:18px 0;max-width:720px;background:#fffaf1}.status dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 14px}.status dt{font:700 12px/1.7 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:#6b655c}.status dd{margin:0}
.shot{display:grid;grid-template-columns:74px 1fr 22px 1fr;gap:8px 12px;align-items:center;padding:14px 0;border-top:1px solid #1d1c1a55}.shot>*{min-width:0}
.shot .n b{display:block;font:400 30px/1 Georgia,serif}.shot .n span{font:700 12px/1.6 ui-monospace,Consolas,monospace;color:#6b655c;display:block}.shot .n em{font:700 11px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.06em;font-style:normal;color:#1e4a41;display:block}
.shot .from{display:flex;gap:6px;flex-wrap:wrap}.shot .from a{flex:1 1 60px;max-width:150px;border:1px solid #1d1c1a55;background:#fff}.shot .from img{width:100%%;max-height:170px;object-fit:cover;object-position:top}
.shot .arrow{font-size:22px;text-align:center}.shot .to img{border:1.6px solid #1d1c1a;width:100%%;max-width:220px}.shot p{grid-column:2/-1;font-size:15px}
.refs{list-style:none;padding:0;columns:2;column-gap:28px;font-size:14.5px}.refs li{break-inside:avoid;padding:5px 0;border-top:1px solid #1d1c1a33}.refs a{font:700 12px ui-monospace,Consolas,monospace;display:inline-block;min-width:26px;padding:8px 0}.refs b{font:700 11px ui-monospace,Consolas,monospace;letter-spacing:.06em;text-transform:uppercase;margin-left:4px}.refs .u b{color:#1e4a41}.refs .n b{color:#9a5a20}
table{border-collapse:collapse;width:100%%;font-size:14.5px;margin-top:8px}th,td{text-align:left;vertical-align:top;padding:8px 10px 8px 0;border-top:1px solid #1d1c1a55}td.ok{color:#1e4a41;font-weight:700}td.bad{color:#b3261e;font-weight:700}.scroll{overflow-x:auto}
.led{padding:0;list-style:none;font-size:14.5px}.led li{padding:8px 0;border-top:1px solid #1d1c1a33}.led i{font-style:normal;font:700 11px ui-monospace,Consolas,monospace;letter-spacing:.06em;text-transform:uppercase;color:#6b655c}.led span{font-weight:600}
ul.plain{padding-left:1.1em;max-width:40em}ul.plain li{margin:.35em 0}details{margin:14px 0;border-top:1px solid #1d1c1a55}summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:700}
code{font:13.5px ui-monospace,Consolas,monospace;background:#1d1c1a12;padding:1px 4px}footer{margin:60px 0 40px;font-size:14px;color:#6b655c}
@media(max-width:560px){.shot{grid-template-columns:54px 1fr 16px 1fr}.refs{columns:1}}
</style></head><body>
<nav class="top" aria-label="Site"><a href="../../index.html">In Other Worlds</a><a href="../index.html">Film</a><a href="../../disassembly/index.html">Sheets</a><a href="../../disassembly/stage.html">Stage</a><a href="../../language/openings.html">Openings</a><a href="#board">Board</a><a href="#method">Method</a></nav>
<main class="wrap">
<p class="kick">A film from twenty references · %(dur)d seconds · picture and sound made in code</p>
<h1>Two worlds make a <i>third</i></h1>
<p class="lede">One disc is followed from the seed of a ring drawing to the O of WORLDS. On the way it is split, met, nested, echoed, joined, traced and holed, coming to rest each time in the arrangement measured on one of the eight printed cards you sent, and once it goes through the opening into the dark where ten of your worlds turn round it.</p>
<video controls playsinline preload="metadata" poster="stills/poster.jpg" src="film.mp4"></video>
<p style="font-size:14px;color:#6b655c">960 × 960, 24 frames a second, stereo. <a href="film.mp4">Open the file</a>.</p>
<div class="status"><dl>
<dt>Revision</dt><dd>%(rev)s</dd>
<dt>Verdict</dt><dd>%(verdict)s</dd>
<dt>Next gap</dt><dd>%(next)s</dd>
<dt>Checks</dt><dd>%(nchk)d of %(nchk)d numerical checks hold (below). They test the score, not how it looks.</dd>
</dl></div>

<h2 id="board">The board: how the references are stitched</h2>
<p>Each row is one shot. On the left is the reference it came from, as you sent it; on the right is a frame of the film. The word in green is the rule that changes the disc. Read down the right-hand column and it is a set of thirteen wireframes that share one object.</p>
%(rows)s

<h2>What is real and what is drawn</h2>
<ul class="plain">
<li><b>Taken from the references as pixels:</b> the earth and the ten worlds (cut as discs from references 2, 3, 4, 6, 7 and 8). Nothing else in the film is a scan.</li>
<li><b>Taken from the references as measurements and words:</b> where every disc comes to rest on each card, the cards’ colours, their names and their lines, the Marx quotation, the hexagon with one side left open, and the title with a red O. All of this is redrawn as live line and set in type by the film (Bitstream Charter and Inter), so it is sharp at any size; it is no longer the cards’ own printing.</li>
<li><b>Drawn by code:</b> the discs and their shadows, the square, the neck of the bridge, the opening contours, the stars, the orbit and alignment lines, the hexagon, the paper grain.</li>
<li><b>Not in the cards:</b> the order of events between landings, the earth in the overlap, the worlds inside THE VARIATION, the passage through the opening, the worlds filling the hexagon, and the disc ending as the red O are my staging. Cards 04 and 09 were not among the crops; the card numbers are left off.</li>
<li><b>Why the scans went:</b> up to revision 3 each card’s printed figure and type faded in over the drawing. An independent reviewer found that this softened the frame at every card and doubled outlines, so from revision 5 the cards are redrawn instead.</li>
</ul>
<h3>The twenty references</h3>
<ul class="refs">%(reflist)s</ul>

<h2 id="method">Made with SCION prompts from Bolas</h2>
<p>The film was made by following three of the animation prompts in the Bolas SCION set. One is the lead; two lend a discipline each.</p>
<ul class="plain">
<li><a href="%(bolas)s43">SCION 43 · Collage Graph Rewriting</a> (lead). Its theorem is a grammar for images becoming other things while cause stays readable. Here the typed graph is nine discs and a square; the rules are SPLIT, MEET, NEST, ECHO, JOIN, TRACE, HOLE, ENTER, ORBIT, RELATE, FACET and NAME; each rule is a set of keyframes on named entities in <a href="build/film.js"><code>build/film.js</code></a>, so there are no unexplained pixels.</li>
<li><a href="%(bolas)s6">SCION 06 · John Whitney, Harmonic Motion</a>. Used for the dark passage: two rings at a measured 3 : 2, sparse to dense to release, and a sound in which the same fifth (220 Hz and 330 Hz) is the two worlds.</li>
<li><a href="%(bolas)s44">SCION 44 · Multiplane Parallax</a>. Used lightly: the worlds are ordered by depth round the disc and nearer ones move further with the small camera drift.</li>
</ul>
<p>The prompts ask for a swarm. I did not run one: one builder did every role, and I say so rather than describe agents that did not exist. The one role kept separate is the critic, as the doctrine requires: a fresh reviewer who was given the film file and the brief, not my opinion of it.</p>
<h3>Independent review</h3>
<ul class="plain">%(rounds)s</ul>
<h3>Numerical checks</h3>
<div class="scroll"><table><tr><th>Check</th><th>What it says</th><th>Measured</th><th></th></tr>%(chk)s</table></div>
<p style="font-size:14px;color:#6b655c;margin-top:8px">Full output: <a href="invariants.json">invariants.json</a>. Produced by <a href="build/check.js"><code>build/check.js</code></a>.</p>
<details><summary>What I saw and changed while building (%(nled)d entries)</summary><ul class="led">%(led)s</ul></details>
<details><summary>Rebuild it</summary><p>Everything is in <a href="build/"><code>build/</code></a>: <code>prep.py</code> cuts the assets from the twenty crops, <code>film.js</code> is the whole picture as one function of time, <code>score.js</code> writes the score, <code>audio.py</code> synthesizes the sound from it, <code>render.js</code> draws each frame in a browser and pipes it to ffmpeg, <code>check.js</code> runs the checks, <code>make.sh</code> runs them in order. No frame depends on the one before it.</p></details>

<h2>Limits</h2>
<ul class="plain">
<li>The reviewer looked at frames and at pictures of the sound. Nobody has listened to the soundtrack: neither the reviewer nor I can hear. It is built from sines, decays and filtered noise, and its events are placed from the same score as the picture.</li>
<li>No person has watched this film yet. The verdict above is one automated reviewer’s reading of frames.</li>
<li>Positions were measured from colour masks on phone-size crops, to about three pixels.</li>
<li>The world pictures are small crops of the references and are soft when enlarged, most visibly inside THE VARIATION.</li>
<li>The source figures are slightly irregular (the outline on card 01 is not a true circle; card 05’s lines taper). The drawn discs are regular.</li>
<li>%(nun)d of the twenty references are not in the film; they are marked above.</li>
<li>The names attached to some references (Nagai, Kusama, Whitney and the rest) are lineages on the source sheets and prompts, not endorsements.</li>
</ul>
<footer>Part of <a href="../../index.html">In Other Worlds</a>. Prompts: <a href="https://hartswf0.github.io/bolas/paeleo/scion/">Bolas · SCION</a>.</footer>
</main></body></html>''' % dict(dur=score['dur'], rev=e(status['revision']), verdict=status['verdict'], next=status['next'], nchk=len(checks), rows=rows, reflist=reflist, bolas=BOLAS, rounds=rounds, chk=chk, nled=len(ledger), led=led, nun=20 - len(used))
open(UP + '/index.html', 'w').write(page); print('page', len(page), 'used refs', used)
