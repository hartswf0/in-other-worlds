#!/usr/bin/env python3
"""CLIP map: what an image-text model makes of the 100 images, set beside the hand tags. Reads research/visual/clip.json
(embeddings made once by tools/ml/clip.mjs); everything on the page is arithmetic on those vectors."""
import os, json, html
import numpy as np
import language as L, visual as V

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
SHAPES = ["door", "hex", "circle", "line", "grid", "arrow", "film", "step", "wave", "letter", "split", "dot", "frame"]
CSS = """
.map{position:relative;aspect-ratio:1.25;border:1.6px solid var(--ink);overflow:hidden;background:var(--ground)}.map a{position:absolute;width:5.2%;aspect-ratio:1;transform:translate(-50%,-50%);border:2px solid var(--c,var(--ink));background:var(--ground);transition:width .2s,z-index 0s}
.map a img{display:block;width:100%;height:100%;object-fit:cover}.map a:hover,.map a:focus-visible,.map a.on{width:13%;z-index:3}.map a.hit{outline:3px solid var(--signal);z-index:2}
@media(max-width:700px){.map{aspect-ratio:.8}.map a{width:8%}.map a:hover,.map a.on{width:24%}}
.key{display:flex;flex-wrap:wrap;gap:6px 14px;font:700 12px ui-monospace,monospace;margin:10px 0}.key i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-1px}
.nbg{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px;margin:10px 0}.nbg a{display:block;text-decoration:none;font:700 11.5px/1.3 ui-monospace,monospace}.nbg img{display:block;width:100%;aspect-ratio:1;object-fit:cover;border:1.6px solid var(--ink);margin-bottom:3px}
.tb{border-collapse:collapse;font-size:14.5px}.tb th,.tb td{border-top:1px solid var(--line);padding:6px 12px 6px 0;text-align:left;vertical-align:top}.tb td.n{text-align:right;font-variant-numeric:tabular-nums}.scroll{overflow-x:auto}.tb img{width:44px;height:44px;object-fit:cover;vertical-align:middle;margin-right:3px}
"""


def kmeans(X, k, seed=3, it=60):
    r = np.random.default_rng(seed); C = X[r.choice(len(X), k, replace=False)]
    for _ in range(it):
        a = (X @ C.T).argmax(1); C2 = np.array([X[a == j].mean(0) if (a == j).any() else C[j] for j in range(k)]); C2 /= np.linalg.norm(C2, axis=1, keepdims=True)
        if np.allclose(C, C2): break
        C = C2
    return a


def build():
    c = json.load(open(os.path.join(ROOT, "research/visual/clip.json"))); ids = sorted(c["images"]); X = np.array([c["images"][i] for i in ids]); T = {k: np.array(v) for k, v in c["texts"].items()}
    cat = json.load(open(os.path.join(ROOT, "field-atlas/catalogue.json"))); cat = {r["id"]: r for r in (cat["records"] if isinstance(cat, dict) else cat)}
    rate = {}
    for l in open(os.path.join(ROOT, "research/visual/field-ratings.txt")):
        p = l.strip().split("|")
        if len(p) >= 3 and p[0][:1] == "V": rate[p[0]] = p[1]
    tags = {}
    for l in open(os.path.join(ROOT, "research/visual/primitives.txt")):
        p = l.strip().split("|")
        if len(p) >= 2 and p[0][:1] == "V": tags[p[0]] = set(p[1].split(","))
    S = X @ X.T; np.fill_diagonal(S, -1); nb = {ids[i]: [[ids[j], round(float(S[i, j]), 3)] for j in np.argsort(-S[i])[:8]] for i in range(len(ids))}
    Xc = X - X.mean(0); U, s, Vt = np.linalg.svd(Xc, full_matrices=False); P = U[:, :2] * s[:2]; P = (P - P.min(0)) / (P.max(0) - P.min(0)); var = (s[:2] ** 2).sum() / (s ** 2).sum()
    worlds = [w[0] for w in V.WORLDS]; k = len(worlds); cl = kmeans(X, k)
    # how far do five CLIP clusters agree with the five hand-assigned worlds: best one-to-one matching, by brute force
    import itertools
    M = np.array([[sum(1 for i, v in enumerate(ids) if cl[i] == a and rate.get(v) == w) for w in worlds] for a in range(k)]); best = max(itertools.permutations(range(k)), key=lambda p: sum(M[a, p[a]] for a in range(k))); agree = sum(M[a, best[a]] for a in range(k))
    Z = np.array([X @ T[s_] for s_ in SHAPES]).T; Zn = (Z - Z.mean(0)) / Z.std(0); rows = []; tot_h = tot_o = 0
    for j, s_ in enumerate(SHAPES):
        hand = [v for v in ids if s_ in tags.get(v, ())]; order = [ids[i] for i in np.argsort(-Zn[:, j])]; top = order[:len(hand)]; ov = len(set(hand) & set(top)); chance = len(hand) ** 2 / len(ids); tot_h += len(hand); tot_o += ov
        rows.append("<tr><td><b>%s</b></td><td>%s</td><td class='n'>%d</td><td class='n'>%d</td><td class='n'>%.0f</td><td>%s</td><td>%s</td></tr>" % (s_, e(c["prompts"][s_]), len(hand), ov, chance,
                    "".join('<a href="../field-atlas/index.html#%s"><img src="../field-atlas/media/%s.webp" alt="%s" loading="lazy"></a>' % (v, v, v) for v in order[:5]),
                    "".join('<a href="../field-atlas/index.html#%s"><img src="../field-atlas/media/%s.webp" alt="%s" loading="lazy"></a>' % (v, v, v) for v in [h for h in hand if h not in top][:4])))
    json.dump({"note": "Eight nearest images to each image by cosine similarity of CLIP ViT-B/16 image embeddings.", "nearest": nb}, open(os.path.join(ROOT, "research/visual/neighbours.json"), "w"), separators=(",", ":"))
    col = {"paper": "#b8392b", "night": "#333a78", "screen": "#2550cc", "proxy": "#7a54a6", "bench": "#17705c"}
    dots = "".join('<a href="../field-atlas/index.html#%s" data-id="%s" style="left:%.1f%%;top:%.1f%%;--c:%s" aria-label="%s %s"><img src="../field-atlas/media/%s.webp" alt="" loading="lazy"></a>' % (v, v, 4 + 92 * P[i, 0], 4 + 92 * P[i, 1], col.get(rate.get(v), "#888"), v, e(cat[v]["title"]), v) for i, v in enumerate(ids))
    pairs = sorted(((float(S[i, j]), ids[i], ids[j]) for i in range(len(ids)) for j in range(i)), reverse=True)
    far = sorted(ids, key=lambda v: nb[v][0][1])[:6]
    body = '''<header class="wrap"><h1>CLIP map</h1><p class="say">A model that has never read the project looks at the 100 images. Where does it agree with the hand tags, and where not?</p><p class="lede">Every image was embedded with CLIP (ViT-B/16), run locally. The page below is arithmetic on those 100 vectors: a flat map, nearest neighbours, five clusters set against the five worlds, and thirteen shape prompts set against the hand-made shape tags. Mean similarity between two images is %.2f.</p></header>
<section><div class="wrap"><h2>The map</h2><p>Two axes found by principal components. They hold %d%% of the spread, so most of what the model sees is not on this page: use it to find groups, not to measure distance. Border colour is the hand-assigned world. Click an image to mark its eight nearest.</p><p class="key">%s</p><div class="map" id="map">%s</div><div id="near"></div></div></section>
<section><div class="wrap"><h2>Closest pairs</h2><p>The pairs the model finds most alike. These are the series: stills from one film, and sheets made in one sitting.</p><div class="nbg">%s</div><h3>Most alone</h3><p>Images whose nearest neighbour is furthest away.</p><div class="nbg">%s</div></div></section>
<section><div class="wrap"><h2>Five clusters against five worlds</h2><p>The images were sorted into five groups by the model's vectors alone (k-means, fixed seed), then matched one-to-one with the five worlds in the way that agrees most. <b>%d of 100</b> images land in the matching world. Chance, with these group sizes, is about %d. The worlds are partly something the model can see and partly a decision about use.</p><div class="scroll"><table class="tb"><thead><tr><th>Cluster</th>%s<th>Matched to</th></tr></thead><tbody>%s</tbody></table></div></div></section>
<section><div class="wrap"><h2>Shape prompts against shape tags</h2><p>For each of the thirteen shapes, the model ranked all 100 images against one plain sentence. If n images carry the hand tag, the top n by the model were compared with them. Over all shapes <b>%d of %d</b> tags are recovered. Whole-image CLIP finds circles and doors in photographs; it does not find small shapes inside sheets, which is why the pieces are embedded separately on the <a href="openings.html">openings page</a>.</p>
<div class="scroll"><table class="tb"><thead><tr><th>Shape</th><th>Prompt</th><th>Hand tags</th><th>Model agrees</th><th>Chance</th><th>Model's top five</th><th>Tagged, missed by model</th></tr></thead><tbody>%s</tbody></table></div></div></section>
<section><div class="wrap"><h2>Limits</h2><ul><li>One model, one size (ViT-B/16), one prompt per shape. A different prompt would move the numbers.</li><li>CLIP reads printed words in images. Sheets with the same title type sit together partly for that reason.</li><li>The clusters depend on the seed; the count of %d is one run, reported as run.</li><li>The hand tags are one reader's. Disagreement is not the model being wrong.</li></ul></div></section>'''
    cl_rows = "".join("<tr><td>%d <small>(%d)</small></td>%s<td>%s</td></tr>" % (a + 1, M[a].sum(), "".join("<td class='n'>%s</td>" % ("<b>%d</b>" % M[a, w] if best[a] == w else M[a, w]) for w in range(k)), worlds[best[a]]) for a in range(k))
    sizes = np.array([sum(1 for v in ids if rate.get(v) == w) for w in worlds]); chance = sum(M[a].sum() * sizes[best[a]] / 100 for a in range(k))
    card = lambda v, t="": '<a href="../field-atlas/index.html#%s"><img src="../field-atlas/media/%s.webp" alt="%s" loading="lazy">%s %s</a>' % (v, v, e(cat[v]["title"]), v, t)
    body %= (float(S[S > -1].mean()), round(var * 100), "".join('<span><i style="background:%s"></i>%s</span>' % (col[w], w) for w in worlds), dots,
             "".join(card(a, "+ %s · %.2f" % (b, s_)) + card(b) for s_, a, b in pairs[:6]), "".join(card(v, "· nearest %.2f" % nb[v][0][1]) for v in far), agree, round(chance), "".join("<th>%s</th>" % w for w in worlds), cl_rows, tot_o, tot_h, "".join(rows), agree)
    js = "const NB=%s;const M=document.getElementById('map'),N=document.getElementById('near');M.addEventListener('click',ev=>{const a=ev.target.closest('a');if(!a)return;ev.preventDefault();M.querySelectorAll('a').forEach(x=>x.classList.remove('on','hit'));a.classList.add('on');const id=a.dataset.id;NB[id].forEach(n=>M.querySelector('[data-id='+n[0]+']').classList.add('hit'));N.innerHTML='<h3>'+id+': eight nearest</h3><div class=\"nbg\">'+[[id,1]].concat(NB[id]).map(n=>'<a href=\"../field-atlas/index.html#'+n[0]+'\"><img src=\"../field-atlas/media/'+n[0]+'.webp\" alt=\"\">'+n[0]+(n[1]<1?' · '+n[1].toFixed(2):' · chosen')+'</a>').join('')+'</div>'});" % json.dumps(nb, separators=(",", ":"))
    open(os.path.join(ROOT, "language/map.html"), "w").write(L.page("map.html", "CLIP map of the 100 images", "CLIP embeddings of all 100 images: map, neighbours, clusters against worlds, shape prompts against hand tags.", "<style>%s</style>" % CSS + body, js))
    print("clip map: clusters agree %d/100 (chance ~%d), shape tags recovered %d/%d" % (agree, round(chance), tot_o, tot_h))


if __name__ == "__main__":
    build()
