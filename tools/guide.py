"""Field guide: all 274 SCIONs at a glance. Generates guide/index.html.

Data: research/scion/scion-register.json (names, sources) and
research/scion/so-what.txt (one hand-written line, one of six mark families and
one of twelve operations per SCION). Icons are drawn here from operation,
family colour and a variation index; they are not generated images.
"""
import html, json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
e = html.escape
INK = "#181815"
FAM = {"1": ("Fiction / Fact", "#b8392b", "what was made, what is claimed, what is evidence"),
       "2": ("Alternity", "#2550cc", "alternatives, rivals, what could have been otherwise"),
       "3": ("Verse / Version", "#7a54a6", "versions, variations, constraints, re-performances"),
       "4": ("Carry Across", "#17705c", "moving between media, machines and materials"),
       "5": ("In Play / Situation", "#b9691c", "acting in something that answers back"),
       "6": ("World / Worlding", "#333a78", "building places and systems that persist")}
OPS = {"probe": "Pokes a system to find out what it really does.",
       "compare": "Sets two things side by side to find the difference.",
       "compile": "Turns a description or a rule into something that runs.",
       "carry": "Moves something from one medium or machine to another.",
       "arrange": "Lets a collection be laid out in more than one way.",
       "trace": "Records who did what, so that it can be checked.",
       "build": "Makes a space, an object or a kit of parts.",
       "loop": "Feeds results back so that the thing changes itself.",
       "play": "Makes something you act in, and it answers.",
       "fork": "Makes several alternatives where there was one.",
       "keep": "Keeps something working after its original support is gone.",
       "score": "One instruction, many performances."}


def glyph(op, col, n):
    s = 'fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"' % INK
    o = []
    if op == "fork":
        k = n + 2
        o.append('<path %s d="M6 24H18"/>' % s)
        for i in range(k):
            y = 8 + i * 32 / (k - 1)
            o.append('<path %s d="M18 24C27 24 27 %.1f 40 %.1f"/>' % (s, y, y))
        o.append('<circle cx="40" cy="8" r="4.5" fill="%s"/>' % col)
    elif op == "compare":
        a = '<circle %s cx="14" cy="24" r="8"/>' % s if n < 2 else '<rect %s x="6" y="16" width="16" height="16"/>' % s
        b = '<rect x="27" y="16" width="16" height="16" fill="%s"/>' % col if n != 1 else '<circle cx="35" cy="24" r="8.5" fill="%s"/>' % col
        o += [a, b, '<path %s d="M24 8V40" stroke-dasharray="2 5"/>' % s]
    elif op == "carry":
        ys = [[24], [17, 31], [13, 24, 35]][n]
        o.append('<path %s d="M24 5V43" stroke-dasharray="3 5"/>' % s)
        for i, y in enumerate(ys):
            o.append('<path %s d="M9 %d H39M33 %d L40 %d L33 %d"/>' % (s, y, y - 5, y, y + 5))
        o.append('<circle cx="8" cy="%d" r="4.5" fill="%s"/>' % (ys[0], col))
    elif op == "keep":
        for i in range(n + 1):
            d = 6 + i * 7
            o.append('<rect %s x="%d" y="%d" width="%d" height="%d"/>' % (s, d, d, 48 - 2 * d, 48 - 2 * d))
        o.append('<circle cx="24" cy="24" r="4.5" fill="%s"/>' % col)
    elif op == "compile":
        k = n + 2
        for i in range(k):
            o.append('<path %s d="M5 %.1fH19"/>' % (s, 24 + (i - (k - 1) / 2) * 7))
        o.append('<path %s d="M22 24H28"/>' % s)
        o.append('<rect x="30" y="14" width="14" height="20" fill="%s"/>' % col)
    elif op == "play":
        o.append('<rect %s x="6" y="8" width="36" height="28" rx="3"/>' % s)
        o.append('<path d="M20 15V29L32 22Z" fill="%s"/>' % col)
        for i in range(n + 1):
            o.append('<circle cx="%d" cy="42" r="2.2" fill="%s"/>' % (24 + (i - n / 2) * 8, INK))
    elif op == "trace":
        k = n + 3
        pts = [(8 + i * 32 / (k - 1), 15 if i % 2 == 0 else 33) for i in range(k)]
        o.append('<path %s d="M%s"/>' % (s, "L".join("%.1f %d" % p for p in pts)))
        for x, y in pts[:-1]:
            o.append('<circle cx="%.1f" cy="%d" r="3.5" fill="%s"/>' % (x, y, INK))
        o.append('<circle cx="%.1f" cy="%d" r="5" fill="%s"/>' % (pts[-1][0], pts[-1][1], col))
    elif op == "arrange":
        cells = [[0, 1, 3, 4, 8], [0, 2, 4, 6, 8], [1, 3, 4, 5, 7]][n]
        for c in cells:
            x, y = 6 + (c % 3) * 13, 6 + (c // 3) * 13
            o.append('<rect x="%d" y="%d" width="10" height="10" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, col if c == 4 else "none", INK))
    elif op == "probe":
        for i in range(n + 1):
            o.append('<circle %s cx="29" cy="24" r="%d"/>' % (s, 8 + i * 5))
        o.append('<path %s d="M3 24H22"/>' % s)
        o.append('<circle cx="29" cy="24" r="4.5" fill="%s"/>' % col)
    elif op == "build":
        k = n + 2
        w = 34 / k
        for i in range(k):
            top = i == k - 1
            o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="2.5"/>' % (7 + i * w * .6, 34 - i * (28 / k), w + 6, 28 / k, col if top else "none", INK))
    elif op == "loop":
        o.append('<path %s d="M24 9A15 15 0 1 1 11 16.5M11 16.5l-1-8M11 16.5l8-1"/>' % s)
        import math
        for i in range(n + 1):
            a = math.radians(60 + i * 90)
            o.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (24 + 15 * math.cos(a), 24 + 15 * math.sin(a), 5 if i == 0 else 3.5, col if i == 0 else INK))
    elif op == "score":
        k = n + 3
        ys = [24 + (i - (k - 1) / 2) * 6 for i in range(k)]
        for y in ys:
            o.append('<path d="M5 %.1fH43" stroke="%s" stroke-width="1.6"/>' % (y, INK))
        for j, x in enumerate((13, 24, 35)):
            o.append('<circle cx="%d" cy="%.1f" r="4" fill="%s"/>' % (x, ys[(j * 2) % k], col if j == 1 else INK))
    return "".join(o)


def icon(op, col, v=0, size=52, title=""):
    rot, n, m = (v % 4) * 90, (v // 4) % 3, (v // 12) % 3
    mark = ['', '<circle cx="44.5" cy="3.5" r="2.2" fill="%s"/>' % INK, '<path d="M39 3.5H46" stroke="%s" stroke-width="2.4"/>' % INK][m]
    return '<svg class="ic" viewBox="0 0 48 48" width="%d" height="%d" role="img" aria-label="%s"><g transform="rotate(%d 24 24)">%s</g>%s</svg>' % (size, size, e(title), rot, glyph(op, col, n), mark)


CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%;scroll-behavior:smooth}
:root{--paper:#f5f2ea;--ink:#181815;--dim:#5d5d55;--line:#cfcabb;--card:#fbf9f3;--mono:ui-monospace,SFMono-Regular,Consolas,monospace;--serif:Georgia,'Times New Roman',serif}
body{margin:0;background:var(--paper);color:var(--ink);font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
a{color:inherit;text-underline-offset:.18em}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #2550cc;outline-offset:2px}
h1,h2,h3,p,ul{margin:0}[hidden]{display:none!important}
.home{display:flex;align-items:center;min-height:46px;padding:8px 16px;background:var(--ink);color:var(--paper);font:700 12px/1.2 var(--mono);letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
.wrap{max-width:1240px;margin:auto;padding:0 clamp(16px,4vw,40px) 70px}
.kick{font:700 12px/1.5 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--dim);margin-top:22px}
h1{font:900 clamp(40px,10vw,96px)/.88 system-ui,sans-serif;letter-spacing:-.05em;text-transform:uppercase;margin:.16em 0 .2em}
.say{font:italic clamp(20px,4.4vw,28px)/1.28 var(--serif);max-width:30ch}.lede{max-width:66ch;margin-top:14px}
h2{font:900 clamp(22px,4.6vw,30px)/1.05 system-ui,sans-serif;letter-spacing:-.03em;text-transform:uppercase;border-top:4px solid var(--ink);padding-top:14px;margin:34px 0 6px}
h2+p{color:var(--dim);font-size:15px;max-width:66ch;margin-bottom:12px}
.ops{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}
.fams{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}
button{font:inherit;color:var(--ink);background:var(--card);border:1px solid var(--ink);border-radius:0;cursor:pointer;text-align:left;min-height:48px;padding:8px 10px}
button[aria-pressed=true]{background:var(--ink);color:var(--paper)}button[aria-pressed=true] .ic{background:var(--paper)}
.op{display:grid;grid-template-columns:44px 1fr;gap:10px;align-items:center}.op b,.fam b{display:block;font:800 16px/1.15 system-ui,sans-serif;text-transform:uppercase;letter-spacing:-.01em}
.op span,.fam span{display:block;font-size:13.5px;line-height:1.3;opacity:.85}.op i,.fam i{font:700 11.5px var(--mono);font-style:normal;opacity:.8}
.fam{border-left:10px solid var(--k)}
.bar{position:sticky;top:0;z-index:5;background:var(--paper);border-bottom:1px solid var(--ink);padding:10px 0;margin-top:26px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.bar input{flex:1 1 200px;min-width:0;font:16px system-ui,sans-serif;min-height:48px;padding:8px 12px;border:2px solid var(--ink);border-radius:0;background:#fff;color:var(--ink)}
.bar button{font-weight:700}.bar output{font:700 12px var(--mono);letter-spacing:.08em;width:100%}
.list{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:10px;margin-top:14px}
.s{display:grid;grid-template-columns:56px 1fr;gap:12px;border:1px solid var(--ink);border-top:6px solid var(--k);background:var(--card);padding:12px;min-width:0}
.ic{display:block;background:#fff;border:1px solid var(--ink)}
.s .id{font:700 11.5px/1.4 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--dim)}.s .id b{color:var(--k)}
.s h3{font:800 16px/1.2 system-ui,sans-serif;margin:2px 0 6px;overflow-wrap:anywhere}
.s .so{font:19px/1.3 var(--serif)}
.s .src{font-size:13.5px;color:var(--dim);margin-top:8px}.s .src a{display:inline-block;padding:6px 0;color:var(--ink);font-weight:700}
.s .src a.run{background:var(--k);color:#fff;padding:6px 10px;text-decoration:none;margin-left:6px}
.note{border-left:5px solid var(--ink);background:#e9e4d6;padding:12px 14px;font-size:15px;margin-top:26px;max-width:76ch}
.empty{padding:30px 0;font:italic 20px var(--serif)}
.op em{font-style:normal}
@media(max-width:560px){.ops,.fams{grid-template-columns:1fr 1fr}.op{grid-template-columns:36px 1fr;gap:8px}.op .ic{width:36px;height:36px}.op em,.fam span{font-size:12.5px}.op b,.fam b{font-size:14px}}
@media(max-width:420px){.list{grid-template-columns:1fr}.s{grid-template-columns:48px 1fr;gap:10px}.s .ic{width:48px;height:48px}}
"""

JS = """const L=[...document.querySelectorAll('.s')],q=document.getElementById('q'),out=document.getElementById('n');let f='',o='';
function apply(){const t=q.value.trim().toLowerCase();let n=0;for(const c of L){const ok=(!f||c.dataset.f===f)&&(!o||c.dataset.o===o)&&(!t||c.dataset.t.includes(t));c.hidden=!ok;n+=ok}
 out.textContent='Showing '+n+' of '+L.length+(f?' · '+document.querySelector('.fam[data-f="'+f+'"] b').textContent:'')+(o?' · '+o:'')+(t?' · “'+t+'”':'');
 document.getElementById('none').hidden=n>0;document.querySelectorAll('.fam').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===f));document.querySelectorAll('.op').forEach(b=>b.setAttribute('aria-pressed',b.dataset.o===o))}
function go(){apply();document.getElementById('bar').scrollIntoView()}
document.querySelectorAll('.fam').forEach(b=>b.onclick=()=>{f=f===b.dataset.f?'':b.dataset.f;go()});
document.querySelectorAll('.op').forEach(b=>b.onclick=()=>{o=o===b.dataset.o?'':b.dataset.o;go()});
q.oninput=apply;document.getElementById('clear').onclick=()=>{f=o='';q.value='';apply()};
if(location.hash.length>1&&!location.hash.startsWith('#S')){const h=location.hash.slice(1);if(document.querySelector('.op[data-o="'+h+'"]'))o=h}
apply();"""


def build():
    import worldtext as W
    reg = json.loads((ROOT / "research/scion/scion-register.json").read_text())
    so = [l.rstrip("\n").split("|", 3) for l in (ROOT / "research/scion/so-what.txt").read_text().splitlines() if l.strip()]
    assert len(so) == len(reg) == 274 and all(int(a[0]) == r["id"] for a, r in zip(so, reg))
    assert all(a[1] in FAM and a[2] in OPS for a in so)
    seen, cards, sigs = defaultdict(int), [], set()
    for (num, fam, op, line), r in zip(so, reg):
        v = seen[(fam, op)]; seen[(fam, op)] += 1
        assert v < 36 and (fam, op, v) not in sigs; sigs.add((fam, op, v))
        name, col, sid = FAM[fam][0], FAM[fam][1], r["site_id"]
        run = '<a class="run" href="../experiments/%s.html">Built · run it →</a>' % W.BUILT[sid] if sid in W.BUILT else ""
        cards.append('<article class="s" id="%s" style="--k:%s" data-f="%s" data-o="%s" data-t="%s">%s<div><p class="id">%s · <b>%s</b> · %s</p><h3>%s</h3><p class="so">%s</p><p class="src">after %s · <a href="../library/scion.html#%s">Full instruction →</a>%s</p></div></article>' % (
            sid, col, fam, op, e((sid + " " + r["scion"] + " " + r["title"] + " " + line + " " + name + " " + op).lower()),
            icon(op, col, v, 56, op + ", " + name), sid, e(name), op, e(r["scion"].title()), e(line), e(r["title"]), sid, run))
    oc, fc = Counter(a[2] for a in so), Counter(a[1] for a in so)
    ops = "".join('<button type="button" class="op" data-o="%s" aria-pressed="false">%s<span><b>%s</b><em>%s</em> <i>%d</i></span></button>' % (k, icon(k, "#8d897c", 0, 44, k), k, e(OPS[k]), oc[k]) for k in OPS)
    fams = "".join('<button type="button" class="fam" data-f="%s" style="--k:%s" aria-pressed="false"><b>%s</b><span>%s <i>%d</i></span></button>' % (k, v[1], e(v[0]), e(v[2]), fc[k]) for k, v in FAM.items())
    page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#181815">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><title>Field guide — 274 SCIONs at a glance · In Other Worlds</title><meta name="description" content="What each of the 274 SCIONs does, in one line, with an icon, a family and an operation.">
<style>%s</style></head><body><a class="home" href="../index.html">&larr; In Other Worlds</a><main class="wrap">
<p class="kick">Field guide · 274 instruments</p><h1>So what?</h1>
<p class="say">One line each. What it does, and which of our systems it belongs to.</p>
<p class="lede">The library holds 274 long instructions. This page brings forward only what each one is for. Every SCION gets one plain sentence, one of the six mark families, one of twelve operations, and an icon drawn from those two. Pick an operation or a family to cut the list down, or search.</p>
<h2>Twelve operations</h2><p>What the instrument does. This sets the shape of the icon.</p><div class="ops">%s</div>
<h2>Six families</h2><p>Which part of the project’s own system it belongs to. This sets the colour.</p><div class="fams">%s</div>
<div class="bar" id="bar"><input id="q" type="search" placeholder="Search 274: try “film”, “undo”, “poem”" aria-label="Search the field guide" autocomplete="off"><button type="button" id="clear">Show all</button><output id="n" aria-live="polite"></output></div>
<div class="list">%s</div><p class="empty" id="none" hidden>Nothing matches. Clear a filter.</p>
<p class="note"><strong>How this was made, and its limits.</strong> The one-line sentences were written in a single pass from each register entry’s stated goal and deliverable. They were not checked against the full instruction text, and none of these instruments has been run except the twelve marked “Built”. The family and operation are one reader’s sorting: many SCIONs could sit in two places, and the sorting can be changed by editing <code>research/scion/so-what.txt</code> and rebuilding. The icons are drawn by rule from operation, family colour and a variation number; they are not generated images and they are not the marks on the plates.</p>
</main><script>%s</script></body></html>
''' % (CSS, ops, fams, "\n".join(cards), JS)
    (ROOT / "guide").mkdir(exist_ok=True)
    (ROOT / "guide/index.html").write_text(page)


if __name__ == "__main__":
    import sys; sys.path.insert(0, str(Path(__file__).parent)); build()
