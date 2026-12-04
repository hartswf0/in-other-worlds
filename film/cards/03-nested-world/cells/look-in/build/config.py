"""Cell look-in: shared geometry, planes, camera path. All numbers measured or declared here."""
import os, json, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.dirname(HERE)
FILM = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(FILM, 'sources', 'look-in')
FRAMES = os.path.join(CELL, 'frames-render')
LOGS = os.path.join(CELL, 'logs')
LAYERS = os.path.join(CELL, 'layers')
SPAN_INDEX = os.path.join(HERE, 'span_index.json')

W = H = 960
FPS = 24
PAPER = (251, 243, 234)
BLACK = (30, 30, 26)
OCHRE = (160, 114, 40)
GEO = json.load(open(os.path.join(FILM, 'ref', 'geometry.json')))['stage_px']
CX = GEO['centre_x']                     # 477.3
RAD = GEO['radii']                       # 240, 189.6, 135.2, 95.5
CYS = GEO['centres_y']                   # 401.8, 452.2, 506.5, 546.3
# The film camera's principal point is the centre of the card's empty middle:
# everything on the camera axis converges on the address the card leaves open.
P = (CX, CYS[3])
F = 960.0                                # focal length in px

# ---- shots (frames at 24 fps) ----
SHOTS = [('A', 0, 18), ('B', 18, 138), ('C', 138, 230), ('D', 230, 240)]
NFRAMES = 240
SRC_FPS = 29.97

# ---- source measurements (measured from frames, see logs/measure.json) ----
PORT = dict(cx=153.0, cy=129.0, frame=270,
            rings=[  # name, r_in, r_out (source px), sector used (deg, source angle, y down), copies
                dict(name='R3', r_in=122.5, r_out=153.5, sector=(-44.0, 44.0)),
                dict(name='R2', r_in=156.5, r_out=166.5, sector=(10.0, 40.0)),
                dict(name='R1', r_in=168.5, r_out=186.0, sector=(-44.0, -26.0)),
            ])
MIRROR = dict(ref_frame=60, cx=252.0, cy=305.0, r_glass=114.0, r_rim=126.0)

# ---- planes: world z, world centre Y (X = 0 for all), world radii ----
# start view (camera at origin): screen scale s = F / z
def _plane(z, screen_c_y, screen_r_out, r_in_src, r_out_src):
    s = F / z
    return dict(z=z, Y=-(screen_c_y - P[1]) / s, W_out=screen_r_out / s,
                W_in=screen_r_out / s * r_in_src / r_out_src)

# each ring rests on the inner bottom of the one in front of it in the opening tableau
_r = {r['name']: r for r in PORT['rings']}
PL = {}
# opening tableau (camera at origin): the rings lie nested, nearly touching at the bottom, and the
# mirror is behind R3's bottom band
PL['R1'] = _plane(10.0, 396.0, 440.0, _r['R1']['r_in'], _r['R1']['r_out'])
PL['R2'] = _plane(12.0, 393.0, 400.0, _r['R2']['r_in'], _r['R2']['r_out'])
PL['R3'] = _plane(14.0, 420.0, 347.0, _r['R3']['r_in'], _r['R3']['r_out'])
_m3 = 420.0 + 347.0 * 0.5 * (1 + _r['R3']['r_in'] / _r['R3']['r_out'])     # mid-band of R3 at the bottom
ZM = 24.0
SM0 = F / ZM
WG = 30.0 / SM0                          # mirror glass (hole) world radius: 30 px at start
YM = -(_m3 - P[1]) / SM0                 # mirror hides behind R3's bottom band at the start
PL['M'] = dict(z=ZM, Y=YM, W_in=WG, W_out=WG * MIRROR['r_rim'] / MIRROR['r_glass'])
DZ_HOLD = F * WG / 300.0                 # glass r = 300 px
ZF = ZM + 0.6                            # the reflection lies behind the glass
PL['F'] = dict(z=ZF, Y=YM, W_out=300.0 * (DZ_HOLD + 0.6) / F)       # face disc exactly fills the glass at the hold
CZ_C_END = ZM + 0.5
R_FC = 372.0                             # final screen radius of the box-camera disc
D_END = 12.4
ZFC = CZ_C_END + D_END
PL['FC'] = dict(z=ZFC, Y=YM, W_out=R_FC * D_END / F)
ORDER_BACK_TO_FRONT = ['FC', 'F', 'M', 'R3', 'R2', 'R1']


def camera_path():
    """Camera (X=0, Y, Z) per film frame for shots B and C. Returns dict frame -> (cy, cz)."""
    cam = {}
    cz = 0.0
    cz_hold = ZM - DZ_HOLD
    nB = SHOTS[1][2] - SHOTS[1][1]
    for k in range(nB):
        # dolly with weight: accelerates from rest, cruises, then a proportional brake on the mirror
        ramp = 0.0 if k < 4 else min(0.21, 0.03 * (k - 3))
        if k > 46:
            ramp = min(0.75, 0.21 + 0.035 * (k - 46))
        v = min(ramp, 0.085 * (cz_hold - cz) + 0.0015)
        cam[SHOTS[1][1] + k] = cz
        cz = min(cz + v, cz_hold)
    czB_end = cam[SHOTS[1][2] - 1]
    nC = SHOTS[2][2] - SHOTS[2][1]
    for k in range(nC):
        u = min(1.0, k / 16.0)
        e = 1 - (1 - u) ** 2                                  # runs in, brakes to a stop
        cam[SHOTS[2][1] + k] = czB_end + (CZ_C_END - czB_end) * e
    out = {}
    for f, z in cam.items():
        # the camera keeps near the ring axis until it is through R3, then drops onto the mirror's axis
        if z <= 14.0:
            h = 0.27 * (z / 14.0) ** 2
        else:
            u = min(1.0, (z - 14.0) / 3.5)
            h = 0.27 + 0.73 * (u * u * (3 - 2 * u))
        cy = YM * h
        out[f] = (cy, z)
    return out


def project(plane, cy, cz):
    """screen scale and screen centre of a plane for camera (0, cy, cz). None if behind camera."""
    dz = plane['z'] - cz
    if dz <= 0.02:
        return None
    s = F / dz
    return s, (P[0], P[1] - s * (plane['Y'] - cy))


def shot_of(f):
    for n, a, b in SHOTS:
        if a <= f < b:
            return n, f - a
    raise ValueError(f)
