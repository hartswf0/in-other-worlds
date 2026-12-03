#!/usr/bin/env python3
"""Families: the small cut pieces of all 100 images grouped by what CLIP sees in each one. Reads research/visual/families.json
(tools/segment.py units + tools/ml/clipseg.mjs + tools/segment.py families). Family names are CLIP's nearest words, not readings."""
import os, json, html
import language as L

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
CSS = """.fam{border-top:1.6px solid var(--ink);padding:18px 0 22px;scroll-margin-top:104px}.fam h3{font:900 clamp(20px,3.6vw,28px)/1 system-ui,sans-serif;letter-spacing:-.03em;text-transform:uppercase;margin:0 0 4px}.fam h3 small{font:700 12px ui-monospace,monospace;letter-spacing:.04em;text-transform:none;color:var(--muted);margin-left:8px}
.fam .meta{font:700 12px/1.7 ui-monospace,monospace;margin-bottom:10px}.fam .meta span{display:inline-block;margin-right:14px}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:6px}.fg a{display:grid;place-items:center;aspect-ratio:1;padding:5px;border:1px solid var(--line);background:#efeae0}[data-world=night] .fg a,[data-world=screen] .fg a{background:#d9d4c8}.fg a.dk{background:#07081a}.fg img{max-width:100%;max-height:100%;width:auto;height:auto;min-height:0}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0;padding:0;list-style:none;max-width:none}.jump a{display:inline-flex;align-items:center;min-height:44px;padding:4px 10px;border:1.6px solid var(--ink);font:700 12px ui-monospace,monospace;text-decoration:none}.jump a b{margin-left:6px;font-weight:400}
details.more>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font:800 14px ui-monospace,monospace;text-transform:uppercase;letter-spacing:.06em}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:14px 0}.nums div{border:1.6px solid var(--ink);padding:10px}.nums b{display:block;font:900 30px/1 system-ui,sans-serif}.nums span{font:700 11.5px ui-monospace,monospace;text-transform:uppercase;letter-spacing:.06em}"""


def build():
    f = os.path.join(ROOT, "research/visual/families.json")
    if not os.path.exists(f): return
    D = json.load(open(f)); C = D["counts"]; ic = json.load(open(os.path.join(ROOT, "disassembly/cut/icons.json")))["icons"]
    def thumb(m):
        s, i, w, h = m
        if s == "icon": v = ic[i]; return '<a class="%s" href="../disassembly/symbols.html#%s" title="%s"><img src="../disassembly/cut/%s" width="%d" height="%d" loading="lazy" alt="%s"></a>' % ("dk" if v["ground"] == "dark" else "", i, e(v["name"]), v["src"], w, h, e(v["name"]))
        return '<a href="../disassembly/stage.html?s=%s&amp;p=%d" title="%s piece %d"><img src="../disassembly/cut/%s/%03d.webp" width="%d" height="%d" loading="lazy" alt="%s piece %d"></a>' % (s, i, s, i, s, i, w, h, s, i)
    def card(k, F):
        return '<article class="fam" id="f-%d"><h3>%s <small>also near: %s</small></h3><p class="meta"><span>%d units</span><span>from %d images</span><span>median size %d px</span><span>tightness %.2f</span></p><div class="fg">%s</div>%s</article>' % (
            F["id"], e(F["names"][0]), e(", ".join(F["names"][1:])), F["n"], F["images"], F["px"], F["tight"], "".join(thumb(m) for m in F["members"]), '<p class="meta" style="margin-top:8px">showing the %d nearest the centre</p>' % len(F["members"]) if F["n"] > len(F["members"]) else "")
    wide = [F for F in D["families"] if F["images"] >= 5]; narrow = [F for F in D["families"] if F["images"] < 5]
    byname = {}
    for F in D["families"]: byname.setdefault(F["names"][0], []).append(F)
    names = sorted(byname.items(), key=lambda kv: -sum(F["n"] for F in kv[1]))
    body = '''<style>%s</style><header class="wrap"><h1>Families</h1><p class="say">Not the sheets and not the big masses: the small things, each looked at on its own, and sorted by what they are.</p><p class="lede">Every one of the 100 images was cut into pieces, by a segmentation model and, on printed sheets, by joining ink. Each piece was then shown to CLIP alone, on a plain ground. Pieces larger than a twentieth of their image are set aside as masses; pieces CLIP reads as type are set aside as type. What is left are the units. They are grouped here by likeness, across all images at once.</p>
<div class="nums"><div><b>%d</b><span>pieces cut</span></div><div><b>%d</b><span>units</span></div><div><b>%d</b><span>type, set aside</span></div><div><b>%d</b><span>masses, set aside</span></div><div><b>%d</b><span>families</span></div><div><b>%d</b><span>families in 5+ images</span></div></div></header>
<section><div class="wrap"><h2>What recurs</h2><p>Families by the word CLIP puts nearest their centre, largest first. Several families can share a word: they are different looks of the same thing.</p><ul class="jump">%s</ul></div></section>
<section><div class="wrap"><h2>Families that cross images</h2><p>Each of these appears in at least five different images. These are the candidates for the language's real atomic units: things the project keeps drawing whether or not anyone named them. The title is CLIP's word, not a reading; look at the pieces.</p>%s</div></section>
<section><div class="wrap"><h2>Families that stay home</h2><p>Groups found in fewer than five images: a single sheet's own vocabulary, or a single film's props.</p><details class="more"><summary>Show %d more families</summary>%s</details></div></section>
<section><div class="wrap"><h2>Use</h2><p>Every piece links to the <a href="../disassembly/stage.html">stage</a>, where it can be added to the tray and taken to the <a href="../disassembly/compose.html">compose bench</a>. On the stage, selecting a piece now lists the six pieces most like it anywhere in the 100 images. The full grouping is in <code>research/visual/families.json</code>.</p></div></section>
<section><div class="wrap"><h2>Limits</h2><ul><li>A family is a k-means group of CLIP vectors with a fixed seed. Another seed or another number of groups would draw some borders differently. The count of families is a setting, not a discovery.</li><li>The names are the nearest of 42 word groups. Where no word fits, the nearest one is still printed. Trust the pictures over the titles.</li><li>CLIP sees look, not role. An arrow that means "returns" and one that means "next" are one family here.</li><li>Units come from two cutters. The model misses thin line work; the ink joiner only works on flat printed ground and joins things that merely sit close together. Photographs have fewer and rougher units.</li><li>The 5%% size line that separates a unit from a mass is a choice. Some real units (a large door in a photograph) fall on the wrong side of it.</li><li>No reader has been asked whether these groups are the ones they would make.</li></ul></div></section>'''
    body %= (CSS, C["pieces"], C["units"], C["type"], C["masses"], C["families"], len(wide), "".join('<li><a href="#f-%d">%s<b>%d</b></a></li>' % (Fs[0]["id"], e(n), sum(F["n"] for F in Fs)) for n, Fs in names),
             "".join(card(k, F) for k, F in enumerate(wide)), len(narrow), "".join(card(k, F) for k, F in enumerate(narrow)))
    open(os.path.join(ROOT, "language/families.html"), "w").write(L.page("families.html", "Families of small pieces across the 100 images", "Every cut piece embedded on its own with CLIP and grouped into families that recur across images.", body))
    print("families: %d units in %d families, %d cross five or more images" % (C["units"], C["families"], len(wide)))


if __name__ == "__main__":
    build()
