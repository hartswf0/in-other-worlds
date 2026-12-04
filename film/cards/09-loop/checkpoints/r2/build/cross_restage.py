#!/usr/bin/env python3
"""Branch A, cell 3 'cross' (film frames 600-959): the change of foot restaged in TIME only.
The simulation (cells/cross/build/sim.py) and every ink sample are untouched. Display frame D shows simulation frame g(D):
  D < 284          g = D        the first boot comes in on the old line and reaches the junction
  284 <= D < 308   g = 283      24 added frames: the first boot stands; the other foot comes down turned (lands D=292) and is HELD on the old line 16 frames
                                while the first boot lifts and leaves the frame; no ink is laid
  D >= 308         g = D - 24   only then does the new blade go across (crossing at D=312), alone in frame
The 24 frames are taken from the end of the cell's last whole-sheet shot (simulation frames 336-359, in which the blade is already off the paper).
Frames 0-257 are r1's own frames (hard links). Rerun: python3 build/cross_restage.py   Reads r1's cell 3 frames in sources/cross/frames-cross; writes sources/edit/r2/ and build/out/cross/."""
import os, sys, json, math, wave, glob
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BR = CARD + '/sources/edit/r2'   # r2 (branch A promoted): frames and stem under sources/edit/r2/, records under build/out/cross/
sys.path.insert(0, CARD + '/cells/cross/build'); sys.path.insert(0, CARD + '/cells/round/build')
import render as R, sim
FR = BR + '/frames-cross'; OUT = CARD + '/build/out/cross'; os.makedirs(OUT, exist_ok=True)
if os.path.isdir(FR):
    for p in glob.glob(FR + '/*.png'): os.remove(p)
os.makedirs(FR, exist_ok=True)
NF = 360; F0 = 600; FC = 284; HOLD = 24; LAND = 8; LIFT1 = 9; J_END = 336
def g(D): return D if D < FC else (FC - 1 if D < FC + HOLD else D - HOLD)
def ginv(s): return s if s < FC else s + HOLD
r = sim.run(); rows = r['rows']; assert r['f_change'] == FC and r['lifted_at'] == 319, (r['f_change'], r['lifted_at'])
assert not any(q['contact'] for q in rows[336:]), 'ink would be lost'
mask = R.base_mask(); prev = None; last = -1
def lay(upto):
    global prev, last
    for s in range(last + 1, upto + 1):
        q = rows[s]
        if q['contact']:
            p = np.array([q['x'], q['y']]); wq = q['width'] if q['mode'] == 'free' else min(q['width'], 56.0 if q['mode'] == 'captured' else 36.0)
            R.stamp(mask, prev[0] if prev is not None else None, p, prev[1] if prev is not None else wq, wq); prev = (p, wq)
    last = max(last, upto)
lay(257)
for f in range(258): os.link(f'{CARD}/sources/cross/frames-cross/{f:04d}.png', f'{FR}/{f:04d}.png')
JM = R.JM; ZJ = R.ZJ; meas = []
for D in range(258, NF):
    s = g(D); lay(s); q = rows[s]; p = np.array([q['x'], q['y']]); h = q['heading']; e = q['env']
    c1 = np.zeros((960, 960), np.float32); c2 = np.zeros((960, 960), np.float32)
    if D < J_END:
        mk = cv2.warpAffine(mask, JM, (960, 960), flags=cv2.INTER_AREA); tw = cv2.warpAffine(R.TOOTH, JM, (960, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        a = (mk.astype(np.float32) / 255)[..., None]; fr = (R.PAPER + tw[..., None] * 0.22) * (1 - a) + R.BLACK * a
        def boot(pos, hdg, side, wd, f_, cover, lifted=0.0, dip=0.0):
            hv = np.array([math.cos(hdg), math.sin(hdg)]); nv = side * np.array([hv[1], -hv[0]])
            Lw = R.SJ * np.array([[-hv[0], -nv[0]], [-hv[1], -nv[1]]])
            Ms = R.aff(Lw, R.TAIL + np.array([0, 6.0]), JM[:, :2] @ pos + JM[:, 2] + nv * (wd * ZJ / 2 + 4.0 + lifted - 5.0 * dip))
            R.over(fr, R.pp(R.SK, f_), Ms, cover)
            Lc = Ms[:, :2] @ R.rotm(q['cuff']); Mc = R.aff(Lc, R.CUFF_PIV, Ms[:, :2] @ (R.CUFF_PIV + R.CUFF_OFF) + Ms[:, 2]); R.over(fr, R.pp(R.CU, f_), Mc, cover)
        if D < FC: boot(p, h, 1.0, q['width'], D, c1, dip=e)
        elif D < FC + HOLD:
            hh = D - FC; t = hh - LIFT1 + 1; q2 = rows[FC]
            if t <= 0: boot(p, h, 1.0, q['width'], FC - 1, c1)                                    # the first boot stands on the old line
            elif t <= 12: boot(p, h, 1.0, q['width'], FC - 1, c1, lifted=8.0 * t + 5.0 * t * t)    # then it is lifted away and leaves the frame
            if hh >= 1:
                s_ = min(1.0, (hh - 1) / float(LAND - 1))
                boot(np.array([q2['x'], q2['y']]), h + math.radians(sim.FOOT_ANGLE_DEG), -1.0, q2['width'], FC + 7, c2, lifted=380.0 * (1 - s_) ** 2, dip=1.0 if hh in (LAND, LAND + 1) else 0.0)
        else: boot(p, h, -1.0, q['width'], s + 7, c2, dip=e)
        kind = 'junction'
    else:
        mk = cv2.warpAffine(cv2.resize(mask, (960, 960), interpolation=cv2.INTER_AREA), R.SHIFT_M, (960, 960))
        tw = cv2.warpAffine(cv2.resize(R.TOOTH, (960, 960), interpolation=cv2.INTER_AREA) * 2.2, R.SHIFT_M, (960, 960), borderMode=cv2.BORDER_REFLECT)
        a = (mk.astype(np.float32) / 255)[..., None]; fr = (R.PAPER + tw[..., None] * 0.22) * (1 - a) + R.BLACK * a
        anc = p / 3 + R.WIDE_M[:, 2]; lift = r['lifted_at']
        if s < lift: hw = np.array([math.cos(h), math.sin(h)])
        hv = hw; nv = np.array([-hv[1], hv[0]]); Lw = R.WS * np.array([[-hv[0], -nv[0]], [-hv[1], -nv[1]]])
        away = nv * 34.0 * max(0, s - lift + 1)
        Mb = R.aff(Lw, R.TAIL + np.array([0, 6.0]), anc + nv * (q['width'] / 6 + 9.0) + away)
        R.over(fr, R.pp(R.SK, s + 7), Mb, c2); Lc = Mb[:, :2] @ R.rotm(q['cuff']); Mc = R.aff(Lc, R.CUFF_PIV, Mb[:, :2] @ (R.CUFF_PIV + R.CUFF_OFF) + Mb[:, 2]); R.over(fr, R.pp(R.CU, s + 7), Mc, c2)
        kind = 'wide'
    fr = fr * q['lamp']
    cv2.imwrite(f'{FR}/{D:04d}.png', np.clip(fr, 0, 255).astype(np.uint8))
    def wd(c): xs = np.nonzero(c.max(0) > 0.5)[0]; return int(xs.max() - xs.min() + 1) if len(xs) else 0
    meas.append(dict(D=D, film=D + F0, sim=s, shot=kind, boot1_px=int((c1 > 0.5).sum()), boot2_px=int((c2 > 0.5).sum()), boot1_w=wd(c1), boot2_w=wd(c2), lamp=round(q['lamp'], 4),
                     ink_px=int((mk > 127).sum())))
lay(NF - 1)
ref = cv2.imread(CARD + '/sources/cross/final_mask.png', 0); same = int((ref != mask).sum())
# ---- sound: the cell's own sound() on the re-timed rows and ink
rows2 = []
for D in range(NF):
    q = dict(rows[g(D)])
    if FC <= D < FC + HOLD: q['speed'] = 0.0; q['env'] = 0.0
    rows2.append(q)
ink2 = [dict(sx, frame=F0 + ginv(sx['frame'] - F0), frame_r1=sx['frame']) for sx in r['ink']]
r2 = dict(r, rows=rows2, ink=ink2, f_change=FC + LAND, cross=dict(r['cross'], f=ginv(r['cross']['f'])))
mix, stems, loc, nibs = R.sound(r2)
w = wave.open(BR + '/cross_mix.wav', 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R.SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
json.dump(ink2, open(OUT + '/line_cross.json', 'w')); json.dump(meas, open(OUT + '/frame_measures.json', 'w'))
b1 = [m for m in meas if m['boot1_px'] > 0]; first_ink_after = next(m['D'] for m in meas if m['D'] >= FC + HOLD and m['ink_px'] > meas[FC + HOLD - 1 - 258]['ink_px'])
summ = dict(mask_pixels_differing_from_r1_final_mask=same, boot1_last_frame_in_view=b1[-1]['film'], boot2_lands_film=F0 + FC + LAND, boot2_held_frames=HOLD - LAND,
            ink_px_constant_through_hold=len(set(m['ink_px'] for m in meas if FC <= m['D'] < FC + HOLD)) == 1, first_new_ink_film=F0 + first_ink_after, crossing_film=F0 + ginv(r['cross']['f']),
            boot2_width_px_in_junction=dict(median=float(np.median([m['boot2_w'] for m in meas if m['shot'] == 'junction' and m['boot2_w']])), min=min(m['boot2_w'] for m in meas if m['shot'] == 'junction' and m['boot2_w'])),
            both_boots_in_view_frames=sum(1 for m in meas if m['boot1_px'] and m['boot2_px']), wide_frames=NF - J_END)
json.dump(summ, open(OUT + '/restage.json', 'w'), indent=1); print(json.dumps(summ, indent=1))
