"""Raw frames + measurements for cell approach. Reads camera.json (the program), draws with scene.py, writes
  sources/approach/raw/NNNN.png      the film's raw frames (straight family)
  sources/approach/control/NNNN.png  S125 control: the same move with a hidden cut at film 46.0 s (cell frame 144)
  sources/approach/arc/NNNN.png      S124: the rejected arc family, every 6th pose
  measure.json, events.json, absence.json, arc_rejected.jpg, control_strip.jpg, depth_passes.jpg, stations.json
Run: python3 build/camera.py && python3 build/render.py && python3 build/sound.py && python3 build/montage.py"""
import os, sys, json, math, numpy as np, cv2
from multiprocessing import Pool
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, FILM); sys.path.insert(0, HERE)
import stage, scene
SRC = os.path.join(FILM, 'sources', 'approach'); RAW = os.path.join(SRC, 'raw'); CTL = os.path.join(SRC, 'control'); ARC = os.path.join(SRC, 'arc')
CAM = json.load(open(os.path.join(CELL, 'camera.json')))
POSES = CAM['families']['straight']['poses']; APOSES = CAM['families']['arc']['poses']; NF = len(POSES)
CUT_AT, CUT_SKIP = 144, 10
DOT = stage.dot_world()
HAND = os.path.join(FILM, 'cells', 'drift', 'handoff.json')
CORNERS = dict(TL=(99.0, 64.0), TR=(264.0, 64.0), BL=(99.0, 224.0), BR=(264.0, 224.0))
PAPER = np.array(stage.PAPER, float); GREEN = np.array(stage.GREEN, float)

def cam_of(p): return stage.cam(p['cx'], p['cy'], p['D'])

def _edge(row, start, step):
    """boundary coordinate of the wall along a line of pixels, to sub-pixel: walk out from `start` to the half-height
    crossing, take the plateau just inside it, and integrate the fractional cover across the edge (unclipped: the
    Lanczos kernel preserves the integral)."""
    x = start; n = len(row)
    while 8 < x < n - 9:
        loc = np.median(row[x - 6 * step: x - step: step] if step > 0 else row[x + 1: x + 6])
        if row[x] < 0.5 * loc and row[x - step] >= 0.5 * loc: break
        x += step
    else: return None
    ref = x - 4 * step; loc = np.median([row[ref - k * step] for k in range(4)])
    part = sum(row[ref + k * step] / loc for k in range(-3, 9)) - 4.0
    return (ref + 1 + part) if step > 0 else (ref - part)
def measure_wall(a):
    """camera distance from the picture alone. Four independent rulers on the green slab: its width along the row 2 px
    inside its top edge and along the row 2 px inside its bottom edge, its height along the columns 2 px inside its left
    and right edges. D = F * 173 / width or F * 168 / height; the median of the four is reported (a torn sheet edge
    lying across one ruler spoils that ruler only)."""
    g = np.abs(a.astype(float) - PAPER).sum(2); col = g[:, 480]; ys = np.where(col > 20)[0]
    if len(ys) == 0: return None
    yt, yb = int(ys[0]), int(ys[-1]); est = []; Wd = stage.SQ['x1'] - stage.SQ['x0']; Hd = stage.SQ['y1'] - stage.SQ['y0']; xs_ = None
    for y in (yt + 2, yb - 2):
        xl, xr = _edge(g[y], 480, -1), _edge(g[y], 480, 1)
        if xl is not None and xr is not None: est.append(stage.F * Wd / (xr - xl)); xs_ = (xl, xr)
    if xs_:
        for x in (int(math.ceil(xs_[0])) + 2, int(math.floor(xs_[1])) - 3):
            c2 = g[:, x]; mid = (yt + yb) // 2; t_, b_ = _edge(c2, mid, -1), _edge(c2, mid, 1)
            if t_ is not None and b_ is not None: est.append(stage.F * Hd / (b_ - t_))
    if not est: return None
    D = float(np.median(est)); return dict(D=D, width_px=stage.F * Wd / D, rulers=[round(e, 2) for e in est])

def veil_at(a, c):
    out = {}
    for k, pt in CORNERS.items():
        x, y = stage.project(pt, c); v = a[int(round(y)), int(round(x))].astype(float)
        out[k] = round(float(((PAPER - v) / (PAPER - GREEN)).mean()), 4)
    return out

def one(job):
    kind, f, pf = job                                   # pf = index of the pose used
    poses = APOSES if kind == 'arc' else POSES; p = poses[pf]; c = cam_of(p)
    im, ps = scene.render(c, pf, DOT)
    out = dict(raw=RAW, control=CTL, arc=ARC)[kind]; im.save(os.path.join(out, '%04d.png' % f))
    a = np.asarray(im); rec = dict(f=f, pose=p['id'], D_program=p['D'])
    rec.update({k: v for k, v in ps.items() if k.endswith('_px') or k.startswith('stage_')})
    rec['absence'] = stage.absence_report(im, c, stage.SHUTTER_PARK, DOT)
    if kind != 'arc':
        rec['wall'] = measure_wall(a); rec['veil'] = veil_at(a, c)
    if kind == 'raw' and f in SAMPLE:
        sc = {}
        for nm, st in scene.STANDEES.items():
            al = ps.get(nm + '_alpha')
            if al is None or (al > 127).sum() == 0: continue
            ys, xs = np.where(al > 127)
            if ys.min() <= 1 or ys.max() >= 958 or xs.min() <= 1 or xs.max() >= 958: continue   # clipped by the frame: not measurable
            src = np.asarray(scene.standee_img(nm, scene.standee_frame(nm, pf)))[..., 3]; sy = np.where((src > 127).any(1))[0]
            hw = (sy.max() - sy.min() + 1) * st['world_h'] / src.shape[0]
            sc[nm] = dict(measured=(ys.max() - ys.min() + 1) / hw, stage=stage.scale(c, st['d']))
        for nm, sh in scene.SHEETS.items():
            m = ps.get(nm + '_mask')
            if m is None: continue
            n, lab = cv2.connectedComponents((m < 0.5).astype(np.uint8)); l = lab[480, 480]
            if l == 0: continue
            th = np.linspace(0, 2 * np.pi, 7200, endpoint=False)
            aw = float((0.5 * scene._tear_radius(sh, th) ** 2).sum() * (2 * np.pi / 7200))
            ys, xs = np.where(lab == l)
            if ys.min() <= 3 or xs.min() <= 3 or ys.max() >= 956 or xs.max() >= 956: continue
            area = float((1.0 - m[ys.min() - 2: ys.max() + 3, xs.min() - 2: xs.max() + 3]).sum())     # the tear's area with its antialiased rim
            sc[nm] = dict(measured=math.sqrt(area / aw), stage=stage.scale(c, sh['d']))
        if rec['wall']: sc['wall'] = dict(measured=rec['wall']['width_px'] / (stage.SQ['x1'] - stage.SQ['x0']), stage=stage.scale(c))
        for k in sc: sc[k]['error_pct'] = round(100 * (sc[k]['measured'] / sc[k]['stage'] - 1), 3)
        rec['scale'] = sc
    return rec
SAMPLE = (0, 12, 24, 40, 60, 90, 120, 150, 170, 200, 220, 240, 260, 287)

def main():
    for d in (RAW, CTL, ARC): os.makedirs(d, exist_ok=True)
    if os.path.exists(HAND): print('drift handoff present:', open(HAND).read()[:400])
    jobs = [('raw', f, f) for f in range(NF)] + [('control', f, f if f < CUT_AT else f + CUT_SKIP) for f in range(CUT_AT - 14, CUT_AT + 14)] + [('arc', f, f) for f in range(0, NF, 6)]
    if '--remeasure' in sys.argv:
        recs = json.load(open(os.path.join(SRC, 'recs.json')))
        for j, r in zip(jobs, recs):
            if j[0] != 'arc': r['wall'] = measure_wall(np.asarray(Image.open(os.path.join(dict(raw=RAW, control=CTL)[j[0]], '%04d.png' % j[1])).convert('RGB')))
    else:
        with Pool(4) as pool: recs = pool.map(one, jobs, chunksize=4)
        json.dump(recs, open(os.path.join(SRC, 'recs.json'), 'w'))
    raw = [r for j, r in zip(jobs, recs) if j[0] == 'raw']; ctl = [r for j, r in zip(jobs, recs) if j[0] == 'control']; arc = [r for j, r in zip(jobs, recs) if j[0] == 'arc']
    # ---- S125: the move measured on the frames ----
    Dm = [r['wall']['D'] if r['wall'] else None for r in raw]
    steps = [abs(Dm[i] / Dm[i - 1] - 1) for i in range(1, NF)]; mono = all(Dm[i] <= Dm[i - 1] * 1.0005 for i in range(1, NF)); strict = sum(1 for i in range(1, NF) if Dm[i] < Dm[i - 1]); rises = [(i, round(100 * (Dm[i] / Dm[i - 1] - 1), 4)) for i in range(1, NF) if Dm[i] > Dm[i - 1]]
    cD = [r['wall']['D'] for r in ctl]; csteps = [(ctl[i]['f'], abs(cD[i] / cD[i - 1] - 1)) for i in range(1, len(ctl))]
    cmax = max(csteps, key=lambda t: t[1])
    # ---- events: program prediction and what the frames show ----
    ev = []
    def first(pred): return next((r['f'] for r in raw if pred(r)), None)
    for nm, sh in scene.SHEETS.items():
        fp = first(lambda r: r['D_program'] <= sh['d'])
        ev.append(dict(event='sheet %s passed' % nm, d=sh['d'], program_frame=fp, frames_show='sheet mask has 0 px from frame %s' % first(lambda r: r[nm + '_px'] == 0)))
    for nm, st in scene.STANDEES.items():
        ev.append(dict(event='%s leaves the frame' % nm, d=st['d'], frames_show=first(lambda r: r[nm + '_px'] == 0), camera_passes_plane_at=first(lambda r: r['D_program'] <= st['d'])))
    ev.append(dict(event='parked shutter and rail leave the frame', frames_show=first(lambda r: r['shutter_px'] == 0)))
    ev.append(dict(event='arrival at CARD; next step refused', frames_show=NF - 1, next_step=CAM['families']['straight']['next_step']))
    for e in ev:
        fr = e['frames_show'] if isinstance(e['frames_show'], int) else e.get('program_frame'); e['frame'] = fr; e['cell_time_s'] = round(fr / 24.0, 3); e['film_time_s'] = round(40 + fr / 24.0, 3)
    ev.sort(key=lambda e: e['frame'])
    # veil steps at the corners (frames where a corner's contrast rises by more than 30 percent in one frame)
    vsteps = {k: [dict(f=raw[i]['f'], before=raw[i - 1]['veil'][k], after=raw[i]['veil'][k]) for i in range(1, NF) if raw[i]['veil'][k] > 1.3 * max(raw[i - 1]['veil'][k], 1e-3)] for k in CORNERS}
    vdown = {k: [dict(f=raw[i]['f'], before=raw[i - 1]['veil'][k], after=raw[i]['veil'][k]) for i in range(1, NF) if raw[i]['veil'][k] < 0.77 * raw[i - 1]['veil'][k]] for k in CORNERS}
    last = np.asarray(Image.open(os.path.join(RAW, '%04d.png' % (NF - 1))).convert('RGB')).astype(int); ref = np.asarray(stage.wall(stage.CARD, 1.5, DOT)).astype(int)
    sc = {r['f']: r['scale'] for r in raw if 'scale' in r}; worst = max((abs(v['error_pct']) for s in sc.values() for v in s.values()), default=None)
    M = dict(duration_frames=NF, duration_s=NF / 24.0,
             D_measured_first=Dm[0], D_measured_last=Dm[-1], non_increasing_within_0_05_pct=bool(mono), strictly_falling_frame_pairs=strict, frame_pairs=NF - 1, upward_steps_pct=rises, max_frame_step_pct=round(100 * max(steps), 4), step_limit_pct=1.5,
             max_abs_error_vs_program_pct=round(100 * max(abs(Dm[i] / raw[i]['D_program'] - 1) for i in range(NF)), 4),
             control=dict(hidden_cut_at_cell_frame=CUT_AT, film_time_s=40 + CUT_AT / 24.0, poses_skipped=CUT_SKIP, largest_step_frame=cmax[0], largest_step_pct=round(100 * cmax[1], 3),
                          detected=bool(cmax[1] > 0.015 and cmax[0] == CUT_AT), other_steps_max_pct=round(100 * max(s for f, s in csteps if f != CUT_AT), 4)),
             last_frame_vs_stage_wall_CARD=dict(max_abs_diff=int(np.abs(last - ref).max())),
             absence=dict(frames=NF, max_not_paper_px=max(r['absence']['not_paper_px'] for r in raw), min_opening_px=min(r['absence']['opening_px'] for r in raw)),
             min_D=min(r['D_program'] for r in raw), stage_overshoot_px_set_to_paper=dict(frames=sum(1 for r in raw if r['stage_overshoot_px_set_to_paper'] > 0), max_px=max(r['stage_overshoot_px_set_to_paper'] for r in raw), last_frame=raw[-1]['stage_overshoot_px_set_to_paper']),
             scale_samples=sc, scale_worst_abs_error_pct=worst,
             veil_at_frame0=raw[0]['veil'], veil_layers_at_frame0={k: round(math.log(max(v, 1e-6)) / math.log(1 - scene.VEIL), 2) for k, v in raw[0]['veil'].items()},
             veil_rises=vsteps, veil_falls=vdown, veil_track_every_12=[dict(f=r['f'], **r['veil']) for r in raw[::12]],
             arc=dict(frames_rendered=len(arc), max_not_paper_px=max(r['absence']['not_paper_px'] for r in arc), frames_violating_absence=sum(1 for r in arc if r['absence']['not_paper_px'] > 0)),
             D_measured=[round(d, 2) for d in Dm])
    json.dump(M, open(os.path.join(CELL, 'measure.json'), 'w'), indent=1)
    json.dump(dict(cell='approach', film_frame_offset=960, events=ev), open(os.path.join(CELL, 'events.json'), 'w'), indent=1)
    json.dump([dict(f=r['f'], **r['absence']) for r in raw], open(os.path.join(CELL, 'absence.json'), 'w'))
    json.dump(dict(move=dict(first=stage.WIDE_ROOM, last=stage.CARD, frames=NF, family='straight', program='cells/approach/camera.json'),
                   evidence=dict(wall='handmade (stage.py)', boy='Let Yourself Go (1940), clip 46874a7c, source frames 96-119: back view only',
                                 row='Winter in Den Haag (1922), clip 3d19d212, frames 49-72: back views only', woman='same clip and frames: back view only'),
                   note='all D >= 1000; cx, cy fixed on the card centre; no lateral move'), open(os.path.join(CELL, 'stations.json'), 'w'), indent=1)
    # ---- strips ----
    def strip(folder, fs, path, w=240):
        s = Image.new('RGB', (w * len(fs), w), stage.PAPER)
        for i, f in enumerate(fs): s.paste(Image.open(os.path.join(folder, '%04d.png' % f)).resize((w, w), Image.LANCZOS), (w * i, 0))
        s.save(path, quality=88)
    strip(ARC, list(range(0, NF, 24)), os.path.join(CELL, 'arc_rejected.jpg'))
    strip(CTL, [CUT_AT - 2, CUT_AT - 1, CUT_AT, CUT_AT + 1], os.path.join(CELL, 'control_strip.jpg'), 480)
    # depth passes at frame 0: each plane alone
    c0 = cam_of(POSES[0]); names = ['boy', 'S3', 'row', 'S2', 'woman', 'S1']; s = Image.new('RGB', (240 * 6, 240), stage.PAPER)
    for i, nm in enumerate(names): s.paste(scene.render(c0, 0, DOT, only=nm)[0].resize((240, 240), Image.LANCZOS), (240 * i, 0))
    s.save(os.path.join(CELL, 'depth_passes.jpg'), quality=88)
    print(json.dumps({k: v for k, v in M.items() if k not in ('D_measured', 'scale_samples', 'veil_track_every_12')}, indent=1)); print(json.dumps(ev, indent=None))

if __name__ == '__main__': main()
