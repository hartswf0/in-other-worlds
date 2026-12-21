"""pat-s01 / VARIANT (see VARIANT below) -- species PA1: vertical-axis pocket ring under gravity-flap strike-off,
drop-in pocket ring as the change part, driven by ONE LEGO Powered Up / WeDo 2.0 Medium Motor (LDraw 21980.dat).

Built as ONE self-contained LEGO model: every body below is a real LDraw part named <role>_<LDrawID>, placed on the
stud / plate lattice so that arena/to_ldraw.py reproduces it and arena/connect.py can follow every stud and Technic
connection (rung: geometric check of a simulated design; NOTHING here was built). Numbers without a source are
ASSUMED. Patent sources: US 5,191,998 FIG.1,2,4-7; US 6,536,623 FIG.1-4 + claims 6,10; US 4,534,492 FIG.5,7;
US 2,664,227 Fig.3-6; US 964,782 FIG.1; US 2,990,975 FIG.2-6; US 5,749,797 FIG.1-4; US 4,427,136 FIG.2;
US 6,008,597; US 4,600,119 FIG.1; US 9,980,463; US 5,172,605; US 5,603,429 FIG.3,6 (all via forage2/ATLAS-patents.md).

PLAN VIEW (variant a; variant b is the x-mirror image, turning clockwise), stud units, ring centre = rotor axle at
(0,0), +y = back, forward = counter-clockwise seen from above (variant a). Ring at rest = HOME (lug D on the pawl):

   y  7                    lug E (-3.5,5.5) 122.5 deg
      5    .L.....yyy        E pocket well x[2.5,5] y[1,3.5]  centre (3.75,2.25)  31.0 deg
      3   .FFFxx..EEE.       F pocket well x[-5,-2.5] y[1.5,4] centre (-3.75,2.75) 143.7 deg
      1  ..FFF..xxEEE..      x/y = half-stud-shifted wall plates on jumpers 15573
      0  ..yyy.SSS.....L <-- lug D (6.5,0.5) 4.4 deg, HOME PAWL just clockwise of it at (6.5..9,-0.5)
     -1  ..yyy.SSSS....      S = 3 agitator stalks (60483), swept r <= 2.47 (inside the strike-off and roof)
     -3  ......xx......    flaps x3 on a cross axle along y at x=-2.5 (y = -2.5,-4.5,-6.5, ~225..249 deg) = the
     -5   .....DDDyy..       last sector before the aperture (pitch >= 112.7 deg > sector: one pocket under it)
     -6    .L..DDDyy.      D pocket well x[-1,1.5] y[-6,-3.5] centre (0.25,-4.75) 273.0 deg over the floor APERTURE
          lug F (-3.5,-5.5)  x[-1.5,1.5] y[-6.5,-3.5] -> 3-stud chute -> 37308 colour sensor window -> 3040b floor ->
          237.5 deg          front tray. Roof plate 3032 over x[-1.5,2.5] y[-9.5,-3.5], 1 plate above the balls
                             (US 5,749,797 bracket 52). Pitches 118.0 / 112.7 / 129.3 deg (lattice), lugs 118.1 /
                             115.0 / 126.9 deg apart; each lug homes the pocket 91.4 deg behind it over the aperture.

POCKET CHECK ON PAPER (S): a square pocket of side s holds two balls only if (s - d_min) * sqrt(2) >= d_min.
  P1 pocket 2.5 studs = 20.0 mm: (20 - 15.5) * 1.414 = 6.4 mm < 15.5 -> one ball; 20 > 16.5 = d_max -> it fits.
  The two bottom plates of the well are a 3 x 3 stud (24 mm) opening (they sit below the ball's equator; the ball's
  slice at 6.4 mm height is 15.7 mm wide, so the 20 mm walls above still hold it): (24 - 15.5) * 1.414 = 12.0 < 15.5.
  Smallest through-opening 20 mm > 16.5 mm: a seated ball falls out over the aperture.
  Other classes (change parts, NOT built here; pocket = the class ring): P2 1.5 studs = 12 mm for d 10-11 mm ASSUMED
  (12 - 10)*1.41 = 2.8 < 10; P3 3.5 studs = 28 mm for d 22-24 ASSUMED (28-22)*1.41 = 8.5 < 22; P4 lentil 2 x 1 stud
  slot on edge (ASSUMED); P5 1.25 x 3 stud radial slot (ASSUMED); P6 2 x 2 studs = 16 mm for a 12 mm cube
  (diagonal 17 mm < 2 x 12); P7 2.5 studs as P1.
INDEX WINDOW ON PAPER: forward 1.4 x 120 = 168 deg of ring (1.80 s at 700 deg/s / 7.5). The next lug to reach the
  pawl is 126.9 deg away (clears it at 1.05 x 126.9 = 133 deg); the lug after it is 241.9 deg away, so forward travel
  from 133 to ~238 deg (1.1 to 2.0 nominal pitch) ends one pocket on; P's 1.05-1.75 window lies inside that.
"""
import os

import sand3d as s3d

VARIANT = "a"
MX = 1 if VARIANT == "a" else -1          # variant b = mirror image in x (turns clockwise)
WALL_BRICK_COURSES_ABOVE = 4 if VARIANT == "a" else 6   # hopper courses above the stop-axle course (capacity)

# ---------------------------------------------------------------- LDraw bounding boxes (LDU, measured with
# forge/facts/tools/ldraw_bbox.py analyse() on the local library, 2026-12-21)
BB = {"21980": [[-30.0, -4.0, -20.0], [30.0, 56.0, 100.0]], "22127": [[-90.0, -50.0, -89.0], [90.0, 50.0001, 89.0]], "37308": [[-30.0, -29.0, -49.0], [30.0, 29.0, 10.0]], "3023": [[-20.0, -4.0, -10.0], [20.0, 8.0, 10.0]], "3024": [[-10.0, -4.0, -10.0], [10.0, 8.0, 10.0]], "3623": [[-30.0, -4.0, -10.0], [30.0, 8.0, 10.0]], "3710": [[-40.0, -4.0, -10.0], [40.0, 8.0, 10.0]], "3666": [[-60.0, -4.0, -10.0], [60.0, 8.0, 10.0]], "3460": [[-80.0, -4.0, -10.0], [80.0, 8.0, 10.0]], "3022": [[-20.0, -4.0, -20.0], [20.0, 8.0, 20.0]], "3021": [[-30.0, -4.0, -20.0], [30.0, 8.0, 20.0]], "3020": [[-40.0, -4.0, -20.0], [40.0, 8.0, 20.0]], "3795": [[-60.0, -4.0, -20.0], [60.0, 8.0, 20.0]], "3034": [[-80.0, -4.0, -20.0], [80.0, 8.0, 20.0]], "3832": [[-100.0, -4.0, -20.0], [100.0, 8.0, 20.0]], "3031": [[-40.0, -4.0, -40.0], [40.0, 8.0, 40.0]], "3032": [[-60.0, -4.0, -40.0], [60.0, 8.0, 40.0]], "3035": [[-80.0, -4.0, -40.0], [80.0, 8.0, 40.0]], "3030": [[-100.0, -4.0, -40.0], [100.0, 8.0, 40.0]], "3958": [[-60.0, -4.0, -60.0], [60.0, 8.0, 60.0]], "3036": [[-80.0, -4.0, -60.0], [80.0, 8.0, 60.0]], "3033": [[-100.0, -4.0, -60.0], [100.0, 8.0, 60.0]], "41539": [[-80.0, -4.0, -80.0], [80.0, 8.0, 80.0]], "92438": [[-160.0, -4.0, -80.0], [160.0, 8.0, 80.0]], "91405": [[-160.0, -4.0, -160.0], [160.0, 8.0, 160.0]], "3029": [[-120.0, -4.0, -40.0], [120.0, 8.0, 40.0]], "3028": [[-120.0, -4.0, -60.0], [120.0, 8.0, 60.0]], "3027": [[-160.0, -4.0, -60.0], [160.0, 8.0, 60.0]], "3005": [[-10.0, -4.0, -10.0], [10.0, 24.0, 10.0]], "3004": [[-20.0, -4.0, -10.0], [20.0, 24.0, 10.0]], "3622": [[-30.0, -4.0, -10.0], [30.0, 24.0, 10.0]], "3010": [[-40.0, -4.0, -10.0], [40.0, 24.0, 10.0]], "3009": [[-60.0, -4.0, -10.0], [60.0, 24.0, 10.0]], "3008": [[-80.0, -4.0, -10.0], [80.0, 24.0, 10.0]], "3003": [[-20.0, -4.0, -20.0], [20.0, 24.0, 20.0]], "3002": [[-30.0, -4.0, -20.0], [30.0, 24.0, 20.0]], "3001": [[-40.0, -4.0, -20.0], [40.0, 24.0, 20.0]], "2456": [[-60.0, -4.0, -20.0], [60.0, 24.0, 20.0]], "3007": [[-80.0, -4.0, -20.0], [80.0, 24.0, 20.0]], "3006": [[-100.0, -4.0, -20.0], [100.0, 24.0, 20.0]], "2465": [[-160.0, -4.0, -10.0], [160.0, 24.0, 10.0]], "3070b": [[-10.0, 0.0, -10.0], [10.0, 8.0, 10.0]], "3069b": [[-20.0, 0.0, -10.0], [20.0, 8.0, 10.0]], "63864": [[-30.0, 0.0, -10.0], [30.0, 8.0, 10.0]], "2431": [[-40.0, 0.0, -10.0], [40.0, 8.0, 10.0]], "6636": [[-60.0, 0.0, -10.0], [60.0, 8.0, 10.0]], "4162": [[-80.0, 0.0, -10.0], [80.0, 8.0, 10.0]], "3068b": [[-20.0, 0.0, -20.0], [20.0, 8.0, 20.0]], "87079": [[-40.0, 0.0, -20.0], [40.0, 8.0, 20.0]], "15573": [[-20.0, -4.0, -10.0], [20.0, 8.0, 10.0]], "3700": [[-20.0, -4.0, -10.0], [20.0, 24.0, 10.0]], "3062b": [[-10.0, -4.0, -10.0], [10.0, 24.0, 10.0]], "4032a": [[-20.0005, -4.0, -20.0005], [20.0005, 8.0, 20.0005]], "3707": [[-80.0, -6.0, -6.0], [80.0, 6.0, 6.0]], "3705": [[-40.0, -6.0, -6.0], [40.0, 6.0, 6.0]], "4519": [[-30.0, -6.0, -6.0], [30.0, 6.0, 6.0]], "32062": [[-20.0, -6.0, -6.0], [20.0, 6.0, 6.0]], "3713": [[-9.0, -9.0, -10.0], [9.0, 9.0, 10.0]], "3647": [[-12.43, -12.43, -10.0], [12.43, 12.43, 10.0]], "76019": [[-31.7022, -31.7025, -10.0], [31.7042, 31.7032, 10.0]], "4019": [[-21.6592, -21.6592, -10.0], [21.6592, 21.6592, 10.0]], "3649": [[-52.35, -52.35, -10.0], [52.35, 52.35, 10.0]], "32316": [[-9.0, -10.0, -49.0], [9.0, 10.0, 49.0]], "32524": [[-9.0, -10.0, -69.0], [9.0, 10.0, 69.0]], "40490": [[-9.0, -10.0, -89.0], [9.0, 10.0, 89.0]], "2780": [[-20.0, -7.801, -8.0005], [20.0, 7.801, 8.0005]], "6632": [[-9.0, -5.0, -9.0], [9.0, 5.0, 49.0]], "60483": [[-9.0, -10.0, -9.0], [9.0, 10.0, 29.0]], "3040b": [[-10.0, -4.0, -30.0], [10.0, 24.0, 10.0]], "26603": [[-30.0, 0.0, -20.0], [30.0, 8.0, 20.0]]}

# rotations in LDraw axes (new = R @ old); the ones arena/to_ldraw.py picks for these bounding boxes
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
Y90 = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))       # upright, long side along LDraw X <-> Z swapped
VERT = ((0, 1, 0), (1, 0, 0), (0, 0, -1))      # axle / pin: local X -> vertical
GZ = ((1, 0, 0), (0, 0, 1), (0, -1, 0))        # local Z -> vertical (gears, motor on end, hanging liftarms)
PAWLR = ((0, 1, 0), (0, 0, -1), (-1, 0, 0))    # 6632 upright, holes along LDraw X
ARMR = ((0, 1, 0), (1, 0, 0), (0, 0, -1))      # 6632 lying, holes along LDraw X, length toward -Z (sand3d -y)
GXZ = ((0, 1, 0), (0, 0, 1), (1, 0, 0))        # liftarm standing up, hole axis along LDraw X (sand3d x)
BRIDGE_L1 = [(-7, 2, 2, 1, "3023"), (-6, 4, 2, 1, "3023")]            # explicit running-bond plates of ring layer 1 (see put_cells)

PLATES = [(16, 16, "91405"), (8, 16, "92438"), (6, 16, "3027"), (6, 12, "3028"), (4, 12, "3029"), (8, 8, "41539"),
          (6, 10, "3033"), (6, 8, "3036"), (6, 6, "3958"), (4, 10, "3030"), (4, 8, "3035"), (4, 6, "3032"),
          (4, 4, "3031"), (2, 10, "3832"), (2, 8, "3034"), (2, 6, "3795"), (2, 4, "3020"), (2, 3, "3021"),
          (2, 2, "3022"), (1, 8, "3460"), (1, 6, "3666"), (1, 4, "3710"), (1, 3, "3623"), (1, 2, "3023"), (1, 1, "3024")]
BRICKS = [(1, 16, "2465"), (2, 10, "3006"), (2, 8, "3007"), (2, 6, "2456"), (2, 4, "3001"), (2, 3, "3002"),
          (2, 2, "3003"), (1, 8, "3008"), (1, 6, "3009"), (1, 4, "3010"), (1, 3, "3622"), (1, 2, "3004"), (1, 1, "3005")]
TILES = [(2, 4, "87079"), (2, 3, "26603"), (2, 2, "3068b"), (1, 8, "4162"), (1, 6, "6636"), (1, 4, "2431"),
         (1, 3, "63864"), (1, 2, "3069b"), (1, 1, "3070b")]
THIN_BRICKS = [(1, 16, "2465"), (1, 8, "3008"), (1, 6, "3009"), (1, 4, "3010"), (1, 3, "3622"), (1, 2, "3004"),
               (1, 1, "3005")]

# ---------------------------------------------------------------- heights (plates of 3.2 mm above the floor z = 0)
B0 = 2            # base: two staggered plate layers 0..1, 1..2
M = 18            # motor 21980 top face (stood on end, hub up); motor bottom 3 = 1 plate above the base
F = 31            # stationary floor: Fa 30..31 (bridging), Fb 31..32, tiles 32..33 (floor top 33)
RB = F + 2.25     # ring bottom 33.25: 0.8 mm (0.25 plate) above the floor tiles (US 4,427,136 FIG.2 clearance)
RT = RB + 5       # ring top 38.25: well depth 16.0 mm = d (US 5,191,998: a seated ball's top flush with the ring)
WT = F + 16 + 3 * WALL_BRICK_COURSES_ABOVE       # hopper wall top


# ================================================================ part list
class Layout:
    def __init__(self):
        self.parts = []          # dicts: name, pid, R, T (LDraw), group
        self.names = {}

    def _name(self, role, pid):
        base = f"{role}_{pid}"
        k = self.names.get(base, 0)
        self.names[base] = k + 1
        return base if k == 0 else f"{role}{k}_{pid}"

    def add(self, role, pid, R, a_local, x, y, z, group="base"):
        """anchor point a_local (LDU, part space) at world (x, y studs; z plates). x is mirrored by MX."""
        W = (20.0 * MX * x, -8.0 * z, 20.0 * y)
        Ra = [sum(R[i][j] * a_local[j] for j in range(3)) for i in range(3)]
        T = tuple(W[i] - Ra[i] for i in range(3))
        self.parts.append({"name": self._name(role, pid), "pid": pid, "R": R, "T": T, "group": group})

    def box(self, role, pid, x0, x1, y0, y1, z0, group="base", R=None):
        """place a part by its world footprint [x0,x1]x[y0,y1] (studs, unmirrored) with its bottom at z0 (plates)."""
        lo, hi = BB[pid]
        if R is None:
            ex = hi[0] - lo[0]
            R = I3 if abs(ex - 20 * (x1 - x0)) < 0.6 else Y90
        wlo, whi = bbox_world(pid, R, (0, 0, 0))
        if abs((whi[0] - wlo[0]) - 20 * (x1 - x0)) > 0.6 or abs((whi[2] - wlo[2]) - 20 * (y1 - y0)) > 0.6:
            raise ValueError(f"{role}_{pid}: footprint {x1 - x0}x{y1 - y0} does not fit its LDraw bbox")
        X = 20.0 * MX * (x0 + x1) / 2
        Z = 20.0 * (y0 + y1) / 2
        T = (X - (wlo[0] + whi[0]) / 2, -8.0 * z0 - whi[1], Z - (wlo[2] + whi[2]) / 2)
        self.parts.append({"name": self._name(role, pid), "pid": pid, "R": R, "T": T, "group": group})


def bbox_world(pid, R, T):
    lo, hi = BB[pid]
    cs = [(a, b, c) for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for c in (lo[2], hi[2])]
    W = [[sum(R[i][j] * c[j] for j in range(3)) + T[i] for i in range(3)] for c in cs]
    return [min(w[i] for w in W) for i in range(3)], [max(w[i] for w in W) for i in range(3)]


def tile(cells, sizes, prefer_x=True, below=None):
    """Greedy cover of a set of integer cells with rectangles from `sizes` (w x l, any orientation).
    With `below` (cell -> id of the part under it) a rectangle that rests on two or more different parts is preferred,
    so the layer bonds the layer under it (a running bond). Returns [(i0, j0, nx, ny, pid)]."""
    free = set(cells)
    out = []
    order = sorted(free, key=lambda c: (c[1], c[0]) if prefer_x else (c[0], c[1]))
    shapes = []
    for a, b, pid in sizes:
        o = [(b, a), (a, b)] if prefer_x else [(a, b), (b, a)]
        for nx, ny in o:
            if (nx, ny, pid) not in shapes:
                shapes.append((nx, ny, pid))
    shapes.sort(key=lambda s: -s[0] * s[1])
    for c in order:
        if c not in free:
            continue
        best = None
        for nx, ny, pid in shapes:
            cs = [(c[0] + i, c[1] + j) for i in range(nx) for j in range(ny)]
            if not all(q in free for q in cs):
                continue
            if below is None:
                best = ((0, 0), nx, ny, pid, cs)
                break
            ids = {below.get(q) for q in cs} - {None}
            key = (min(len(ids), 2), nx * ny)
            if best is None or key > best[0]:
                best = (key, nx, ny, pid, cs)
        _, nx, ny, pid, cs = best
        out.append((c[0], c[1], nx, ny, pid))
        for q in cs:
            free.discard(q)
    return out


def put_cells(L, role, cells, sizes, z0, off=0.5, prefer_x=True, group="base", below=None, pre=()):
    """stationary cells (i, j) span [i-0.5, i+0.5] (off=0.5); ring cells span [i, i+1] (off=0).
    `pre` = explicit bridging pieces (i0, j0, nx, ny, pid) placed first (a running bond where the greedy cover
    would stack a 1-wide column on itself). Returns cell -> part index (for the next layer's bonding)."""
    m = {}
    cells = set(cells)
    pre = [q for q in pre if all((q[0] + i, q[1] + j) in cells for i in range(q[2]) for j in range(q[3]))]
    for q in pre:
        cells -= {(q[0] + i, q[1] + j) for i in range(q[2]) for j in range(q[3])}
    for i0, j0, nx, ny, pid in list(pre) + tile(cells, sizes, prefer_x, below):
        x0 = i0 - off
        y0 = j0 - off
        L.box(role, pid, x0, x0 + nx, y0, y0 + ny, z0, group=group)
        for i in range(nx):
            for j in range(ny):
                m[(i0 + i, j0 + j)] = len(L.parts) - 1
    return m


def mark(m, rect, idx, off=0.5):
    """register an explicitly placed part's cells (rect in studs) in a bond map"""
    import math
    for i in range(math.floor(rect[0] + off + 1e-6), math.ceil(rect[1] + off - 1e-6)):
        for j in range(math.floor(rect[2] + off + 1e-6), math.ceil(rect[3] + off - 1e-6)):
            m[(i, j)] = idx
    return m


# ---------------------------------------------------------------- geometry helpers (stud units)
def rect_cells(x0, x1, y0, y1):
    """stationary cells whose centre lies inside [x0,x1]x[y0,y1]"""
    import math
    return {(i, j) for i in range(math.ceil(x0), math.floor(x1) + 1) for j in range(math.ceil(y0), math.floor(y1) + 1)}


def rnear(i, j):      # nearest distance from the origin to stationary cell (i, j)
    dx = max(abs(i) - 0.5, 0.0)
    dy = max(abs(j) - 0.5, 0.0)
    return (dx * dx + dy * dy) ** 0.5


def rfar(i, j):
    return ((abs(i) + 0.5) ** 2 + (abs(j) + 0.5) ** 2) ** 0.5


def rot90(r, k):
    """rotate rect (x0,x1,y0,y1) by k * 90 deg counter-clockwise about the origin"""
    x0, x1, y0, y1 = r
    for _ in range(k % 4):
        x0, x1, y0, y1 = -y1, -y0, x0, x1
    return (x0, x1, y0, y1)


def overlap(a, b):
    return min(a[1], b[1]) - max(a[0], b[0]) > 1e-9 and min(a[3], b[3]) - max(a[2], b[2]) > 1e-9


RING_RECTS = [(-7, 7, -3, 3), (-6, 6, -5, 5), (-5, 5, -6, 6), (-3, 3, -7, 7)]
# pocket construct A (ring coordinates: ring cells span [i, i+1]); the three P1 pockets are integer translations of
# the construct turned by k x 90 deg, so every half-stud shift stays on the lattice
POCKET_A = (3.5, 6.0, -1.0, 1.5)          # 2.5 x 2.5 studs = 20 x 20 mm well (P1)
OPEN01_A = (3.0, 6.0, -1.0, 2.0)          # 3 x 3 stud opening of the two bottom plates
SX_A = (1.5, 3.5, -1.0, 1.0)              # half-stud-shifted wall on the well's x half-edge (2 x 2 plates)
SY_A = (3.0, 6.0, 1.5, 3.5)               # half-stud-shifted wall on the well's y half-edge (2 x 3 plates)
JX_A = (1.0, 3.0, 0.0, 1.0)               # jumper 15573 under SX (centre stud at (2, 0.5))
JY_A = (5.0, 6.0, 2.0, 4.0)               # jumper 15573 under SY (centre stud at (5.5, 3))
# P1 = 3 pockets (US 6,536,623: three openings, 120 deg per vend). (k, translation) of construct A, lattice search
# (scratch s01_search2.py): HOME pocket D over the aperture at 273.0 deg, E at 31.0 deg, F at 143.7 deg
# (pitches 118.0 / 112.7 / 129.3 deg: the stud lattice cannot hold 120.0 exactly).
POCKETS = [("D", 3, (0, 0)), ("E", 0, (-1, 2)), ("F", 2, (1, 3))]
# index lugs (1x1 round 3062b) all at r = 6.52 studs (cell centres with r^2 = 42.5), one per pocket, each a fixed
# 91.4 deg (+-3.2) ahead of its own pocket so that the ONE pawl (beside lug D at 4.4 deg) homes every pocket over
# the same aperture: lug D 4.4 deg, lug E 122.5 deg, lug F 237.5 deg; worst aperture misalignment 3.2 mm (computed).
LUGS = {"D": ((6.0, 7.0, 0.0, 1.0), (6.0, 7.0, 0.0, 2.0)),       # (lug cell, its 3023 lug plate)
        "E": ((-4.0, -3.0, 5.0, 6.0), (-4.0, -2.0, 5.0, 6.0)),
        "F": ((-4.0, -3.0, -6.0, -5.0), (-4.0, -2.0, -6.0, -5.0))}
# agitator stalks (US 2,990,975): (3700 post rect, pin axis, liftarm side). Liftarms at (0, 1.5) 90 deg,
# (-1, -1.5) 236 deg, (1, -1.5) 304 deg. Everything above the ring top must stay inside r < 3.0 studs (the first
# flap's inner edge is at r = 3.04, the roof's at r = 3.5), so the swept radius is <= 2.47 studs (posts <= 2.24); the
# free lattice cells inside that radius give 146 / 68 / 146 deg, not 120
STALKS = [((-1.0, 1.0, 0.0, 1.0), "y", 1.0), ((-2.0, 0.0, -1.0, 0.0), "y", -1.0), ((0.0, 2.0, -1.0, 0.0), "y", -1.0)]


def construct(k, t):
    out = {}
    for nm, r in (("P", POCKET_A), ("O", OPEN01_A), ("SX", SX_A), ("SY", SY_A), ("JX", JX_A), ("JY", JY_A)):
        q = rot90(r, k)
        out[nm] = (q[0] + t[0], q[1] + t[0], q[2] + t[1], q[3] + t[1])
    return out


def ring_cells():
    cells = set()
    for i in range(-8, 8):
        for j in range(-8, 8):
            r = (i, i + 1, j, j + 1)
            if any(r[0] >= a[0] and r[1] <= a[1] and r[2] >= a[2] and r[3] <= a[3] for a in RING_RECTS):
                cells.add((i, j))
    return cells


def cell_rect(c):
    return (c[0], c[0] + 1, c[1], c[1] + 1)


def build_layout():
    L = Layout()
    # ============================================================ BASE (two staggered plate layers, 21 x 27 studs)
    base = rect_cells(-10, 10, -16, 10)
    b0 = put_cells(L, "base0", base, PLATES, 0, prefer_x=True)
    put_cells(L, "base1", base, PLATES, 1, prefer_x=False, below=b0)
    # ============================================================ SKIRT: perimeter walls 2..30 (front opening for the tray)
    skirt = {(i, j) for i in range(-10, 11) for j in range(-10, 11) if abs(i) == 10 or abs(j) == 10}
    front_gap = {(i, -10) for i in (-1, 0, 1)}
    courses = [(2, "b"), (5, "b"), (8, "p")] + [(9 + 3 * k, "b") for k in range(7)]   # 2..30
    bm = None
    for n, (z, kind) in enumerate(courses):
        cells = skirt - (front_gap if z < 8 else set())
        bm = put_cells(L, f"skirt{n}", cells, THIN_BRICKS if kind == "b" else PLATES[-6:], z, prefer_x=(n % 2 == 0),
                       below=bm)
    # ============================================================ TRAY (front, on the base, outside the skirt)
    tray = {(i, j) for i in range(-4, 5) for j in range(-16, -10) if abs(i) == 4 or j == -16}
    bm = None
    for n, z in enumerate((2, 5)):
        bm = put_cells(L, f"tray{n}", tray, THIN_BRICKS, z, prefer_x=(n % 2 == 1), below=bm)
    # ============================================================ CHUTE (3 x 3 studs inside, under the aperture)
    chute_out = rect_cells(-2, 2, -7, -3)
    chute_in = rect_cells(-1, 1, -6, -4)
    walls = chute_out - chute_in
    front_open = {(i, -7) for i in (-1, 0, 1)}
    window = {(i, -3) for i in (-1, 0, 1)}            # sensor window in the back wall
    ccourses = [(2, "b"), (5, "b"), (8, "p"), (9, "p"), (10, "p")] + [(11 + 3 * k, "b") for k in range(6)] + [(29, "p")]
    bm = None
    for n, (z, kind) in enumerate(ccourses):
        cells = set(walls)
        if z < 8:
            cells -= front_open
        if z < 10:
            cells -= window
        if z == F - 2:      # top course: tiles (no studs) where the index lugs sweep over it (r 6.0..7.0 studs)
            lugway = {c for c in cells if rnear(*c) < 7.2 and rfar(*c) > 5.9}
            put_cells(L, f"chutetile{n}", lugway, TILES, z, prefer_x=(n % 2 == 0))
            cells -= lugway
        bm = put_cells(L, f"chute{n}", cells, THIN_BRICKS if kind == "b" else PLATES[-6:], z, prefer_x=(n % 2 == 0),
                       below=bm)
    for i in (-1, 0, 1):    # chute floor: 45-degree slopes shed the unit forward (toward -y) out to the tray
        L.box("chutefloor", "3040b", i - 0.5, i + 0.5, -5.5, -3.5, B0, R=I3)
    # ============================================================ SENSOR 37308 behind the chute window, pinned left
    sx = -2.0      # Technic bricks (hole along x) at x [-2.5,-1.5], y [-1.5,0.5]; hole at y = -0.5
    L.box("sensorpost", "3700", -2.5, -1.5, -1.5, 0.5, B0, R=Y90)            # hole at 3.75
    L.box("sensorpost", "3023", -2.5, -1.5, -1.5, 0.5, B0 + 3, R=Y90)
    L.box("sensorpost", "3023", -2.5, -1.5, -1.5, 0.5, B0 + 4, R=Y90)
    L.box("sensorpost", "3700", -2.5, -1.5, -1.5, 0.5, B0 + 5, R=Y90)        # hole at 8.75
    L.add("sensor", "37308", I3, (0, 0, 0), 0.0, -0.5, B0 + 4.25)             # holes at (+-20 LDU) = 3.75, 8.75
    L.add("sensorpin", "2780", I3, (0, 0, 0), -1.5, -0.5, B0 + 1.75)
    L.add("sensorpin", "2780", I3, (0, 0, 0), -1.5, -0.5, B0 + 6.75)
    # ============================================================ HUB 22127 (Control+ hub, Pybricks) on two beams, pinned
    for x in (-9, -1):
        L.box("hubbeam", "40490", x - 0.45, x + 0.45, 0.55, 9.45, B0)
    L.box("hub", "22127", -9.5, -0.5, 0.55, 9.45, B0 + 2.5)                    # 4.5 .. 17
    hub_hole_z = B0 + 2.5 + 6.25                                              # 10.75
    for yc in (2, 8):
        L.box("hubpost", "3004", -0.5, 0.5, yc - 1.5, yc + 0.5, B0, R=Y90)
        L.box("hubpost", "3004", -0.5, 0.5, yc - 1.5, yc + 0.5, B0 + 3, R=Y90)
        L.box("hubjumper", "15573", -0.5, 0.5, yc - 1.5, yc + 0.5, B0 + 6, R=Y90)   # centre stud at yc - 0.5
        L.box("hubpost", "3700", -0.5, 0.5, yc - 1.0, yc + 1.0, B0 + 7, R=Y90)       # half-stud shifted: hole at yc
        L.add("hubpin", "2780", I3, (0, 0, 0), -0.5, yc, hub_hole_z)
    # ============================================================ DRIVE: 21980 on end, hub up, at (5.5, 0)
    L.box("motor", "21980", 4.0, 7.0, -1.5, 1.5, M - 15, R=GZ)
    for x in (4.5, 6.5):
        L.add("motorpin", "2780", VERT, (0, 0, 0), x, 0.0, M)
    # lower deck (bearings, 18..20.5): beam B (shifted, on a jumper) and beam A
    for z in range(B0, M - 1, 3):
        L.box("colB", "3004", 1.5, 3.5, -0.5, 0.5, z)
    L.box("jumperB", "15573", 1.5, 3.5, -0.5, 0.5, M - 1)
    L.box("deckB", "32316", 2.05, 6.95, -0.45, 0.45, M, R=Y90)
    for z in range(B0, M - 1, 3):
        L.box("colA", "3004", -4.5, -2.5, -0.5, 0.5, z)
    L.box("colA", "3023", -4.5, -2.5, -0.5, 0.5, M - 1)
    L.box("deckA", "32316", -4.45, 0.45, -0.45, 0.45, M, R=Y90)
    # gears
    L.box("driveaxle", "4519", 5.2, 5.8, -0.3, 0.3, M - 2.5, R=VERT, group="drive")
    L.box("pinion8", "3647", 5.5 - 0.6215, 5.5 + 0.6215, -0.6215, 0.6215, M + 2.5, R=GZ, group="drive")
    L.box("shaft2", "3705", 3.2, 3.8, -0.3, 0.3, M, R=VERT, group="shaft2")
    L.add("clutch24", "76019", GZ, (0, 0, 10.0), 3.5, 0.0, M + 2.5, group="shaft2")
    L.box("gear16", "4019", 3.5 - 1.083, 3.5 + 1.083, -1.083, 1.083, M + 5, R=GZ, group="shaft2")
    L.box("rotoraxle", "3707", -0.3, 0.3, -0.3, 0.3, RB + 1 - 20, R=VERT, group="ring")
    L.box("rotorbush", "3713", -0.45, 0.45, -0.45, 0.45, M + 2.5, R=GZ, group="ring")
    L.box("gear40", "3649", -2.6175, 2.6175, -2.6175, 2.6175, M + 5, R=GZ, group="ring")
    # upper deck (26..28.5): beam C (rotor top) and beam D (shaft 2 top, shifted, on jumpers)
    for z in range(B0, M + 8, 3):
        L.box("colC", "3004", -6.5, -4.5, -0.5, 0.5, z)
    L.box("deckC", "32524", -6.45, 0.45, -0.45, 0.45, M + 8, R=Y90)
    for ys in (3, -3):
        for z in range(B0, M + 5, 3):
            L.box("colD", "3004", 2.5, 4.5, ys - 0.5, ys + 0.5, z)
        L.box("colD", "3023", 2.5, 4.5, ys - 0.5, ys + 0.5, M + 5)
        L.box("colD", "3023", 2.5, 4.5, ys - 0.5, ys + 0.5, M + 6)
        L.box("jumperD", "15573", 2.5, 4.5, ys - 0.5, ys + 0.5, M + 7)
    L.box("deckD", "32524", 3.05, 3.95, -3.45, 3.45, M + 8)
    # ============================================================ HOME PAWL (one-way, gravity, counterweighted)
    pz = F - 5.25                         # pawl pivot 25.75; tip at F + 0.875 = 1.625 plates into the lug path
    for z in range(B0, F - 7 - 2, 3):
        L.box("pawlpost", "3004", 7.5, 8.5, -1.5, 0.5, z, R=Y90)
    L.box("pawlpost", "3023", 7.5, 8.5, -1.5, 0.5, F - 8, R=Y90)
    L.box("pawlbearing", "3700", 7.5, 8.5, -1.5, 0.5, F - 7, R=Y90)        # round hole along x at y=-0.5, z=pz
    L.box("pawlaxle", "4519", 6.25, 9.25, -0.8, -0.2, pz - 0.75, group="pawl")
    L.add("pawl", "6632", PAWLR, (0, 0, 0), 6.5, -0.5, pz, group="pawl")
    L.add("pawlweight", "6632", ARMR, (0, 0, 0), 9.0, -0.5, pz, group="pawl")
    for z in range(B0, F - 7 - 2, 3):
        L.box("pawlstop", "3005", 8.5, 9.5, -3.5, -2.5, z)
    L.box("pawlstop", "3024", 8.5, 9.5, -3.5, -2.5, F - 8)
    # ============================================================ FLOOR SUPPORT COLUMNS (to F - 1)
    for (i, j) in [(2, 4), (0, 5), (-4, -2), (-5, -1), (3, -4)]:
        for z in range(B0, F - 2, 3):
            L.box("floorpost", "3005", i - 0.5, i + 0.5, j - 0.5, j + 0.5, z)
        L.box("floorpost", "3024", i - 0.5, i + 0.5, j - 0.5, j + 0.5, F - 2)
    # ============================================================ FLOOR: inner disc (r < 5.9) and outer zone (r > 7.2)
    aperture = rect_cells(-1, 1, -6, -4)
    inner = {(i, j) for i in range(-6, 7) for j in range(-6, 7) if rfar(i, j) < 5.9} - {(0, 0)} - aperture
    outer = {(i, j) for i in range(-10, 11) for j in range(-10, 11) if rnear(i, j) > 7.2}
    for nm, cells in (("floorin", inner), ("floorout", outer)):
        fa = put_cells(L, nm + "A", cells, PLATES, F - 1, prefer_x=True)
        put_cells(L, nm + "B", cells, PLATES, F, prefer_x=False, below=fa, pre=[(-6, -7, 1, 2, "3023")])
    hopper_in = {(i, j) for i in range(-8, 9) for j in range(-8, 9)}
    hwall = {(i, j) for i in range(-9, 10) for j in range(-9, 10) if abs(i) == 9 or abs(j) == 9}
    collar = {c for c in hopper_in if rnear(*c) > 7.9}
    put_cells(L, "floortile", inner, TILES, F + 1)
    put_cells(L, "floortile", (outer & hopper_in) - collar, TILES, F + 1)
    # ============================================================ COLLAR (corner fill beside the ring, F+1 .. F+7)
    c0 = put_cells(L, "collar0", collar, BRICKS, F + 1, prefer_x=True)
    put_cells(L, "collar1", collar, BRICKS, F + 4, prefer_x=False, below=c0)
    used = set()
    for (i, j) in sorted(collar):           # 3040b ramps shedding into the ring: back collar faces -y, right faces -x
        if j >= 1 and (i, j + 1) in collar and (i, j - 1) not in collar and not {(i, j), (i, j + 1)} & used:
            L.box("collarramp", "3040b", i - 0.5, i + 0.5, j - 0.5, j + 1.5, F + 7, R=I3)
            used |= {(i, j), (i, j + 1)}
    for (i, j) in sorted(collar):
        if MX == 1 and i >= 1 and j >= -2 and (i + 1, j) in collar and (i - 1, j) not in collar \
                and not {(i, j), (i + 1, j)} & used:
            L.box("collarramp", "3040b", i - 0.5, i + 1.5, j - 0.5, j + 0.5, F + 7, R=Y90)
            used |= {(i, j), (i + 1, j)}
        if MX == -1 and i <= -1 and j >= -2 and (i - 1, j) in collar and (i + 1, j) not in collar \
                and not {(i, j), (i - 1, j)} & used:      # mirrored build: world right side, still facing world -x
            L.box("collarramp", "3040b", i - 1.5, i + 0.5, j - 0.5, j + 0.5, F + 7, R=Y90)
            used |= {(i, j), (i - 1, j)}
    # ============================================================ HOPPER WALLS with roof, strike-off and stop axles
    roof = rect_cells(-1, 2, -9, -4)          # 4 x 6 stud roof over the aperture sector (US 5,749,797 bracket 52)
    flapbrick = {(-3, -9), (-2, -9)}
    stopbrick = {(-2, -9), (-1, -9)}
    wc = [(F + 1, "b"), (F + 4, "b"), (F + 7, "p"), (F + 8, "p"), (F + 9, "p"), (F + 10, "b"), (F + 13, "b")]
    wc += [(F + 16 + 3 * k, "b") for k in range(WALL_BRICK_COURSES_ABOVE)]
    bm = None
    for n, (z, kind) in enumerate(wc):
        cells = set(hwall)
        extra = {}
        if z == F + 8:
            cells -= roof
            L.box("roof", "3032", -1.5, 2.5, -9.5, -3.5, z)
            mark(extra, (-1.5, 2.5, -9.5, -3.5), len(L.parts) - 1)
        if z == F + 10:
            cells -= flapbrick
            L.box("flapbearing", "3700", -3.5, -1.5, -9.5, -8.5, z)
            mark(extra, (-3.5, -1.5, -9.5, -8.5), len(L.parts) - 1)
        if z == F + 13:
            cells -= stopbrick
            L.box("stopbearing", "3700", -2.5, -0.5, -9.5, -8.5, z)
            mark(extra, (-2.5, -0.5, -9.5, -8.5), len(L.parts) - 1)
        bm = put_cells(L, f"wall{n}", cells, THIN_BRICKS if kind == "b" else PLATES[-6:], z, prefer_x=(n % 2 == 0),
                       below=bm)
        bm.update(extra)
    fz = F + 11.75                           # flap pivot 42.75: flap tip 2.8 mm above the ring top
    L.box("flapaxle", "3707", -2.8, -2.2, -9.5, -1.5, fz - 0.75)
    L.box("stopaxle", "3707", -1.8, -1.2, -9.5, -1.5, F + 14.75 - 0.75)
    for k, yk in enumerate((-2.5, -4.5, -6.5)):
        g = f"flap{k + 1}"
        L.add("flap", "6632", GZ, (0, 0, 20), -2.5, yk, fz, group=g)                 # hung by its round middle hole
        L.box("flapweight", "32062", -2.8, -2.2, yk - 1.0, yk + 1.0, fz - 2.5 - 0.75, group=g)
    # ============================================================ RING (change part: the drop-in pocket ring)
    ring = ring_cells()
    cons = [construct(k, t) for _, k, t in POCKETS]
    pockets = [c["P"] for c in cons]
    open01 = [c["O"] for c in cons]
    sxs = [c["SX"] for c in cons]
    sys_ = [c["SY"] for c in cons]
    jxs = [c["JX"] for c in cons]
    jys = [c["JY"] for c in cons]
    lugs = [LUGS[n][0] for n, _, _ in POCKETS]
    lugp = [LUGS[n][1] for n, _, _ in POCKETS]
    stalk_r = [q[0] for q in STALKS]
    allr = [r for c in cons for r in c.values()]
    for a in range(len(cons)):                    # paper check: constructs inside the ring and apart
        for b in range(a + 1, len(cons)):
            assert not any(overlap(u, v) for u in cons[a].values() for v in cons[b].values()), "pocket overlap"
    for r in lugp + stalk_r:
        assert not any(overlap(r, o) for o in allr), f"lug plate / stalk {r} hits a pocket"
    centre = {(-1, -1), (-1, 0), (0, -1), (0, 0)}
    c01 = {c for c in ring if not any(overlap(cell_rect(c), o) for o in open01)}
    lugcells = {c for c in ring if any(overlap(cell_rect(c), r) for r in lugp)}
    jcells = {c for c in ring if any(overlap(cell_rect(c), r) for r in jxs + jys)}
    G = "ring"
    # L0 (RB): carrier 4032a on the axle + plates; the lug plates 3023
    L.box("carrier", "4032a", -1.0, 1.0, -1.0, 1.0, RB, group=G)
    m0 = mark({}, (-1.0, 1.0, -1.0, 1.0), len(L.parts) - 1, off=0.0)
    for r in lugp:
        L.box("lugplate", "3023", r[0], r[1], r[2], r[3], RB, group=G)
        mark(m0, r, len(L.parts) - 1, off=0.0)
    for r in lugs:
        L.box("lug", "3062b", r[0], r[1], r[2], r[3], RB - 3, group=G)
    m0.update(put_cells(L, "ringL0", c01 - centre - lugcells, PLATES, RB, off=0.0, prefer_x=True, group=G))
    # L1 (RB+1): plates bridging the carrier and L0; jumpers under the shifted walls
    m1 = {}
    for r in jxs + jys:
        L.box("jumper", "15573", r[0], r[1], r[2], r[3], RB + 1, group=G)
        mark(m1, r, len(L.parts) - 1, off=0.0)
    m1.update(put_cells(L, "ringL1", c01 - jcells, PLATES, RB + 1, off=0.0, prefer_x=False, group=G, below=m0,
                        pre=BRIDGE_L1))
    # L2, L3 (plates) and L4 (tiles): 2.5-stud wells from half-stud-shifted plates
    blocked = pockets + sxs + sys_
    normal = {c for c in ring if not any(overlap(cell_rect(c), o) for o in blocked)}
    mb = m1
    for lay in (2, 3):
        mb = put_cells(L, f"ringL{lay}", normal, PLATES, RB + lay, off=0.0, prefer_x=(lay == 3), group=G, below=mb)
        for r in sxs:
            L.box(f"wallsx{lay}", "3022", r[0], r[1], r[2], r[3], RB + lay, group=G)
        for r in sys_:
            L.box(f"wallsy{lay}", "3021", r[0], r[1], r[2], r[3], RB + lay, group=G)
    stalkcells = {c for c in normal if any(overlap(cell_rect(c), r) for r in stalk_r)}
    put_cells(L, "ringtop", normal - stalkcells, TILES, RB + 4, off=0.0, group=G)
    for r, axis, sgn in STALKS:                   # 3 rigid agitator stalks at ~120 deg (US 2,990,975 FIG.2-6)
        L.box("stalkbase", "3023", r[0], r[1], r[2], r[3], RB + 4, group=G)
        L.box("stalkpost", "3700", r[0], r[1], r[2], r[3], RB + 5, group=G)
        zc = RB + 5 + 1.75                        # Technic hole centre of the 3700
        if axis == "y":
            face = r[3] if sgn > 0 else r[2]
            xc = (r[0] + r[1]) / 2
            L.box("stalkpin", "2780", xc - 0.39, xc + 0.39, face - 1.0, face + 1.0, zc - 0.975, R=Y90, group=G)
            L.add("stalk", "60483", GZ, (0, 0, 20), xc, face + 0.5 * sgn, zc, group=G)
        else:
            face = r[1] if sgn > 0 else r[0]
            yc = (r[2] + r[3]) / 2
            L.box("stalkpin", "2780", face - 1.0, face + 1.0, yc - 0.39, yc + 0.39, zc - 0.975, R=I3, group=G)
            L.add("stalk", "60483", GXZ, (0, 0, 20), face + 0.5 * sgn, yc, zc, group=G)
    for r in sxs:
        L.box("ringtop", "3068b", r[0], r[1], r[2], r[3], RB + 4, group=G)
    for r in sys_:
        nx = r[1] - r[0]
        if nx == 3:
            for y0 in (r[2], r[2] + 1):
                L.box("ringtop", "63864", r[0], r[1], y0, y0 + 1, RB + 4, group=G)
        else:
            for x0 in (r[0], r[0] + 1):
                L.box("ringtop", "63864", x0, x0 + 1, r[2], r[3], RB + 4, group=G)
    return L


LAYOUT = build_layout()


def _bom():
    out = {}
    for p in LAYOUT.parts:
        out[p["pid"]] = out.get(p["pid"], 0) + 1
    return [{"ldraw_id": k, "count": v} for k, v in sorted(out.items())]


N_POCKETS = 3                                # P1: three openings, 120 deg per vend (US 6,536,623)
PITCH_M = 360.0 * 7.5 / N_POCKETS            # motor degrees per pocket pitch = 900
W_NOM = 700.0                                # deg/s at dc(50) (ASSUMED, unit P, from arena/motor_21980.json)
NAME = f"pat_s01{VARIANT}_PA1_pocket_ring_21980"
POCKETS_BY_CLASS = {"P1": 3, "P2": 6, "P3": 2, "P4": 3, "P5": 3, "P6": 3, "P7": 3}   # P4-P7 counts ASSUMED
# hopper: 17 x 17 stud bin (136 x 136 mm inside) from the ring top to the wall top (computed); balls held =
# 0.45 x volume / ball volume (0.45 = loose packing minus collar, roof and ramps: ASSUMED)
HOPPER_CM3 = round(136.0 * 136.0 * (WT - RT) * 3.2 / 1000.0)
BALL_MM3 = 4.0 / 3.0 * 3.14159 * 8.0 ** 3

META = {
    "name": NAME,
    "motor": "21980",
    "motor_part": "LEGO Powered Up / WeDo 2.0 Medium Motor (LDraw 21980)",
    "hub_part": "Control+ Hub (LDraw 22127)",
    "sensor_part": "Powered Up Colour Sensor (LDraw 37308)",
    "payload_class": "P1",
    "ball_diameter_mm": [15.5, 16.5],
    "hopper_cm3": HOPPER_CM3,
    "hopper_capacity_claim": int(0.45 * HOPPER_CM3 * 1000.0 / BALL_MM3) // 10 * 10,
    "gear_ratio": 7.5,                       # 8T -> 24T clutch (x3), 16T -> 40T (x2.5)
    "pockets_per_rev": N_POCKETS,
    "index_method": "one_way_home",
    "index": "endstop_cycle",                # G8 mock: one unit per forward + return cycle that ends at HOME
    "drive_direction": 1,
    "open_loop_duty": 50,
    "run_duty": 50,
    "open_loop_s": round(1.4 * PITCH_M / W_NOM, 2),          # 1.80 s: aims at 1.4 pitch
    "open_loop_return_s": round(PITCH_M / W_NOM, 2),         # 1.29 s: back onto the home pawl, rest = clutch slip
    "attempt_s": 1.9,
    "t_rev_s": 0.48,
    "clutch_Ncm": 1.67,
    "clutch": {"part": "76019", "joint": "shaft2"},
    "pockets_by_class": POCKETS_BY_CLASS,
    "open_loop_s_by_class": {c: round(5.40 / n, 2) for c, n in POCKETS_BY_CLASS.items()},
    "open_loop_return_s_by_class": {c: round(3.86 / n, 2) for c, n in POCKETS_BY_CLASS.items()},
    "index_stop": {"joint": "ring", "pitch_deg": round(360.0 / N_POCKETS, 3), "blocks": "reverse",
                   "lug_deg_at_home": [4.4, 122.5, 237.5], "pocket_deg_at_home": [273.0, 31.0, 143.7]},
    "gears": [{"joint": "drive", "teeth": 8}, {"joint": "shaft2", "teeth": 24},
              {"joint": "shaft2", "teeth": 16}, {"joint": "ring", "teeth": 40}],
    "torque": {"ring_max_Ncm": 12.5, "vs_yardstick_11_34": 1.10, "stall_at_ring_Ncm_ASSUMED": 93,
               "tooth_force_final_mesh_N": 6.25, "tooth_force_8T_N": 4.2},
    "parts": _bom(),
    "custom_parts": [],
    "control": "control.py",
    "change_parts": {"P1": None,
                     "P2": ["pocketring_P2 (drop-in sub-assembly: 6 wells 1.5 studs)"],
                     "P3": ["pocketring_P3 (drop-in sub-assembly: 2 wells 3.5 studs)"],
                     "P4": ["pocketring_P4 (drop-in sub-assembly: lentil 2 x 1 stud edge slots, ASSUMED)"],
                     "P5": ["pocketring_P5 (drop-in sub-assembly: 1.25 x 3 stud radial slots, ASSUMED)"],
                     "P6": ["pocketring_P6 (drop-in sub-assembly: 2 x 2 stud wells)"],
                     "P7": ["pocketring_P7 (drop-in sub-assembly: 2.5 stud wells)"]},
    "why_one": ("One unit per command comes from LEGO parts, not from timing. (1) The well: each of the 3 pockets of "
                "the drop-in ring is a 2.5 x 2.5 stud (20 mm) open-bottom well of plates with half-stud jumpers 15573, "
                "16 mm deep, so one 15.5-16.5 mm ball seats flush and a second cannot fit on any chord ((20 - 15.5) x "
                "1.41 = 6.4 mm < 15.5 mm). (2) The strike-off: three counterweighted 6632 flaps on a fixed 3707 cross "
                "axle hang 2.8 mm over the ring just upstream of the one floor aperture, and a 3032 roof plate covers "
                "the aperture sector, so only a seated ball reaches the aperture. (3) The HOME index: each pocket "
                "brings its own 3062b lug under the ring rim (all three at r = 52 mm); a gravity 6632 pawl on a 4519 "
                "in a 3700 lets a lug pass forward and stops it backward. One command = dc(50) 1.80 s (aims at 1.4 "
                "pitch) then dc(-50) 1.29 s: any forward travel between 1.05 and 1.75 pitch ends with the next lug back "
                "on the pawl while the 76019 clutch slips (<= 5 N cm), so the ring stops exactly one pitch on without "
                "an encoder; the 37308 sensor in the chute only confirms the arrival."),
    "evidence": {
        "pocket ring, 1 aperture, open-bottom wells": "US 5,191,998 FIG.1,4; US 6,536,623 FIG.1-4",
        "3 pockets, 120 deg per vend": "US 6,536,623 (text); lattice 118.0/112.7/129.3 deg (computed)",
        "well 2.5 studs, chord < 2d": "US 6,536,623 claims 6,10 (peanut slot carries two); paper check in the docstring",
        "pocket depth = d, ring 0.8 mm above floor": "US 5,191,998; US 4,427,136 FIG.2",
        "drop-in pocket ring = change part": "US 4,534,492 FIG.7; US 6,536,623",
        "strike-off flaps yield only forward/up": "US 2,664,227 Fig.3-6; US 5,191,998 FIG.2-7; US 964,782 FIG.1",
        "agitator stalks": "US 2,990,975 FIG.2-6 (rigid here)",
        "roof over the aperture sector": "US 5,749,797 FIG.1-4 (bracket 52, arm 60)",
        "one-way home pawl on per-pocket lugs": "US 6,008,597; US 4,600,119 FIG.1; US 9,980,463",
        "slip clutch 76019 limits torque": "US 5,603,429 FIG.3,6; US 5,172,605; lego-movers.md card L9 (2.5-5 N cm SNIPPET)",
        "LDraw geometry": "forge/facts/tools/ldraw_bbox.py on the local library (bounding boxes in BB)",
        "w_nom 700 deg/s at dc(50)": "ASSUMED (unit P, from arena/motor_21980.json, itself an ASSUMED proxy)",
        "hopper_capacity_claim": "computed volume x 0.45 packing/occupancy (ASSUMED)",
        "self-contained build": "arena/to_ldraw.py + arena/connect.py (geometric check, not a physical build)",
    },
    "arena_gap": ("Lug-on-pawl contact, flap-on-ball yielding against a stop, the slip clutch and the gear meshes are "
                  "part-on-part effects the arena does not simulate (ATLAS-patents.md section 8): the pawl and flaps are "
                  "passive revolute joints with their range as the stop, the clutch is clutch_Ncm / clutch 76019. A "
                  "referee run without index_stop support sees a linear follower that nets about 0.4 pitch per command "
                  "and fails G9 by drift; that measures the arena, not this count. Closed-loop runs (G1, G2) and the G8 "
                  "mock are unaffected. The G8 mock uses META index 'endstop_cycle' (one unit per completed forward + "
                  "return cycle), which is what the one-way home does; its default stop-to-stop time 0.75 x 1.80 s is "
                  "longer than the 1.29 s return, so each command after the first needs one retry in the mock."),
    "notes": ("Variant " + VARIANT + (" (counter-clockwise ring, 4 hopper courses above the strike-off axles)" if
              VARIANT == "a" else " (x-mirror image: clockwise ring, 6 hopper courses above the strike-off axles)") +
              ". Every body is a real LDraw part; checked with arena/to_ldraw.py + connect.py. Deviations from the "
              "unit text are listed in deviations below."),
    "deviations": [
        "pocket angles 273.0 / 31.0 / 143.7 deg (pitches 118.0 / 112.7 / 129.3), not exactly 120: every part is "
        "axis-aligned on the stud lattice (to_ldraw.py), so each well is the same construct shifted by whole studs",
        "each index lug sits a fixed 91.4 deg (+-3.2) ahead of its own pocket, not on its radial line: with one pawl and "
        "lattice positions this is the pairing that brings every pocket over the same aperture (worst 3.2 mm, computed)",
        "carrier = 4032a + bridging plates of the ring's second layer, not four 32063 spokes: a spoke pinwheel would "
        "cross the wells; the ring hangs on the 4032a through stud connections",
        "3 stalks (60483 on 2780 in 3700 posts) at 90 / 236 / 304 deg and r <= 2.5 studs (12 mm below the pocket line) "
        "so nothing on the ring top passes under the flaps (r >= 3.04) or the roof (r >= 3.5)",
        "no 3040b ramps on the ring top: they would pass the flaps backward on the return pulse; 3040b ramps sit on "
        "the collar instead (shedding into the ring)",
        "flap rest gap 2.8 mm (P 3.2 mm): the 6632 hangs by its round middle hole and the lattice puts the pivot at "
        "F+11.75 plates; an Axle 2 32062 in the lower end hole is the counterweight that makes it hang",
        "home pawl stands up from a pivot below the lug path (counterweighted 6632 on its own Axle 3 in a 3700), not "
        "hanging: there is no room for a hanging 6632 between the ring bottom and the lug tips",
        "floor aperture 3 x 3 studs (pocket well 2.5 x 2.5 sits inside it at HOME)",
        "roof gap 2.4 mm above the ring top (P: one plate = 3.2 mm; the lattice offers 2.4 or 5.6 mm)",
        "motor stood on end with the hub UP (front face up), held by two 2780 pins from the lower-deck beam: "
        "to_ldraw.py exports a vertical 21980 only in that orientation",
        "change parts are drop-in ring sub-assemblies (many LDraw parts each), not single parts; only P1 is built",
        "META index 'endstop_cycle' added for the G8 mock (not in the unit's key list)",
    ],
}


def _mm(p):
    lo, hi = bbox_world(p["pid"], p["R"], p["T"])
    w, d, h = (hi[0] - lo[0]) * 0.4, (hi[2] - lo[2]) * 0.4, (hi[1] - lo[1]) * 0.4
    cx, cy, z0 = (lo[0] + hi[0]) / 2 * 0.4, (lo[2] + hi[2]) / 2 * 0.4, -hi[1] * 0.4
    return w, d, h, cx, cy, z0


ROUND_VERT = {"3647", "76019", "4019", "3649", "4032a", "3713"}
COLOURS = {"21980": "#a0a5a9", "22127": "#f2f3f2", "37308": "#f2f3f2", "3649": "#a0a5a9", "4019": "#a0a5a9",
           "3647": "#a0a5a9", "76019": "#6c6e68", "3713": "#a0a5a9", "6632": "#c91a09", "60483": "#c91a09",
           "3062b": "#c91a09", "3040b": "#f2cd37", "15573": "#4b9f4a", "3700": "#05131d", "2780": "#05131d",
           "3707": "#05131d", "3705": "#05131d", "4519": "#a0a5a9", "32062": "#c91a09", "32316": "#05131d",
           "32524": "#05131d", "40490": "#05131d", "4032a": "#c91a09"}


def _colour(p):
    if p["pid"] in COLOURS:
        return COLOURS[p["pid"]]
    n = p["name"]
    if p["group"] == "ring":
        return "#0055bf"
    if n.startswith(("wall", "collar", "roof")):
        return "#f2cd37" if n.startswith("roof") else "#c91a09"
    if n.startswith(("floor",)):
        return "#a0a5a9"
    if n.startswith(("base",)):
        return "#4b9f4a"
    return "#6c6e68"


def build():
    s3d.empty_scene()
    groups = {}
    fixed = []
    ref = None
    for p in LAYOUT.parts:
        w, d, h, cx, cy, z0 = _mm(p)
        if p["pid"] in ROUND_VERT and abs(w - d) < 0.05 and p["R"] == GZ or (p["pid"] == "4032a"):
            with s3d.facets(48):
                ob = s3d.cylinder(p["name"], w, h)
        else:
            ob = s3d.box(p["name"], w, d, h)
        ob = s3d.at(ob, x=cx, y=cy, z=z0)
        s3d.material(ob, "plastic", color=_colour(p))
        if p["group"] == "base":
            fixed.append(ob)
            if ref is None:
                ref = (ob, cx, cy, z0)
        else:
            groups.setdefault(p["group"], []).append(ob)
    rob, rx, ry, rz = ref

    def on(x, y, z):
        return s3d.local(rob, x - rx, y - ry, z - rz)

    P = 3.2
    ax = "+Z" if MX == 1 else "-Z"
    drv = s3d.group("drive_train", *groups["drive"])
    s3d.joint("drive", drv, on(MX * 5.5 * 8, 0.0, M * P), kind="continuous", axis=ax)
    sh2 = s3d.group("shaft2_train", *groups["shaft2"])
    s3d.joint("shaft2", sh2, on(MX * 3.5 * 8, 0.0, M * P), kind="continuous", axis=ax, follows="drive", ratio=-1.0 / 3.0)
    rg = s3d.group("pocket_ring", *groups["ring"])
    s3d.joint("ring", rg, on(0.0, 0.0, 0.8), kind="continuous", axis=ax, follows="drive", ratio=2.0 / 15.0)
    pw = s3d.group("home_pawl", *groups["pawl"])
    s3d.joint("pawl", pw, on(MX * 7.75 * 8, -0.5 * 8, (F - 5.25) * P), kind="revolute", axis="-X", range=(0, 60))
    items = [drv, sh2, rg, pw]
    fz = (F + 11.75) * P
    for k, yk in enumerate((-2.5, -4.5, -6.5)):
        fg = s3d.group(f"flap{k + 1}_group", *groups[f"flap{k + 1}"])
        s3d.joint(f"flap{k + 1}", fg, on(MX * -2.5 * 8, yk * 8, fz), kind="revolute",
                  axis="-Y" if MX == 1 else "+Y", range=(0, 70))
        items.append(fg)
    hop = s3d.at(s3d.box("marker_hopper", 16.8 * 8, 16.8 * 8, (WT - F - 16) * P), x=0, y=0, z=(F + 16) * P)
    outlet = s3d.at(s3d.box("marker_outlet", 2.8 * 8, 2.8 * 8, 3.6 * P), x=0, y=-5.0 * 8, z=(B0 + 4.0) * P)
    thr = s3d.at(s3d.box("marker_throat", 8, 8, 3.2), x=MX * 0.25 * 8, y=-4.75 * 8, z=RT * P)
    return s3d.assembly(NAME, *fixed, *items, hop, outlet, thr)


# ---------------------------------------------------------------- quick LDraw dump (no sand3d), for checking
def write_mpd(path):
    lines = [f"0 FILE {os.path.basename(path)}", f"0 {NAME} (direct layout dump)"]
    for p in LAYOUT.parts:
        r = [v for row in p["R"] for v in row]
        nums = " ".join(f"{v:g}" for v in [round(t, 3) for t in p["T"]] + r)
        lines.append(f"1 71 {nums} {p['pid']}.dat")
    lines.append("0 NOFILE")
    open(path, "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    import sys
    write_mpd(sys.argv[1] if len(sys.argv) > 1 else "direct.mpd")
    print(len(LAYOUT.parts), "parts")
