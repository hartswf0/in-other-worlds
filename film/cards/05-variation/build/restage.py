"""Card 05, repair round 1: the editor's re-staging layer. One film, not a reel of cells.
Nothing in cells/ or stage.py is edited. This module imports the frozen stage.py and cell 1's kit, changes four things IN MEMORY
(each one is listed in amendments.md, editor r1), and re-renders every shot of the film from the cells' layers into
sources/film/r1/<cell>/NNNN.png. build/film.py then assembles those frames.

  python3 build/restage.py all          (cells 1, 2, 4, 5 + tail; cell 3 is build/restage_cell3.py)

In-memory changes:
 1. ring birth: a ring's edge is drawn only where the ring stands clear of the disc (width limited to 0.75 of the clearance),
    so no hairline is drawn round the disc while a ring is still the size of the disc (frames after 240, 840, 1128, 1380).
 2. ending geometry: RING_FINAL refitted on ref/card.png at 960 px (stroke-centre least squares), stroke weight raised to the
    card's (about 10 px at 960), oldest ring's interior moved toward the card's paper-like interior.
 3. kit: the one pale attendant drawing (A-...-584, mean level 160 against 88-113 for the rest) is left out;
    the sunlit entering drawings are printed down to the level of the flight drawings (same man, same black).
 4. climb close: the kit mast (solid) is drawn and the man-only cut-out is put on it; drawings whose matte area is an outlier are held over.
"""
import os, sys, json, math, hashlib
import numpy as np, cv2
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
for p in (CARD, os.path.join(CARD, 'cells/as-it-was/build')):
    if p not in sys.path: sys.path.insert(0, p)
import stage, kit
R1 = os.path.join(CARD, 'sources', 'film', 'r1')
W = H = 960

# ---------------------------------------------------------------- 2. the card's ring places, refitted (see build/refit.json)
REFIT = json.load(open(os.path.join(HERE, 'refit.json')))
RING_FINAL_R1 = [((r['c'][0], r['c'][1]), r['r']) for r in REFIT['rings_stroke_centre']]
EDGE_FINAL = REFIT['edge_max_px']; SPAN_FINAL = REFIT['edge_span_deg']; EXP_FINAL = REFIT['edge_exponent']
RING0_FILL_FINAL = tuple(REFIT['ring0_interior_final'])

def ring_state(f):
    """as stage.ring_state (same parked crescents, same emit frames, read from stage.RING_EMIT at call time), with the refitted
    final places. -> list of (cx, cy, r, grow, spread)"""
    f2 = f - (f % 2); out = []; E = stage.RING_EMIT
    for i, e in enumerate(E):
        if f2 < e: continue
        younger = sum(1 for e2 in E[i + 1:] if f2 >= e2)
        grow = stage._ease((f2 - e) / 18.0)
        px = stage.DISC_C[0] - 14.0 * (1 + younger) * grow; py = stage.DISC_C[1]; pr = stage.DISC_R + (10.0 + 5.0 * younger) * grow
        s = stage._ease((f2 - stage.SPREAD[0]) / float(stage.SPREAD[1] - stage.SPREAD[0]))
        (fx, fy), fr = RING_FINAL_R1[i]
        out.append((px + (fx - px) * s, py + (fy - py) * s, pr + (fr - pr) * s, grow, s, i))
    return out

def draw_rings_and_disc(img, f, cam=(1.0, 0.0, 0.0), ss=3):
    s, tx, ty = cam; big = img.resize((W * ss, H * ss), Image.LANCZOS) if ss > 1 else img.copy(); d = ImageDraw.Draw(big)
    def P(x, y): return ((x * s + tx) * ss, (y * s + ty) * ss)
    for (cx, cy, r, grow, sp, i) in ring_state(f):
        if grow <= 0.0: continue
        X, Y = P(cx, cy); R = r * s * ss
        fill = stage.RING_PAPER if i else tuple(int(round(a + (b - a) * sp)) for a, b in zip(stage.RING_PAPER, RING0_FILL_FINAL))
        d.ellipse([X - R, Y - R, X + R, Y + R], fill=fill)
        emax = (stage.EDGE_MAX + (EDGE_FINAL - stage.EDGE_MAX) * sp); span = stage.EDGE_SPAN + (SPAN_FINAL - stage.EDGE_SPAN) * sp; ex = 0.8 + (EXP_FINAL - 0.8) * sp
        outer, inner = [], []
        for k in range(0, 211):
            a = -span + k * (2 * span / 210.0); w = emax * s * ss * max(0.0, math.cos(math.radians(a) * 90.0 / span)) ** ex
            th = math.radians(180.0 + a)
            clear = math.hypot(cx + r * math.cos(th) - stage.DISC_C[0], cy + r * math.sin(th) - stage.DISC_C[1]) - stage.DISC_R
            w = min(w, max(0.0, clear - 1.5) * 0.75 * s * ss)             # 1: an edge is drawn only where the ring stands clear of the disc, with ring paper between
            ro = R + 0.5 * w * sp; ri = ro - w                      # parked: edge inside the ring boundary (as stage.py); at the card's places: centred on it (as the card)
            outer.append((X + ro * math.cos(th), Y + ro * math.sin(th))); inner.append((X + ri * math.cos(th), Y + ri * math.sin(th)))
        d.polygon(outer + inner[::-1], fill=stage.GREEN)
    X, Y = P(*stage.DISC_C); R = stage.DISC_R * s * ss
    d.ellipse([X - R, Y - R, X + R, Y + R], fill=stage.OCHRE)
    return big.resize((W, H), Image.LANCZOS) if ss > 1 else big

_patched = False
def patch():
    global _patched
    if _patched: return
    _patched = True
    stage.draw_rings_and_disc = draw_rings_and_disc                    # 1 + 2 (in memory; stage.py on disk is untouched)
    At = kit.KIT['attendant']; lv = []
    for a in At['frames']:
        sp = kit.sprite(a['sprite']); m = sp[..., 3] > 127; lv.append(float(sp[..., 0][m].mean()))
    med = float(np.median(lv)); At['frames'] = [a for a, v in zip(At['frames'], lv) if v < med + 30]          # 3a
    dark = [float(kit.sprite(t['sprite'])[..., 0][kit.sprite(t['sprite'])[..., 3] > 127].mean()) for t in kit.TRACE if t['event'] == 'turns']
    target = float(np.median(dark))
    for t in kit.TRACE:                                                # 3b: every flight drawing printed to one level (never up)
        if t['event'] == 'climbs': continue
        sp = kit.sprite(t['sprite']); lvl = float(sp[..., 0][sp[..., 3] > 127].mean())
        t['print_gain_r0'] = t.get('print_gain', 1.0); t['print_gain'] = round(min(1.0, target / lvl), 4)
    return dict(attendant_frames_kept=len(At['frames']), attendant_dropped=[a for a, v in zip(lv, lv) if v >= med + 30], print_target_level=target)

def save(cell, j, rgb):
    d = os.path.join(R1, cell); os.makedirs(d, exist_ok=True); cv2.imwrite(os.path.join(d, '%04d.png' % j), np.ascontiguousarray(rgb[..., ::-1]))

CAMS = {}     # global frame -> cam, written to build/cams.json

# ---------------------------------------------------------------- cell 1
def cell1():
    T = kit.KIT['timing']; O = kit.KIT['outline']
    climb = sorted(k for k in kit.BY_K if kit.BY_K[k]['event'] == 'climbs')
    area = {k: int((kit.sprite(kit.BY_K[k]['sprite'])[..., 3] > 127).sum()) for k in climb}
    good = []
    for i, k in enumerate(climb):                                       # 4: outlier mattes are held over (previous good drawing)
        loc = np.median([area[q] for q in climb[max(0, i - 4):i + 5]])
        good.append(k if abs(area[k] - loc) < 0.2 * loc or not good else good[-1])
    ys = np.array([kit.BY_K[k]['world'][1] for k in climb])
    M = kit.KIT['mast']; A = M['hold_point_world']
    def nearest(k):
        while k not in kit.BY_K: k -= 1
        return k
    def src_k(f):
        if f < 84: return 286 + int(round((f - 60) * 14 / 23.0))
        return min(503, 300 + int(round((f - 84) * T['src_per_frame'])))
    log = []
    for f in range(312):
        img = kit.canvas()
        if f < 60:
            i = min(len(climb) - 1, int(round(f * (len(climb) - 1) / 59.0))); i2 = i - (i % 2)      # the climb on twos
            t = kit.BY_K[good[i2]]; wy = float(ys[i]); wx = A[0] + 9.0      # HANDMADE blocking: the man on the right rail of the stage mast
            s = kit.KIT['close_climb_cam_scale']; cam = (s, 470 - s * wx, 480 - s * wy)
            kit.draw_mast(img, cam); kit.draw_body(img, t['id'], cam, world=(wx, wy)); body = t['id']
        else:
            cam = (1.0, 0.0, 0.0) if f < 200 else tuple(T['cams']['close_disc'])
            k = nearest(src_k(f)); t = kit.BY_K[k]
            for ko in range(O['first'], 477, O['every']):
                if k >= ko + 6 and f >= 84: kit.draw_outline(img, kit.BY_K[nearest(ko)]['id'], cam)
            kit.draw_mast(img, cam); kit.draw_attendant(img, f // 3, cam); kit.draw_body(img, t['id'], cam); body = t['id']
        if f >= T['splash_from']: kit.draw_splash(img, f - T['splash_from'], cam)
        save('c1', f, kit.finish(img, f, cam)); CAMS[f] = list(cam); log.append(dict(f=f, body=body, cam=list(cam)))
    return log

# ---------------------------------------------------------------- cell 2: re-cut so the parting is held in close
C2_SHOTS = [(0, 24, 'wide'), (24, 132, 'track'), (132, 168, 'wide'), (168, 252, 'miss'), (252, 288, 'wide')]
TRACK_S = 2.9; MISS_CAM = (2.2, 480 - 2.2 * 550.0, 480 - 2.2 * 470.0)
def cell2():
    sys.path.insert(0, os.path.join(CARD, 'cells/let-go/build')); import engine as E
    s_new = float(json.load(open(os.path.join(CARD, 'cells/let-go/sweep.json')))['chosen'])
    # B38 decoder kept, re-parameterised for the close: every second flight drawing in the library, holds of 2..6 frames (twos and threes)
    full = [k for i, k in enumerate(E.FLIGHT_K) if i % 2 == 0]
    lib0 = E.library; dec0 = E.decode
    E.library = lambda: full
    E.decode = lambda s, n, **kw: dec0(s, n, lam=0.01, kappa=0.05, sigma=10.0, minhold=2, maxhold=6)
    r1 = E.make_r1(); r2 = E.make_branch('r2-film', s_new)
    E.library = lib0; E.decode = dec0
    log = []
    for a, b, name in C2_SHOTS:
        for j in range(a, b):
            c = E.C0 + j
            if name == 'wide': cam = E.CAM_WIDE
            elif name == 'miss': cam = MISS_CAM
            else:
                t = j - E.DEED; pb = E.pos(s_new, t); gap = float(E.pos(1.0, t)[0] - pb[0])
                cx = pb[0] + 0.42 * min(gap, 190.0); cy = pb[1] + 6.0; cam = (TRACK_S, 480 - TRACK_S * cx, 440 - TRACK_S * cy)
            im, drawn = E.render(r2, c, cam, E.G0 + j, history=[r1])
            save('c2', j, im); CAMS[E.G0 + j] = [float(x) for x in cam]
            log.append(dict(j=j, shot=name, body=drawn, cam=[round(float(x), 2) for x in cam]))
    holds = []; p = None; n = 0
    for k in r2['flight']:
        if k == p: n += 1
        else:
            if p is not None: holds.append(n)
            p = k; n = 1
    return dict(shots=C2_SHOTS, poses_used=len(set(r2['flight'])), library=len(full), holds_first_40=holds[:40], frames=log)

# ---------------------------------------------------------------- cell 4 (unchanged score; drawn through the patched stage and kit)
def cell4():
    sys.path.insert(0, os.path.join(CARD, 'cells/chorus/build')); import draw as D
    p = D.load_params(); corpus = D.load_corpus(); byid = {a['id']: a for a in corpus['assets']}
    # cell 4's corpus names 20 boy mattes under cells/other-bodies/layers/boys, a folder its maker later superseded. The alpha channels
    # of exactly those 20 files are kept in build/mattes_c4 (mattes only; no boy pixel is drawn by cell 4) and read from there.
    for a in corpus['assets']:
        if '/layers/boys/' in a['path']: a['path'] = 'build/mattes_c4/' + os.path.basename(a['path'])
    # the 8 'c2' assets were cell 2's own first cut (cells/let-go/layers/pose_NNN.png), deleted when cell 2 was repaired onto cell 1's kit.
    # Each is replaced by cell 1's matte of the SAME source frame (same man, same frame; declared in assembly.md).
    c1 = {a['src_frame']: a for a in corpus['assets'] if a['source'] == 'c1'}
    for a in corpus['assets']:
        if a['source'] == 'c2': b = c1[a['src_frame']]; a.update(path=b['path'], mirrored=b['mirrored'], pivot=b['pivot'], length_px=b['length_px'], axis_deg=b['axis_deg'])
    byid = {a['id']: a for a in corpus['assets']}
    tr = D.compute(p, corpus)
    for st in tr:
        save('c4', st['frame'], D.render_frame(st, corpus, byid, p)); CAMS[st['global_frame']] = [float(x) for x in st['cam']] if 'cam' in st else None
    return len(tr)

# ---------------------------------------------------------------- cell 5 + the leaving (tail)
TAIL = 18
def cell5():
    sys.path.insert(0, os.path.join(CARD, 'cells/world-otherwise/build')); import grammar as G
    sch = G.schedule(); n = len(sch); T = kit.KIT['timing']; O = kit.KIT['outline']
    outs = [G.nearest(ko) for ko in range(O['first'], 477, O['every'])]
    for sdict in sch:
        j = sdict['cell_frame']; gf = sdict['global_frame']
        if j < n - TAIL:
            cam = G.TEMPLATES[sdict['template']]; out = kit.finish(G.layer(sdict['f1'], sdict['template']), gf, cam)
        else:
            # HANDMADE blocking: wide; the cut-outs are taken off the paper on twos. Outlines are lifted one by one from the mast end,
            # the mast is slid off to the left, the attendant off the bottom. The last frame holds only disc and rings.
            q = j - (n - TAIL); q2 = q - q % 2; u = q2 / float(TAIL - 2); cam = (1.0, 0.0, 0.0); img = kit.canvas()
            keep = outs[int(round(len(outs) * min(1.0, u * 1.15))):]
            for k in keep: kit.draw_outline(img, kit.BY_K[k]['id'], cam)
            if u < 1.0:
                kit.draw_mast(img, (1.0, -460.0 * u * u, 0.0)); kit.draw_attendant(img, sdict['f1'] // 3, (1.0, 0.0, 520.0 * u * u))
                kit.draw_splash(img, sdict['f1'] - T['splash_from'] + 200 * u, cam) if u < 0.4 else None
            out = kit.finish(img, gf, cam)
        save('c5', j, out); CAMS[gf] = [float(x) for x in cam]
    return n

def main():
    info = dict(patch=patch())
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    for w in (['c1', 'c2', 'c4', 'c5'] if what == 'all' else [what]):
        CAMS.clear()
        r = {'c1': cell1, 'c2': cell2, 'c4': cell4, 'c5': cell5}[w]()
        if w == 'c2': info['cell2'] = r; json.dump(r, open(os.path.join(HERE, 'cell2_recut.json'), 'w'))
        json.dump({str(k): CAMS[k] for k in sorted(CAMS)}, open(os.path.join(HERE, 'cams_%s.json' % w), 'w'))
    print(json.dumps({k: (v if k != 'cell2' else {kk: vv for kk, vv in v.items() if kk != 'frames'}) for k, v in info.items()}, default=str)[:1500])

if __name__ == '__main__': main()
