#!/usr/bin/env python3
"""page.py - writes index.html from credits.json and proofs.json (numbers are read, not typed). Run after build/records.py."""
import json, os, html
CARD=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda *p: json.load(open(os.path.join(CARD,*p)))
P=J('proofs.json'); C=J('credits.json'); c={x['id']:x for x in P['constraints']}; fm=c['B5']['result']['format']; e=html.escape
def verdict(x): return 'holds' if x['pass'] is True else ('does not hold' if x['pass'] is False else 'not judged')
rows=''.join(f"<tr><td>{x['id']}</td><td>{e(x['constraint'])}</td><td>{e(x['evidence'].split(' (')[0])}</td><td class=\"{'ok' if x['pass'] is True else 'bad'}\">{verdict(x)}</td></tr>" for x in P['constraints'])
cred=''.join(f"<li><span>{e(x['title'])}</span> · {e(x['author'])} · <i>{e(x['license'])}</i><br>{e(x['used_as'])}"+(f" · source film {x['start']}–{x['end']} s" if x['start'] is not None else '')+(f" · <a href=\"{e(x['source_url'])}\">archive page</a>" if x['source_url'].startswith('http') else f" · {e(x['source_url'])}")+"</li>" for x in C)
cells=[('0:00–0:11','two-shots','cutting between','B29 GrabCut; in part: B31 Alpha Matting (no matting solver), S127, S123 (no historical inquiry)','The man walks right with camera and tripod; the boy pushes his mower left; four shots, hard cut, each with only its own sound. Then both discs in one frame, each moving only when its inhabitant moves, until they touch at one point. Its critic did not pass it.'),
 ('0:11–0:25','who-is-in-front','layering over','in part (no contact shadows, no independent paths or critic): B45 Occlusion Compositing, S013, S214, S210','He shoves and the overlap is ochre; the boy shoves and it is green; four faster exchanges; both at once and it is black. In close shots each strains, slips and recovers.'),
 ('0:25–0:38','the-third-opens','holding out','in part (no independent gag critic, no alternate beats, no independent perceptual verdict): B1 Gilliam cut-out, S229, S230','He lets go and steps back: green. The boy pulls back: bare paper, and it stays paper. A tripod, an arm and the mower pushed across are cut at the arc and come back whole, each in a close shot. The cell\'s critic did not pass it.'),
 ('0:38–0:53','passage','passing through','B43 Collage Graph Rewriting; in part (no independent critic, no historical inquiry): B3 Ernst collage, S220, S241','Close on the boy: he lets go of the mower. After 18 frames with nothing drawn, close on the man: a crane leaves the arc on his side; the wordmark drops out. He pushes his camera part-way and takes it back: nothing; he looks at the paper and waits. He folds it, carries it in and lets it go. Close on the boy: a white sheet comes out for him and the sentence drops out.'),
 ('0:53–0:58','end hold','beside the card','editor, each without the independent critic it asks for: B54, S183, S215, S273, S274, S198','One cut from a close shot back to the whole stage: the header is in place. The crane beats its wings and the sheet moves for two seconds; then everything holds in the card\'s arrangement.')]
crow=''.join(f"<tr><td>{a}</td><td><b>{b}</b><br>{d}</td><td>{e(f)}</td><td>{e(g)}</td></tr>" for a,b,d,f,g in cells)
open(os.path.join(CARD,'index.html'),'w').write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#faf2e7">
<link rel="icon" href="../../../favicon.svg" type="image/svg+xml"><title>Card 02 · The Encounter · Two worlds make a third · In Other Worlds</title>
<meta name="description" content="A film for card 02 of the sign system: a man with a camera and a boy with a lawn mower, cut out of two archive films, settle an overlap that ends as bare paper.">
<style>
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%;text-size-adjust:100%}}body{{margin:0;background:#faf2e7;color:#1d1c1a;font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}}
a{{color:inherit;text-underline-offset:.18em}}a:focus-visible,summary:focus-visible{{outline:3px solid #c49133;outline-offset:2px}}h1,h2,h3,p,ul,ol{{margin:0}}img{{max-width:100%;display:block}}
.wrap{{max-width:900px;margin:auto;padding:0 clamp(16px,4vw,40px)}}
.top{{display:flex;flex-wrap:wrap;gap:0 16px;padding:2px clamp(16px,4vw,40px);border-bottom:1.6px solid #1d1c1a;font:700 12px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}}.top a{{display:inline-flex;align-items:center;min-height:44px}}
.kick{{font:700 12px/1.4 ui-monospace,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:#6b655c;margin-top:28px}}
h1{{font:400 clamp(38px,9vw,78px)/.98 Georgia,'Times New Roman',serif;letter-spacing:-.02em;margin:.25em 0 .3em}}h1 i{{color:#1e4a41}}
h2{{font:400 clamp(26px,5.4vw,38px)/1.1 Georgia,serif;margin:56px 0 12px}}
.lede{{font-size:clamp(17px,2.6vw,20px);max-width:38em}}p{{max-width:40em}}p+p{{margin-top:.7em}}
video{{width:100%;max-width:720px;aspect-ratio:1;background:#faf2e7;border:1.6px solid #1d1c1a;display:block;margin:22px 0 8px}}
.status{{border:1.6px solid #1d1c1a;padding:14px 16px;margin:18px 0;max-width:720px;background:#fffaf1}}.status dl{{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 14px}}.status dt{{font:700 12px/1.7 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:#6b655c}}.status dd{{margin:0}}
table{{border-collapse:collapse;width:100%;font-size:14.5px;margin-top:8px}}th,td{{text-align:left;vertical-align:top;padding:8px 10px 8px 0;border-top:1px solid #1d1c1a55}}td.ok{{color:#1e4a41;font-weight:700}}td.bad{{color:#b3261e;font-weight:700}}.scroll{{overflow-x:auto}}
.led{{padding:0;list-style:none;font-size:14.5px}}.led li{{padding:8px 0;border-top:1px solid #1d1c1a33}}.led i{{font-style:normal;color:#6b655c}}.led span{{font-weight:600}}
ul.plain{{padding-left:1.1em;max-width:40em}}ul.plain li{{margin:.35em 0}}code{{font:13.5px ui-monospace,Consolas,monospace;background:#1d1c1a12;padding:1px 4px}}footer{{margin:60px 0 40px;font-size:14px;color:#6b655c}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:720px;margin-top:12px}}.pair img{{border:1.6px solid #1d1c1a;width:100%}}
</style></head><body>
<nav class="top" aria-label="Site"><a href="../../../index.html">In Other Worlds</a><a href="../../index.html">Film</a><a href="#cells">Cells</a><a href="#checks">Checks</a><a href="#credits">Credits</a></nav>
<main class="wrap">
<p class="kick">Card 02 · The Encounter · {fm['duration_s']:.0f} seconds · archive footage cut out and animated in code</p>
<h1>Two worlds make a <i>third</i></h1>
<p class="lede">A man with a camera on a tripod lives in an ochre disc. A boy with a lawn mower lives in a green one. Where the discs overlap they push for it: his colour, the boy's colour, both at once and black. Then each steps back, and the overlap is bare paper. Nothing is ever shown in it. What is let go into it comes out on the other side as something else.</p>
<video controls playsinline preload="metadata" poster="poster.jpg" src="film.mp4"></video>
<p style="font-size:14px;color:#6b655c">{fm['w']} × {fm['h']}, 24 frames a second, H.264 and AAC, {fm['bytes']/1e6:.1f} MB. <a href="film.mp4">Open the file</a>.</p>
<div class="status"><dl>
<dt>Revision</dt><dd>r1, repaired after an independent review of r0 (which did not pass it). r1 itself is not yet reviewed.</dd>
<dt>Verdict</dt><dd><b>Not yet reviewed.</b></dd>
<dt>Known gaps</dt><dd>Two of the four cells did not pass their own critic. The figures jump at the 0:11 cut. The crane is one archive frame; its wing beat and flight are made by hand, and no better bird was found. The mower is hidden wherever it lies under the overlap, and its own contrast on green is low. The four fastest flips of the overlap (0:18.5–0:19.4) were not slowed. Nobody has played the film in real time with sound: picture claims come from frames, sound claims from measured levels.</dd>
<dt>Checks</dt><dd>{sum(1 for x in P['constraints'] if x['pass'] is True)} of {len(P['constraints'])} conditions hold on measurement, {sum(1 for x in P['constraints'] if x['pass'] is False)} do not, {sum(1 for x in P['constraints'] if x['pass'] is None)} need readers (<a href="#checks">below</a>).</dd>
</dl></div>

<h2>The card and the reading</h2>
<p>On the card an ochre disc and a green disc overlap, and the overlap is left as bare paper. The ordinary ways to draw two overlapping colours are to put one on top or to mix the inks; the counterpart card prints the overlap black. Card 02 refuses both. The third world is a place that exists only because two things met, belongs to neither, and is kept empty.</p>
<p>The sentence says the two <em>make</em> it, so the film shows two parties doing something to each other until that place exists. The rule the film keeps from the first frame to the last is that no picture, outline or type is drawn inside the overlap.</p>
<div class="pair"><img src="poster.jpg" alt="Last frame of the film: the two discs with the man, the crane, the boy and the sheet; the overlap is empty paper; the card's three lines of type are in place."><img src="ref/card.png" alt="Card 02 from the plate: an ochre and a green disc overlapping, the overlap left as paper, with the lines 02 THE ENCOUNTER, in other worlds, Two worlds make a third."></div>
<p style="font-size:14px;color:#6b655c">Left: the last frame. Right: the card.</p>

<h2 id="cells">The cells and their SCIONs</h2>
<div class="scroll"><table><tr><th>Time</th><th>Cell</th><th>SCIONs run</th><th>What happens</th></tr>{crow}</table></div>
<p>The full sequence list, the ledger ids and the SCIONs that were not enacted are in <a href="assembly.md">assembly.md</a>. Each cell's own proof is in <code>cells/&lt;name&gt;/proof.md</code>.</p>

<h2>What is foraged and what is handmade</h2>
<ul class="plain">
<li><b>Foraged:</b> the man, the boy, the mower, the sheet and the crane are cut from three archive films; three music sources (A Place to Live in 0:02.5–0:11; Broadway Limited and Mirror of America from 0:07) and the blows (Men, Steel and Earthquakes) come from four more; the three lines of type are cut from the card.</li>
<li><b>Handmade in code:</b> the discs and paper; the hinges of the puppets; the camera that renders the close shots again from the cut-outs; the crane's wing beat and flight; the wing, cloth, step and mower-rattle sounds and the impact at 0:10 (synthesized); the third sound, which is the product of the two beds (plus, before 0:38, the product of the two blow tracks) and is silent if either bed is muted.</li>
<li><b>Not used:</b> generated images, text-to-speech, tints or filters. Segmentation is cv2.grabCut and hand polygons; no SAM model was installed.</li>
</ul>

<h2 id="checks">Checks</h2>
<p>Each condition of the frozen bar, restated with its check in <a href="proofs.json">proofs.json</a>. A condition that holds on measurement is not a claim about how the film reads.</p>
<div class="scroll"><table><tr><th></th><th>Condition</th><th>Evidence</th><th>Result</th></tr>{rows}</table></div>
<p>Records: <a href="records/provenance.json">provenance graph</a>, <a href="records/ledger.json">derivation ledger</a>, <a href="records/chain.json">three chains of reference</a>, <a href="records/experiments.json">experiments</a>, <a href="records/edit_register.json">edit register and cuts</a>, <a href="records/briefs.json">briefs and deliveries</a>.</p>

<h2 id="credits">Credits</h2>
<ul class="led">{cred}</ul>
<p style="margin-top:14px">Archive rights are as listed by movingimagearchive.com and were not independently verified.</p>
<footer>In Other Worlds · film for card 02 of the ten-card sign system (plate V057). <a href="notes.txt">Notes</a> · <a href="credits.json">credits.json</a></footer>
</main></body></html>
""")
print('index.html written')
