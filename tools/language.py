#!/usr/bin/env python3
"""The mark language: four standalone pages built from the traced marks, the shape tags, the blind readings and the Lego library.
language/index.html (levels, sign or style, findings), shapes.html (thirteen shapes and every place each appears),
marks.html (79 marks, animated, with what blind readers made of each), build.html (assemble shapes, operators and marks)."""
import html, json
from pathlib import Path
import visual as V
ROOT = Path(__file__).resolve().parent.parent
e = html.escape
SHAPES = ["line", "frame", "circle", "door", "hex", "grid", "arrow", "dot", "step", "letter", "split", "wave", "film", "dash"]
MEAN = {"line": "A sentence or a rule laid down.", "frame": "The edge of a world: a room, a screen, a page.", "circle": "A world seen whole, or the lens it is seen through.",
        "door": "Passage from saying to doing.", "hex": "One world among many, joined edge to edge.", "grid": "A field of positions: a rule-space.", "arrow": "Direction, return, translation.",
        "dot": "The one who is in it: inhabitant, token, point.", "step": "Something you can stand on.", "letter": "The word itself.", "split": "Two versions of one thing.",
        "wave": "Flow, weather, time passing.", "film": "What has been recorded.", "dash": "Not a shape but a way of drawing one: dashed means not yet, absent or proposed."}
EVID = {"line": "V015 prints it: new worlds are born between the lines. Family 03 is built on it: turning a line is a way of making a world.",
        "frame": "V007 names four of them: room, stage, screen, rule-space. In the marks a frame is almost always the thing that gets broken, doubled or left empty.",
        "circle": "V025 puts a circle over a sentence and the rain becomes a leaking roof. V031 sets two circles side by side as a world and its reversal. V029 hangs a globe off an index. V030 cuts one open.",
        "door": "The most repeated picture in the set: the line that opens (V015), the door through film (V032), the lit doorway (V028), the door diagram (V054), the choice card (V071), three film stills of one door (V096, V097, V100).",
        "hex": "V027 leaves one cell open and says a world where many worlds fit. V036 gives the reason. The compound-eye spheres of V037, V039 and V040 are the same idea drawn as a lens of many cells.",
        "grid": "V014 bends one into a board. Family 05 uses it for play: a missing piece changes the whole field.",
        "arrow": "Every bench diagram runs on arrows, and the two that matter are returns (V002).", "dot": "In the marks the dot is nearly always the coloured part: the thing that moves, sits, or is missing.",
        "step": "V006 ends on one: someone can now cross the flooded road. Mark 76 says an image of a step becomes something to stand on.",
        "letter": "The L that turns words into worlds (V061, V005, V007).", "split": "Every comparison in the set: two buttons (V066 to V074), two renderings (V087 to V092), two histories (V082).",
        "wave": "Rain, sea and signal. Mostly atmosphere; it carries the weather the examples depend on.", "film": "The perforated strip marks anything already recorded, as against anything still playable.",
        "dash": "Mark 62 (the Not-Yet), mark 57 (As If), mark 79 (Translation Loss), the open hexagon, the return arrows of the bench diagrams."}
OPS = [("accent", "Colour the part that changes."), ("dash", "Draw it dashed: not yet, absent, proposed."), ("open", "Leave a gap: an invitation."), ("cut", "Take a bite out: another view."),
       ("double", "Set a second beside the first: a version."), ("turn", "Turn it round: a reversal."), ("nest", "Put a second inside the first: a world within."), ("repeat", "Make seven: a field of them.")]
RECIPES = [("line|door", "A room between two lines", "V015"), ("circle+cut", "A sphere with a crescent opening", "V030"), ("circle+double+turn", "A world and its reversal", "V031"),
           ("circle|line", "It rains. The roof leaks.", "V025"), ("hex+repeat+open", "An unfinished hexagonal world", "V027"), ("film|door", "A doorway cut through film", "V032"),
           ("circle+open", "The open world", "V057"), ("circle+nest", "The nested world", "V057"), ("frame+nest+dash", "The Not-Yet", "V021"), ("letter|circle", "Tlön takes shape as an index", "V029")]
STYLE = [
 ("Sign", "Which shape it is", "Changing a door to a circle changes what is said.", "Kept: thirteen shapes."),
 ("Sign", "The coloured part", "On the Volume 02 sheets the colour sits on the part that changes.", "Kept: one accent layer per mark."),
 ("Sign", "Which colour", "Hue says which of the six families the operation belongs to.", "Kept: six family colours, constant across worlds."),
 ("Sign", "Dashed or solid", "Dashed is used for what is absent, proposed or lost.", "Kept: an operator."),
 ("Sign", "Open or closed", "A gap is an invitation (V027, the open world).", "Kept: an operator."),
 ("Sign", "One, two or many", "Two is a version or a reversal; many is a field.", "Kept: double, repeat."),
 ("Sign", "Inside or beside", "Inside is a world within; beside is a version.", "Kept: nest, double."),
 ("Sign", "Direction of an arrow", "Forward is a step; back is a revision.", "Kept in the diagrams."),
 ("Style", "Grain, halftone, stipple", "Present on the posters, absent from the mark sheets. Nothing depends on it.", "Dropped. Belongs to a world."),
 ("Style", "Photographs inside shapes", "Clouds in a doorway, planets in a circle. They set mood; the shape does the work.", "Dropped."),
 ("Style", "Glow and gradient", "The night boards (V033, V034, V037).", "Dropped. Belongs to the night world."),
 ("Style", "Typeface", "Heavy sans, italic serif, mono. Consistent, but no mark changes meaning with it.", "Held as tokens."),
 ("Style", "Green and ochre, all red, blue", "Colourways of the identity boards (V057, V042, V053).", "Dropped as colour; the shapes are kept."),
 ("Undecided", "Line weight", "Thick marks read small and hairline marks do not. Whether thin is meant to say something is not stated anywhere.", "Open question."),
 ("Undecided", "Circle as globe or as lens", "The images use both and never say which.", "Open question."),
 ("Undecided", "Hexagon or square cell", "Both stand for one world among many.", "Open question."),
]
CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-padding-top:104px}
body{margin:0;font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}a{color:inherit;text-underline-offset:.18em}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid var(--signal);outline-offset:2px}
h1,h2,h3,p,ul,ol{margin:0}.wrap{max-width:1180px;margin:auto;padding:0 clamp(16px,4vw,40px)}
.top{position:sticky;top:0;z-index:5;background:var(--ground);border-bottom:1.6px solid var(--ink);display:flex;flex-wrap:wrap;align-items:center;gap:0 16px;padding:2px clamp(16px,4vw,40px);font:700 12px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}
.top a{display:inline-flex;align-items:center;min-height:44px}.top a[aria-current]{text-decoration-thickness:3px}.top select{margin-left:auto}
select,input[type=search],button.b{font:16px system-ui,sans-serif;min-height:44px;padding:6px 10px;border:1.6px solid var(--ink);background:var(--ground);color:var(--ink);border-radius:0}
button.b{font-weight:700;cursor:pointer}button.b[aria-pressed=true]{background:var(--ink);color:var(--ground)}
h1{font:900 clamp(40px,10vw,96px)/.88 system-ui,sans-serif;letter-spacing:-.05em;text-transform:uppercase;margin:.4em 0 .2em}
.say{font:italic clamp(21px,4.6vw,30px)/1.28 Georgia,serif;max-width:32ch}.lede{max-width:66ch;margin-top:16px}
section{padding:58px 0 8px}h2{font:900 clamp(26px,5.6vw,50px)/1 system-ui,sans-serif;letter-spacing:-.04em;text-transform:uppercase;margin-bottom:12px}
h3{font:800 17px/1.2 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.02em;margin:22px 0 6px}section>p,section>ul,section>ol{max-width:68ch;margin-bottom:12px}section>ul,section>ol{padding-left:20px}
.kick{font:700 12px/1.3 ui-monospace,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.rule{border-left:4px solid var(--signal);padding-left:12px;max-width:66ch;margin:14px 0}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{text-align:left;padding:8px;border-bottom:1px solid var(--line);vertical-align:top}th{font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase}
code{font:13px ui-monospace,Consolas,monospace}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:0;border:1.6px solid var(--ink);margin:16px 0}.stats div{padding:14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.stats b{display:block;font:900 clamp(30px,7vw,48px)/1 system-ui,sans-serif;letter-spacing:-.03em}.stats span{display:block;font-size:14px;margin-top:6px}
.lv{display:grid;grid-template-columns:44px minmax(0,1fr);gap:4px 14px;padding:16px 0;border-top:1.6px solid var(--ink)}.lv>b{font:900 34px/1 system-ui,sans-serif}.lv h3{margin:0}.lv p{max-width:60ch}.lv .ex{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:10px;--size:48px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px;margin-top:14px}.card{display:block;border:1.6px solid var(--ink);padding:14px;text-decoration:none}.card b{font:900 22px/1 system-ui,sans-serif;text-transform:uppercase;display:block}.card span{display:block;margin-top:6px;font-size:14.5px}.card .ex{--size:40px;margin-top:10px;display:flex;gap:8px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px;margin-top:8px}.tile{display:block;text-decoration:none;font:700 11.5px ui-monospace,Consolas,monospace}.tile img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;height:auto;outline:1px solid var(--line);margin-bottom:3px}
.mrow{display:flex;flex-wrap:wrap;gap:10px 12px;margin-top:8px;--size:44px}.mrow a{display:block;text-decoration:none;text-align:center;font:600 10.5px/1.2 ui-monospace,Consolas,monospace;width:64px;min-height:44px}.mrow a span{display:block;margin-top:2px;overflow-wrap:anywhere}
.sh{display:grid;grid-template-columns:minmax(0,170px) minmax(0,1fr);gap:8px 26px;padding:34px 0;border-top:1.6px solid var(--ink)}.sh .big{--size:150px}.sh h2{font-size:clamp(26px,5vw,40px);margin-bottom:4px}.sh .mean{font:italic 20px/1.3 Georgia,serif;max-width:40ch}
.opsr{display:flex;flex-wrap:wrap;gap:8px 14px;--size:54px;margin-top:6px}.opsr figure{margin:0;text-align:center;font:600 10.5px ui-monospace,Consolas,monospace;text-transform:uppercase;letter-spacing:.04em}
.bars{display:grid;grid-template-columns:70px minmax(0,1fr) 34px minmax(0,1fr) 34px;gap:4px 8px;align-items:center;font:600 12px ui-monospace,Consolas,monospace;max-width:620px}.bars i{display:block;height:12px;background:var(--ink)}.bars i.s{background:var(--signal)}
.mg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:0;margin-top:14px;border-top:1.6px solid var(--ink);border-left:1px solid var(--line)}
.mc{padding:14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);--size:92px}.mc[hidden]{display:none}.mc h3{margin:8px 0 2px;font-size:16px}.mc .id{font:600 11.5px ui-monospace,Consolas,monospace;color:var(--muted)}
.mc .gl{font:italic 15.5px/1.35 Georgia,serif;margin:4px 0 8px}.mc dl{margin:0;font-size:13.5px}.mc dt{font:700 10.5px ui-monospace,Consolas,monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:7px}.mc dd{margin:0}
.vd{display:inline-block;font:700 11px/1 ui-monospace,Consolas,monospace;letter-spacing:.05em;text-transform:uppercase;padding:5px 7px;border:1.6px solid var(--ink);margin-top:8px}.vd.ok{background:var(--ink);color:var(--ground)}.vd.bad{border-style:dashed}
.flt{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0;align-items:center}.flt label{font:700 11.5px ui-monospace,Consolas,monospace;letter-spacing:.06em;text-transform:uppercase;display:grid;gap:3px}
.bench{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;margin-top:14px}.stage{border:1.6px solid var(--ink);display:grid;place-items:center;min-height:260px;--size:min(60vw,220px);position:sticky;top:60px}
.pick{display:flex;flex-wrap:wrap;gap:6px}.pick button{--size:34px;display:inline-flex;flex-direction:column;align-items:center;gap:2px;min-width:58px;min-height:62px;padding:5px 4px;border:1.6px solid var(--ink);background:var(--ground);color:var(--ink);font:600 10.5px ui-monospace,Consolas,monospace;text-transform:uppercase;cursor:pointer}
.pick button[aria-pressed=true]{background:var(--ink);color:var(--ground)}.pick button[aria-pressed=true] .iow-lego{color:var(--ground)}.pick button[aria-pressed=true] .hole{fill:var(--ink)}
pre.code{white-space:pre-wrap;overflow-wrap:anywhere;font:13px/1.5 ui-monospace,Consolas,monospace;border:1px solid var(--line);padding:10px;margin:8px 0}
.rec{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:12px;margin-top:10px}.rec button{display:grid;grid-template-columns:64px 64px;gap:8px;align-items:center;text-align:left;padding:10px;border:1.6px solid var(--ink);background:var(--ground);color:var(--ink);cursor:pointer;--size:64px;font:14px system-ui,sans-serif;min-height:44px}
.rec button img{width:64px;height:64px;object-fit:cover}.rec button span{grid-column:1/-1}.rec code{display:block;margin-top:2px}
.sentence{min-height:96px;border:1.6px solid var(--ink);padding:12px;--size:64px;display:flex;align-items:center}
@media(max-width:700px){.sh{grid-template-columns:1fr}.sh .big{--size:110px}.bench{grid-template-columns:1fr}.stage{position:static;min-height:200px}}
"""
HYD = """const q=new URLSearchParams(location.search).get('world'),W=document.getElementById('world');if(q&&[...W.options].some(o=>o.value===q)){document.body.dataset.world=q;W.value=q}
W.onchange=()=>{document.body.dataset.world=W.value;document.querySelectorAll('.top a[data-k]').forEach(a=>a.href=a.dataset.k+'?world='+W.value)};if(q)W.onchange();
function hyd(r){r.querySelectorAll('[data-shape]').forEach(x=>x.innerHTML=IOW.shape(x.dataset.shape));r.querySelectorAll('[data-mark]').forEach(x=>x.insertAdjacentHTML('afterbegin',IOW.mark(x.dataset.mark,x.hasAttribute('data-go'))));r.querySelectorAll('[data-row]').forEach(x=>x.innerHTML=IOW.row(x.dataset.row.split(' ')))}hyd(document);"""
PAGES = [("index.html", "Language"), ("table.html", "Table"), ("shapes.html", "Shapes"), ("marks.html", "Marks"), ("build.html", "Build"), ("../film/index.html", "Film"), ("../disassembly/index.html", "Sheets"), ("openings.html", "Openings"), ("families.html", "Families"), ("map.html", "Map"), ("amounts.html", "Sum")]


def page(fn, title, desc, body, js=""):
    nav = "".join('<a href="%s" data-k="%s"%s>%s</a>' % (f, f, ' aria-current="page"' if f == fn else "", n) for f, n in PAGES)
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#181815">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><title>%s · In Other Worlds</title><meta name="description" content="%s"><link rel="stylesheet" href="../design/worlds.css"><style>%s</style></head><body data-world="paper">
<nav class="top" aria-label="Mark language"><a href="../index.html">&larr; IOW</a>%s<a href="../design/index.html">Design</a><select id="world" aria-label="World">%s</select></nav>
%s<script src="marks.js"></script><script src="lego.js"></script><script>%s%s</script></body></html>
''' % (e(title), e(desc), CSS, nav, "".join('<option value="%s">%s</option>' % (w[0], w[1]) for w in V.WORLDS), body, HYD, js)


def build():
    out = ROOT / "language"; out.mkdir(exist_ok=True)
    marks = json.loads((ROOT / "design/marks.json").read_text())["marks"]; mby = {m["id"]: m for m in marks}
    bench = json.loads((ROOT / "research/visual/mark-bench.json").read_text()); bby = {b["id"]: b for b in bench["marks"]}; S = bench["summary"]
    recs = json.loads((ROOT / "research/visual/field-palettes.json").read_text())["records"]; rby = {r["id"]: r for r in recs}
    tags = {}
    for l in (ROOT / "research/visual/primitives.txt").read_text().splitlines():
        if l and l[0] != "#": i, t = l.split("|"); tags[i] = [x for x in t.split(",") if x]
    assert all(m["id"] in tags for m in marks) and all(r["id"] in tags for r in recs)
    (out / "marks.js").write_text("/* Traced marks. Generated by tools/language.py from design/marks.json. n name, f family, i ink path, a accent path, s set. */\nwindow.IOW_MARKS=" + json.dumps(
        {m["id"]: dict({"n": m["name"], "f": m["family"] or 0, "i": m["paths"].get("ink", ""), "s": m["set"]}, **({"a": m["paths"]["acc"]} if "acc" in m["paths"] else {})) for m in marks}, separators=(",", ":"), ensure_ascii=False) + ";\n")
    mk_using = {s: [m for m in marks if s in tags[m["id"]]] for s in SHAPES}
    im_using = {s: sorted((r for r in recs if s in tags[r["id"]]), key=lambda r: -r["total"]) for s in SHAPES}
    tile = lambda r: '<a class="tile" href="../continuum/index.html#%s" title="%s"><img src="../%s" alt="%s" loading="lazy" width="160" height="120">%s</a>' % (r["id"], e(r["title"]), r["image"], e(r["title"]), r["id"])
    mlink = lambda m: '<a href="marks.html#%s" data-mark="%s"><span>%s</span></a>' % (m["id"], m["id"], e(m["name"]))
    vcount = {}
    for b in bench["marks"]: vcount[b["verdict"]] = vcount.get(b["verdict"], 0) + 1
    v2 = [b for b in bench["marks"] if "match" in b]
    need = [b for b in v2 if b["verdict"] == "needs its gloss"]; reads = [b for b in v2 if b["verdict"] == "reads without its gloss"]
    twins = sorted((b for b in bench["marks"] if b["lookalike_overlap"] >= .7), key=lambda b: -b["lookalike_overlap"])
    job = lambda js: sum(1 for r in recs if r["becomes"] in js)

    # ---------- index
    fam_names = ["Fiction / Fact", "Alternity", "Verse / Version", "Carry Across", "In Play / Situation", "World / Worlding"]
    famrows = "".join("<tr><th>%02d %s</th><td>%d of 16</td></tr>" % (i + 1, n, S["hits_by_family_of_16"][str(i + 1)]) for i, n in enumerate(fam_names))
    motif = ""
    for s, head in (("circle", "The circle"), ("hex", "The hexagon"), ("door", "The door")):
        motif += '<h3 id="motif-%s">%s · %d images, %d marks</h3><p style="max-width:68ch"><em>%s</em> %s <a href="shapes.html#s-%s">Everything that uses it →</a></p><div class="tiles">%s</div>' % (
            s, head, len(im_using[s]), len(mk_using[s]), MEAN[s], e(EVID[s]), s, "".join(tile(r) for r in im_using[s][:10]))
    srows = "".join("<tr><th>%s</th><td>%s</td><td>%s</td><td>%s</td></tr>" % (a, e(b), e(c), e(d)) for a, b, c, d in STYLE)
    idx = '''<header class="wrap"><p class="kick" style="margin-top:26px">The mark language · run 1</p><h1>What the marks can say</h1>
<p class="say">A sign that changes its world has to be read first. So we asked two readers who had never seen the names.</p>
<p class="lede">The images hold about eighty separate marks and a few shapes that return everywhere: the circle, the door, the hexagon, the line. This is an account of them as a language. What are its parts, which parts carry meaning and which are only finish, can a mark be understood without its caption, and can the whole thing be taken apart into pieces of code and put together again. Start with <a href="amounts.html">what it amounts to</a>, the <a href="table.html">table</a> or the <a href="../film/index.html">film</a>; the <a href="shapes.html">shapes</a>, the <a href="marks.html">marks</a> and a <a href="build.html">bench for building</a> are behind them.</p></header>
<main class="wrap">
<section id="found"><h2>Can a mark be read without its caption?</h2><p>All %d marks were cut out of the sheets, traced as vector outlines, shuffled, stripped of names, and shown in one neutral colour to two model readers. Each wrote what it saw and what the mark seemed to do. Then, for the forty-eight marks of Volume 02, each reader was given the forty-eight glosses in random order and asked to pick the one that fits. Guessing would get one right.</p>
<div class="stats"><div><b>%d and %d</b><span>of 48 matched to the right gloss on the first choice, by reader one and reader two</span></div><div><b>%d</b><span>of 48 matched by both readers, first or second choice</span></div><div><b>%d</b><span>of 48 matched by neither. These need their captions.</span></div><div><b>%d</b><span>of %d marks break down when drawn 20 pixels wide</span></div></div>
<p>So about half of Volume 02 already works as a sign: a stranger looks at the mark and arrives at the sentence. A third does not. Looking at which is which, my reading is that the marks that work show a before and an after in one picture (the stamp and its dent, the piece missing from the board), and the ones that fail show a state with nothing happening in it. That is an impression from the two lists below, not something the test measured.</p>
<div class="scroll"><table style="max-width:420px"><thead><tr><th>Family</th><th>Matches, two readers × eight marks</th></tr></thead><tbody>%s</tbody></table></div>
<p style="margin-top:12px">Carry Across reads worst. Its marks are pairs of similar blocks, and the readers confused them with one another and with the split marks of other families. Measured by overlap of their filled shapes, %d marks have a near twin (70%% or more the same pixels at icon size): %s.</p>
<p class="rule">Two model readers are not a study of people. This is a first run of the mark bench proposed in the plate atlas: enough to sort the marks into those to keep, those to redraw and those that need their words, and to say what a proper test should check.</p></section>
<section id="levels"><h2>Six levels</h2><p>The images mix these up. Taken apart, the language has six levels, and each one is built from the one before.</p>
<div class="lv"><b>1</b><div><h3>Shape · 13</h3><p>The smallest part that means something. A circle is a world seen whole. A door is the passage from saying to doing.</p><div class="ex">%s</div><p><a href="shapes.html">The thirteen shapes →</a></p></div></div>
<div class="lv"><b>2</b><div><h3>Operator · 8</h3><p>What is done to a shape: open it, cut it, double it, turn it, nest it, repeat it, dash it, colour one part. An operator changes the statement, not the look.</p><div class="ex"><span data-shape="circle"></span><span data-shape="circle+open"></span><span data-shape="circle+cut"></span><span data-shape="circle+double+turn"></span><span data-shape="circle+nest"></span><span data-shape="circle+dash"></span><span data-shape="circle+repeat+open"></span></div></div></div>
<div class="lv"><b>3</b><div><h3>Mark · %d cut out, 48 defined</h3><p>Shapes and operators fixed into one sign, with one coloured part showing what changes, and one sentence saying so. Only the Volume 02 marks have that sentence.</p><div class="ex"><span data-mark="m50"></span><span data-mark="m62"></span><span data-mark="m76"></span><span data-mark="m82"></span><span data-mark="m94"></span></div><p><a href="marks.html">Every mark, with its reading →</a></p></div></div>
<div class="lv"><b>4</b><div><h3>Sentence · 8 diagrams</h3><p>Marks or stations joined by arrows. The bench diagrams are sentences of this kind, and so are the icon rows on V033.</p><div class="ex" data-row="m50 m76 m94"></div><p><a href="../design/index.html#diagrams">Eight diagrams in code →</a></p></div></div>
<div class="lv"><b>5</b><div><h3>Page · 7 layouts</h3><p>One sentence given a whole surface: the line that opens, the stem that branches, two globes at equal size.</p><p><a href="../design/index.html#components">Seven layouts →</a></p></div></div>
<div class="lv"><b>6</b><div><h3>World · 5</h3><p>The ground, ink and light a page is set in. A world changes how everything looks and nothing about what it says. Change it with the menu at the top of this page.</p><p><a href="../design/index.html#worlds">Five worlds →</a></p></div></div>
<p class="rule">Levels one to four are the language. Levels five and six are how it is shown.</p></section>
<section id="style"><h2>Sign or style</h2><p>A feature is a sign if changing it changes what is said. It is style if changing it only changes the look. Sorted that way:</p>
<div class="scroll"><table><thead><tr><th></th><th>Feature</th><th>Why</th><th>In code</th></tr></thead><tbody>%s</tbody></table></div>
<p style="margin-top:12px">Counted by image: %d of the 100 mainly contribute signs (glyphs, diagrams, components and briefs), %d mainly contribute composition and colour (layouts and tokens), and %d are evidence or motion studies that the language looks at but does not take from. Most of what makes the posters striking is style. Most of what makes the project usable is on the plain sheets.</p></section>
<section id="motifs"><h2>Three shapes that hold it together</h2><p>The same three shapes organise very different images. That is the best evidence that this is a way of thinking with pictures and not only a look.</p>%s
<p class="rule">The compound-eye spheres and the open hexagon are one idea at two scales: a whole made of cells, one of which is yours to fill.</p></section>
<section id="useful"><h2>Which marks are useful</h2><p>A useful mark does three things: it can be read without its caption, it survives being small, and it is not mistaken for its neighbour.</p>
<div class="stats"><div><b>%d</b><span>read without their gloss (both readers)</span></div><div><b>%d</b><span>read for one reader only</span></div><div><b>%d</b><span>need their gloss</span></div><div><b>%d</b><span>break when small: emblems, not icons</span></div></div>
<h3>Keep as they are</h3><div class="mrow">%s</div><h3>Redraw or always caption</h3><div class="mrow">%s</div>
<p style="margin-top:14px">The thirty-one marks outside Volume 02 (the early ten, the ten encounters, the six forces, the five emblems) have no one-sentence gloss, so they could only be read freely. Readers were fairly sure of %d and guessing at %d. <a href="marks.html">Each reading is on the marks page.</a></p></section>
<section id="next"><h2>Where to go</h2><div class="cards">
<a class="card" href="table.html"><b>Table</b><span>Shapes, operators and the forty-eight marks on one page, each with a definition, a test and its nearest instruments.</span><span class="ex"><i data-mark="m50"></i><i data-mark="m60"></i><i data-mark="m71"></i><i data-mark="m76"></i></span></a>
<a class="card" href="../film/index.html"><b>Film</b><span>It rains. The roof leaks. Six marks joined into one small world with eight endings.</span><span class="ex"><i data-shape="line|door"></i><i data-shape="wave"></i><i data-shape="step"></i><i data-shape="dot"></i></span></a>
<a class="card" href="amounts.html"><b>Sum</b><span>What it all amounts to: one question, six chains from picture to running toy, and what is known and how.</span><span class="ex"><i data-shape="arrow"></i><i data-shape="circle+nest"></i></span></a>
<a class="card" href="shapes.html"><b>Shapes</b><span>Thirteen shapes, eight operators, and every mark and image each one appears in.</span><span class="ex"><i data-shape="circle"></i><i data-shape="door"></i><i data-shape="hex"></i><i data-shape="line"></i></span></a>
<a class="card" href="marks.html"><b>Marks</b><span>All %d as vector drawings that move, with their glosses, what blind readers made of them, and a verdict.</span><span class="ex"><i data-mark="m49"></i><i data-mark="m65"></i><i data-mark="m81"></i><i data-mark="e032"></i></span></a>
<a class="card" href="build.html"><b>Build</b><span>Put shapes, operators and marks together and take away the code.</span><span class="ex"><i data-shape="line|door"></i><i data-shape="hex+repeat+open"></i><i data-shape="film|door"></i></span></a></div></section>
<section id="limits"><h2>Limits</h2><ul><li>The readers were two runs of a language model, shown the marks once. No person has taken the test.</li><li>The matching task used the glosses, which are themselves short and abstract; a mark can be clear and still miss its sentence.</li><li>The shape tags, the meanings given to the shapes, and the sign-or-style sorting are one reader’s proposals drawn from what the images print and repeat.</li><li>The traced outlines are polygons made from screen-resolution images. They are true to the sheets, not redrawn, and curves are slightly faceted.</li><li>Each mark’s movement follows a rule for its family, applied to its coloured part. No mark has been animated by hand.</li><li>Not traced: the forty symbols of V023, the thirty-four smaller figures of V012, the tile sets V042 and V059, the six verb icons of V026 and the glossy icons of V033.</li></ul>
<p>Data: <a href="../research/visual/mark-bench.json">mark-bench.json</a> (every reading and score) · the sheets the readers saw (<a href="../research/visual/blind/setA-1.png">1</a>, <a href="../research/visual/blind/setA-2.png">2</a>, <a href="../research/visual/blind/setA-3.png">3</a>, <a href="../research/visual/blind/setB-1.png">4</a>, <a href="../research/visual/blind/setB-2.png">5</a>) · <a href="../research/visual/primitives.txt">shape tags</a> · <a href="../design/marks.json">traced paths</a>.</p></section></main>''' % (
        len(marks), S["reader_first_choice_hits"][0], S["reader_first_choice_hits"][1], S["both_readers_hit"], S["neither_hit"], S["break_at_20px"], len(marks), famrows,
        len(twins), ", ".join("%s and %s" % (e(mby[b["id"]]["name"]), e(mby[b["lookalike"]]["name"])) for b in twins[:5]),
        "".join('<span data-shape="%s"></span>' % s for s in SHAPES[:13]), len(marks), srows, job({"glyph", "diagram", "component", "spec"}), job({"layout", "token"}), job({"reference", "motion"}), motif,
        vcount.get("reads without its gloss", 0), vcount.get("reads for one reader", 0), vcount.get("needs its gloss", 0), vcount.get("breaks small", 0),
        "".join(mlink(mby[b["id"]]) for b in reads), "".join(mlink(mby[b["id"]]) for b in need), vcount.get("readers were fairly sure", 0), vcount.get("readers were guessing", 0), len(marks))
    (out / "index.html").write_text(page("index.html", "What the marks can say", "The marks of In Other Worlds assessed as a language: six levels, sign against style, and a blind reading of 79 marks.", idx))

    # ---------- shapes
    mx = max(max(len(mk_using[s]), len(im_using[s])) for s in SHAPES)
    bars = "".join('<a href="#s-%s">%s</a><i style="width:%d%%"></i><span>%d</span><i class="s" style="width:%d%%"></i><span>%d</span>' % (s, s, 100 * len(mk_using[s]) / mx, len(mk_using[s]), 100 * len(im_using[s]) / mx, len(im_using[s])) for s in SHAPES)
    secs = ""
    for s in SHAPES:
        co = {}
        for i, t in tags.items():
            if s in t:
                for o in t:
                    if o != s: co[o] = co.get(o, 0) + 1
        top = sorted(co.items(), key=lambda kv: -kv[1])[:3]
        draw = '<span class="big" data-shape="%s"></span>' % ("frame+dash" if s == "dash" else s)
        opsr = "" if s == "dash" else '<h3>Under each operator</h3><div class="opsr">%s</div>' % "".join('<figure><span data-shape="%s+%s"></span><figcaption>%s</figcaption></figure>' % (s, o, o) for o, _ in OPS)
        secs += '''<div class="sh" id="s-%s"><div>%s</div><div><h2>%s</h2><p class="mean">%s</p><p style="max-width:66ch;margin-top:10px">%s</p>%s
<h3>Usually found with</h3><p>%s</p><h3>In %d marks</h3><div class="mrow">%s</div><h3>In %d images</h3><div class="tiles">%s</div>%s</div></div>''' % (
            s, draw, s, MEAN[s], e(EVID[s]), opsr, ", ".join('<a href="#s-%s">%s</a> (%d)' % (o, o, n) for o, n in top) or "nothing in particular",
            len(mk_using[s]), "".join(mlink(m) for m in mk_using[s]) or "<p>None of the traced marks.</p>", len(im_using[s]), "".join(tile(r) for r in im_using[s]),
            '<p style="margin-top:10px"><code>IOW.shape(\'%s\')</code></p>' % s if s != "dash" else '<p style="margin-top:10px"><code>IOW.shape(\'frame+dash\')</code></p>')
    oprows = "".join('<tr><th>%s</th><td>%s</td><td style="--size:44px"><span data-shape="circle+%s"></span> <span data-shape="frame+%s"></span> <span data-shape="door+%s"></span></td></tr>' % (o, d, o, o, o) for o, d in OPS)
    shp = '''<header class="wrap"><p class="kick" style="margin-top:26px">Level 1 and 2 · shapes and operators</p><h1>Thirteen shapes</h1><p class="say">Before there are marks there are a few shapes, and each already means something.</p>
<p class="lede">Every mark and every image was tagged by eye with the shapes it is built from. The same thirteen account for nearly all of them. Each is drawn below by one line of code, shown under each of the eight operators, and followed by every mark and every image it appears in. The drawings change with the world chosen in the menu.</p></header><main class="wrap">
<section><h2>How often each appears</h2><p>Black: in the %d traced marks. Colour: in the 100 images.</p><div class="bars">%s</div>
<p style="margin-top:14px">The marks are made of frames and lines; the images are made of circles, frames and doors. The door is everywhere in the pictures (%d images) and almost absent from the marks (%d). The hexagon is in %d images and one mark. The two most memorable shapes of the project have barely been given signs of their own.</p></section>
<section><h2>Eight operators</h2><div class="scroll"><table><thead><tr><th>Operator</th><th>What it says</th><th>On a circle, a frame, a door</th></tr></thead><tbody>%s</tbody></table></div></section>
<section>%s</section></main>''' % (len(marks), bars, len(im_using["door"]), len(mk_using["door"]), len(im_using["hex"]), oprows, secs)
    (out / "shapes.html").write_text(page("shapes.html", "Thirteen shapes", "The thirteen shapes and eight operators under the marks of In Other Worlds, with every mark and image each appears in.", shp))

    # ---------- marks
    cards = ""
    setn = []
    for m in marks:
        if m["set"] not in setn: setn.append(m["set"])
        b = bby[m["id"]]; v = b["verdict"]
        cls = "ok" if v in ("reads without its gloss", "readers were fairly sure") else "bad" if v in ("needs its gloss", "breaks small", "readers were guessing") else ""
        match = ""
        if "match" in b:
            match = "<dt>Matched to its gloss</dt><dd>%s</dd>" % " · ".join("Reader %d: %s" % (i + 1, ["no (chose “%s”)" % e(mby["m%02d" % h["first"]]["name"]), "second choice", "first choice"][h["hit"]]) for i, h in enumerate(b["match"]))
        cards += '''<article class="mc" id="%s" data-set="%s" data-v="%s" data-t="%s" data-q="%s"><span data-mark="%s"></span><p class="id">%s · %s · from <a href="../continuum/index.html#%s">%s</a></p><h3>%s</h3>%s
<dl><dt>Reader one saw</dt><dd>%s → <em>%s</em></dd><dt>Reader two saw</dt><dd>%s → <em>%s</em></dd>%s<dt>Shapes</dt><dd>%s</dd><dt>At 20 pixels</dt><dd>%d%% of the shape survives</dd><dt>Nearest look-alike</dt><dd><a href="#%s">%s</a> · %d%% overlap</dd></dl><span class="vd %s">%s</span></article>''' % (
            m["id"], e(m["set"]), e(v), " ".join(tags[m["id"]]), e((m["name"] + " " + b.get("gloss", "") + " " + m["id"]).lower()), m["id"],
            ("No. %d" % m["number"]) if m["number"] else m["id"], e(fam_names[m["family"] - 1]) if m["family"] else e(m["set"]), m["source"], m["source"], e(m["name"]),
            '<p class="gl">%s</p>' % e(b["gloss"]) if "gloss" in b else '<p class="gl" style="color:var(--muted)">No gloss on the sheet.</p>',
            e(b["readers"][0]["sees"]), e(b["readers"][0]["does"]), e(b["readers"][1]["sees"]), e(b["readers"][1]["does"]), match,
            ", ".join('<a href="shapes.html#s-%s">%s</a>' % (t, t) for t in tags[m["id"]]), round(b["survives_20px"] * 100), b["lookalike"], e(mby[b["lookalike"]]["name"]), round(b["lookalike_overlap"] * 100), cls, e(v))
    verds = sorted(vcount)
    mkp = '''<header class="wrap"><p class="kick" style="margin-top:26px">Level 3 · marks</p><h1>%d marks, read blind</h1><p class="say">Under each mark: what it is said to mean, and what two readers thought it meant before they were told.</p>
<p class="lede">Every mark here is a vector drawing traced from the sheets, in two parts: ink, and the coloured part that shows what changes. Hover, or switch on movement, and the coloured part moves in the manner of its family: a trace is pressed in, a rule is varied, a line turns, a thing is carried across, a piece is in play, a world grows. The readers saw the marks shuffled and unnamed.</p></header><main class="wrap">
<div class="flt"><label>Search<input type="search" id="q" placeholder="name, gloss or id"></label><label>Set<select id="fs"><option value="">All sets</option>%s</select></label><label>Shape<select id="ft"><option value="">Any shape</option>%s</select></label><label>Verdict<select id="fv"><option value="">Any verdict</option>%s</select></label><button class="b" type="button" id="go" aria-pressed="false">Movement off</button></div>
<p id="n" aria-live="polite" class="kick"></p><div class="mg">%s</div>
<section><h2>How to read a card</h2><ul><li><strong>Reader saw → did.</strong> First what is literally drawn, then the action the reader thought it showed. Written before any names or glosses were seen.</li><li><strong>Matched to its gloss.</strong> Volume 02 only. Each reader chose a first and second gloss out of forty-eight.</li><li><strong>At 20 pixels.</strong> The mark is shrunk to 20 pixels and blown back up; the figure is how much of the filled shape is still in the right place. Under 50%% it is an emblem for a cover, not an icon for a button.</li><li><strong>Nearest look-alike.</strong> The other mark whose filled shape overlaps this one most at icon size.</li><li><strong>Verdict.</strong> Follows from the three results by a fixed rule in <code>tools/bench.py</code>. It is a sorting, not a judgement of the drawing.</li></ul></section></main>''' % (
        len(marks), "".join("<option>%s</option>" % e(s) for s in setn), "".join("<option>%s</option>" % s for s in SHAPES), "".join("<option>%s</option>" % e(v) for v in verds), cards)
    mjs = """const C=[...document.querySelectorAll('.mc')],$=i=>document.getElementById(i);function f(){const q=$('q').value.toLowerCase().trim(),s=$('fs').value,t=$('ft').value,v=$('fv').value;let n=0;C.forEach(c=>{const ok=(!q||c.dataset.q.includes(q))&&(!s||c.dataset.set===s)&&(!t||c.dataset.t.split(' ').includes(t))&&(!v||c.dataset.v===v);c.hidden=!ok;n+=ok});$('n').textContent=n+' of '+C.length+' marks'}
['q','fs','ft','fv'].forEach(i=>$(i).addEventListener('input',f));f();$('go').onclick=function(){const on=this.getAttribute('aria-pressed')!=='true';this.setAttribute('aria-pressed',on);this.textContent=on?'Movement on':'Movement off';document.querySelectorAll('.mc .iow-m').forEach(x=>x.classList.toggle('go',on))};"""
    (out / "marks.html").write_text(page("marks.html", "%d marks, read blind" % len(marks), "Every traced mark of In Other Worlds as an animated vector, with its gloss, two blind readings and a verdict.", mkp, mjs))

    # ---------- build
    rec = "".join('<button type="button" data-spec="%s"><span data-shape="%s"></span><img src="../%s" alt="" loading="lazy" width="64" height="64"><span><strong>%s</strong><code>%s</code></span></button>' % (sp, sp, rby[v]["image"], e(t), sp) for sp, t, v in RECIPES)
    bld = '''<header class="wrap"><p class="kick" style="margin-top:26px">The bench</p><h1>Build</h1><p class="say">Thirteen shapes, eight operators, %d marks. Put them together and take the code away.</p>
<p class="lede">Everything on these pages is drawn by one small file, <a href="lego.js"><code>lego.js</code></a>, with no dependencies. A drawing is a short string: a shape, then the operators applied to it, or two shapes with one set inside the other. The result takes its colours from whatever world it is placed in.</p></header><main class="wrap">
<section><h2>1 · A shape and what is done to it</h2><div class="bench"><div><h3>Shape</h3><div class="pick" id="ps"></div><h3>Operators</h3><div class="pick" id="po"></div><h3>Set inside it</h3><div class="pick" id="pi"></div>
<h3>Family colour</h3><select id="fam" aria-label="Family colour">%s</select><h3>Reads as</h3><p id="reads" aria-live="polite" style="font:italic 19px/1.35 Georgia,serif;max-width:40ch"></p></div>
<div><div class="stage" id="stage"></div><pre class="code" id="code"></pre><button class="b" type="button" id="copy">Copy SVG</button></div></div></section>
<section><h2>2 · Images rebuilt from parts</h2><p>Ten images from the set, each restated as a string. These are the same idea drawn from parts, not copies of the pictures: they show that the pictures were already made of these pieces. Tap one to load it above.</p><div class="rec">%s</div></section>
<section><h2>3 · Marks in a row</h2><p>Choose marks to make a sentence. The row is a proposal for how marks could be combined; nothing in the images fixes a grammar for it yet.</p>
<div class="flt"><label>Add a mark<select id="add"><option value="">Choose…</option>%s</select></label><button class="b" type="button" id="undo">Remove last</button><button class="b" type="button" id="clear">Clear</button></div>
<div class="sentence" id="sent"></div><p id="sentt" aria-live="polite" style="font:italic 18px/1.4 Georgia,serif;margin-top:10px;max-width:60ch"></p><pre class="code" id="scode"></pre></section>
<section><h2>Using it elsewhere</h2><pre class="code">&lt;link rel="stylesheet" href="design/worlds.css"&gt;
&lt;script src="language/marks.js"&gt;&lt;/script&gt;
&lt;script src="language/lego.js"&gt;&lt;/script&gt;
&lt;div data-world="night" id="here"&gt;&lt;/div&gt;
&lt;script&gt;
  here.innerHTML = IOW.shape('hex+repeat+open')      // seven cells, one left open
                 + IOW.mark('m50', true)             // The Impression, moving
                 + IOW.row(['m50', 'm76', 'm94']);   // three marks as a sentence
&lt;/script&gt;</pre>
<p>Each mark is also a file: <code>design/marks/m50.svg</code>. The eight diagrams and four components are in <a href="../design/index.html">the design language</a>.</p></section></main>''' % (
        len(marks), "".join('<option value="%d">%02d %s</option>' % (i + 1, i + 1, n) for i, n in enumerate(fam_names)), rec,
        "".join('<option value="%s">%s%s</option>' % (m["id"], ("%d " % m["number"]) if m["number"] else "", e(m["name"])) for m in marks))
    gl = {m["id"]: bby[m["id"]].get("gloss", "") for m in marks}
    bjs = """const $=i=>document.getElementById(i),st={s:'circle',o:[],i:''};const GL=%s;
function btn(p,k,l,h){const b=document.createElement('button');b.type='button';b.dataset.k=k;b.innerHTML=h+'<span>'+l+'</span>';p.appendChild(b);return b}
IOW.shapes.forEach(s=>btn($('ps'),s,s,IOW.shape(s)).onclick=()=>{st.s=s;draw()});IOW.ops.forEach(o=>btn($('po'),o,o,IOW.shape('circle+'+o)).onclick=()=>{const k=st.o.indexOf(o);k<0?st.o.push(o):st.o.splice(k,1);st.i='';draw()});
btn($('pi'),'','none','<svg class="iow-lego" viewBox="0 0 100 100"></svg>').onclick=()=>{st.i='';draw()};IOW.shapes.forEach(s=>btn($('pi'),s,s,IOW.shape(s)).onclick=()=>{st.i=s;st.o=[];draw()});
function spec(){return st.i?st.s+'|'+st.i:[st.s].concat(st.o).join('+')}
function draw(){const sp=spec();$('stage').innerHTML=IOW.shape(sp);$('stage').style.setProperty('--fc','var(--f'+$('fam').value+')');$('code').textContent="IOW.shape('"+sp+"')";
 document.querySelectorAll('#ps button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===st.s));document.querySelectorAll('#po button').forEach(b=>b.setAttribute('aria-pressed',st.o.includes(b.dataset.k)));document.querySelectorAll('#pi button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===st.i));
 let r=IOW.meaning[st.s];r=r.charAt(0).toUpperCase()+r.slice(1)+'.';if(st.i)r+=' Set inside it: '+IOW.meaning[st.i]+'.';st.o.forEach(o=>r+=' '+IOW.opMeaning[o].charAt(0).toUpperCase()+IOW.opMeaning[o].slice(1)+'.');$('reads').textContent=r}
$('fam').value='2';$('fam').onchange=draw;draw();$('copy').onclick=function(){const cs=getComputedStyle($('stage')),v=n=>cs.getPropertyValue(n).trim();let s=$('stage').innerHTML.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ').replace('>','><style>'+IOW.css.replace(/var\\(--ink[^)]*\\)/g,v('--ink')).replace(/var\\(--ground[^)]*\\)/g,v('--ground')).replace(/var\\(--fc[^)]*\\)\\)/g,v('--f'+$('fam').value))+'</style>');
 const d=()=>{this.textContent='Copied';setTimeout(()=>this.textContent='Copy SVG',1200)};(navigator.clipboard?navigator.clipboard.writeText(s):Promise.reject()).then(d,d)};
document.querySelectorAll('.rec button').forEach(b=>b.onclick=()=>{const sp=b.dataset.spec;if(sp.includes('|')){[st.s,st.i]=sp.split('|');st.o=[]}else{const p=sp.split('+');st.s=p[0];st.o=p.slice(1);st.i=''}draw();$('stage').scrollIntoView({block:'center',behavior:'smooth'})});
const row=['m50','m76','m94'];function sent(){$('sent').innerHTML=row.length?IOW.row(row):'<span class="kick">Empty</span>';$('sent').querySelectorAll('.iow-m').forEach(x=>x.classList.add('go'));$('sentt').textContent=row.map(i=>IOW_MARKS[i].n+(GL[i]?': '+GL[i]:'')).join(' → ');$('scode').textContent='IOW.row('+JSON.stringify(row)+')'}
$('add').onchange=function(){if(this.value){row.push(this.value);this.value='';sent()}};$('undo').onclick=()=>{row.pop();sent()};$('clear').onclick=()=>{row.length=0;sent()};sent();""" % json.dumps(gl, ensure_ascii=False)
    (out / "build.html").write_text(page("build.html", "Build with the marks", "A bench for assembling the shapes, operators and marks of In Other Worlds into new signs, with the code for each.", bld, bjs))
    return len(marks), S


if __name__ == "__main__":
    print(build())
