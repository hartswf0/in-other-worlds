#!/usr/bin/env python3
"""render.py (cell four-views, card 10, repair r1): draws the shots listed in views.json from cell C's live band log. 960x960, 24 fps, cuts only.
What moves, and what moves it:
  band     = logged node positions of the simulation frame on screen, one ink line 1.6 card px wide
  anchor   = each holder's contact point sits on the logged position of its node while it grips. When the child's grip is off (logged),
             the child stays where the node was at the release and the band leaves it.
  pose     = WHICH FRAME OF THE FOOTAGE is exposed, read from a logged quantity (pose_frame): the footage's own motion is the acting
             HALT  the arm comes up and thrusts out (clip frames 8..24) as the logged reaction on the pin grows
             MARK  the drawing fist's own stroke (clip frames 6..48) advances with the distance the band has carried its node
             PRESS the reaching arm goes up (clip frames 53..57) as the logged reaction on the palm grows; from the logged release the
                   footage runs on FORWARD (57..104): the child turns its back on the door and the hand comes away
             HAUL  the row keeps aiming (clip frames 34..57, forward then back), one clip frame per screen frame
  keep-out = no cut-out may lie inside what the band encloses: after placing, a cut-out whose outline reaches inside the band polygon is
             pushed straight out along the ring's radius until it does not (authored collision rule; amount logged per frame)
  stagger  = HAUL only: a damped spring on the logged velocity of its node tips the men back when the band gives (authored; logged)
Usage: python3 render.py [main|alt]"""
import os, sys, json, math
import numpy as np, cv2
import views as VW
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
LAYC = os.path.join(CARD, 'cells', 'held-ring', 'layers'); LAYD = os.path.join(CELL, 'layers'); SRC = os.path.join(CARD, 'sources', 'four-sheets')
OUT = os.path.join(CARD, 'sources', 'four-views'); W = 960
PAPER = (251, 244, 232); INK = (30, 30, 24)
OPS = VW.OPS; WORLD_OF = VW.WORLD_OF
# size of each world in card px (height of its cut-out), in the ratio of the card's disc radii 23.5 : 13.8 : 9.5 : 6.6
HEIGHT = dict(fire=58.0, halt=36.0, mark=25.0, child=17.0); SRC_H = dict(fire=198.0, halt=291.0, mark=75.0, child=205.0)
UNIT = {w: HEIGHT[w] / SRC_H[w] for w in HEIGHT}        # card px per cut-out px
ZOOM = dict(fire=8.0, halt=14.0, mark=18.0, child=24.0)  # screen px per card px in the close shots (3.0x, 5.3x, 6.8x, 9.0x the card framing)
FIRE_HAND = np.array([158.0, 138.0]); CHILD_P0 = np.array([150.0, 62.0])     # source px: the near man's leading hand; the child's palm on the door (frames 44-56)
RECT0 = 34                                               # first clip frame shown in the archive rectangle (V4a)


def fill_holes(a):
    h, w = a.shape; pad = np.pad((a == 0).astype(np.uint8), 1, constant_values=1); cv2.floodFill(pad, None, (0, 0), 2)
    out = a.copy(); out[pad[1:-1, 1:-1] == 1] = 255; return out


def load_sprites():
    cj = json.load(open(os.path.join(LAYC, 'cutouts.json'))); lj = json.load(open(os.path.join(LAYD, 'layers.json'))); sp = {}
    for w in ('halt', 'mark'):                                    # cut by cells held-ring / drawn-trail, read unchanged (halt: button holes closed)
        d = {}
        for e in cj[w]:
            f = e['frame']
            if (w == 'halt' and not 8 <= f <= 24) or (w == 'mark' and not 6 <= f <= 48): continue
            im = cv2.imread(os.path.join(LAYC, w, '%04d.png' % f), cv2.IMREAD_UNCHANGED)
            d[f] = dict(bgr=im[..., :3], a=fill_holes(im[..., 3]) if w == 'halt' else im[..., 3], hand=np.array(e['hand'], float), bbox=e['bbox'])
        sp[w] = d
    for w, P in (('fire', FIRE_HAND), ('child', CHILD_P0)):       # re-cut in this cell (build/cut.py)
        d = {}
        for e in lj[w]:
            im = cv2.imread(os.path.join(LAYD, '%s_%04d.png' % (w, e['frame'])), cv2.IMREAD_UNCHANGED)
            d[e['frame']] = dict(bgr=im[..., :3], a=im[..., 3], hand=P - np.array(e['bbox'][:2], float), bbox=e['bbox'])
        sp[w] = d
    for w in sp:
        for f, e in sp[w].items():
            ys, xs = np.nonzero(e['a'] > 127); e['cent'] = np.array([xs.mean(), ys.mean()]) - e['hand']
            cs, _ = cv2.findContours((e['a'] > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            e['edge'] = np.vstack([c[:, 0, :] for c in cs])[::2].astype(float) - e['hand']
            pm = e['bgr'].astype(np.float32) * (e['a'][..., None] / 255.0); e['pm'] = np.dstack([pm, e['a'].astype(np.float32)])
    return sp


def pp(i, n):
    p = 2 * (n - 1); i %= p; return i if i < n else p - i


def Rm(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


def pose_series(S, L):
    """per operator, per logged frame: the clip frame exposed (fire is per screen frame, see Scene.frame)"""
    n = len(L['round']); x = L['x']; nd = L['node']; out = {}
    F = {op: np.array([np.linalg.norm(L['react'][f][op]) for f in range(n)]) for op in OPS}
    out['HALT'] = [8 + 2 * int(round(8 * min(1.0, F['HALT'][f] / max(F['HALT'].max(), 1e-9)))) for f in range(n)]
    path = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(x[:, nd['MARK']], axis=0), axis=1))]); f0 = VW.interval(S)[0]
    out['MARK'] = [6 + pp(int(round(1.3 * max(0.0, path[f] - path[f0]))), 43) for f in range(n)]
    pr = []; rel = None; Fm = max(F['PRESS'].max(), 1e-9)
    for f in range(n):
        if L['grip'][f]['PRESS']: pr.append(53 + int(round(4 * F['PRESS'][f] / Fm))); rel = None      # 53..57 only: in this cell's cut of frames 37-52 the head is lost
        else:
            if rel is None: rel = f
            pr.append(min(104, 57 + int(round(1.6 * (f - rel + 1)))))
    out['PRESS'] = pr
    return out


def placement(S, sp, world, node):
    """flip and base angle: within 40 degrees of upright, the turn that leaves the fewest outline points inside the rest circle
    (then the smallest such turn); what is still inside is dealt with per frame by the keep-out push"""
    home = S.node_home(node); u = UNIT[world]; fr = sorted(sp[world]); test = [sp[world][fr[i]] for i in (0, len(fr) // 2, -1)]; cands = []
    for ang in range(-40, 41, 5):
        for flip in (False, True):
            inside = 0; out = 0.0
            for e in test:
                q = e['edge'] * ([-1, 1] if flip else [1, 1]); p = home + (q * u) @ Rm(math.radians(ang)).T
                r = np.linalg.norm(p - S.C0, axis=1); inside += int((r < S.R + 0.3).sum()); out += r.mean()
            cands.append((inside, abs(ang), -out, flip, ang))
    cands.sort(); return dict(flip=bool(cands[0][3]), angle_deg=float(cands[0][4]), edge_px_inside_at_rest=int(cands[0][0]))


def stagger(S, L, op):
    """HAUL: lean (radians) from a damped spring driven by the logged radial velocity of its node"""
    n = len(L['round']); nd = L['node'][op]; rad = S.radial(nd); x = 0.0; v = 0.0; th = np.zeros(n)
    for f in range(1, n):
        vr = float((L['x'][f, nd] - L['x'][f - 1, nd]) @ rad)            # card px per frame, outward positive
        tgt = math.radians(14) * math.tanh(vr / 0.6)
        for _ in range(4):
            acc = 0.09 * (tgt - x) - 0.3 * v; v += acc * 0.25; x += v * 0.25
        th[f] = x
    return th


def affine(hand_screen, e, unit_px, flipx, ang):
    Mx = Rm(ang) @ np.diag([flipx * unit_px, unit_px]); t = hand_screen - Mx @ e['hand']
    return np.hstack([Mx, t[:, None]]).astype(np.float64)


class Scene:
    def __init__(s):
        s.S, s.g, s.V, s.comp, s.L, s.LV, s.vo = VW.main()
        s.sp = load_sprites(); S = s.S
        s.runs = {'selected': (s.L, s.g['selected']), 'variant': (s.LV, s.vo)}
        s.place = {}; s.pose = {}; s.stag = {}; s.anchor = {}
        for rn, (L, order) in s.runs.items():
            s.place[rn] = {op: placement(S, s.sp, WORLD_OF[op], L['node'][op]) for op in OPS}
            s.pose[rn] = pose_series(S, L); s.stag[rn] = stagger(S, L, 'HAUL')
            # anchors: the node while gripping; frozen where the node was when the grip went off
            A = {}
            for op in OPS:
                a = []; last = None
                for f in range(len(L['round'])):
                    if L['grip'][f][op] or last is None: last = L['x'][f, L['node'][op] if op != 'MARK' else 0].copy()
                    a.append(last)
                A[op] = np.array(a)
            s.anchor[rn] = A
        s.fire_frames = {}
        hp = S.node_home(s.L['node']['HAUL']); s.rect_tl = hp + np.array([62.0, -90.0]); s.rect_unit = UNIT['fire']; s.cam_fire = (hp + np.array([70.0, -38.0]), 5.5)

    def camera(s, rn, op, frames):
        """fixed for the shot: the middle of the box round the node's logged path over the shot and the body at its first frame"""
        S = s.S; L, _ = s.runs[rn]; world = WORLD_OF[op]; pl = s.place[rn][op]; e = s.sp[world][sorted(s.sp[world])[0]]
        q = e['edge'] * ([-1, 1] if pl['flip'] else [1, 1]); body = s.anchor[rn][op][frames[0]] + (q * UNIT[world]) @ Rm(math.radians(pl['angle_deg'])).T
        pts = np.vstack([body, L['x'][frames][:, L['node'][op]], s.anchor[rn][op][frames]])
        bc = (body.min(0) + body.max(0)) / 2; lim = 0.22 * W / ZOOM[world]       # the body never sits further than this from the middle of the frame
        return bc + np.clip((pts.min(0) + pts.max(0)) / 2 - bc, -lim, lim), ZOOM[world]

    def src_frame(s, n):
        if n not in s.fire_frames: s.fire_frames[n] = cv2.imread(os.path.join(SRC, 'fr_fire', '%04d.png' % n))
        return s.fire_frames[n]

    def frame(s, rn, f, cam, k=0, rect_src=None, stepout=None):
        """one screen frame: run rn at logged frame f through camera cam=(centre, zoom); k = running screen-frame count for the HAUL pose"""
        S = s.S; L, _ = s.runs[rn]; c, z = cam
        canvas = np.empty((W, W, 3), np.float32); canvas[:] = PAPER[::-1]; cutmask = np.zeros((W, W), bool)
        to_s = lambda p: (np.asarray(p) - c) * z + W / 2
        info = dict(run=rn, sim_frame=int(f), holders={})
        if rect_src is not None:                                   # the archive frame as found: all 320x240 pixels, only scaled
            im = s.src_frame(rect_src); kk = s.rect_unit * z; A = np.array([[kk, 0, to_s(s.rect_tl)[0]], [0, kk, to_s(s.rect_tl)[1]]])
            wp = cv2.warpAffine(im, A, (W, W), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
            m = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), A, (W, W), flags=cv2.INTER_NEAREST) > 0
            canvas[m] = wp[m]; cutmask |= m; info['archive_rect'] = dict(source_frame=int(rect_src), screen_xywh=[float(A[0, 2]), float(A[1, 2]), float(320 * kk), float(240 * kk)])
        pts = to_s(L['x'][f]); t = max(2, int(round(1.6 * z))); closed = bool(L['joined'][f])
        band = np.zeros((W, W), np.uint8); cv2.polylines(band, [np.round(pts * 16).astype(np.int32)], closed, 255, t, cv2.LINE_AA, 4)
        a = band[..., None] / 255.0; canvas = canvas * (1 - a) + np.array(INK[::-1], np.float32) * a
        poly = L['x'][f][:S.NSEG].astype(np.float32).reshape(-1, 1, 2); pc = L['x'][f][:S.NSEG].mean(0)
        for op in OPS:
            if op not in L['node']: continue
            world = WORLD_OF[op]; pl = s.place[rn][op]; node = L['node'][op]
            pf = (RECT0 + pp(k, 24)) if op == 'HAUL' else s.pose[rn][op][f]; e = s.sp[world][pf]
            anc = s.anchor[rn][op][f].copy(); fx = -1.0 if pl['flip'] else 1.0
            ang = math.radians(pl['angle_deg']) + (s.stag[rn][f] * (1 if pl['flip'] else -1) if op == 'HAUL' else 0.0)
            # keep-out: push the cut-out out along the radius until none of its outline is inside the band polygon
            q = (e['edge'] * [fx, 1.0] * UNIT[world]) @ Rm(ang).T; out_dir = anc - pc; out_dir /= np.linalg.norm(out_dir); push = 0.0
            for _ in range(40):
                p = anc + out_dir * push + q; r = np.linalg.norm(p - pc, axis=1); near = np.argsort(r)[:60]
                dmax = max(cv2.pointPolygonTest(poly, (float(p[i, 0]), float(p[i, 1])), True) for i in near)
                if dmax <= -0.15: break
                push += dmax + 0.3
            hand = to_s(anc + out_dir * push)
            if op == 'HAUL' and stepout is not None:
                if stepout < 0: info['holders'][op] = dict(drawn=False, note='still inside the archive frame'); continue
                u = stepout * stepout * (3 - 2 * stepout)
                reg = to_s(s.rect_tl + s.rect_unit * (np.array(e['bbox'][:2], float) + e['hand']))     # where this hand is in the archive frame
                hop = np.array([0.0, -abs(math.sin(3 * math.pi * stepout)) * 3.0 * z]) * (1 - u)
                hand = reg * (1 - u) + hand * u + hop; fx = (1 - u) * 1.0 + u * fx; ang = ang * u
                if abs(fx) < 0.04: fx = 0.04 if fx >= 0 else -0.04
            wp = cv2.warpAffine(e['pm'], affine(hand, e, UNIT[world] * z, fx, ang), (W, W), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
            al = wp[..., 3:4] / 255.0; canvas = canvas * (1 - al) + wp[..., :3]; cm = wp[..., 3] > 8; cutmask |= cm; ys, xs = np.nonzero(cm)
            bb = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None
            info['holders'][op] = dict(world=world, screen_bbox=bb, source_frame=int(pf), node=int(node), anchor_screen=[float(hand[0]), float(hand[1])], node_screen=[float(v) for v in to_s(L['x'][f, node])],
                                       pushed_out_cardpx=float(push), stagger_deg=float(math.degrees(s.stag[rn][f])) if op == 'HAUL' else 0.0,
                                       reaction=float(np.linalg.norm(L['react'][f][op])), grip=bool(L['grip'][f][op]))
        chk = None
        if closed:                                                   # B3: what the band encloses, shrunk by half the band's width plus 6 px
            pm_ = np.zeros((W, W), np.uint8); cv2.fillPoly(pm_, [np.round(pts).astype(np.int32)], 255)
            kk = 2 * (t // 2 + 6) + 1; inner = cv2.erode(pm_, np.ones((kk, kk), np.uint8), borderValue=0) > 0
            chk = dict(enclosed_px=int(inner.sum()), mean_abs_diff=float(np.abs(canvas[inner] - np.array(PAPER[::-1], np.float32)).mean()) if inner.any() else 0.0, cutout_px_inside=int((cutmask & inner).sum()))
        info['enclosed'] = chk; info['band_closed'] = closed; info['roundness'] = float(L['round'][f])
        return np.clip(canvas + 0.5, 0, 255).astype(np.uint8), info


def render(which='main'):
    sc = Scene(); V = sc.V; outdir = os.path.join(OUT, 'frames-out' if which == 'main' else 'frames-alt'); os.makedirs(outdir, exist_ok=True)
    for p in os.listdir(outdir): os.remove(os.path.join(outdir, p))
    log = []; n = 0
    for sh in (V['selected'] if which == 'main' else V['alternate']):
        op = sh['viewpoint']; rn = sh['run']
        cam = sc.cam_fire if sh['shot'] == 'V4a' else sc.camera(rn, op, sh['sim_frames'])
        for i, f in enumerate(sh['sim_frames']):
            kw = dict(k=i)
            if sh['shot'] == 'V4a':        # the rectangle plays the clip at its own rate (29.97 frames a second shown at 24): clip frame = 34 + i * 29.97 / 24
                j = int(round(i * 29.97 / 24)); kw = dict(k=(15 + i - 12) if i >= 12 else 0, rect_src=RECT0 + j, stepout=(-1 if i < 12 else (i - 12) / 23.0))
            if sh['shot'] == 'V4': kw = dict(k=15 + 24 + i)             # the men carry on from where the step-out left them
            im, info = sc.frame(rn, f, cam, **kw)
            info.update(screen_frame=n, shot=sh['shot'], viewpoint=op, camera=dict(centre=[float(cam[0][0]), float(cam[0][1])], zoom_px_per_cardpx=cam[1], times_wide=round(cam[1] / (960 / 361.0), 2)))
            cv2.imwrite(os.path.join(outdir, '%04d.png' % n), im); log.append(info); n += 1
    json.dump(dict(stage=sc.g['stage'], placements=sc.place, size_cardpx=HEIGHT, zoom=ZOOM, frames=log), open(os.path.join(CELL, 'viewlog.json' if which == 'main' else 'viewlog_alt.json'), 'w'))
    print(which, n, 'frames ->', outdir)


if __name__ == '__main__':
    render(sys.argv[1] if len(sys.argv) > 1 else 'main')
