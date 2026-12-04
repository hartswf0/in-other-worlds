#!/usr/bin/env python3
"""The stage as a world: rig (B2), collision runtime and boundary atlas (S237), mechanic contract (S224).

Coordinates: stage pixels, x right, y down. Angles in degrees, positive = clockwise on screen.
Everything that reaches the screen is rendered from poses that have passed World.move().
"""
import copy, hashlib, json, math, os
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.dirname(HERE)
LAY = os.path.join(CELL, 'layers')
RIG = json.load(open(os.path.join(LAY, 'rig.json')))
W = H = 960
PAPER = (251, 243, 234); BLACK = (28, 28, 26)
DISC_C = (407.6, 404.1); DISC_R = 228.9
RING_R = 216.7; RING_APART = (900.0, 397.1); STROKE = 4
S = 2.2                                  # puppet scale: source px -> stage px
SUPPORT_W = (30.0, 960.0)                # support point on the bottom edge of the frame; never moves
CAMS = {'wide': {'c': (480.0, 480.0), 'z': 1.0}, 'close': {'c': (425.0, 700.0), 'z': 2.2}}


# ---------- 2D affine helpers (3x3) ----------
def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1.0]])
def R(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
def Sc(k): return np.array([[k, 0, 0], [0, k, 0], [0, 0, 1.0]])
def ap(M, p): v = M @ np.array([p[0], p[1], 1.0]); return (float(v[0]), float(v[1]))
def cam_matrix(cam):
    c = CAMS[cam]; return T(W / 2, H / 2) @ Sc(c['z']) @ T(-c['c'][0], -c['c'][1])


# ---------- pieces ----------
PIECES = {}
for n in ['torso', 'head', 'upper', 'fore_fist', 'fore_flat']:
    im = cv2.imread(os.path.join(LAY, n + '.png'), cv2.IMREAD_UNCHANGED).astype(np.float32)
    a = im[..., 3:4] / 255.0
    PIECES[n] = np.dstack([im[..., :3] * a, im[..., 3:4]])     # premultiplied BGRA
PIN = RIG['pins']; TIP = RIG['tips']; SUP = RIG['support_src']
LIM = {'torso': (-8, 8), 'neck': (-28, 28), 'elev': (-25, 185), 'flex': (-155, 5)}
def _dir(a, b): return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
REST_UP = _dir(PIN['shoulder'][3], PIN['elbow_fist'][1])
REST_FORE = {'fist': _dir(PIN['elbow_fist'][3], TIP['fore_fist']), 'flat': _dir(PIN['elbow_flat'][3], TIP['fore_flat'])}
def _len(a, b): return S * math.hypot(b[0] - a[0], b[1] - a[1])
L1 = _len(PIN['shoulder'][3], PIN['elbow_fist'][1])
L2 = {'fist': _len(PIN['elbow_fist'][3], TIP['fore_fist']), 'flat': _len(PIN['elbow_flat'][3], TIP['fore_flat'])}


def clamp_pose(p):
    q = dict(p); hit = []
    for k in ('torso', 'neck', 'elev', 'flex'):
        lo, hi = LIM[k]
        if q[k] < lo or q[k] > hi: hit.append(k)
        q[k] = min(hi, max(lo, q[k]))
    return q, hit


def transforms(p):
    """World matrices of the four pieces for pose p = {torso, neck, elev, flex, profile}.
    elev: shoulder elevation, 0 = arm hanging straight down from the torso, 90 = pointing right.
    flex: forearm direction minus upper-arm direction, 0 = straight arm, negative = folded upward."""
    Mt = T(*SUPPORT_W) @ R(p['torso']) @ Sc(S) @ T(-SUP[0], -SUP[1])
    neck_w = ap(Mt, PIN['neck'][1])
    Mh = T(*neck_w) @ R(p['torso'] + p['neck']) @ Sc(S) @ T(-PIN['neck'][3][0], -PIN['neck'][3][1])
    sh_w = ap(Mt, PIN['shoulder'][1])
    d_up = p['torso'] + 90 - p['elev']
    Mu = T(*sh_w) @ R(d_up - REST_UP) @ Sc(S) @ T(-PIN['shoulder'][3][0], -PIN['shoulder'][3][1])
    key = 'elbow_' + p['profile']
    el_w = ap(Mu, PIN[key][1])
    d_f = d_up + p['flex']
    Mf = T(*el_w) @ R(d_f - REST_FORE[p['profile']]) @ Sc(S) @ T(-PIN[key][3][0], -PIN[key][3][1])
    tip_w = ap(Mf, TIP['fore_' + p['profile']])
    gaps = {'neck': math.dist(neck_w, ap(Mh, PIN['neck'][3])), 'shoulder': math.dist(sh_w, ap(Mu, PIN['shoulder'][3])),
            'elbow': math.dist(el_w, ap(Mf, PIN[key][3]))}
    return {'torso': Mt, 'head': Mh, 'upper': Mu, 'forearm': Mf}, {'shoulder': sh_w, 'elbow': el_w, 'tip': tip_w,
            'neck': neck_w, 'support': ap(Mt, SUP)}, gaps


def ik(p, tip):
    """Two-bone solve: return pose p with elev/flex set so the forearm tip sits at `tip` (elbow hanging low)."""
    q = dict(p); q['elev'] = 0; q['flex'] = 0
    _, pts, _ = transforms(q)
    sx, sy = pts['shoulder']; l2 = L2[p['profile']]
    dx, dy = tip[0] - sx, tip[1] - sy; d = math.hypot(dx, dy)
    d2 = min(L1 + l2 - 0.5, max(abs(L1 - l2) + 0.5, d))
    base = math.atan2(dy, dx)
    a = math.acos(max(-1, min(1, (L1 * L1 + d2 * d2 - l2 * l2) / (2 * L1 * d2))))
    best = None
    for sgn in (1, -1):
        du = base + sgn * a
        ex, ey = sx + L1 * math.cos(du), sy + L1 * math.sin(du)
        tx, ty = sx + d2 * math.cos(base), sy + d2 * math.sin(base)
        df = math.atan2(ty - ey, tx - ex)
        flex = (math.degrees(df - du) + 180) % 360 - 180
        elev = (p['torso'] + 90 - math.degrees(du) + 180) % 360 - 180
        cand = (flex, elev)
        if best is None or flex < best[0]: best = cand      # elbow-low solution: forearm folds upward
    q['flex'], q['elev'] = best
    return clamp_pose(q)[0]        # the solver may not ask a hinge for more than its limit


def raster(name, M, cam='wide'):
    """Premultiplied BGRA layer of one piece under world matrix M seen by a camera. Bilinear, no sharpening."""
    Mc = cam_matrix(cam) @ M
    return cv2.warpAffine(PIECES[name], Mc[:2], (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def layers(p, cam='wide'):
    Ms, pts, gaps = transforms(p)
    out = {}
    for part, src in (('head', 'head'), ('torso', 'torso'), ('upper', 'upper'), ('forearm', 'fore_' + p['profile'])):
        out[part] = raster(src, Ms[part], cam)
    return out, pts, gaps


def disc_mask(cam='wide', c=DISC_C, r=DISC_R):
    cm = CAMS[cam]; M = cam_matrix(cam)
    cx, cy = ap(M, c); rr = r * cm['z']
    yy, xx = np.mgrid[0:H, 0:W]
    return (xx - cx) ** 2 + (yy - cy) ** 2 <= rr * rr


def background(cam='wide', ring_c=RING_APART, disc_drawn=True):
    """HANDMADE: paper, disc, ring line. 3x supersampled, flat."""
    k = 3; cm = CAMS[cam]; M = cam_matrix(cam)
    im = np.full((H * k, W * k, 3), PAPER[::-1], np.uint8)
    if disc_drawn:
        cx, cy = ap(M, DISC_C)
        cv2.circle(im, (round(cx * k), round(cy * k)), round(DISC_R * cm['z'] * k), BLACK[::-1], -1, cv2.LINE_AA)
    rx, ry = ap(M, ring_c)
    cv2.circle(im, (round(rx * k), round(ry * k)), round(RING_R * cm['z'] * k), BLACK[::-1], round(STROKE * cm['z'] * k), cv2.LINE_AA)
    return cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)


def ring_masks(cam='wide', ring_c=RING_APART):
    cm = CAMS[cam]; M = cam_matrix(cam); rx, ry = ap(M, ring_c); z = cm['z']
    yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot(xx - rx, yy - ry)
    return {'interior': d < (RING_R - STROKE / 2) * z, 'line': np.abs(d - RING_R * z) <= STROKE / 2 * z,
            'outside': d > (RING_R + STROKE / 2) * z}


def render(p, cam='wide', bg=None, ring_c=RING_APART):
    """Compose one frame. Body rule of the stage contract: photographic cut-out on paper and in the disc;
    inside the ring's interior only the contour of this frame's matte, drawn in the ring's line weight."""
    if bg is None: bg = background(cam, ring_c)
    ls, pts, gaps = layers(p, cam)
    body = np.zeros((H, W, 4), np.float32)
    for part in ('head', 'torso', 'upper', 'forearm'):
        l = ls[part]; a = l[..., 3:4] / 255.0
        body = l + body * (1 - a)
    a = body[..., 3:4] / 255.0
    out = body[..., :3] + bg.astype(np.float32) * (1 - a)
    union = body[..., 3] > 0
    rm = ring_masks(cam, ring_c)
    inside = union & (rm['interior'] | rm['line'])
    if inside.any():
        keep = rm['interior'] | rm['line']
        out[keep] = bg[keep]
        cnts, _ = cv2.findContours(union.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        line = np.zeros((H, W), np.uint8)
        cv2.drawContours(line, cnts, -1, 255, max(1, round(STROKE * CAMS[cam]['z'])), cv2.LINE_AA)
        line[~rm['interior']] = 0
        la = line[..., None] / 255.0
        out = out * (1 - la) + np.array(BLACK[::-1], np.float32) * la
    mattes = {k: v[..., 3] > 0 for k, v in ls.items()}
    return np.clip(out + 0.5, 0, 255).astype(np.uint8), mattes, pts, gaps


# ---------- the world ----------
class World:
    VERSION = 'threshold-stage/knock-1'

    def __init__(self):
        self.boundaries = {
            'disc': {'kind': 'filled disc', 'c': list(DISC_C), 'r': DISC_R, 'enforced': True, 'open': False},
            'ring': {'kind': 'drawn line', 'c': list(RING_APART), 'r': RING_R, 'enforced': False, 'open': True},
        }
        self.actor = {'id': 'man', 'region': 'paper', 'pose': None, 'knocks': 0}
        self.rasters = ['wide', 'close']          # the collider is tested at every camera raster used in the cell
        self._dm = {c: disc_mask(c) for c in self.rasters}
        self.log = []

    def fork(self):
        w = World.__new__(World)
        w.boundaries = copy.deepcopy(self.boundaries); w.actor = copy.deepcopy(self.actor)
        w.rasters = list(self.rasters); w._dm = self._dm; w.log = []
        return w

    def disc_sha(self):
        return hashlib.sha256(np.packbits(self._dm['wide']).tobytes()).hexdigest()

    def state(self):
        return {'version': self.VERSION, 'boundaries': self.boundaries, 'actor': self.actor, 'disc_mask_sha256': self.disc_sha()}

    def hash(self):
        return hashlib.sha256(json.dumps(self.state(), sort_keys=True).encode()).hexdigest()

    # collision: pixels of each piece's matte inside the disc mask, per raster
    def overlap(self, p, parts=('head', 'torso', 'upper', 'forearm')):
        Ms, pts, _ = transforms(p)
        tot = {}; where = None
        for cam in self.rasters:
            for part in parts:
                src = 'fore_' + p['profile'] if part == 'forearm' else part
                m = raster(src, Ms[part], cam)[..., 3] > 0
                hit = m & self._dm[cam]
                n = int(hit.sum()); tot[f'{part}@{cam}'] = n
                if n and cam == 'wide' and where is None:
                    ys, xs = np.nonzero(hit); where = [float(xs.mean()), float(ys.mean())]
        return tot, where

    def free(self, p):
        if not self.boundaries['disc']['enforced']: return True
        tot, _ = self.overlap(p)
        return sum(tot.values()) == 0

    def move(self, p):
        """Commit a pose. A pose that would put any part of the actor inside an enforced boundary is rejected
        and the previous pose stays (circuit breaker); joint limits are clamped."""
        q, hit = clamp_pose(p)
        if self.actor['pose'] is not None and not self.free(q):
            self.log.append({'event': 'move_rejected', 'pose': q}); return dict(self.actor['pose']), 'rejected'
        self.actor['pose'] = dict(q)
        return dict(q), ('clamped:' + ','.join(hit) if hit else 'ok')

    # ---- S224 methods ----
    def knock(self, actor, boundary, point_deg, profile, base, windup=85.0, intent_depth=60.0, step=1.0):
        """method knock(actor, boundary, point)
        actor:        the man (only an actor standing in region 'paper' may invoke it)
        precondition: actor.region == 'paper'; boundary exists; the rim point is within the arm's reach
        argument:     point on the boundary's rim (degrees from its centre, 90 = straight down), hand profile
        state delta:  actor.knocks += 1; actor.pose := the contact pose; the boundary is NOT altered
        failure:      'precondition_failed' or 'out_of_reach' -> no state change
        The hand is driven along the inward normal from a wind-up point toward an intent point inside the
        boundary in 1 px steps; the first step whose matte intersects an enforced boundary is refused."""
        b = self.boundaries.get(boundary)
        rec = {'method': 'knock', 'actor': actor, 'boundary': boundary, 'argument': {'point_deg': point_deg, 'profile': profile},
               'precondition': "actor.region=='paper' and boundary exists and rim point within reach",
               'state_before': self.hash()}
        if b is None or self.actor['region'] != 'paper':
            rec.update(result='precondition_failed', state_after=self.hash()); self.log.append(rec); return rec
        th = math.radians(point_deg); n = (math.cos(th), math.sin(th))
        rim = (b['c'][0] + b['r'] * n[0], b['c'][1] + b['r'] * n[1])
        A = (rim[0] + windup * n[0], rim[1] + windup * n[1])
        base = dict(base, profile=profile)
        _, pts, _ = transforms(ik(base, rim))
        if math.dist(pts['tip'], rim) > 1.0:
            rec.update(result='out_of_reach', state_after=self.hash()); self.log.append(rec); return rec
        last = None; blocked = None; steps = 0
        total = windup + intent_depth
        s = 0.0
        while s <= total:
            tp = (A[0] - s * n[0], A[1] - s * n[1])
            q = ik(base, tp)
            tot, where = self.overlap(q, parts=('upper', 'forearm'))
            if b['enforced'] and sum(tot.values()) > 0:
                blocked = {'step_px': s, 'attempted_tip': list(tp), 'would_overlap_px': tot, 'overlap_centroid': where, 'pose': q}
                break
            last = (s, tp, q, tot); s += step; steps += 1
        if last is None:
            rec.update(result='blocked_at_windup', failed_traversal=blocked, state_after=self.hash()); self.log.append(rec); return rec
        s_c, tp_c, q_c, tot_c = last
        # contact point: the matte pixel nearest the boundary centre
        Ms, _, _ = transforms(q_c)
        m = raster('fore_' + profile, Ms['forearm'], 'wide')[..., 3] > 0
        ys, xs = np.nonzero(m); d = np.hypot(xs - b['c'][0], ys - b['c'][1]); i = int(np.argmin(d))
        self.actor['knocks'] += 1; self.actor['pose'] = dict(q_c)
        rec.update(result='stopped_at_edge' if blocked else 'passed', rim_point=list(rim), windup_point=list(A),
                   intent_point=[rim[0] - intent_depth * n[0], rim[1] - intent_depth * n[1]],
                   contact_pose=q_c, contact_tip=list(tp_c), travelled_px=s_c,
                   collision_point=[int(xs[i]), int(ys[i])], gap_to_boundary_px=float(d[i] - b['r']),
                   overlap_px_at_contact=tot_c, failed_traversal=blocked,
                   state_delta={'actor.knocks': '+1', 'actor.pose': 'contact pose', boundary: 'unchanged'},
                   state_after=self.hash())
        self.log.append(rec); return rec

    def enter(self, actor, region):
        """method enter(actor, region)
        actor:        the man
        precondition: the region's boundary is open, or is not enforced (a drawn line)
        argument:     region name
        state delta:  actor.region := region
        failure:      'refused' -> no state change at all"""
        b = self.boundaries.get(region)
        rec = {'method': 'enter', 'actor': actor, 'argument': {'region': region},
               'precondition': 'boundary.open or not boundary.enforced', 'state_before': self.hash()}
        if b is None or (b['enforced'] and not b['open']):
            rec.update(result='refused', state_delta={}, state_after=self.hash())
        else:
            self.actor['region'] = region
            rec.update(result='entered', state_delta={'actor.region': region}, state_after=self.hash())
        self.log.append(rec); return rec
