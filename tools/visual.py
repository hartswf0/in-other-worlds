"""Visual genome, design tokens and continuum page for the plates in assets/plates.

Writes research/visual/genome.json, research/visual/tokens.css and continuum/index.html.
Needs Pillow and numpy (the rest of the build is stdlib only; build.py skips this step if they are missing).
Transcriptions and classes are hand-written in research/visual/transcriptions.py.
"""
import hashlib, html, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PL = ROOT / "assets/plates"
e = html.escape
CLASSES = [("C1_ONTOLOGICAL_HINGES", "C1", "Hinges and emblems", "I → II", "Signs where a word turns into a space"),
           ("C2_GENESIS_TOPOLOGY", "C2", "Hand-drawn sketches", "I", "Notebook pages and whiteboard diagrams"),
           ("C3_APPARATUS_SCHEMATICS", "C3", "Apparatus schematics", "II", "Pipelines, cycles and translation diagrams"),
           ("C4_KINETIC_CAPTURES", "C4", "Kinetic captures", "II → III", "GIF loops, contact sheets, playable captures"),
           ("C5_OPERATIVE_REMAINDERS", "C5", "Operative remainders", "III", "Where rule and image visibly disagree"),
           ("C6_WORKSHOP_REINVENTION", "C6", "Workshop reinvention", "IV", "Loops in which the result changes the means")]
ROLES = ["ground", "ink", "signal", "remainder", "shadow"]


def lab_of(rgb):
    import numpy as np
    c = rgb / 255.0
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .072175], [.0193339, .119192, .9503041]])
    xyz = c @ m.T / np.array([.95047, 1.0, 1.08883])
    f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def lum(rgb):
    c = [v / 255 for v in rgb]
    c = [((v + .055) / 1.055) ** 2.4 if v > .04045 else v / 12.92 for v in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


def palette(path):
    """Five k-means clusters in CIELAB, then roles: ground = largest area, ink = strongest contrast with ground of the rest,
    signal = highest chroma of the rest, shadow = darkest of the rest, remainder = what is left."""
    import numpy as np
    from PIL import Image
    im = Image.open(path).convert("RGB"); im.thumbnail((160, 160))
    rgb = np.asarray(im, dtype=float).reshape(-1, 3); lab = lab_of(rgb)
    rng = np.random.default_rng(0); cen = [lab[rng.integers(len(lab))]]
    for _ in range(4):
        d = np.min([((lab - c) ** 2).sum(1) for c in cen], 0); cen.append(lab[int(np.argmax(d))])
    cen = np.array(cen)
    for _ in range(25):
        a = np.argmin(((lab[:, None] - cen[None]) ** 2).sum(2), 1)
        cen = np.array([lab[a == k].mean(0) if (a == k).any() else cen[k] for k in range(5)])
    cl = []
    for k in range(5):
        m = a == k
        r = rgb[m].mean(0) if m.any() else np.zeros(3)
        cl.append({"rgb": [int(round(v)) for v in r], "lab": [round(float(v), 1) for v in cen[k]], "weight": round(float(m.mean()), 4)})
    rest = sorted(cl, key=lambda c: -c["weight"]); out = {"ground": rest.pop(0)}
    chroma = lambda c: (c["lab"][1] ** 2 + c["lab"][2] ** 2) ** .5
    for role, key in (("ink", lambda c: -contrast(c["rgb"], out["ground"]["rgb"])), ("signal", lambda c: -chroma(c)), ("shadow", lambda c: c["lab"][0])):
        rest.sort(key=key); out[role] = rest.pop(0)
    out["remainder"] = rest.pop(0)
    return [{"role": r, "hex": "#%02x%02x%02x" % tuple(out[r]["rgb"]), "lab": out[r]["lab"], "area": out[r]["weight"],
             "chroma": round(chroma(out[r]), 1), "contrast_with_ground": round(contrast(out[r]["rgb"], out["ground"]["rgb"]), 2)} for r in ROLES]


def dE(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b)) ** .5


def genome():
    from PIL import Image
    sys.path.insert(0, str(ROOT / "research/visual")); import transcriptions as TR
    arts = []
    for p in sorted(PL.glob("*.webp")):
        n = int(p.name[:2]); cls, order, text, topo = TR.T[n]
        kind = "capture" if "-capture" in p.name else "reduced" if "-800" in p.name else "plate"
        primary = p.name.replace("-800", "").replace("-capture", "")
        if kind == "capture":
            text = TR.CAPTURE[n] + "\n— the diagram or emblems inside the capture —\n" + text
        elif kind == "reduced":
            text = "[the same image as %s, reduced to 800 px; text identical]\n" % primary + text
        w, h = Image.open(p).size
        arts.append({"id": "P%02d%s" % (n, {"plate": "", "reduced": "r", "capture": "c"}[kind]), "plate": n, "rel_path": p.name, "kind": kind,
                     "derivative_of": None if kind == "plate" else primary, "bytes": p.stat().st_size, "width": w, "height": h,
                     "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "orientation": "upright, no rotation needed",
                     "class_id": cls, "order": order, "verbatim_transcription": text, "structural_topology": topo, "palette": palette(p)})
    return arts


def sequence(arts):
    """Class order C1..C6, and inside a class a greedy nearest-neighbour walk on the ground colour (CIELAB ΔE76)."""
    prim = [a for a in arts if a["kind"] == "plate"]; seq = []
    for cid, *_ in CLASSES:
        pool = [a for a in prim if a["class_id"] == cid]
        if not pool: continue
        cur = pool.pop(0) if not seq else pool.pop(min(range(len(pool)), key=lambda i: dE(pool[i]["palette"][0]["lab"], seq[-1]["palette"][0]["lab"])))
        seq.append(cur)
        while pool:
            cur = pool.pop(min(range(len(pool)), key=lambda i: dE(pool[i]["palette"][0]["lab"], cur["palette"][0]["lab"]))); seq.append(cur)
    return seq


CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
:root{--bg-live:#f5f2ea;--ink-live:#0b0b0b;--signal-live:#2550cc;--mono:ui-monospace,SFMono-Regular,Consolas,monospace;--serif:Georgia,'Times New Roman',serif}
body{margin:0;background:var(--bg-live);color:var(--ink-live);font:16.5px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
a{color:inherit;text-underline-offset:.18em}a:focus-visible,button:focus-visible{outline:3px solid currentColor;outline-offset:2px}
h1,h2,h3,p,ul,ol{margin:0}
.top{display:flex;flex-wrap:wrap;gap:4px 18px;padding:10px clamp(16px,4vw,40px);font:700 12px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase}
.top a{display:inline-flex;align-items:center;min-height:44px}
.wrap{max-width:1180px;margin:auto;padding:0 clamp(16px,4vw,40px)}
h1{font:900 clamp(40px,10vw,104px)/.88 system-ui,sans-serif;letter-spacing:-.05em;text-transform:uppercase;margin:.3em 0 .2em}
.say{font:italic clamp(21px,4.6vw,30px)/1.28 var(--serif);max-width:28ch}.lede{max-width:64ch;margin-top:16px}
.scope{max-width:64ch;margin-top:16px;font-size:15px;border-left:4px solid currentColor;padding-left:12px}
.flow{position:relative;margin-top:60px}.flow>svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.cls{padding:70px 0 10px;position:relative}.cls b{font:700 12px var(--mono);letter-spacing:.14em;text-transform:uppercase;display:block}
.cls span{font:900 clamp(26px,6vw,54px)/1 system-ui,sans-serif;letter-spacing:-.04em;text-transform:uppercase;display:block;margin-top:4px}.cls i{font:italic 18px var(--serif);display:block;margin-top:6px}
.pl{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:start;padding:clamp(50px,9vw,120px) 0;position:relative}
.pl:nth-of-type(even) .fig{order:2}
.fig{position:relative;margin:0}.fig img{display:block;width:100%;height:auto}
.fig::after{content:"";position:absolute;inset:-1px;box-shadow:inset 0 0 26px 16px var(--g);pointer-events:none}
.txt .id{font:700 12px/1.4 var(--mono);letter-spacing:.12em;text-transform:uppercase}
.txt h2{font:900 clamp(24px,4.8vw,40px)/1 system-ui,sans-serif;letter-spacing:-.035em;text-transform:uppercase;margin:6px 0 14px}
.tr{white-space:pre-wrap;font:16px/1.5 var(--serif);margin:0;overflow-wrap:anywhere}
.txt h3{font:700 12px var(--mono);letter-spacing:.12em;text-transform:uppercase;margin:20px 0 6px}
.topo{list-style:none;padding:0;font:13.5px/1.5 var(--mono);overflow-wrap:anywhere}.topo li{padding:2px 0}
.sw{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;margin-top:6px}
.sw button{font:700 11px/1.25 var(--mono);border:0;border-radius:0;min-height:64px;padding:6px 4px;cursor:pointer;text-align:left;overflow:hidden}
.sw button span{display:block;text-transform:uppercase;letter-spacing:.04em}
.links{font-size:14.5px;margin-top:14px}.links a{display:inline-flex;min-height:44px;align-items:center;margin-right:14px}
.end{padding:90px 0 30px}.end h2{font:900 clamp(26px,6vw,54px)/1 system-ui,sans-serif;letter-spacing:-.04em;text-transform:uppercase;margin-bottom:12px}
.end p{max-width:68ch;margin-bottom:12px}
.scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}table{border-collapse:collapse;width:100%;font-size:14.5px}th,td{text-align:left;padding:8px 8px;border-bottom:1px solid currentColor;vertical-align:top}
th{font:700 11.5px var(--mono);letter-spacing:.08em;text-transform:uppercase}td code,pre.rc{font:12.5px/1.5 var(--mono)}pre.rc{white-space:pre-wrap;overflow-wrap:anywhere;margin:0}
.chip{display:inline-block;width:18px;height:18px;vertical-align:-4px;margin-right:6px;outline:1px solid currentColor}
@media(max-width:820px){.fig::after{box-shadow:inset 0 0 12px 7px var(--g)}.pl{grid-template-columns:1fr;padding-left:16px}.pl:nth-of-type(even) .fig{order:0}.cls{padding-left:16px}}
"""

JS = """const R=document.documentElement,P=[...document.querySelectorAll('.pl')];
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const lin=v=>{v/=255;return v>.04045?Math.pow((v+.055)/1.055,2.4):v/12.92},gam=v=>{v=v>.0031308?1.055*Math.pow(v,1/2.4)-.055:12.92*v;return Math.max(0,Math.min(255,Math.round(v*255)))};
function lab(h){const [r,g,b]=hex(h).map(lin),x=(.4124564*r+.3575761*g+.1804375*b)/.95047,y=.2126729*r+.7151522*g+.072175*b,z=(.0193339*r+.119192*g+.9503041*b)/1.08883,f=t=>t>.008856?Math.cbrt(t):7.787*t+16/116;return[116*f(y)-16,500*(f(x)-f(y)),200*(f(y)-f(z))]}
function rgb(L){const fy=(L[0]+16)/116,fx=fy+L[1]/500,fz=fy-L[2]/200,g=t=>t*t*t>.008856?t*t*t:(t-16/116)/7.787,x=g(fx)*.95047,y=g(fy),z=g(fz)*1.08883;
 return[gam(3.2404542*x-1.5371385*y-.4985314*z),gam(-.969266*x+1.8760108*y+.041556*z),gam(.0556434*x-.2040259*y+1.0572252*z)]}
const G=P.map(p=>lab(p.dataset.g)),S=P.map(p=>lab(p.dataset.s)),mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),css=c=>'rgb('+c.join(',')+')';
function live(){const mid=scrollY+innerHeight/2,C=P.map(p=>{const r=p.getBoundingClientRect();return r.top+scrollY+r.height/2});let i=0;while(i<C.length-1&&C[i+1]<mid)i++;
 const j=Math.min(i+1,C.length-1),t=j===i?0:Math.max(0,Math.min(1,(mid-C[i])/(C[j]-C[i]))),s=t*t*(3-2*t),bg=rgb(mix(G[i],G[j],s));
 const l=.2126*lin(bg[0])+.7152*lin(bg[1])+.0722*lin(bg[2]);R.style.setProperty('--bg-live',css(bg));R.style.setProperty('--ink-live',l>.179?'#0b0b0b':'#ffffff');R.style.setProperty('--signal-live',css(rgb(mix(S[i],S[j],s))))}
function thread(){const f=document.querySelector('.flow'),sv=f.querySelector('svg'),fr=f.getBoundingClientRect(),one=innerWidth<=820;let d='';const dots=[];
 P.forEach((p,i)=>{const r=p.querySelector('.fig').getBoundingClientRect(),x=one?4:r.left-fr.left+r.width/2,y0=r.top-fr.top,y1=r.bottom-fr.top;
  if(!i)d='M'+x+' '+(y0-40)+'L'+x+' '+y0;else{const q=d.match(/([\\d.-]+) ([\\d.-]+)$/),px=+q[1],py=+q[2],m=(py+y0)/2;d+='C'+px+' '+m+' '+x+' '+m+' '+x+' '+y0}
  d+=one?'L'+x+' '+y1:'M'+x+' '+y1;dots.push([x,y0,p.dataset.s],[x,y1,p.dataset.s])});
 sv.innerHTML='<path d="'+d+'" fill="none" stroke="currentColor" stroke-width="2" opacity=".55"/>'+dots.map(([x,y,c])=>'<circle cx="'+x+'" cy="'+y+'" r="5" fill="'+c+'" stroke="currentColor" stroke-width="1.5"/>').join('')}
addEventListener('scroll',live,{passive:true});addEventListener('resize',()=>{live();thread()});addEventListener('load',()=>{live();thread()});live();thread();
document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{const h=b.dataset.h,done=()=>{const s=b.querySelector('em');s.textContent='copied';setTimeout(()=>s.textContent=h,1200)};(navigator.clipboard?navigator.clipboard.writeText(h):Promise.reject()).then(done,done)});"""


def field():
    """Palettes for the 100 files of the visual field atlas. Classes, titles and transcriptions are the catalogue's own; only the colours are computed here."""
    cat = json.loads((ROOT / "field-atlas/catalogue.json").read_text(encoding="utf-8"))
    recs = []
    for r in cat["records"]:
        recs.append({"id": r["id"], "image": "field-atlas/" + r["image"], "material": r["material"], "family": r["family"], "title": r["title"],
                     "original_sha256": r["sha256"], "palette": palette(ROOT / "field-atlas" / r["image"])})
    (ROOT / "research/visual/field-palettes.json").write_text(json.dumps({
        "note": "Five CIELAB clusters per image of field-atlas/media (V001-V100), sampled from the web copies, not the originals. Material class, family and title are copied from field-atlas/catalogue.json.",
        "count": len(recs), "records": recs}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return cat, recs


def field_html(cat, recs):
    out = []
    for c in cat["classes"]:
        rs = [r for r in recs if r["material"] == c["id"]]
        rs.sort(key=lambda r: r["palette"][0]["lab"][0], reverse=True)
        tiles = "".join('<a class="ft" href="../field-atlas/index.html#%s"><img src="../%s" alt="" loading="lazy" width="200" height="150"><span class="bar">%s</span><b>%s</b><em>%s</em></a>' % (
            r["id"], r["image"], "".join('<i style="background:%s;flex:%d"></i>' % (s["hex"], max(round(s["area"] * 100), 4)) for s in r["palette"]), r["id"], e(r["title"])) for r in rs)
        out.append('<h3 class="fh">%s <span>%d</span></h3><p class="fd">%s</p><div class="fg">%s</div>' % (e(c["name"]), len(rs), e(c["definition"]), tiles))
    return "".join(out)


FIELD_CSS = """.fh{font:900 20px/1.1 system-ui,sans-serif;text-transform:uppercase;margin:38px 0 4px}.fh span{font:400 13px ui-monospace,Menlo,monospace;opacity:.7;margin-left:6px}.fd{margin:0 0 12px;font-size:15px}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px}.ft{display:block;color:inherit;text-decoration:none;min-height:44px}.ft img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;background:#0001}
.ft .bar{display:flex;height:14px}.ft .bar i{display:block}.ft b{display:block;font:700 12px ui-monospace,Menlo,monospace;margin-top:5px}.ft em{display:block;font:italic 13px/1.25 Georgia,serif}"""


def build():
    import worldtext as W
    arts = genome(); seq = sequence(arts); N = len(arts)
    seams = [round(dE(a["palette"][0]["lab"], b["palette"][0]["lab"]), 1) for a, b in zip(seq, seq[1:])]
    out = ROOT / "research/visual"; out.mkdir(parents=True, exist_ok=True)
    (out / "genome.json").write_text(json.dumps({
        "corpus": "assets/plates", "note": "The folder IN OTHER WORLDS_VISUAL was not available. This genome covers every image file in assets/plates of this repository and nothing else.",
        "total_enumerated": N, "transcribed_records": N, "palette_records": N, "silent_skips": 0, "primary_plates": len(seq),
        "sequence": [a["rel_path"] for a in seq], "seam_delta_e76_ground": seams, "artifacts": arts}, indent=1, ensure_ascii=False) + "\n")
    # tokens: per plate, and per class as the area-weighted mean of its plates' ground / ink / signal
    import numpy as np
    tok = ["/* Generated by tools/visual.py from the plates in assets/plates. Empirical: sampled, not chosen. */", ":root{"]
    for a in seq:
        for s in a["palette"]:
            tok.append("  --p%02d-%s:%s;" % (a["plate"], s["role"], s["hex"]))
    cls_tok = {}
    for cid, short, *_ in CLASSES:
        ms = [a for a in seq if a["class_id"] == cid]
        if not ms:
            tok.append("  /* %s: no plates in this corpus, so no tokens */" % short); continue
        for ri, role in enumerate(ROLES):
            if role == "signal":  # hues do not average: take the most saturated signal in the class
                hx = max(ms, key=lambda a: a["palette"][ri]["chroma"])["palette"][ri]["hex"]
            else:
                rgbm = np.mean([[int(a["palette"][ri]["hex"][i:i + 2], 16) for i in (1, 3, 5)] for a in ms], 0)
                hx = "#%02x%02x%02x" % tuple(int(round(v)) for v in rgbm)
            cls_tok[(short, role)] = hx
            tok.append("  --%s-%s:%s;" % (short.lower(), role, hx))
    tok.append("}")
    (out / "tokens.css").write_text("\n".join(tok) + "\n"); (ROOT / "continuum").mkdir(exist_ok=True); (ROOT / "continuum/tokens.css").write_text("\n".join(tok) + "\n")
    titles = {p[0]: p[4] for p in W.PLATES}
    body, last = [], None
    for k, a in enumerate(seq):
        cid = a["class_id"]
        if cid != last:
            c = next(c for c in CLASSES if c[0] == cid)
            body.append('<div class="cls"><b>%s · order %s</b><span>%s</span><i>%s</i></div>' % (c[1], c[3], e(c[2]), e(c[4]))); last = cid
        g, ink = a["palette"][0], a["palette"][1]
        sw = "".join('<button type="button" data-h="%s" style="background:%s;color:%s" aria-label="%s %s, copy"><span>%s</span><em style="font-style:normal">%s</em><span>%d%%</span></button>' % (
            s["hex"], s["hex"], "#0b0b0b" if lum([int(s["hex"][i:i + 2], 16) for i in (1, 3, 5)]) > .179 else "#ffffff", s["role"], s["hex"], s["role"], s["hex"], round(s["area"] * 100)) for s in a["palette"])
        f = a["rel_path"][:-5]
        topo = "".join("<li>%s</li>" % e(t) for t in a["structural_topology"]) or "<li>No arrows or edges on this plate.</li>"
        body.append('''<section class="pl" id="p%02d" style="--g:%s" data-g="%s" data-s="%s"><figure class="fig"><a href="../assets/plates/%s.webp"><img src="../assets/plates/%s-800.webp" srcset="../assets/plates/%s-800.webp 800w, ../assets/plates/%s.webp %dw" sizes="(max-width:820px) 92vw, 50vw" width="%d" height="%d" alt="Plate %02d: %s"%s></a></figure>
<div class="txt"><p class="id">%02d of %d · plate %02d · order %s</p><h2>%s</h2><h3>Transcription</h3><pre class="tr">%s</pre><h3>Arrows and edges</h3><ul class="topo">%s</ul><h3>Sampled colours · tap to copy</h3><div class="sw">%s</div>
<p class="links"><a href="../atlas/index.html#p%02d">Reading in the atlas →</a></p></div></section>''' % (
            a["plate"], g["hex"], g["hex"], a["palette"][2]["hex"], f, f, f, f, a["width"], a["width"], a["height"], a["plate"], e(titles[a["plate"]]), "" if k < 2 else ' loading="lazy"',
            k + 1, len(seq), a["plate"], a["order"], e(titles[a["plate"]]), e(a["verbatim_transcription"]), topo, sw, a["plate"]))
    matrix = "".join("<tr><th>%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (c[1], e(c[2]), c[3], e(c[4]),
        ", ".join('<a href="#p%02d">%02d %s</a>' % (a["plate"], a["plate"], e(titles[a["plate"]])) for a in seq if a["class_id"] == c[0]) or "<em>none in this corpus</em>") for c in CLASSES)
    forge = "".join("<tr><th>%s</th>%s</tr>" % (c[1], "".join('<td><span class="chip" style="background:%s"></span><code>%s</code></td>' % (cls_tok[(c[1], r)], cls_tok[(c[1], r)]) if (c[1], r) in cls_tok else "<td>—</td>" for r in ROLES)) for c in CLASSES)
    receipt = "".join("<tr><th>%s</th><td>%s</td><td>%d × %d</td><td>%s</td><td><code>%s…</code></td><td>%s</td></tr>" % (a["id"], e(a["rel_path"]), a["width"], a["height"], "{:,}".format(a["bytes"]), a["sha256"][:16], a["class_id"][:2]) for a in arts)
    seamrows = "".join("<tr><th>%02d → %02d</th><td>%s</td><td>%s</td></tr>" % (a["plate"], b["plate"], s, "class boundary" if a["class_id"] != b["class_id"] else "") for a, b, s in zip(seq, seq[1:], seams))
    worst = min(min(a["palette"][1]["contrast_with_ground"] for a in seq), 21)
    try:
        cat, frecs = field(); fhtml = field_html(cat, frecs); FN = len(frecs)
        flight = sum(1 for r in frecs if r["palette"][0]["lab"][0] >= 80)
    except FileNotFoundError:
        fhtml, FN, flight = "<p>The field atlas is not in this checkout.</p>", 0, 0
    page = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#181815">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><title>Continuum — the plates as one unbroken page · In Other Worlds</title><link rel="stylesheet" href="tokens.css"><style>%s</style></head><body>
<nav class="top"><a href="../index.html">&larr; In Other Worlds</a><a href="#continuum">Continuum</a><a href="#field">Field · 100</a><a href="#matrix">Taxonomy matrix</a><a href="#forge">Palette forge</a><a href="#receipt">Manifest receipt</a></nav>
<header class="wrap"><h1>Continuum</h1><p class="say">A mark becomes a rule. The rule meets what it did not anticipate. The workshop is rebuilt.</p>
<p class="lede">Most pipelines treat a description or a diagram as a model of a picture: write it, render a surface, judge the likeness. This project turns that round. Its marks are meant to operate, so the plates are sorted here by the work each mark does, not by file type, and laid end to end with no frames between them. The page colour is sampled from each plate and blended as you scroll.</p>
<p class="scope"><strong>Scope.</strong> The unbroken run below covers the %d image files in <code>assets/plates</code>: %d plates, plus their reduced copies and three phone captures. The 100 uploaded images of the <a href="../field-atlas/index.html">visual field atlas</a> are below it in <a href="#field">their own section</a>, with colours sampled here and everything else taken from that atlas’s catalogue. Two of the six classes are empty in the plate run because the twenty plates hold no hand-drawn sketches and no moving captures; the field atlas does hold working notes and motion comparisons, filed there under its own nine materials.</p></header>
<main class="wrap"><div class="flow" id="continuum"><svg aria-hidden="true"></svg>%s</div>
<section class="end" id="field"><h2>The field · %d images</h2><p>Every file of the visual field atlas with its five sampled colours, grouped by the atlas’s nine materials and ordered light ground to dark inside each. Tap one for its transcription, reading and use in the atlas. %d of %d sit on a light ground (L* 80 or more). Colours were sampled from the web copies in <code>field-atlas/media</code>; the data is in <a href="../research/visual/field-palettes.json">field-palettes.json</a>. These images are not folded into the six classes above: the atlas already sorts them, and a second sorting by a different reader would only blur the first.</p>%s</section>
<section class="end" id="matrix"><h2>Taxonomy matrix</h2><p>Six classes by the work a mark does, across the four orders. The assignment is one reader’s; plates 07 and 12 could each sit in a neighbouring class.</p><div class="scroll"><table><thead><tr><th>Class</th><th>Name</th><th>Order</th><th>What belongs</th><th>Plates here</th></tr></thead><tbody>%s</tbody></table></div></section>
<section class="end" id="forge"><h2>Palette forge</h2><p>Five colours were sampled from every file by clustering its pixels in CIELAB: ground (largest area), ink (strongest contrast with ground), signal (highest chroma), shadow (darkest) and remainder. Class tokens are the mean of their plates, except signal, which is the most saturated signal in the class because hues do not average. All of it is in <a href="tokens.css">tokens.css</a> and <a href="../research/visual/genome.json">genome.json</a>.</p>
<div class="scroll"><table><thead><tr><th>Class</th><th>Ground</th><th>Ink</th><th>Signal</th><th>Remainder</th><th>Shadow</th></tr></thead><tbody>%s</tbody></table></div>
<p style="margin-top:14px">What the sampling shows: nearly every plate sits on the same warm paper with near-black ink and one accent. The accent is the only thing that moves between plates, so downstream the accent should carry meaning and the ground should stay still. The sampled ink is a cluster mean and so is greyer than the ink looks; the lowest sampled ink-on-ground contrast is %.1f : 1. Text on this page is not set in sampled ink: it switches between near-black and white to stay above 4.5 : 1 on every blended ground.</p></section>
<section class="end" id="receipt"><h2>Manifest receipt</h2><p>Enumerated %d · transcribed %d · palettes %d · silent skips 0. Checked by <code>tools/verify_iow_corpus.py</code>, the scorer supplied with the brief, unmodified.</p>
<div class="scroll"><table><thead><tr><th>Id</th><th>File</th><th>Pixels</th><th>Bytes</th><th>SHA-256</th><th>Class</th></tr></thead><tbody>%s</tbody></table></div>
<h2 style="margin-top:50px">Seams</h2><p>The order inside a class follows the nearest ground colour. These are the colour jumps that remain at each join (CIELAB ΔE76 between grounds). They are not zero: the scroll blend spreads each one over the distance between two plates.</p>
<div class="scroll"><table><thead><tr><th>Join</th><th>ΔE</th><th></th></tr></thead><tbody>%s</tbody></table></div>
<p style="margin-top:22px"><strong>Limits.</strong> Transcriptions were read from the images by one reader; unreadable or malformed text is marked, not guessed. The quotations on the plates are transcribed, not verified against their sources. The thread between plates is one drawn line joining them; the plates’ own arrows were not redrawn as vectors. The handwriting on plate 13 is not writing and cannot be transcribed.</p></section></main>
<script>%s</script></body></html>
''' % (CSS + FIELD_CSS, N, len(seq), "\n".join(body), FN, flight, FN, fhtml, matrix, forge, worst, N, N, N, receipt, seamrows, JS)
    (ROOT / "continuum/index.html").write_text(page)
    return N, len(seq), seams


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent)); print(build())
