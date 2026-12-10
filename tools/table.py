#!/usr/bin/env python3
"""Two more pages of the mark language: table.html (the periodic table: shapes, operators and the 48 defined marks, each linked to its sheet,
its definition, its blind reading, a built toy and the nearest instruments) and amounts.html (what it all adds up to, with a ledger)."""
import html, json, re
from pathlib import Path
import visual as V, language as L
ROOT = Path(__file__).resolve().parent.parent
e = html.escape
FAM = [("Fiction / Fact", "Leave a trace"), ("Alternity", "Vary one rule"), ("Verse / Version", "Return with a difference"), ("Carry Across", "Test a translation"), ("In Play / Situation", "Intervene in play"), ("World / Worlding", "Revise the instrument")]
SHEET = {1: "V022", 2: "V021", 3: "V020", 4: "V019", 5: "V017", 6: "V016"}
TOY = {"rain": ("S234", "Rain"), "crossed-out-branch": ("S270", "The crossed-out branch"), "crossing-rule": ("S197", "The crossing rule"), "forking-histories": ("S091", "Forking histories"), "open-the-line": ("S219", "Open the line"),
       "cloud-and-blocks": ("S229", "Cloud and blocks"), "two-arrows": ("S198", "Two arrows"), "eight-deeds": ("S268", "Eight deeds"), "speech-acts": ("S098", "Speech acts"), "three-versions": ("S231", "Three versions")}
STOP = set("that this with from into what which when then than they them their have been does make made makes thing things something someone other another same different become becomes without between about there where each every only more most also very after before again".split())
words = lambda s: {w[:6] for w in re.findall(r"[a-z]{4,}", s.lower()) if w not in STOP}
CHAINS = [(1, "V022", "line", 53), (2, "V021", "frame", 58), (3, "V015", "line", 70), (4, "V006", "step", 76), (5, "V017", "dot", 81), (6, "V002", "arrow", 94)]
CSS = """.pt{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:3px;margin:6px 0 16px}.pt.s13{grid-template-columns:repeat(auto-fill,minmax(64px,1fr))}
.pt a{display:block;text-decoration:none;border:1.6px solid var(--ink);padding:4px 2px 3px;text-align:center;--size:min(9vw,54px);min-height:44px;position:relative;font:700 11px/1.15 ui-monospace,Consolas,monospace}
.pt a b{display:block;font-weight:700}.pt a i{display:none;font-style:normal;font-weight:400;overflow-wrap:anywhere}.pt a.need{border-style:dashed}.pt a.read::after{content:"";position:absolute;top:0;right:0;border:5px solid var(--fc);border-left-color:transparent;border-bottom-color:transparent}
.pt a:hover,.pt a:focus-visible{background:var(--line)}.prow{font:800 13px/1.2 system-ui,sans-serif;text-transform:uppercase;letter-spacing:.03em;color:var(--fc);margin-top:10px}.prow em{font:italic 14px Georgia,serif;text-transform:none;letter-spacing:0;color:var(--muted);margin-left:6px}
@media(min-width:760px){.pt a i{display:block}}
.key{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;margin:10px 0}.key span{display:inline-flex;align-items:center;gap:6px}.key u{display:inline-block;width:22px;height:22px;border:1.6px solid var(--ink);position:relative;text-decoration:none}.key u.need{border-style:dashed}
.key u.read::after{content:"";position:absolute;top:0;right:0;border:5px solid var(--signal);border-left-color:transparent;border-bottom-color:transparent}
.def{display:grid;grid-template-columns:110px minmax(0,1fr);gap:6px 22px;padding:26px 0;border-top:1.6px solid var(--ink);--size:100px}.def h3{margin:0;font-size:22px}.def .no{font:700 12px ui-monospace,Consolas,monospace;color:var(--fc);letter-spacing:.08em;text-transform:uppercase}
.def .gl{font:italic 19px/1.3 Georgia,serif;margin:4px 0 10px;max-width:44ch}.def dl{margin:0;max-width:66ch}.def dt{font:700 11px ui-monospace,Consolas,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-top:10px}.def dd{margin:0}
.def .lk a{display:inline-flex;align-items:center;min-height:44px;margin-right:14px}
.chain{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:0;border:1.6px solid var(--ink);margin:10px 0 22px}.chain>*{padding:10px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);font-size:13.5px;text-decoration:none;--size:52px;display:block}
.chain small{display:block;font:700 10.5px ui-monospace,Consolas,monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}.chain img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;height:auto;margin-bottom:4px}
.led{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:0;border:1.6px solid var(--ink)}.led div{padding:14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}.led h3{margin:0 0 6px}.led ul{padding-left:18px;font-size:14.5px}
@media(max-width:620px){.def{grid-template-columns:1fr;--size:84px}}
"""


def build():
    out = ROOT / "language"
    marks = json.loads((ROOT / "design/marks.json").read_text())["marks"]; mby = {m["id"]: m for m in marks}
    bench = {b["id"]: b for b in json.loads((ROOT / "research/visual/mark-bench.json").read_text())["marks"]}
    S = json.loads((ROOT / "research/visual/mark-bench.json").read_text())["summary"]
    recs = {r["id"]: r for r in json.loads((ROOT / "research/visual/field-palettes.json").read_text())["records"]}
    tags = {}
    for l in (ROOT / "research/visual/primitives.txt").read_text().splitlines():
        if l and l[0] != "#": i, t = l.split("|"); tags[i] = [x for x in t.split(",") if x]
    defs = {}
    for l in (ROOT / "research/visual/mark-definitions.txt").read_text().splitlines():
        if l and l[0] != "#": n, do, done, toy = l.split("|"); defs[int(n)] = (do, done, toy)
    assert sorted(defs) == list(range(49, 97))
    reg = {r["site_id"]: r for r in json.loads((ROOT / "research/scion/scion-register.json").read_text())}
    so = {}
    for l in (ROOT / "research/scion/so-what.txt").read_text().splitlines():
        if l.strip(): n, f, op, s = l.split("|", 3); so["S" + n] = (int(f), op, s)
    def nearest(n, m):
        do, done, _ = defs[n]; w = words(m["name"] + " " + bench[m["id"]]["gloss"] + " " + do + " " + done)
        sc = sorted(((len(w & words(s + " " + reg[i]["title"] + " " + reg[i].get("goal", ""))), i) for i, (f, op, s) in so.items() if f == m["family"]), reverse=True)
        return [i for k, i in sc[:3] if k > 0]
    cell = lambda m: '<a href="#d-%s" class="%s" style="--fc:var(--f%d)" data-mark="%s" title="%s"><b>%d</b><i>%s</i></a>' % (
        m["id"], {"reads without its gloss": "read", "needs its gloss": "need"}.get(bench[m["id"]]["verdict"], ""), m["family"], m["id"], e(m["name"]), m["number"], e(m["name"]))
    rows = ""
    for f in range(1, 7):
        rows += '<p class="prow" style="--fc:var(--f%d)">%02d %s<em>%s</em></p><div class="pt">%s</div>' % (f, f, FAM[f - 1][0], FAM[f - 1][1], "".join(cell(m) for m in marks if m["number"] and m["family"] == f))
    shapes = "".join('<a href="shapes.html#s-%s"><span data-shape="%s"></span><b>%s</b></a>' % (s, s, s) for s in L.SHAPES[:13])
    ops = "".join('<a href="shapes.html"><span data-shape="circle+%s"></span><b>%s</b></a>' % (o, o) for o, _ in L.OPS)
    dl = ""; linked = 0
    for m in (m for m in marks if m["number"]):
        n = m["number"]; do, done, toy = defs[n]; b = bench[m["id"]]; near = nearest(n, m); linked += bool(near)
        hits = sum(1 for h in b["match"] if h["hit"] >= 1)
        lk = '<a href="../continuum/index.html#%s">On its sheet (%s) →</a><a href="marks.html#%s">Blind reading →</a>' % (SHEET[m["family"]], SHEET[m["family"]], m["id"])
        if toy: lk += '<a href="../experiments/%s.html">Run the toy: %s →</a>' % (toy, e(TOY[toy][1]))
        dl += '''<article class="def" id="d-%s" style="--fc:var(--f%d)"><div><span data-mark="%s" data-go></span></div><div><p class="no">No. %d · %s · %s</p><h3>%s</h3><p class="gl">%s</p>
<dl><dt>To do it</dt><dd>%s</dd><dt>It is done when</dt><dd>%s</dd><dt>Built from</dt><dd>%s</dd><dt>Read blind</dt><dd>%s</dd><dt>Nearest instruments, by shared words</dt><dd>%s</dd></dl><p class="lk">%s</p></div></article>''' % (
            m["id"], m["family"], m["id"], n, FAM[m["family"] - 1][0], FAM[m["family"] - 1][1], e(m["name"]), e(b["gloss"]), e(do), e(done),
            ", ".join('<a href="shapes.html#s-%s">%s</a>' % (t, t) for t in tags[m["id"]]),
            ["Neither reader matched it to its gloss.", "One of two readers matched it to its gloss.", "Both readers matched it to its gloss."][hits] + " One wrote: “%s”." % e(b["readers"][0]["does"]),
            "; ".join('<a href="../library/scion.html#%s">%s %s</a> — %s' % (i, i, e(reg[i]["title"]), e(so[i][2])) for i in near) or "None found by this rule.", lk)
    tbl = '''<header class="wrap"><p class="kick" style="margin-top:26px">The table</p><h1>Periodic table</h1><p><a href="../design/language/periodic.html">Explore the complete table of 413 marks →</a></p><p class="say">Thirteen shapes, eight operators, forty-eight defined marks. Everything the language is made of, on one page, each part tied to its picture, its sentence and an instrument.</p>
<p class="lede">The first two rows are the parts: shapes and what can be done to them. The six rows below are the marks of Volume 02, one row for each family, in the order the sheets print them. Tap any mark for its definition: what the sheet says, what to do, how to tell it has been done, what a blind reader made of it, and which of the 274 instruments stands nearest.</p></header><main class="wrap">
<section><h2>Parts</h2><p class="prow">Shapes<em>what is drawn</em></p><div class="pt s13">%s</div><p class="prow">Operators<em>what is done to it</em></p><div class="pt s13">%s</div></section>
<section><h2>Marks</h2><div class="key"><span><u class="read"></u> both blind readers matched it to its gloss</span><span><u></u> one reader, or it breaks when small</span><span><u class="need"></u> neither reader: needs its caption</span></div>%s
<p class="rule">Rows are the six families, as printed. The eight columns are only the order on the sheets: nothing in the images says that the third mark of one family corresponds to the third of another. A true periodic table would need that column law, and finding or refusing it is open work.</p></section>
<section id="defs"><h2>Forty-eight definitions</h2><p>The gloss in italics is transcribed from the sheet. “To do it” and “It is done when” were written here, once, from the gloss: they are proposals that make each mark something a person could carry out and check. The instruments listed are the SCIONs of the same family whose one-line descriptions share the most words with the mark; that is a computed suggestion, found for %d of 48, not a reading of the instruments.</p>%s</section></main>''' % (shapes, ops, rows, linked, dl)
    (out / "table.html").write_text(L.page("table.html", "Periodic table of the mark language", "Shapes, operators and the forty-eight defined marks of In Other Worlds, each with a definition, a test, a blind reading and linked instruments.", tbl).replace("<style>", "<style>" + CSS, 1))

    # ---------- amounts
    chains = ""
    for f, v, shp, n in CHAINS:
        m = mby["m%02d" % n]; do, done, toy = defs[n]; sid, tname = TOY[toy]
        chains += '''<p class="prow" style="--fc:var(--f%d)">%02d %s<em>%s</em></p><div class="chain" style="--fc:var(--f%d)"><a href="../continuum/index.html#%s"><small>Image</small><img src="../%s" alt="" loading="lazy" width="160" height="120">%s %s</a>
<a href="shapes.html#s-%s"><small>Shape</small><span data-shape="%s"></span><br>%s: %s</a><a href="table.html#d-%s"><small>Mark %d</small><span data-mark="%s" data-go></span><br>%s</a><a href="table.html#d-%s"><small>Definition</small>%s <em>%s</em></a>
<a href="../library/scion.html#%s"><small>Instrument</small>%s %s<br>%s</a><a href="../experiments/%s.html"><small>Toy, built</small>%s<br>Runs in the page.</a></div>''' % (
            f, f, FAM[f - 1][0], FAM[f - 1][1], f, v, recs[v]["image"], v, e(recs[v]["title"]), shp, shp, shp, e(L.MEAN[shp]), m["id"], n, m["id"], e(m["name"]), m["id"], e(do), e(done),
            sid, sid, e(reg[sid]["title"]), e(so[sid][2]), toy, e(tname))
    nt = [sum(1 for r in recs.values() if r["tier"] == t) for t in V.TIERS]
    amt = '''<header class="wrap"><p class="kick" style="margin-top:26px">The sum</p><h1>What it amounts to</h1><p class="say">A vocabulary for one question: what does a description do when it is made to act?</p>
<p class="lede">The project has a great many parts. Read together they say one thing. To put something <em>in other words</em> is to say it again. To put it <em>in other worlds</em> is to build somewhere the saying has consequences, and then to look at what happens that the words did not predict. Everything here is equipment for doing that on purpose and for noticing the difference.</p></header><main class="wrap">
<section><h2>What there is</h2><div class="stats"><div><b>274</b><span>instruments (SCIONs), each a procedure for one kind of encounter between media</span></div><div><b>100</b><span>images, rated and sorted into five worlds</span></div><div><b>%d</b><span>marks cut out and traced, 48 of them defined</span></div><div><b>13 + 8</b><span>shapes and operators the marks are built from</span></div><div><b>13</b><span>small toys that run in the page, and one short film</span></div></div>
<p>These are five views of the same thing at different sizes. A shape is the smallest claim. A mark is a claim about a change. An instrument is a procedure for testing such a claim. A toy is one instrument actually run. A world is where the result is shown.</p></section>
<section><h2>One line through everything</h2><p>For each family, one path from a picture to something that runs. Every box is a link. These six are the places where the project is already joined end to end.</p>%s
<p>Six chains out of forty-eight marks. For the other forty-two, the chain stops at the definition: there is a sentence saying what to do and how to tell, and nothing yet that does it. The <a href="../film/index.html">film</a> joins six marks, one from each family, into a single small world.</p></section>
<section><h2>What is known, and how</h2><div class="led">
<div><h3>Observed</h3><ul><li>What is printed on the 100 images, transcribed.</li><li>Thirteen shapes account for almost every mark and image.</li><li>The door is in 25 images and 5 marks; the hexagon in 10 images and 1 mark.</li></ul></div>
<div><h3>Measured</h3><ul><li>Two model readers matched %d and %d of 48 marks to the right gloss at first choice; chance is 1.</li><li>%d of 48 were matched by neither.</li><li>%d of %d marks break down at 20 pixels.</li></ul></div>
<div><h3>Proposed</h3><ul><li>The meanings given to the shapes and operators.</li><li>The 48 definitions and their tests.</li><li>Five worlds, eight diagrams, the ratings (%d to carry forward).</li><li>That “operative” is a fourth kind of translation. It keeps its question mark.</li></ul></div>
<div><h3>Run</h3><ul><li>Thirteen deterministic toys and one film, all hand-written rules.</li><li>No video model, game engine or renderer has been run.</li><li>No person has taken the mark test or played the toys under observation.</li></ul></div></div></section>
<section><h2>So what is it?</h2><p>It is a working way of arranging thought across situations, and it is partly proven. The proven part is small and real: a stranger can look at about half the marks and recover the sentence each stands for, which means those marks carry their meaning and are not only decoration. The same shapes do organise very different images, which means there is a grammar under the style. And thirteen of the claims have been turned into small things that run.</p>
<p>The unproven part is the centre of the argument: that making a description executable teaches something the description could not. Every toy here was written by hand to behave as the theory says, so none of them can surprise the theory yet. That needs a run in which a generator, an engine or a person is free to do something else.</p></section>
<section><h2>What to build next, in order</h2><ol><li><strong>Give the door and the hexagon marks of their own.</strong> They are the project’s strongest pictures and almost absent from its sign set.</li><li><strong>Redraw or caption the sixteen marks no reader could match</strong>, starting with Carry Across, then run the test with people.</li><li><strong>Extend the six chains.</strong> Each remaining mark needs one toy in which its “done when” can come out false.</li><li><strong>Make more films from the parts.</strong> The first uses the rain sentence. The sack at the door (V082) and the three stills of one doorway (V096, V097, V100) are ready-made second and third.</li><li><strong>One real run.</strong> A clip, a rule written from it, a playable version, a re-rendering, and the three compared. This is the experiment the whole bench is drawn around, and it has not been done.</li></ol>
<p>Pages: <a href="table.html">the table</a> · <a href="../film/index.html">the film</a> · <a href="build.html">the bench</a> · <a href="../guide/index.html">the 274 instruments</a> · <a href="../continuum/index.html">the 100 images</a> · <a href="../index.html#experiments">the toys</a>.</p></section></main>''' % (
        len(marks), chains, S["reader_first_choice_hits"][0], S["reader_first_choice_hits"][1], S["neither_hit"], S["break_at_20px"], len(marks), nt[0])
    (out / "amounts.html").write_text(L.page("amounts.html", "What it amounts to", "What In Other Worlds adds up to: one question, five kinds of part, six chains from picture to running toy, and a ledger of what is observed, measured, proposed and run.", amt).replace("<style>", "<style>" + CSS, 1))
    return linked


if __name__ == "__main__":
    print(build())
