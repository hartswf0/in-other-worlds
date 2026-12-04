"""Mast pieces, the authoritative trace (S003), the turn atlas (B39), kit.json for cells 2, 4, 5."""
from common import *
import stage
fl = {int(k): v for k, v in json.load(open(os.path.join(SRC, 'flight_raw.json'))).items() if int(k) >= 286 and int(k) not in (297, 426, 444, 445)}   # 297, 426, 444, 445: matte broke (length pop), dropped by hand after measuring
cl = {int(k): v for k, v in json.load(open(os.path.join(SRC, 'climb_raw.json'))).items() if 206 <= int(k) <= 248}
at = {int(k): v for k, v in json.load(open(os.path.join(SRC, 'attendant_raw.json'))).items() if int(k) >= 560}
# ---- mast pieces (threshold<105 inside the mast band; top from frame 330, shaft from frame 392)
def piece(k, name, cut_left, y0=0):
    g = raw(k); dark = (g < 105).astype(np.uint8); dark[:, :cut_left] = 0; dark[:y0] = 0
    f = dark.mean(0); xc = int(np.argmax(np.convolve(f, np.ones(12), 'same'))); x0, x1 = max(cut_left, xc - 14), min(320, xc + 14)
    m = np.zeros_like(dark); m[:, x0:x1] = dark[:, x0:x1]
    ys, xs = np.nonzero(m); box = (x0, int(ys.min()), x1, 240)
    G = cv2.resize(g[box[1]:box[3], box[0]:box[2]], None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
    A = cv2.resize(m[box[1]:box[3], box[0]:box[2]].astype(np.float32), None, fx=UP, fy=UP, interpolation=cv2.INTER_LINEAR)
    A = np.clip(cv2.GaussianBlur(A, (0, 0), 1.0) * 1.5 * 255, 0, 255).astype(np.uint8); save_la(os.path.join(LAY, name), G, A)
    mb = m[box[3] - 20:box[3], x0:x1]; mt_ = m[box[1]:box[1] + 20, x0:x1]
    tipx = float(np.nonzero(m[ys.min()])[0].mean()); return dict(bottom_centre_px=float(np.nonzero(mb)[1].mean() * UP), top_centre_px=float(np.nonzero(mt_)[1].mean() * UP), src_frame=k, box=[int(v) for v in box], tip_src=[tipx, int(ys.min())], centre_x_src=xc)
top = piece(330, 'mast_top.png', int(fl[330]['centroid_src'][0] + 30)); shaft = piece(392, 'mast_shaft.png', 275)
# geometry read off frame 300 by hand: spire tip (251.5,45), the place his feet hold the mast (247,138)
TIP300 = np.array([251.5, 45.0]); ATT300 = np.array([247.0, 138.0])
S0 = 2.3; A = np.array([176.0, 140.0])                     # stage px per source px; stage point where he holds the mast
c300 = np.array(fl[300]['centroid_src']); P0 = A + np.array([-(c300[0] - ATT300[0]), c300[1] - ATT300[1]]) * S0   # mirrored in x
E_ = np.array(stage.DISC_C); UEND = 1.15; VY0 = -40.0
BQ = (E_[1] - P0[1] - VY0 * UEND) / UEND ** 2
def path(u): return np.array([P0[0] + (E_[0] - P0[0]) * u / UEND, P0[1] + VY0 * u + BQ * u * u])
def vel(u): return np.array([(E_[0] - P0[0]) / UEND, VY0 + 2 * BQ * u])
ks = sorted(fl); Ls = np.array([fl[k]['length_src'] for k in ks]); Lsm = np.array([np.median(Ls[max(0, i - 4):i + 5]) for i in range(len(ks))])
Lsm = np.convolve(np.pad(Lsm, 6, mode='edge'), np.ones(13) / 13, 'valid')
trace = []
def ori(k, a):
    if k < 300: return 'leaning'
    if k >= 446: return 'entering'
    if a < 22 or a > 166: return 'flat'
    if a >= 22: return 'leaning' if a > 100 or k < 380 else 'flat'
for k in sorted(cl):
    v = cl[k]; t = (k - 206) / 42.0
    w = [A[0] + 13 + (v['centroid_src'][0] - v['rail_x']) * 3.0, 470 - 250 * t]
    trace.append(dict(id='T-55c605ed-%03d' % k, src_frame=k, event='climbs', orientation='upright', sprite='layers/climb/f%03d.png' % k, ladder_sprite='layers/climb_ladder/f%03d.png' % k, ladder_pivot_px=v['ladder_pivot_px'], mirrored=False, pivot_px=v['pivot_px'],
                      centroid_src=v['centroid_src'], angle_src=v['angle'], length_src=v['length_src'], scale=3.0, world=[round(w[0], 2), round(w[1], 2)], vel=[0, -1], print_gain=1.0,
                      world_from='handmade blocking: constant climb rate on the stage mast; x from measured distance to the rail', matte=v['method']))
for i, k in enumerate(ks):
    v = fl[k]; sc = S0 * min(1.0, 62.0 / Lsm[i]); ang = (180.0 - v['angle']) % 180.0
    if k < 300:
        d = np.array(v['centroid_src']) - c300 - (np.array(v['cam']) - np.array(fl[300]['cam'])); w = P0 + np.array([-d[0], d[1]]) * S0; ev = 'stands'; vv = vel(0); wf = 'measured: centroid relative to frame 300 with the LK camera offset removed, mirrored'
    else:
        u = (k - 300) / 176.0; w = path(u); vv = vel(u); ev = 'leaves' if k < 320 else ('turns' if k < 446 else 'enters'); wf = 'handmade ballistic path (x linear, y quadratic) from the measured stand point to the disc centre; u=(k-300)/176'
    o = ori(k, v['angle']); o = 'head-down' if (o == 'flat' and 100 < v['angle'] <= 166) or (ev == 'turns' and 140 < v['angle'] <= 166) else o
    trace.append(dict(id='T-55c605ed-%03d' % k, src_frame=k, event=ev, orientation=o, sprite='layers/diver/f%03d.png' % k, mirrored=True, pivot_px=v['pivot_px'], centroid_src=v['centroid_src'], cam_src=v['cam'],
                      angle_src=v['angle'], angle_stage=round(ang, 2), length_src=v['length_src'], scale=round(float(sc), 4), world=[round(float(w[0]), 2), round(float(w[1]), 2)], vel=[round(float(vv[0]), 2), round(float(vv[1]), 2)],
                      print_gain=0.55 if k >= 446 else 1.0, world_from=wf, matte=v['method']))
last = trace[-1]
for k in range(477, 504):   # the source is motion-blurred here; the body is by now behind the disc edge. Position continues the path; drawing substituted from 476.
    u = (k - 300) / 176.0; w = path(u); vv = vel(u)
    trace.append(dict(last, id='T-55c605ed-%03d' % k, src_frame=k, event='enters', sprite=last['sprite'], substituted_from=last['id'], world=[round(float(w[0]), 2), round(float(w[1]), 2)], vel=[round(float(vv[0]), 2), round(float(vv[1]), 2)],
                      world_from='path continued; source frame blurred, drawing substituted from frame 476 (declared, not invented: same cut-out)'))
json.dump(dict(source='55c605ed-9ddd-563f-89b4-acf69aaed8f6', note='authoritative execution of run 1. Render only from these entries.', entries=trace), open(os.path.join(CELL, 'trace.json'), 'w'), indent=0)
# ---- turn atlas (B39)
atlas = {}
for t in trace:
    if 'substituted_from' in t: continue
    atlas.setdefault(t['orientation'], []).append(t['id'])
att = [dict(id='A-55c605ed-%03d' % k, src_frame=k, sprite='layers/attendant/f%03d.png' % k, feet_px=at[k]['feet_px'], top_px=at[k]['top_px']) for k in sorted(at)]
kit = dict(
    what='Run-1 kit for cells 2, 4, 5. Import build/kit.py (functions) or read this file. All sprites are grey+alpha PNG at 4x source resolution; draw at scale/4.',
    stage_px_per_src_px=S0, sprite_upsample=UP, mirrored_flight=True,
    mast=dict(top='layers/mast_top.png', shaft='layers/mast_shaft.png', hold_point_world=A.tolist(), top_tip_px=[(top['tip_src'][0] - top['box'][0]) * UP, 0], hold_below_tip_src=(ATT300 - TIP300).tolist(), scale=S0, mirrored=True,
              note='top piece from src frame 330, shaft from src frame 392 repeated downward (same section, declared). The spire runs off the top of the frame.', top_raw=top, shaft_raw=shaft),
    stand_point_world=P0.tolist(), path=dict(form='x=P0x+(Ex-P0x)*u/UEND; y=P0y+VY0*u+BQ*u^2; u=(src_frame-300)/176', P0=P0.tolist(), E=E_.tolist(), UEND=UEND, VY0=VY0, BQ=float(BQ)),
    timing=dict(cell_frames=312, climb=[0, 60], stand=[60, 84], flight_from=84, src_per_frame=1.2754, close_disc_from=200, splash_from=212, ring=240,
                cams=dict(wide=[1.0, 0.0, 0.0], close_disc=[2.5, -1200.0, -375.0], close_climb='scale 2.9 centred on the climber')),
    outline=dict(every=12, first=312, colour=list(stage.GREEN), max_width=3.0, span_deg=105.0, rule='heaviest opposite the direction of travel, zero on the leading side; interior bare'),
    attendant=dict(frames=att, feet_world=[520.0, 505.0], scale=1.15, mirrored=False, hold=3), atlas=atlas,
    close_climb_cam_scale=2.67,
    splash=dict(kind='HANDMADE (see amendments.md): seeded open green jets, build/kit.py draw_splash(img, t, cam)', seed=5, frames=78),
    trace='trace.json', invariants='invariants.json')
json.dump(kit, open(os.path.join(CELL, 'kit.json'), 'w'), indent=1)
print('trace', len(trace), 'atlas', {k: len(v) for k, v in atlas.items()}, 'P0', P0, 'BQ', BQ, 'scales', min(t['scale'] for t in trace), max(t['scale'] for t in trace))
