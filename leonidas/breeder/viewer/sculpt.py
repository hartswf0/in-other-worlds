"""Turn a solid shape into LEGO: bricks inside, curved slopes and tiles on the skin. Real LDraw parts only.

Grid: a cell is one stud wide (i along x, k along z, cell i covers 20i..20i+20) and one plate high (n counts up).
LDraw axes: x right, y down, z to the back. The face of a figure looks to -z.
"""
import math
import random
import numpy as np

BRICK = {(1, 1): "3005", (1, 2): "3004", (1, 3): "3622", (1, 4): "3010", (1, 6): "3009", (2, 2): "3003", (2, 3): "3002", (2, 4): "3001", (2, 6): "2456"}
PLATE = {(1, 1): "3024", (1, 2): "3023", (1, 3): "3623", (1, 4): "3710", (1, 6): "3666", (2, 2): "3022", (2, 3): "3021", (2, 4): "3020", (2, 6): "3795", (4, 4): "3031", (4, 6): "3032"}
TILE = {(1, 1): "3070b", (1, 2): "3069b", (1, 3): "63864", (1, 4): "2431", (2, 2): "3068b", (2, 3): "26603", (1, 6): "6636"}
OUT = {(0, -1): 0, (1, 0): -90, (0, 1): 180, (-1, 0): 90}      # turn that points a part's low end (-z) to that side
I3 = np.eye(3)
STUD2 = 0


def ry(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rx(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rz(d):
    a = math.radians(d); c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def aim(d, up):
    """The turn that points a part's +z along d, and its -y as near to `up` as it can."""
    z = np.asarray(d, float); z = z / np.linalg.norm(z)
    y = -np.asarray(up, float); y = y - z * (y @ z); y = y / np.linalg.norm(y)
    return np.stack([np.cross(y, z), y, z], 1)


class Model:
    def __init__(self):
        self.steps, self.M, self.O, self.stack = [], I3, np.zeros(3), []

    def step(self, key, say=""):
        self.steps.append([key, say, []])

    def push(self, M, O):
        self.stack.append((self.M, self.O)); self.O = self.M @ np.asarray(O, float) + self.O; self.M = self.M @ M

    def pop(self):
        self.M, self.O = self.stack.pop()

    def put(self, part, col, T, R=I3):
        self.steps[-1][2].append((part, col, self.M @ np.asarray(T, float) + self.O, self.M @ R))

    def text(self):
        f = lambda v: f"{round(float(v), 4) + 0:g}"
        return "\n".join(f"1 {c} " + " ".join(map(f, T)) + " " + " ".join(map(f, np.asarray(R).ravel())) + f" {p}.dat" for _, _, ps in self.steps for p, c, T, R in ps) + "\n"


def rects(cells, table, flip=False, rnd=None, most=99):
    """Cover flat cells {(i, k): colour} with rectangles, big first."""
    left, out = dict(cells), []
    sizes = sorted((s for s in table if s[0] * s[1] <= most), key=lambda s: -s[0] * s[1])
    s = -1 if flip else 1
    for c in sorted(cells, key=lambda c: (s * c[0], s * c[1]) if flip else (c[1], c[0])):
        if c not in left:
            continue
        opts = sizes if rnd is None else sorted(sizes, key=lambda q: -q[0] * q[1] * rnd.uniform(.45, 1))
        for a, b in opts:
            hit = None
            for nx, nz in ((a, b), (b, a)) if flip else ((b, a), (a, b)):
                sp = [(c[0] + s * i, c[1] + s * k) for i in range(nx) for k in range(nz)]
                if all(left.get(q) == left[c] for q in sp):
                    hit = sp, nx, nz
                    break
            if hit:
                sp, nx, nz = hit
                out.append((table[(a, b)], left[c], sum(20 * q[0] + 10 for q in sp) / len(sp), sum(20 * q[1] + 10 for q in sp) / len(sp), I3 if nx >= nz else ry(90)))
                for q in sp:
                    del left[q]
                break
    return out


class Solid:
    """cells {(i, k, n): colour}. `build` makes the parts."""
    def __init__(self, cells=None):
        self.c = dict(cells or {}); self.plain = ()          # plain: colours that take flat tiles only

    def fill(self, f, x, z, n):
        for i in range(*x):
            for k in range(*z):
                for m in range(*n):
                    v = f(i + .5, k + .5, m + .5)
                    if v is not None:
                        self.c[(i, k, m)] = v
        return self

    def cut(self, f):
        for q in [q for q in self.c if f(*q)]:
            del self.c[q]

    def hollow(self, wall=2):
        c = self.c
        def deep(q):
            i, k, n = q
            return all((i + a, k + b, n) in c for a in range(-wall, wall + 1) for b in range(-wall, wall + 1) if abs(a) + abs(b) <= wall) and all((i, k, n + d) in c for d in range(-3, 6))
        for q in [q for q in c if deep(q)]:
            del c[q]
        return self

    def build(self, m, base=0, skin="curve", keep=(), rnd=None, studs=lambda i, k, n: False, sides=None, clad=False, single=True):
        """Parts from the lowest layer up. sides(i, k, n) -> True: that brick shows a stud on each open side. clad: a plate sits on those studs."""
        c, over = dict(self.c), {}
        ext = set(self.c)
        tops = [q for q in c if (q[0], q[1], q[2] + 1) not in c and q not in keep]
        cover = []
        if skin == "curve":
            cand = []
            for i, k, n in tops:
                if studs(i, k, n) or c[(i, k, n)] in self.plain:
                    continue
                best = None
                for (a, b), t in OUT.items():
                    lo = 0
                    while lo < 9 and (i + a, k + b, n - lo) not in ext: lo += 1
                    inner = (i - a, k - b, n) in ext
                    if lo >= 1 and inner:
                        flat = (i - a, k - b, n + 1) not in ext
                        score = min(lo, 4) + (2 if flat else 0) - .1 * abs(a if abs(i) < abs(k) else b)
                        if best is None or score > best[0]:
                            best = (score, a, b, t, lo, flat)
                if best:
                    cand.append((best, (i, k, n)))
            for best, (i, k, n) in sorted(cand, key=lambda x: (-x[0][0], x[1])):
                _, a, b, t, lo, flat = best
                if (i, k, n) not in c or (i, k, n - 1) not in c or lo < 2:
                    continue
                q = (i - a, k - b, n)
                if flat and q in c and (q[0], q[1], n - 1) in c and not studs(*q) and c[q] == c[(i, k, n)]:
                    for z in ((i, k, n), (i, k, n - 1), q, (q[0], q[1], n - 1)): over[z] = 1; 
                    col = c[(i, k, n)]
                    for z in ((i, k, n), (i, k, n - 1), q, (q[0], q[1], n - 1)): del c[z]
                    cover.append(("c", i, k, n, a, b, t, col))
                else:
                    col = c[(i, k, n)]
                    for z in ((i, k, n), (i, k, n - 1)): del c[z]
                    cover.append(("w", i, k, n, a, b, t, col))
            used = set()
            for x in cover:
                if id(x) in used: continue
                kind, i, k, n, a, b, t, col = x
                mate = None
                for s in (1, -1):
                    y = (kind, i + s * abs(b), k + s * abs(a), n, a, b, t, col)
                    mate = next((z for z in cover if z == y and id(z) not in used and z is not x), None)
                    if mate: break
                used.add(id(x))
                cx, cz = 20 * i + 10, 20 * k + 10
                if mate:
                    used.add(id(mate)); cx, cz = (cx + 20 * mate[1] + 10) / 2, (cz + 20 * mate[2] + 10) / 2
                y = -8 * (n - 1 + base)
                if kind == "c" and not mate and not single:      # no narrow curved part: a slope, a plate and a tile
                    m.put("54200", col, (cx, y, cz), ry(t)); m.put("3024", col, (cx - 20 * a, y, cz - 20 * b)); m.put("3070b", col, (cx - 20 * a, y - 8, cz - 20 * b))
                elif kind == "c":
                    m.put("15068" if mate else "11477", col, (cx - 10 * a, y, cz - 10 * b), ry(t))
                else:
                    m.put("85984" if mate else "54200", col, (cx, y, cz), ry(t))
        flat = {}
        for q in list(c):
            if (q[0], q[1], q[2] + 1) not in ext and q not in keep and skin and not studs(*q):
                flat.setdefault(q[2], {})[(q[0], q[1])] = c.pop(q)
        for n, cells in flat.items():
            ks = set(cells)
            for (i, k) in list(cells):
                if skin == "round":
                    o = [(a, b) for a, b in OUT if (i + a, k + b, n) not in ext]
                    if len(o) == 2 and o[0][0] * o[1][0] + o[0][1] * o[1][1] == 0:
                        ax, az = o[0][0] + o[1][0], o[0][1] + o[1][1]
                        t = {(1, -1): 0, (1, 1): -90, (-1, 1): 180, (-1, -1): 90}[(ax, az)]
                        m.put("25269", cells.pop((i, k)), (20 * i + 10, -8 * (n + 1 + base), 20 * k + 10), ry(t))
            for p, col, x, z, R in rects(cells, TILE, n % 2, rnd, 6):
                m.put(p, col, (x, -8 * (n + 1 + base), z), R)
        if not c:
            return
        lo, hi = min(q[2] for q in c), max(q[2] for q in c)
        n = lo
        layers = {}
        for (i, k, q), col in c.items(): layers.setdefault(q, {})[(i, k)] = col
        while n <= hi:
            L = [layers.get(n + d, {}) for d in range(3)]
            tall = {q: v for q, v in L[0].items() if L[1].get(q) == v and L[2].get(q) == v}
            if sides:
                for t_ in OUT:                       # studs on the outside: long bricks first, solid studs
                    a, b = t_
                    row = {q for q in tall if (q[0] + a, q[1] + b, n + 1) not in ext and sides(q[0], q[1], n)}
                    for (i, k) in sorted(row):
                        o = [(p, q) for p, q in OUT if (i + p, k + q, n + 1) not in ext]
                        if len(o) > 1 and (i, k) in tall:
                            v = tall[(i, k)]
                            for d in range(3): L[d].pop((i, k), None)
                            del tall[(i, k)]; row.discard((i, k))
                            s = {(1, -1): 0, (1, 1): -90, (-1, 1): 180, (-1, -1): 90}.get((o[0][0] + o[1][0], o[0][1] + o[1][1]), 0)
                            m.put("26604", v, (20 * i + 10, -8 * (n + 3 + base), 20 * k + 10), ry(s + STUD2))
                            if clad:
                                for p, q in o[:2]: m.put("3024", v, (20 * i + 10 + 18 * p, -8 * (n + 3 + base) + 10, 20 * k + 10 + 18 * q), ry(OUT[(p, q)]) @ rx(90))
                    for w, part in ((4, "30414"), (2, "11211"), (1, "87087")):
                        for (i, k) in sorted(row):
                            sp = [(i + j * abs(b), k + j * abs(a)) for j in range(w)]
                            if all(q in row and q in tall and tall[q] == tall[sp[0]] for q in sp):
                                v = tall[sp[0]]
                                for q in sp:
                                    row.discard(q); del tall[q]
                                    for d in range(3): L[d].pop(q, None)
                                m.put(part, v, (sum(20 * q[0] + 10 for q in sp) / w, -8 * (n + 3 + base), sum(20 * q[1] + 10 for q in sp) / w), ry(OUT[t_]))
                                if clad: m.put({4: "3710", 2: "3023", 1: "3024"}[w], v, (sum(20 * q[0] + 10 for q in sp) / w + 18 * a, -8 * (n + 3 + base) + 10, sum(20 * q[1] + 10 for q in sp) / w + 18 * b), ry(OUT[t_]) @ rx(90))
            for p, col, x, z, R in rects(tall, BRICK, (n // 3) % 2, rnd): m.put(p, col, (x, -8 * (n + 3 + base), z), R)
            for d in range(3):
                rest = {q: v for q, v in L[d].items() if q not in tall}
                if rest:
                    for p, col, x, z, R in rects(rest, PLATE, (n + d) % 2, rnd): m.put(p, col, (x, -8 * (n + d + 1 + base), z), R)
            n += 3
