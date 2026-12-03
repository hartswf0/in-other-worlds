#!/usr/bin/env python3
"""Openings: the door, the porthole, the hexagon cell, the frame, the stair and the line as one family, with the real pieces
that carry each one. Reads language/motif/index.json (tools/segment.py motifs + motifcut), disassembly/cut/icons.json,
research/visual/primitives.txt. Definitions and the grammar table are one reader's proposals."""
import os, json, html
import language as L, visual as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
# key, name, shape spec, one-line definition, what you can do, V023 symbols, primitive tag
FAM = [("line", "Line", "line", "An edge. It says there are two sides and nothing else.", "Stand on one side.", ["v023-01", "v023-13"], "line"),
       ("frame", "Frame", "frame", "A line closed on itself. It holds a view and keeps you out of it.", "Look in.", ["v023-16", "v023-12"], "frame"),
       ("door", "Door", "door", "A frame that reaches the floor. It can be gone through, and it has conditions.", "Go through.", ["v023-17", "v023-19", "v023-07"], "door"),
       ("sphere", "Porthole", "circle", "A frame with no corners. A whole world held at once and seen from outside.", "Hold a world.", ["v023-04", "v023-21", "v023-03"], "circle"),
       ("hexagon", "Cell", "hex", "A frame that tiles. One is a window; many are an eye.", "See many at once.", ["v023-09", "v023-25"], "hex"),
       ("stairs", "Stair", "step", "A door turned on its side. It joins levels, not sides.", "Change scale.", ["v023-18"], "step"),
       ("film", "Strip", "film", "Frames in a row. The opening repeated in time.", "See one after another.", ["v023-13", "v023-14"], "film"),
       ("waves", "Contour", "wave", "A line that does not close and does not stop. It shows a field, not an edge.", "Follow a flow.", ["v023-22", "v023-24", "v023-26"], "wave")]
GRAMMAR = [("Door inside a porthole", "A world you can enter, held inside a world you can only see.", ["v023-21"], "circle|door"), ("Cells inside a sphere", "Many views bent into one object: the compound eye.", ["v023-09"], "hex+repeat"),
           ("Portholes in a grid", "The same view repeated until the repeat is the subject.", ["v023-25"], "circle+repeat"), ("Stair inside a door", "Entry that is also a change of level.", ["v023-07"], "door|step"),
           ("Frame inside a frame", "A view of a view: the tunnel at the centre of the media wheel.", ["v033-portal"], "frame+nest"), ("Two portholes crossing", "Two worlds sharing a region neither owns.", ["v023-10", "v033-overlap"], "circle+double"),
           ("Line through a strip", "A cut that joins what it separates.", ["v023-13"], "film|line"), ("Door with rooms", "Rules laid out as a house.", ["v023-19"], "door+frame")]
CSS = L.CSS + """
.inst{display:grid;gap:18px;border:1.6px solid var(--ink);padding:clamp(12px,3vw,24px)}.inst>*{min-width:0}@media(min-width:860px){.inst{grid-template-columns:minmax(0,1fr) 340px;align-items:center}}
.hole{max-width:520px;width:100%;margin:auto;background:var(--ink);padding:5%}.row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:6px 0}.row>label{font:700 11px ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase;min-width:52px}.row input[type=range]{flex:1;min-width:120px;min-height:44px;accent-color:var(--signal)}.row select{flex:1 1 0;min-width:0;width:100%}
.fam{border-collapse:collapse;font-size:15px;min-width:760px}.fam th,.fam td{border-top:1px solid var(--line);padding:10px 14px 10px 0;text-align:left;vertical-align:middle}.fam svg.iow-lego{width:46px;height:46px}.fam img{height:52px;width:auto;vertical-align:middle;margin-right:6px}.fam td b{font:900 19px system-ui,sans-serif;text-transform:uppercase;letter-spacing:-.02em}.scroll{overflow-x:auto}
.mo{border-top:1.6px solid var(--ink);padding:22px 0;scroll-margin-top:104px}.mo h3{font:900 clamp(22px,4vw,32px)/1 system-ui,sans-serif;letter-spacing:-.03em;margin:0 0 6px}.mo .def{font:italic 19px/1.35 Georgia,serif;max-width:46ch;margin-bottom:10px}
.mo .meta{font:700 12px/1.7 ui-monospace,monospace;letter-spacing:.03em;margin-bottom:12px}.mo .meta span{display:inline-block;margin-right:16px}.mo .sy{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:10px 0}.mo .sy svg.iow-lego{width:64px;height:64px}.mo .sy img{height:74px;width:auto}.mo .sy .mk svg{width:38px;height:38px}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:8px}.gal a{display:grid;grid-template-rows:118px auto;text-decoration:none;border:1px solid var(--line);background:repeating-conic-gradient(rgba(127,127,127,.16) 0 25%,transparent 0 50%) 0 0/14px 14px}
.gal a span{display:grid;place-items:center;padding:6px;min-height:0}.gal img{max-width:100%;max-height:104px;width:auto;height:auto}.gal small{font:700 10.5px ui-monospace,monospace;padding:3px 5px;background:var(--ground);border-top:1px solid var(--line)}
.gr{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px}.gr article{border:1.6px solid var(--ink);padding:12px}.gr .ev{display:flex;gap:12px;align-items:center;min-height:86px}.gr .ev img{height:76px;width:auto;max-width:60%}.gr .ev svg.iow-lego{width:58px;height:58px}.gr h4{margin:8px 0 2px;font:800 15px system-ui,sans-serif;text-transform:uppercase}.gr p{font-size:14.5px;margin:0}.gr code{font-size:11.5px;color:var(--muted)}
img.dkp{background:#07081a;padding:5px;border-radius:5px}
"""


def pic(ic, k, cls=""):
    v = ic.get(k)
    if not v: return ""
    return '<a href="../disassembly/symbols.html#%s"><img class="%s%s" src="../disassembly/cut/%s" width="%d" height="%d" loading="lazy" alt="%s" title="%s"></a>' % (k, "dkp " if v["ground"] == "dark" else "", cls, v["src"], v["w"], v["h"], e(v["name"]), e(v["name"] + (": " + v["gloss"] if v.get("gloss") else "")))


def build():
    ic = json.load(open(os.path.join(ROOT, "disassembly/cut/icons.json")))["icons"] if os.path.exists(os.path.join(ROOT, "disassembly/cut/icons.json")) else {}
    mf = os.path.join(ROOT, "language/motif/index.json"); MO = {m["key"]: m for m in json.load(open(mf))["motifs"]} if os.path.exists(mf) else {}
    tags = {}
    for l in open(os.path.join(ROOT, "research/visual/primitives.txt")):
        p = l.strip().split("|")
        if len(p) >= 2 and not l.startswith("#"): tags[p[0]] = set(p[1].split(","))
    cat = json.load(open(os.path.join(ROOT, "field-atlas/catalogue.json"))); cat = cat["records"] if isinstance(cat, dict) else cat
    rows = "".join('<tr><td><span data-shape="%s"></span></td><td><b><a href="#mo-%s">%s</a></b></td><td>%s</td><td><i>%s</i></td><td>%s</td></tr>' % (sp, k, n, e(d), e(do), "".join(pic(ic, s) for s in sy)) for k, n, sp, d, do, sy, tg in FAM)
    secs = []
    for k, n, sp, d, do, sy, tg in FAM:
        m = MO.get(k, {"pieces": [], "labelled": 0}); imgs = sorted(v for v, t in tags.items() if v[0] == "V" and tg in t); marks = sorted(v for v, t in tags.items() if v[0] == "m" and tg in t)
        gal = "".join('<a href="../field-atlas/index.html#%s"><span><img src="%s" width="%d" height="%d" loading="lazy" alt="%s piece cut from %s"></span><small>%s · %.2f</small></a>' % (p["img"], p["src"], p["w"], p["h"], n.lower(), p["img"], p["img"], p["p"]) for p in m["pieces"])
        secs.append('''<article class="mo" id="mo-%s"><h3>%s</h3><p class="def">%s <b>%s</b></p><p class="meta"><span>hand-tagged images: %d</span><span>segments CLIP labels this way: %d</span><span>cut out below: %d from %d images</span><span>marks built on it: %d</span></p>
<div class="sy"><span data-shape="%s"></span>%s<span class="mk">%s</span></div>%s</article>''' % (k, n, e(d), e(do), len(imgs), m.get("labelled", 0), len(m["pieces"]), len({p["img"] for p in m["pieces"]}), len(marks), sp, "".join(pic(ic, s) for s in sy),
            "".join('<a href="table.html#d-%s" data-mark="%s" aria-label="mark %s"></a>' % (x, x, x) for x in marks[:8]), '<div class="gal">%s</div>' % gal if gal else "<p><i>No piece passed the threshold for this motif. The model that cuts pieces rarely returns a bare line or a flow as an object.</i></p>"))
    gram = "".join('<article><div class="ev">%s<span data-shape="%s"></span></div><h4>%s</h4><p>%s</p><code>%s</code></article>' % ("".join(pic(ic, s) for s in sy), sp, e(t), e(d), sp) for t, d, sy, sp in GRAMMAR)
    opts = "".join('<option value="%s"%s>%s · %s</option>' % (r["id"], " selected" if r["id"] == "V096" else "", r["id"], e(r["title"])) for r in cat)
    nseg = sum(len(m["pieces"]) for m in MO.values())
    body = '''<header class="wrap"><h1>Openings</h1><p class="say">The doors, the portholes, the fly's eye and the unfinished hexagonal world are one family. Each is a way a boundary lets a world through.</p><p class="lede">This page puts the family in order, gives each member one definition, shows it as code, and then shows the real thing: pieces cut by a segmentation model from all 100 images and sorted by an image-text model, so the claim that "there are a lot of doors" can be looked at. %d pieces below.</p></header>
<section><div class="wrap"><h2>One shape, opened</h2><p>Line, frame, door and porthole are not four drawings. In code they are one shape, <code>inset(… round …)</code>, under three numbers: how far it is open, how round it is, and whether it has an arch. Move them and one becomes another. The cell is the same idea made to tile; many cells make the eye.</p>
<div class="inst"><div class="hole"><div id="hole"></div></div><div><div class="row" id="kinds" role="group" aria-label="Opening"></div><div class="row"><label for="o-open">Open</label><input type="range" id="o-open" min="2" max="100" value="56"></div><div class="row"><label for="o-round">Round</label><input type="range" id="o-round" min="0" max="100" value="0"></div><div class="row"><label for="o-arch">Arch</label><input type="range" id="o-arch" min="0" max="100" value="100"></div>
<div class="row"><select id="o-img" aria-label="Image seen through the opening">%s</select></div><p id="o-say" aria-live="polite" style="font:italic 18px/1.35 Georgia,serif;min-height:4.2em;margin-top:8px"></p><p style="font-size:14px">“Many” fills the cells with this image and its nearest neighbours by CLIP. Use it in a page with <code>IOW.opening('door', src)</code> and <code>IOW.eye([src…])</code> from <a href="openings.js">openings.js</a>, or in the <a href="../disassembly/compose.html">compose bench</a>.</p></div></div></div></section>
<section><div class="wrap"><h2>The family</h2><p>Eight members, each with the shape it is built from, one definition, the one thing it lets you do, and where sheet V023 already names it.</p><div class="scroll"><table class="fam"><thead><tr><th>Shape</th><th>Name</th><th>Definition</th><th>Lets you</th><th>Named on V023</th></tr></thead><tbody>%s</tbody></table></div></div></section>
<section><div class="wrap"><h2>Found in the images</h2><p>Every image was cut into segments by SAM 2.1. Each segment was shown to CLIP beside a list of %d plain word groups, and kept for a motif only where CLIP gave that group at least 45%% of its confidence. At most three pieces per image. The number under each piece is that share. The pieces link to their source image.</p>%s</div></section>
<section><div class="wrap"><h2>How they combine</h2><p>The stronger images do not use one opening. They put one inside another. Eight combinations, each with a symbol from the sheets that already draws it and the shape code that builds it.</p><div class="gr">%s</div></div></section>
<section><div class="wrap"><h2>What this amounts to</h2><p>The project's subject is passage between worlds, and its pictures keep drawing the place where passage happens. Sorted this way the family gives a small working grammar: an <b>edge</b> (line), a <b>view</b> (frame, porthole), a <b>way through</b> (door, stair), a <b>multiplication</b> (cell, strip), and a <b>field</b> (contour). A diagram, a page or a film scene can be asked which of the five it is using, and the answer picks its shape.</p></div></section>
<section><div class="wrap"><h2>Limits</h2><ul><li>The definitions, the five-part grammar and the combinations are one reader's proposals, written after looking. They have not been tested on anyone.</li><li>The segmenter returns objects. It rarely returns a bare line, an arrow or a flow, so those motifs are thin here even though they are everywhere in the diagrams.</li><li>CLIP's word for a piece is a guess from its look. Some pieces below are wrong: an arch read as a door, a round logo read as a sphere. They are left in, with their scores, so the error rate can be seen.</li><li>Counts depend on the threshold (45%%) and the cap (three per image). They are not a census.</li><li>Hand tags and model labels count different things: images against segments.</li></ul></div></section>'''
    body %= (nseg, opts, rows, 42, "".join(secs), gram)
    say = {k: d for k, n, sp, d, do, sy, tg in FAM}
    js = '''const NBR=%s;IOW.picBase='../disassembly/cut/';const H=document.getElementById('hole'),K=document.getElementById('kinds'),I=document.getElementById('o-img'),S=document.getElementById('o-say');let kind='door';
const SAY={line:%s,slit:"A line opened a little: a view too narrow to be a frame yet.",frame:%s,door:%s,porthole:%s,hex:%s,many:"Many cells at once. Each holds a different image, and none is merged with its neighbour."};const media=v=>'../field-atlas/media/'+v+'.webp';
function draw(){const g=id=>document.getElementById(id).value/100;if(kind==='many')H.innerHTML=IOW.eye([I.value].concat((NBR[I.value]||[]).map(n=>n[0])).map(media),2);else if(kind==='hex')H.innerHTML=IOW.opening('hex',media(I.value));else H.innerHTML=IOW.opening({open:g('o-open'),round:g('o-round'),arch:g('o-arch')},media(I.value));S.textContent=SAY[kind]||'Somewhere between: '+(g('o-round')>.5?'nearer a porthole':g('o-arch')>.5?'nearer a door':g('o-open')<.3?'nearer a line':'nearer a frame')+'.';K.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===kind))}
['line','slit','door','frame','porthole','hex','many'].forEach(k=>{const b=document.createElement('button');b.className='b';b.dataset.k=k;b.textContent=k;b.onclick=()=>{kind=k;const o=IOW.openingKinds[k];if(o){document.getElementById('o-open').value=o.open*100;document.getElementById('o-round').value=o.round*100;document.getElementById('o-arch').value=o.arch*100}draw()};K.appendChild(b)});
['o-open','o-round','o-arch'].forEach(id=>document.getElementById(id).oninput=()=>{kind='custom';draw()});I.onchange=draw;draw();''' % (json.dumps(json.load(open(os.path.join(ROOT, "research/visual/neighbours.json")))["nearest"], separators=(",", ":")), json.dumps(say["line"]), json.dumps(say["frame"]), json.dumps(say["door"]), json.dumps(say["sphere"]), json.dumps(say["hexagon"]))
    nav = "".join('<a href="%s" data-k="%s"%s>%s</a>' % (f, f, ' aria-current="page"' if f == "openings.html" else "", n) for f, n in L.PAGES)
    doc = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#181815">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><title>Openings: door, porthole, cell, frame · In Other Worlds</title><meta name="description" content="The doors, portholes, hexagon cells and frames across the 100 images as one family: definitions, code, and real pieces cut by a segmentation model."><link rel="stylesheet" href="../design/worlds.css"><style>%s</style></head><body data-world="paper">
<nav class="top" aria-label="Mark language"><a href="../index.html">&larr; IOW</a>%s<a href="../design/index.html">Design</a><select id="world" aria-label="World">%s</select></nav>
%s<script src="marks.js"></script><script src="lego.js"></script><script src="openings.js"></script><script>%s%s</script></body></html>
''' % (CSS, nav, "".join('<option value="%s">%s</option>' % (w[0], w[1]) for w in V.WORLDS), body, L.HYD, js)
    open(os.path.join(ROOT, "language/openings.html"), "w").write(doc); print("openings: %d motif pieces, %d family members" % (nseg, len(FAM)))


if __name__ == "__main__":
    build()
