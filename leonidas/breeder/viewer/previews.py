"""previews.py: the files for the live previews (look.js).
  data/shapes.bin   every part shape that any build uses, once (gzip)
  data/looks.bin    for each build: which shape, which colour, which place (gzip)
Run it after a build changes:  python3 -B previews.py
Part shapes come from the LDraw parts library (CC BY 2.0). The embossed brand logo that some parts carry is left off."""
import json, gzip, struct, os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ["LDMESH_CACHE"] = os.path.join(tempfile.gettempdir(), "ldmesh-nologo")
import numpy as np, ldmesh as L
_flat = L.flat
def flat(n, depth=0):       # an embossed logo gives nothing
    try:
        if open(L.find(n), encoding="latin1").readline().lower().startswith('0 ~logo "lego"'): return np.zeros((0, 3, 3)), np.zeros(0, int)
    except FileNotFoundError: pass
    return _flat(n, depth)
L.flat = flat
FEW = {"33320": 700, "32607": 260, "24866": 200, "2417": 700, "2423": 500, "32606": 500}      # there are very many of these in one build

def smooth(v, crease=38):   # triangles -> corners with normals: soft inside a curve, hard at an edge
    e = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); a = np.linalg.norm(e, axis=1); v, e, a = v[a > 1e-6], e[a > 1e-6], a[a > 1e-6]
    n = e / a[:, None]; _, at = np.unique(np.round(v.reshape(-1, 3), 2), axis=0, return_inverse=True); at = at.ravel(); f = np.repeat(np.arange(len(v)), 3)
    o = np.argsort(at, kind="stable"); cut = np.flatnonzero(np.diff(at[o])) + 1; N = np.zeros((len(at), 3)); c = np.cos(np.radians(crease))
    for g in np.split(o, cut):
        q = n[f[g]]; near = q @ q.T > c; N[g] = near @ e[f[g]]
    N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
    return v.reshape(-1, 3), N

def shape(ref):             # [(own colour or 16, places, normals, index)]
    v, col = L.part(ref); k = ref.lower().replace(".dat", "")
    if k in FEW and len(v) > FEW[k]:
        import fast_simplification as fs
        q, i = np.unique(np.round(v.reshape(-1, 3), 2), axis=0, return_inverse=True); f = i.ravel().reshape(-1, 3); f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
        p, t = fs.simplify(q.astype(np.float32), f.astype(np.int32), target_count=FEW[k], agg=5); v = p[t].astype(float); col = np.full(len(v), 16)
    out = []
    for c in sorted(set(col.tolist())):
        p, n = smooth(v[col == c])
        if not len(p): continue
        key = np.hstack([np.round(p * 40), np.round(n * 126)]).astype(np.int32); u, i = np.unique(key, axis=0, return_inverse=True); out.append((int(c), u[:, :3], u[:, 3:], i.ravel()))
    return out

def parts(id):              # every part of one build: (reference, colour, place, turn)
    txt = open(f"{HERE}/data/{id}.mpd.txt").read(); inf = json.load(open(f"{HERE}/data/{id}.json")); F, now = {}, None
    for l in txt.split("\n"):
        m = re.match(r"0 FILE (.+?)\s*$", l)
        if m: now = F.setdefault(m[1].lower(), []); continue
        if l.startswith("0 NOFILE"): now = None if now is None else now
        if now is not None and l[:2] == "1 ": now.append(l)
    out = []
    for i in range(len(inf["links"])):
        for l in F.get(f"link_{i}.ldr", []):
            t = l.split(); out.append((" ".join(t[14:]).lower(), int(t[1], 0), np.array(t[2:14], float)))
    for c in inf.get("custom") or []:       # not a LEGO part: a magenta box, as in the steps
        b = c.get("bounds_world_m") or (c.get("bbox_mm") and [[x / 1000 for x in v] for v in c["bbox_mm"]])
        if not b: continue
        lo, hi = np.array(b[0]) / .0004, np.array(b[1]) / .0004; m, s = (lo + hi) / 2, (hi - lo) / 2
        out.append(("box", -1, np.array([m[0], -m[2], m[1], s[0], 0, 0, 0, s[2], 0, 0, 0, s[1]])))
    return out

def main():
    ids = [d["id"] for d in json.load(open(f"{HERE}/data/builds.json"))]; P = {i: parts(i) for i in ids}
    refs = sorted({p[0] for v in P.values() for p in v} - {"box"}); at = {r: k for k, r in enumerate(refs)}; at["box"] = len(refs)
    head, body, o, tri = [], [], 0, {}
    cube = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float); Q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; box = np.array([cube[list(t)] for a, b, c, d in Q for t in ((a, b, c), (a, c, d))])
    for r in refs + ["box"]:
        if r == "box": p, n = smooth(box); S = [(16, np.round(p * 40).astype(int), np.round(n * 126).astype(int), np.arange(len(p)))]
        else: S = shape(r)
        subs = []; tri[r] = sum(len(s[3]) // 3 for s in S)
        for c, p, n, i in S:
            assert len(p) < 65536 and np.abs(p).max() < 32767, r
            b = p.astype("<i2").tobytes() + n.astype("i1").tobytes(); b += b"\0" * (-len(b) % 2) + i.astype("<u2").tobytes(); b += b"\0" * (-len(b) % 4)
            subs.append([c, len(p), len(i)]); body.append(b); o += len(b)
        head.append(subs)
    cols = L.colours(); used = sorted({p[1] for v in P.values() for p in v if p[1] >= 0} | {s[0] for h in head for s in h if s[0] != 16}); pal = {}
    for ln in open(L.ROOT + "/LDConfig.ldr", encoding="latin1"):
        t = ln.split()
        if "!COLOUR" in t and int(t[t.index("CODE") + 1]) in used: pal[int(t[t.index("CODE") + 1])] = [t[t.index("VALUE") + 1], int(t[t.index("ALPHA") + 1]) / 255 if "ALPHA" in t else 1]
    miss = [c for c in used if c not in pal]
    for c in miss: assert c >= 0x2000000, c; pal[c] = ["#%06X" % (c & 0xFFFFFF), 1]
    pal[-1] = ["#FF2BD6", .6]
    def save(name, h, b):
        j = json.dumps(h, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); raw = struct.pack("<I", len(j)) + j + b; z = gzip.compress(raw, 9, mtime=0); open(f"{HERE}/data/{name}", "wb").write(z); print(name, f"{len(raw) / 1e6:.2f} MB, packed {len(z) / 1e6:.2f} MB")
    save("shapes.bin", {"shapes": head, "colours": pal}, b"".join(body))
    looks, b, o = {}, [], 0
    for i in ids:
        v = P[i]; bad = [p[0] for p in v if np.linalg.det(p[2][3:].reshape(3, 3)) < 0]
        if bad: print(i, "mirrored parts", len(bad), bad[:3])
        g = {}
        for r, c, m in v: g.setdefault((at[r], c), []).append(m)
        w = []
        for (r, c), ms in sorted(g.items()): w.append([r, c, len(ms)]); b.append(np.array(ms, "<f4").tobytes())
        looks[i] = {"o": o, "g": w}; o += len(v); print(f"{i}: {len(v)} parts, {sum(tri[p[0]] for p in v)} triangles")
    save("looks.bin", looks, b"".join(b)); print(len(refs), "shapes; heaviest", sorted(tri.items(), key=lambda t: -t[1])[:8])
main()
