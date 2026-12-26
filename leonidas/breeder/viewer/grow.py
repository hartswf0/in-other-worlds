"""Grow leaves and blossoms on open studs. Every new part is tried against what is there: it must have a joint and room."""
import numpy as np
from onebox import own, boxes, apart, spin, FACE, OPEN


def solid(line):
    t = line.split()
    q = {"id": t[14][:-4], "col": int(t[1]), "T": np.array([float(v) for v in t[2:5]]), "R": np.array([float(v) for v in t[5:14]]).reshape(3, 3)}
    q["studs"] = [(q["R"] @ a + q["T"], q["R"] @ d) for a, d in own(q["id"])["studs"]]
    q["solid"] = boxes(q)
    r = [np.abs(R) @ h for _, R, h in q["solid"]] or [np.array([4, 4, 4.])]
    c = [c for c, _, _ in q["solid"]] or [q["T"]]
    q["lo"], q["hi"] = np.min([a - b for a, b in zip(c, r)], 0), np.max([a + b for a, b in zip(c, r)], 0)
    return q


SHAPE = np.array([(0, 0, 0), (0, 0, -15), (0, 0, -30), (0, 0, -45), (0, 0, -60), (-20, 0, -20), (20, 0, -20), (-20, 0, -40), (20, 0, -40), (10, 0, -30), (-10, 0, -30)], float)      # points of a leaf


BIG = np.array([(0, 0, 0), (40, 0, 40), (-40, 0, 40), (40, 0, 0), (-40, 0, 0), (20, 0, -20), (-20, 0, -20), (20, 0, -40), (-20, 0, -40), (0, 0, -60), (0, 0, -30), (20, 0, 20), (-20, 0, 20)], float)      # the same for a big leaf


class Grower:
    def __init__(self, b):
        self.b, self.ps = b, [solid(l) for _, _, ls in b.steps for l in ls]
        self.used = set()

    def key(self, p):
        return tuple(int(round(v)) for v in p)

    def line(self, part, col, T, R):
        return f"1 {col} " + " ".join(f"{round(float(v), 4) + 0:g}" for v in T) + " " + " ".join(f"{round(float(v), 5) + 0:g}" for v in np.asarray(R).ravel()) + f" {part}.dat"

    def fits(self, q, joint):          # joint: the stud points that q takes, or that take q
        for p in self.ps:
            if not (np.all(p["lo"] - 6 <= q["hi"]) and np.all(q["lo"] - 6 <= p["hi"])):
                continue
            for a, b in ((p, q), (q, p)):
                for s, d in a["studs"]:
                    if a is p and self.key(s) in joint:
                        continue
                    tip = s + d * 2.5
                    if any(np.all(np.abs(R.T @ (tip - c)) < h - 1.1) for c, R, h in b["solid"]):
                        return False
            if max((apart(x, y, .7) for x in p["solid"] for y in q["solid"]), default=0):
                return False
        return True

    def add(self, line):
        self.b.steps[-1][2].append(line)
        self.ps.append(solid(line))

    def leaves(self, start, score, n, col=15, step=15, tips=True, face="front", per=None, name=None, part="2423"):
        """start: studs (world points) on a wall that looks to `face`. score(points of the leaf): more is better, None: no."""
        shape, foot = (SHAPE, ((0, 8, 0), (0, 8, -60))) if part == "2423" else (BIG, ((0, 8, 0), (0, 8, -60), (40, 8, 0), (-40, 8, 0)))
        F, out = FACE[face], FACE[face] @ np.array([0, -1., 0])
        free, done = [np.array(s, float) for s in start], 0
        while done < n:
            best = None
            for s in free:
                for a in range(0, 360, step):
                    R = F @ spin(a)
                    for off in foot if tips else foot[:1]:
                        T = s - R @ np.array(off, float)
                        v = score(shape @ R.T + T)
                        if v is None or (best and v <= best[0]):
                            continue
                        q = solid(self.line(part, col, T, R))
                        if self.fits(q, {self.key(s)}):
                            best = (v, q, s, self.line(part, col, T, R))
            if not best:
                break
            v, q, s, l = best
            if per and done % per == 0 and done:
                self.b.step(*name(done // per))
            self.add(l)
            score.take(shape @ q['R'].T + q['T'])
            free = [f for f in free if self.key(f) != self.key(s)] + [p for p, d in q["studs"] if d @ out > .9]
            done += 1
        self.free = free
        return done

    def blossom(self, part, col, n, order, where=None, turn=None):
        """Put n flowers or frogs on free studs. order(point): small goes first."""
        turn = turn or (lambda i: 90 * i if part in ("33320", "32606", "32607") else 0)
        spots = []
        taken = [p["T"] for p in self.ps if p["id"] in ("33320", "32606", "98138", "24866", "32607")]
        for p in self.ps:
            for s, d in p["studs"]:
                if (part != "32606" or p["id"] in OPEN) and (where is None or where(p, s, d)):
                    spots.append((order(s), tuple(s), tuple(d), tuple(p["R"][:, 0])))
        done = 0
        for _, s, d, hx in sorted(spots, key=lambda t: t[0]):
            if done == n:
                break
            s, d = np.array(s), np.array(d)
            y = -d
            x = np.array(hx) if abs(y @ np.array(hx)) < .1 else np.cross(y, [0, 0, 1.]) if abs(y[2]) < .9 else np.array([1., 0, 0])
            x = x / np.linalg.norm(x)
            for more in (0,) if part in ("98138", "24866", "6141", "32606") else (0, 90, 180, 270, 45, 135, 225, 315):      # turn it until it has room
                R = np.stack([x, y, np.cross(x, y)], 1) @ spin(turn(done) + more)
                l = self.line(part, col, s - R @ np.array([0, 0 if part in ("33320", "32606") else 8., 0]), R)
                if self.fits(solid(l), {self.key(s)}):
                    self.add(l)
                    done += 1
                    break
        return done


class Cloud:
    """Fill a shape made of circles (x, y up, radius) with leaves: a leaf scores for new ground, and loses for ground outside."""
    def __init__(self, circles, depth=(-400, 400), deep=.02, cell=10):
        self.c, self.seen, self.depth, self.deep, self.cell = circles, {}, depth, deep, cell

    def cells(self, P):
        return {(int(x // self.cell), int(-y // self.cell)) for x, y, _ in P}

    def __call__(self, P):
        if P[:, 2].min() < self.depth[0] or P[:, 2].max() > self.depth[1]:
            return None
        v = 0.
        for x, y, _ in P:
            if any((x - a) ** 2 + (-y - b) ** 2 < r * r for a, b, r in self.c):
                v += 1 / (1 + 2 * self.seen.get((int(x // self.cell), int(-y // self.cell)), 0))
            else:
                v -= 1.2
        return v + self.deep * P[:, 2].mean() if v > .8 else None

    def take(self, P):
        for k in self.cells(P):
            self.seen[k] = self.seen.get(k, 0) + 1
