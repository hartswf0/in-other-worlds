#!/usr/bin/env python3
"""Build step for the In Other Worlds static site. Idempotent; standard library only.

    python3 tools/build.py

1. Renders theory/*.md to phone-readable theory/*.html.
2. Injects a small, clearly marked mobile layer (home link, touch targets,
   readable type, reader dock, swipe) into the self-contained readers.
   Everything between IOW-MOBILE markers can be stripped to recover the
   original bytes.
3. Regenerates manifest.json (sizes and SHA-256).
"""
import hashlib, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S, E = "<!--IOW-MOBILE:start-->", "<!--IOW-MOBILE:end-->"
STRIP = re.compile(re.escape(S) + r".*?" + re.escape(E), re.S)

HOME = '<a class="iow-home" href="../index.html">&larr; In Other Worlds</a>'
BASE_CSS = """
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
.iow-home{display:flex;align-items:center;min-height:44px;padding:8px 16px;background:#28382f;color:#f3ebd7!important;
font:700 12px/1.2 ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
.iow-home:focus-visible{outline:3px solid #e5c483;outline-offset:-4px}
.iow-dock{display:none}
@media print{.iow-home,.iow-dock{display:none!important}}
"""
DOCK_CSS = """
@media(max-width:700px){
.iow-dock.on{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:20;gap:8px;padding:8px 12px calc(8px + env(safe-area-inset-bottom));
background:rgba(40,56,47,.96);box-shadow:0 -1px 0 rgba(0,0,0,.25)}
.iow-dock button{flex:1;min-height:44px;font:600 14px system-ui,sans-serif;color:#f3ebd7;background:transparent;border:1px solid #6f8274;border-radius:5px;padding:6px}
.iow-dock button:active{background:#3c5145}
}
"""
DOCK_JS = """
(function(){var mq=matchMedia('(max-width:700px)'),list=document.getElementById('sites'),aside=document.querySelector('aside'),
reader=document.querySelector('%(reader)s');if(!list||!aside||!reader)return;
var dock=document.createElement('div');dock.className='iow-dock';dock.setAttribute('role','toolbar');dock.setAttribute('aria-label','Reader navigation');
[['prev','\\u2039 Previous'],['list','Sites'],['next','Next \\u203a']].forEach(function(p){var b=document.createElement('button');b.type='button';b.dataset.a=p[0];b.textContent=p[1];dock.appendChild(b)});
document.body.appendChild(dock);
function find(a){var id=document.getElementById(a);if(id)return id;var t=a==='prev'?'Previous':'Next';
return Array.prototype.filter.call(reader.querySelectorAll('button'),function(b){return b.textContent===t})[0]}
function top(el){el.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'})}
dock.addEventListener('click',function(e){var a=e.target.dataset.a;if(!a)return;if(a==='list'){top(aside);return}
var b=find(a);if(b&&!b.disabled){b.click();reader.scrollIntoView()}});
list.addEventListener('click',function(e){if(mq.matches&&e.target.closest('button'))setTimeout(function(){top(reader)},0)});
function sync(){dock.classList.toggle('on',aside.getBoundingClientRect().bottom<80)}
addEventListener('scroll',sync,{passive:true});addEventListener('resize',sync);sync();})();
"""

EXC_CSS = DOCK_CSS + """
@media(max-width:700px){
input,select{font-size:16px;min-height:44px}
#sites{max-height:38vh}
#sites button{font-size:15px;padding:12px 8px;min-height:44px}
.bar button{min-height:44px;font-size:14px;padding:8px 12px}
pre{font-size:13px}
.tag,.status,#count,header p{font-size:12px}
main{padding-bottom:88px}
}
"""
ANA_CSS = DOCK_CSS + """
@media(max-width:700px){
aside input,aside select{font-size:16px;min-height:44px}
#sites{max-height:38vh}
.site{font-size:15px;padding:11px 10px;min-height:44px}
.tabs button,.nav button{min-height:44px;padding:8px 14px}
.kicker,.count,.metrics span,.site span:first-child,footer{font-size:12px}
.sources{font-size:13px}
article{padding-bottom:88px}
}
"""
SCION_CSS = """
@media(max-width:700px){
header{padding:18px 16px 14px}h1{font-size:28px}
main{padding:12px}
.controls input{min-width:0;flex:1 1 100%}
.controls select{flex:1}
.controls input,.controls select,.controls button{min-height:46px}
.record{min-height:0;padding:15px}
dialog{width:100vw;max-width:100vw;height:100dvh;max-height:100dvh;margin:0;border:0;border-radius:0}
.toolbar{padding:8px;gap:6px}
.toolbar button{min-height:44px;padding:8px 12px;font-size:14px}
article{padding:16px 16px 40px}
article pre,article code{white-space:pre-wrap;overflow-wrap:anywhere}
}
"""
SCION_JS = """
(function(){function go(){var m=/^#(S\\d{3})$/.exec(location.hash);if(!m)return;var r=Array.prototype.filter.call(document.querySelectorAll('.record'),function(b){return b.textContent.trim().indexOf(m[1])===0})[0];if(r)r.click()}
addEventListener('hashchange',go);setTimeout(go,0);})();
"""
CRATE_CSS = """
.shell{padding-left:max(clamp(16px,4vw,64px),env(safe-area-inset-left));padding-right:max(clamp(16px,4vw,64px),env(safe-area-inset-right))}
@media(max-width:620px){.shell{padding-left:max(13px,env(safe-area-inset-left));padding-right:max(13px,env(safe-area-inset-right))}}
@media(max-width:620px){
.brand,.edition,.hero-note,.field label,.reader-nav .counter,.reader-actions .note-state,.source-list .mono{font-size:11px}
.sleeve-top,.status{font-size:10.5px}
.hero p{font-size:15px}
.toggle,.quiet{font-size:12px;min-height:40px;padding:6px 10px}
.record-info{font-size:12px}
.reader-nav button,.reader-tabs button{min-height:40px}
.reader-actions button{min-height:40px;font-size:12px}
dialog{padding-bottom:env(safe-area-inset-bottom)}
}
@media(max-width:350px){.sleeve{aspect-ratio:auto;min-width:0}}
"""
EXP_CSS = """
@media(max-width:520px){
.controls button{font-size:13px;padding:9px 11px;min-height:44px}
#play{min-height:44px;min-width:64px}
.worlds p{font-size:11px;min-height:50px}
.bit{font-size:11px}
.worlds h2{font-size:11px}
.small,pre{font-size:13px}
.timeline input{min-height:44px}
summary{min-height:44px;display:flex;align-items:center}
}
"""
DECK_CSS = """
@media screen{.slide:not(.active){display:none!important}.slide.active{display:flex!important}
section.slide{margin:0;gap:0;width:auto;max-width:none;max-height:none}.slide>main{flex:1 0 auto}}
nav .iow-back{display:inline-flex;align-items:center;justify-content:center;min-width:42px;height:40px;border:1px solid #34545a;border-radius:5px;background:#102b34;color:#f4f0de;font-size:17px}
nav .iow-back:hover{text-decoration:none}
@media(max-width:760px){
nav{gap:6px;padding:8px 10px}
nav button,nav select{min-height:40px;padding:8px 11px}
nav select{font-size:16px}
#count{font-size:12px}
.micro,.demo .micro,.rule b{font-size:11px}
header{font-size:11px;gap:10px}
.slide footer{font-size:12px;gap:2px;padding-top:14px}
.slide footer a{display:inline-block;padding:8px 0}
.slide footer small,.demo .micro,.slide small{font-size:11px}
.tag{font-size:11px}
.tile small,.demo article span{font-size:12px}
}
@media(max-width:760px) and (orientation:portrait){
.catalog,.demo,.ecosystem{grid-template-columns:1fr 1fr}
.linkgrid{grid-template-columns:1fr}
.linkgrid a{font-size:16px;padding:16px}
.diagram{max-width:100%}
.auditgrid{gap:4px}
.rows article{padding:12px}
.swarm article,.roles article,.ecosystem article,.status article{padding:12px}
.stat{font-size:54px}
.slide strong{font-size:17px}
.rows span,.roles span,.swarm span{font-size:14px}
}
@media(max-width:480px) and (orientation:portrait){.ecosystem,.demo{grid-template-columns:1fr}#full{display:none}}
"""
DECK_JS = """
(function(){var nav=document.querySelector('nav');if(nav){var a=document.createElement('a');a.className='iow-back';a.href='../index.html';a.setAttribute('aria-label','Back to In Other Worlds');a.textContent='\\u2302';nav.insertBefore(a,nav.firstChild)}
var f=document.getElementById('full');if(f&&!document.documentElement.requestFullscreen)f.hidden=true;
var x0=null,y0=0;document.addEventListener('touchstart',function(e){if(e.touches.length!==1||e.target.closest('nav')){x0=null;return}x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
document.addEventListener('touchend',function(e){if(x0===null)return;var t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;x0=null;
if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy)){var b=document.getElementById(dx<0?'next':'prev');if(b)b.click()}},{passive:true});})();
"""

PAGES = {
    "library/excavations.html": (EXC_CSS, DOCK_JS % {"reader": "#main"}, True),
    "library/excavations-v1.html": (EXC_CSS, DOCK_JS % {"reader": "#main"}, True),
    "library/excavations-v2.html": (EXC_CSS, DOCK_JS % {"reader": "#main"}, True),
    "library/analyses.html": (ANA_CSS, DOCK_JS % {"reader": "#reader"}, True),
    "library/scion.html": (SCION_CSS, SCION_JS, True),
    "library/crate.html": (CRATE_CSS, "", True),
    "experiments/operative-equivalence.html": (EXP_CSS, "", True),
    "works/contaminant-presentation.html": (DECK_CSS, DECK_JS, False),
}


def inject(path, css, js, home):
    p = ROOT / path
    t = STRIP.sub("", p.read_text(encoding="utf-8"))
    if home:
        m = re.search(r"<body[^>]*>", t) if "<body" in t[:200000] else None
        at = m.end() if m else t.index("<header")
        t = t[:at] + S + HOME + E + t[at:]
    block = S + "<style>" + BASE_CSS + css + "</style>" + ("<script>" + js + "</script>" if js else "") + E
    at = t.rfind("</body>")
    t = t[:at] + block + t[at:] if at != -1 else t + block
    p.write_text(t, encoding="utf-8")


# ---------- theory pages ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)


def md(text):
    out, lst = [], None
    def close():
        nonlocal lst
        if lst:
            out.append("</%s>" % lst); lst = None
    for line in text.splitlines():
        line = line.rstrip()
        h = re.match(r"(#{1,3}) (.*)", line)
        o = re.match(r"\d+\. (.*)", line)
        u = re.match(r"- (.*)", line)
        if not line:
            close()
        elif h:
            close(); n = len(h.group(1)); out.append("<h%d>%s</h%d>" % (n, inline(h.group(2)), n))
        elif o or u:
            kind = "ol" if o else "ul"
            if lst != kind:
                close(); out.append("<%s>" % kind); lst = kind
            out.append("<li>%s</li>" % inline((o or u).group(1)))
        else:
            close(); out.append("<p>%s</p>" % inline(line))
    close()
    return "\n".join(out)


THEORY = [("manifesto", "Manifesto"), ("argument", "Argument and outline"), ("notebook", "Theory notebook"), ("SCION_000", "SCION 000")]
THEORY_EXTRA = '<a href="../atlas/index.html">Plate atlas</a>'
THEORY_CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
body{margin:0;background:#f2efe5;color:#252a24;font:17px/1.62 Georgia,'Times New Roman',serif}
a{color:inherit;text-underline-offset:.18em}a:focus-visible{outline:3px solid #a14c28;outline-offset:3px}
.iow-home{display:flex;align-items:center;min-height:44px;padding:8px 16px;background:#28382f;color:#f3ebd7;font:700 12px/1.2 ui-monospace,SFMono-Regular,Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;text-decoration:none}
nav{display:flex;flex-wrap:wrap;gap:6px 18px;max-width:720px;margin:auto;padding:10px 20px;border-bottom:1px solid #acac99;font:13px/1.2 system-ui,sans-serif}
nav a{display:inline-flex;align-items:center;min-height:44px}nav a[aria-current=page]{font-weight:700;text-decoration:none}
main{max-width:720px;margin:auto;padding:26px 20px 56px;overflow-wrap:break-word}
h1{font:clamp(34px,8vw,56px)/1 Georgia,serif;letter-spacing:-.045em;margin:.3em 0 .5em}
h2{font:clamp(23px,5vw,30px)/1.15 Georgia,serif;letter-spacing:-.02em;margin:1.7em 0 .5em;padding-top:.9em;border-top:1px solid #acac99}
h1+h2{border:0;padding:0;margin-top:0;color:#555d52;font-style:italic}
h3{font:700 12px/1.4 ui-monospace,monospace;letter-spacing:.13em;text-transform:uppercase;color:#696c60;margin:2em 0 .6em}
p{margin:0 0 1em}ol,ul{padding-left:1.3em;margin:0 0 1em}li{margin-bottom:.7em}
.manifesto p{font-size:clamp(20px,5vw,26px);line-height:1.38}
footer{max-width:720px;margin:auto;padding:0 20px 40px;font:13px/1.5 system-ui,sans-serif;color:#5b6056}
footer a{display:inline-flex;align-items:center;min-height:44px;margin-right:16px}
@media(prefers-color-scheme:dark){body{background:#1d231f;color:#e9e5d6}nav,h2{border-color:#414b42}h1+h2,h3,footer{color:#aab1a3}}
@media print{.iow-home,nav,footer{display:none}body{background:#fff;color:#000}}"""


def theory():
    for slug, title in THEORY:
        body = md((ROOT / "theory" / (slug + ".md")).read_text(encoding="utf-8"))
        links = "".join('<a href="%s.html"%s>%s</a>' % (s, ' aria-current="page"' if s == slug else "", t) for s, t in THEORY) + THEORY_EXTRA
        page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '<meta name="theme-color" content="#28382f"><link rel="icon" href="../favicon.svg" type="image/svg+xml">'
                '<title>%s — In Other Worlds</title><style>%s</style></head><body>'
                '<a class="iow-home" href="../index.html">&larr; In Other Worlds</a>'
                '<nav aria-label="Theory">%s</nav><main%s>\n%s\n</main>'
                '<footer><a href="../index.html">In Other Worlds</a><a href="../library/crate.html">Crate Digger</a><a href="../library/scion.html">SCION library</a></footer>'
                '</body></html>\n') % (title, THEORY_CSS, links, ' class="manifesto"' if slug == "manifesto" else "", body)
        (ROOT / "theory" / (slug + ".html")).write_text(page, encoding="utf-8")


def manifest():
    old = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    files = []
    for p in sorted(ROOT.rglob("*")):
        rel = p.relative_to(ROOT).as_posix()
        if not p.is_file() or rel.startswith(".git/") or rel == "manifest.json":
            continue
        b = p.read_bytes()
        files.append({"path": rel, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    old["files"] = files
    (ROOT / "manifest.json").write_text(json.dumps(old, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import worldtext; worldtext.build()
    import guide; guide.build()
    try:
        import marks; marks.build()
        import visual; visual.build()
        import design; design.build()
        import visual_language; visual_language.write_pages()
        import bench; bench.build()
        import language; language.build()
        import table; table.build()
        import textures; textures.build()
        import icons; icons.build()
        import clipmap; clipmap.build()
        import openings; openings.build()
        import families; families.build()
        import disassemble; disassemble.build()
    except ImportError as err:
        print('skipped marks, continuum and design language (needs Pillow and numpy):', err)
    theory()
    for path, (css, js, home) in PAGES.items():
        inject(path, css, js, home)
    manifest()
    print("built: %d theory pages, %d readers patched" % (len(THEORY), len(PAGES)))
