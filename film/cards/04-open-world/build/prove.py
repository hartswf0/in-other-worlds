"""prove.py -- editor's measurements on the finished film.mp4 (card 04). Run after film.py:  python3 build/prove.py
Writes: build/measure.json (all numbers), matte_audit.json, ledger.json, chain_of_reference.json, experiments.json,
poster.jpg, side-by-side.jpg, frames-editor/run_*.jpg (silent textless 24-frame runs), frames-editor/cuts.jpg.
Nothing here was watched in real time or heard; everything is decoded frames and sample levels."""
import os, sys, json, glob, subprocess, hashlib, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import wall as W, ring as R
FILM = os.path.join(ROOT, 'film.mp4'); FE = os.path.join(ROOT, 'frames-editor'); os.makedirs(FE, exist_ok=True)
EDL = json.load(open(os.path.join(HERE, 'edl.json'))); SEG = {s['seg']: s for s in EDL['segments']}
# r1: the film re-cuts cell 3 (S1 = cell frames 36-50, O = outside shot, S2 = cell frames 65-93); 'S' is an alias whose first frame is where cell frame 0 would fall
SEG['S'] = {'film_frames': [SEG['S1']['film_frames'][0] - 36, SEG['S2']['film_frames'][1]]}
G = json.load(open(os.path.join(ROOT, 'ref', 'geometry.json')))
PAPER = np.array(G['colours_rgb']['paper'], np.float32); GREEN = np.array(G['colours_rgb']['green'], np.float32); INK = np.array(G['colours_rgb']['type_ink'], np.float32)
SR = 48000; FPS = 24
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def frames(path, a, b, size=960):
    cmd = ['ffmpeg', '-v', 'error', '-i', path, '-vf', 'select=between(n\\,%d\\,%d),scale=%d:%d' % (a, b, size, size), '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    buf = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(buf, np.uint8).reshape(-1, size, size, 3)
def nframes(path):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', path], stdout=subprocess.PIPE).stdout.decode().strip().strip(','))
def is_paper(fr, tol=30): return np.abs(fr.astype(np.float32) - PAPER).max(-1) <= tol
def is_green(fr): f = fr.astype(np.float32); return (np.abs(f - GREEN).max(-1) <= 45) | ((f[..., 1] - f[..., 0] > 14) & (f[..., 1] < 140))
M = {'labels': 'measured unless a field says otherwise'}

# ---- format
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', FILM], stdout=subprocess.PIPE).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
M['format'] = {'video': v['codec_name'], 'audio': a['codec_name'], 'size': [v['width'], v['height']], 'fps': v['r_frame_rate'], 'frames': int(v['nb_frames']),
               'duration_s': float(pr['format']['duration']), 'bytes': int(pr['format']['size']), 'sha256': sha(FILM)}
N = M['format']['frames']

# ---- cuts and holds (whole film at 96 px, grey)
small = frames(FILM, 0, N - 1, 96).astype(np.float32).mean(-1); d = np.abs(np.diff(small, axis=0)).mean((1, 2))
cuts = []
for s in EDL['segments'][1:]:
    f0 = s['film_frames'][0]; cuts.append({'into': s['seg'], 'film_frame': f0, 'diff_before': round(float(d[f0 - 2]), 2), 'diff_at_cut': round(float(d[f0 - 1]), 2), 'diff_after': round(float(d[f0]), 2)})
still = d < 0.05; runs = []; i = 0
while i < len(still):
    if still[i]:
        j = i
        while j < len(still) and still[j]: j += 1
        if j - i >= 12: runs.append([i, j, round((j - i + 1) / FPS, 2)])
        i = j
    else: i += 1
M['cuts'] = {'transitions': cuts, 'note': 'a hard cut shows as one large frame difference with ordinary differences either side; Z1->Z2 only adds type so its difference is small',
             'still_runs_of_12_frames_or_more': runs, 'still_note': 'runs of consecutive frames with mean grey difference under 0.05/255 at 96 px (film frame first, last, seconds)'}
# cut sheet: last frame before and first after each cut
tiles = []
for c in cuts:
    fr = frames(FILM, c['film_frame'] - 1, c['film_frame'], 160); tiles.append(np.hstack([fr[0], fr[1], np.full((160, 12, 3), 255, np.uint8)]))
rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]; wmax = max(r.shape[1] for r in rows)
rows = [np.pad(r, ((0, 0), (0, wmax - r.shape[1]), (0, 0)), constant_values=255) for r in rows]
cv2.imwrite(os.path.join(FE, 'cuts.jpg'), np.vstack(rows)[..., ::-1])

# ---- sound
au = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', FILM, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], stdout=subprocess.PIPE).stdout, np.float32)
w = SR // 10; nwin = len(au) // w; r = np.sqrt((au[:nwin * w].reshape(nwin, w).astype(np.float64) ** 2).mean(1)); db = 20 * np.log10(np.maximum(r, 1e-9))
quiet = db < -60; longest = 0; cur = 0
for q in quiet[:-5]:           # the last 0.5 s is the declared fade
    cur = cur + 1 if q else 0; longest = max(longest, cur)
steps = []
for c in cuts:
    s0 = c['film_frame'] * SR // FPS; b4 = au[max(0, s0 - SR // 4):s0]; af = au[s0:s0 + SR // 4]
    f = lambda x: 20 * np.log10(max(1e-9, float(np.sqrt((x.astype(np.float64) ** 2).mean()))))
    steps.append({'into': c['into'], 'db_before': round(f(b4), 1), 'db_after': round(f(af), 1), 'step_db': round(f(af) - f(b4), 1)})
M['sound'] = {'peak_dbfs': round(20 * np.log10(float(np.abs(au).max())), 2), 'full_scale_samples': int((np.abs(au) >= 0.999).sum()),
              'rms_dbfs_whole': round(20 * np.log10(float(np.sqrt((au.astype(np.float64) ** 2).mean()))), 1),
              'min_100ms_rms_dbfs_before_final_fade': round(float(db[:-5].min()), 1), 'longest_stretch_below_-60dBFS_s': longest / 10.0,
              'per_second_rms_dbfs': [round(float(20 * np.log10(max(1e-9, np.sqrt((au[i * SR:(i + 1) * SR].astype(np.float64) ** 2).mean())))), 1) for i in range(len(au) // SR)],
              'level_step_at_each_picture_cut': steps, 'content': 'unknown: nobody listened; levels only'}

# ---- B3 end and B5 card
S = 960 / 361.0; cx, cy = R.OCX * S, R.OCY * S; ys, xs = np.mgrid[0:960, 0:960].astype(np.float32)
inner = (((xs / S - R.ICX) / R.IA) ** 2 + ((ys / S - R.ICY) / R.IB) ** 2) < 0.97
band = (ys / S >= R.BAND[0] + 0.5) & (ys / S < R.BAND[1] - 0.5)
last72 = frames(FILM, N - 72, N - 1)
np_in = [float((~is_paper(f))[inner].mean()) for f in last72]; np_band = [float((~is_paper(f))[band].mean()) for f in last72]
M['B3_final_3s'] = {'frames': [N - 72, N - 1], 'inside_ring_nonpaper_share_max': max(np_in), 'equatorial_band_full_frame_width_nonpaper_share_max': max(np_band),
                    'green_pixels_in_band_max': int(max(int(is_green(f)[band].sum()) for f in last72)), 'limit': 0.005,
                    'met': bool(max(np_in) <= 0.005 and max(np_band) <= 0.005),
                    'note': 'the band test covers both gaps and everything left and right of them to the frame edge, so a removed piece left in frame would be counted'}
lastf = last72[-1]; card = np.asarray(Image.open(os.path.join(ROOT, 'ref', 'card.png')).convert('RGB').resize((960, int(round(359 * S))), Image.LANCZOS))
card = np.vstack([card, np.tile(card[-1:], (960 - card.shape[0], 1, 1))])
def ringmask(im):       # ring = pixels nearer the sampled green than the sampled paper (half level), within the ring's rows
    f = im.astype(np.float32); a_ = ((PAPER - f) @ (PAPER - GREEN)) / ((PAPER - GREEN) @ (PAPER - GREEN)); m_ = (a_ > 0.5) & (f[..., 1] - f[..., 0] > 8); m_[:int(56 * S)] = 0; m_[int(246 * S):] = 0; return m_
ma, mb = ringmask(lastf), ringmask(card); iou = float((ma & mb).sum() / max(1, (ma | mb).sum()))
def gaprows(m): rowsum = m[:, int(92 * S):int(270 * S)].sum(1); yy = np.where(rowsum > 0)[0]; e = [y for y in range(yy.min(), yy.max()) if rowsum[y] == 0]; return [min(e), max(e)] if e else None
ink_px = lastf[(np.abs(lastf.astype(np.float32) - INK).max(-1) < 40)]
tm = (np.abs(lastf.astype(np.float32) - PAPER).max(-1) > 80) & ~ma; tm[int(56 * S):int(246 * S)] = False
rs = tm.sum(1) > 0; lines = int(((rs[1:] & ~rs[:-1]).sum()) + int(rs[0]))
other = (~is_paper(lastf, 40)) & ~cv2.dilate((ma | tm).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
cols = {'paper': [float(x) for x in np.median(lastf[is_paper(lastf, 12)], 0)], 'green': [float(x) for x in np.median(lastf[cv2.erode(ma.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)], 0)],
        'type_ink_darkest_decile_median': [float(x) for x in np.median(ink_px, 0)] if len(ink_px) else None}
dev = {'paper': float(np.abs(np.array(cols['paper']) - PAPER).max()), 'green': float(np.abs(np.array(cols['green']) - GREEN).max()), 'type_ink': float(np.abs(np.array(cols['type_ink_darkest_decile_median']) - INK).max())}
M['B5_card'] = {'iou_ring_last_frame_vs_card': round(iou, 4), 'registration': 'the end ring (shots Z1, Z2 only) was fitted to the card by build/fitring.py (12 numbers, coordinate descent on this same IoU), so this figure is partly true by construction', 'iou_of_the_unfitted_ring_py_ring_used_everywhere_else': json.load(open(os.path.join(HERE, 'ringfit.json')))['iou_unfitted_ring_py'],
                'gap_rows_film_px': gaprows(ma), 'gap_rows_card_px': gaprows(mb), 'colours_last_frame': cols, 'max_channel_deviation_from_sampled': dev,
                'type_line_bands_outside_ring_rows': lines, 'pixels_that_are_neither_paper_ring_nor_type_4px_away_from_both': int(other.sum()),
                'met_measured_part': bool(iou >= 0.90 and max(dev.values()) <= 12 and lines == 3), 'side_by_side_judged_by_fresh_critic': 'not done: owed'}
sbs = np.hstack([lastf, np.full((960, 5, 3), 255, np.uint8), card]); cv2.imwrite(os.path.join(ROOT, 'side-by-side.jpg'), sbs[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
pf = SEG['S']['film_frames'][1] - 4; cv2.imwrite(os.path.join(ROOT, 'poster.jpg'), frames(FILM, pf, pf)[0][..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88]); M['poster_film_frame'] = pf

# ---- B3 in the body of the film: frames that should hold only paper and green; second gap
def neither(f):         # pixels that are neither paper nor green, more than 4 px from any green edge (edge blends and the hand-made contact shadow are excluded)
    g_ = is_green(f); near = cv2.dilate(g_.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool); return int((~is_paper(f, 45) & ~near).sum())
def seg_frames(k): a, b = SEG[k]['film_frames']; return frames(FILM, a, b)
g2 = seg_frames('G2'); g3 = seg_frames('G3'); g5 = seg_frames('G5')
x0, y0, x1, y1 = R.gap_rect(4.4, 'left'); lg = (slice(int(y0) + 3, int(y1) - 3), slice(int(x0) + 3, int(x1) - 3))
M['B3_second_gap'] = {'G2_wall_level_hold_pixels_neither_paper_nor_green_max': max(neither(f) for f in g2),
                      'G3_plan_pixels_neither_paper_nor_green_max': max(neither(f) for f in g3), 'G5_plan_pixels_neither_paper_nor_green_max': max(neither(f) for f in g5),
                      'G5_left_gap_rect_nonpaper_share_max': max(float((~is_paper(f))[lg].mean()) for f in g5),
                      'G1': 'NOT MET while the boy is in shot: he stands in front of the opening he is making (cell 5 proof: up to 9.8% of it). Carried from the cell, not re-measured here.',
                      'met': 'in part: met from the cut to the empty opening (film frame %d) to the end; not met during G1' % SEG['G2']['film_frames'][0]}

# ---- B2 controls (S273): each control against its live counterpart, measured on the files
c2 = os.path.join(ROOT, 'cells', 'c2-show-of-hands'); n_open = nframes(os.path.join(c2, 'clip.mp4')); n_shut = nframes(os.path.join(c2, 'records', 'shut.mp4'))
def slit(f): reg = f[70:520]; return int(is_paper(reg[:, 295:325]).sum() + is_paper(reg[:, 635:665]).sum())
o = frames(os.path.join(c2, 'clip.mp4'), n_open - 1, n_open - 1)[0]; s_ = frames(os.path.join(c2, 'records', 'shut.mp4'), n_shut - 1, n_shut - 1)[0]; o0 = frames(os.path.join(c2, 'clip.mp4'), 0, 0)[0]
c1 = os.path.join(ROOT, 'cells', 'c1-knock'); live = frames(os.path.join(c1, 'clip.mp4'), 0, 23).astype(np.float32); ctl = frames(os.path.join(c1, 'control.mp4'), 0, 23).astype(np.float32)
dw = np.abs(live - ctl)[:, 40:80, 560:900].mean((1, 2, 3)); dp = np.abs(live - ctl)[:, 900:955, 45:300].mean((1, 2, 3))
c3r = json.load(open(os.path.join(ROOT, 'cells', 'c3-slide', 'records', 'proofs.json')))
M['controls'] = {
 'arms_never_raised': {'file': 'cells/c2-show-of-hands/records/shut.mp4', 'sha256': sha(os.path.join(c2, 'records', 'shut.mp4')), 'paper_pixels_in_slit_columns_last_frame': {'film_branch_OPEN': slit(o), 'control_SHUT': slit(s_), 'film_branch_first_frame': slit(o0)},
                       'reads': 'the control ends with as few paper pixels in the slit columns as the film has before any arm is raised; the film branch ends with the slits cut'},
 'broadcast_wall': {'file': 'cells/c1-knock/control.mp4', 'sha256': sha(os.path.join(c1, 'control.mp4')), 'region': 'first wide shot (cell frames 0-23): top edge of the wall over the contact column (x 560-900, y 40-80) against a strip of bare paper below the wall (x 45-300, y 900-955)',
                    'live_minus_control_top_edge_mean_abs_per_frame': [round(float(x), 2) for x in dw], 'live_minus_control_paper_strip_max': round(float(dp.max()), 3),
                    'reads': 'where the per-frame difference at the top edge rises above the paper-strip level, the live wall has moved and the control wall has not'},
 'authored_curve_slide': {'files': ['cells/c3-slide/records/silent_A.mp4', 'cells/c3-slide/records/silent_B.mp4', 'cells/c3-slide/records/run_wide_ease.json'],
                          'from_cell_record': 'measured stream: panel edge within 6 px of his hand on 37 of 37 grip frames; authored ease: 19 of 37, max 61 px; curves differ by 46 px RMS (cells/c3-slide/records/proofs.json, not re-measured here)',
                          'blind_A_B_reading': 'not run: owed; key sealed outside the cell'}}

# ---- S198: silent, textless 24-frame runs of each cause, cut from the film; questions and falsifiers fixed here before any reading
RUNS = {'knock': SEG['K']['film_frames'][0] + 4, 'arms': SEG['H2']['film_frames'][0] + 6, 'slide': SEG['S1']['film_frames'][0],
        'entry': SEG['E1']['film_frames'][0], 'second_gap': SEG['G1']['film_frames'][0] + 40}
PRE = {
 'knock': {'question': 'What is the person doing, to what, and what happens to that thing?', 'counts_for': 'a man hits, slaps, knocks or pounds on a wall or door and it does not open',
           'counts_against': ['it is described as waving, signalling, painting or leaning', 'the green is not named as a wall, door or barrier', 'the wall is said to open or change state', 'the reader mentions flicker or a glitch as the main event']},
 'arms': {'question': 'What do the people do, and what happens to the green as they do it?', 'counts_for': 'people raise or wave their arms and lines or cuts come down the green while they do',
          'counts_against': ['the gesture is read as a salute', 'the lines are not connected with the people', 'the lines are read as a countdown, timer or decoration', 'only agitation is seen, no arms']},
 'slide': {'question': 'What moves, and what makes it move?', 'counts_for': 'a boy pushes or slides a piece of the green wall aside with his hands and a gap opens',
           'counts_against': ['the wall is said to move by itself', 'the boy is said to walk along or past it', 'the whole wall is said to shrink or wipe', 'the opening is described as a picture or screen']},
 'entry': {'question': 'Who is here, where do they come from and where do they go?', 'counts_for': 'people come through the opening toward us; they look as if from another film than the wall',
           'counts_against': ['they are said to appear, pop up or be pasted in', 'a rectangle or photograph is named in the opening', 'no crossing is seen']},
 'second_gap': {'question': 'What does the boy do, and does anyone use what he makes?', 'counts_for': 'he opens the wall a second time and nobody comes',
                'counts_against': ['it is read as the same opening as before', 'it is read as closing the wall', 'the reader cannot say which edge he holds']}}
exp = []
for k, f0 in RUNS.items():
    fr = frames(FILM, f0, f0 + 23, 240); sheet = np.vstack([np.hstack(list(fr[i:i + 6])) for i in range(0, 24, 6)]); p = os.path.join(FE, 'run_%s.jpg' % k); cv2.imwrite(p, sheet[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
    exp.append({'id': 'X-' + k, 'hypothesis': 'the cause reads without words or sound', 'intervention': '24 consecutive film frames %d-%d, silent, no text, shown as a 6x4 sheet (git-ignored: frames-editor/run_%s.jpg; regenerate with build/prove.py)' % (f0, f0 + 23, k),
                'sheet_sha256': sha(p), 'question_fixed_in_advance': PRE[k]['question'], 'prediction': PRE[k]['counts_for'], 'falsifiers': PRE[k]['counts_against'],
                'control': {'knock': 'cells/c1-knock/control.mp4 (wall does not answer)', 'arms': 'cells/c2-show-of-hands/records/shut.mp4', 'slide': 'cells/c3-slide/records/silent_A.mp4 / silent_B.mp4 (sealed key)', 'entry': 'none built', 'second_gap': 'none built'}[k],
                'readers': [], 'outcome': 'NOT RUN', 'evidence': 'unknown',
                'why_not_run': 'the editor had no means to call a fresh reader from this session; the editor has seen every cell and its proofs and is not a fresh reader, so no answer is recorded in a reader\'s place'})
json.dump({'scion': 'S198 Discriminating Experiment Engine', 'preregistered_before_any_reading': True, 'criteria_may_not_change_without_new_entry': True, 'experiments': exp,
           'verdict': 'inconclusive: predictions and falsifiers are frozen and the stimuli exist, but no reading has been taken. This is not confirmation.'}, open(os.path.join(ROOT, 'experiments.json'), 'w'), indent=1)

# ---- B29 / B31 matte audit over every RGBA layer the cells kept
def audit(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if im is None or im.ndim != 3 or im.shape[2] != 4: return None
    al = im[..., 3].astype(np.float32) / 255; m = al > 0.5
    if m.sum() < 50: return {'file': os.path.relpath(p, ROOT), 'empty': True}
    yy, xx = np.where(m); bx0, bx1, by0, by1 = xx.min(), xx.max(), yy.min(), yy.max(); bw, bh = bx1 - bx0 + 1, by1 - by0 + 1; H, Wd = m.shape
    fill = float(m.sum() / (bw * bh)); frac = float(((al > 0.02) & (al < 0.98)).sum() / max(1, (al > 0.02).sum()))
    # longest straight run of matte boundary along one column / one row, not on the image border
    ev = m[:, 1:] != m[:, :-1]; eh = m[1:, :] != m[:-1, :]
    def longest(e, axis):
        best = 0; lines = e.T if axis == 0 else e
        for idx, ln in enumerate(lines):
            if not ln.any(): continue
            dd = np.diff(np.concatenate([[0], ln.astype(np.int8), [0]])); st = np.where(dd == 1)[0]; en = np.where(dd == -1)[0]; best = max(best, int((en - st).max()))
        return best
    lv = longest(ev, 0); lh = longest(eh, 1)
    plate = fill > 0.90; straight = (lv > 80 and lv > 0.45 * bh) or (lh > 80 and lh > 0.45 * bw)
    return {'file': os.path.relpath(p, ROOT), 'size': [Wd, H], 'coverage_share': round(float(m.mean()), 4), 'bbox_fill': round(fill, 3), 'fractional_alpha_share': round(frac, 3),
            'longest_straight_vertical_edge_px': lv, 'longest_straight_horizontal_edge_px': lh, 'bbox': [int(bx0), int(by0), int(bw), int(bh)],
            'touches_image_border': bool(bx0 == 0 or by0 == 0 or bx1 == Wd - 1 or by1 == H - 1), 'flag_rectangular_plate': bool(plate), 'flag_straight_edge': bool(straight),
            'flag_hard_edge_only': bool(frac < 0.01)}
HAND = ('panel', 'wall', 'leaf', 'ring', 'slot', 'plate_', 'flat')
aud = {}
for p in sorted(glob.glob(os.path.join(ROOT, 'cells', '*', 'layers', '**', '*.png'), recursive=True)):
    r_ = audit(p)
    if r_ is None: continue
    cell = os.path.relpath(p, ROOT).split(os.sep)[1]; b = os.path.basename(p).lower()
    r_['kind'] = 'negative control (deliberately unmatted)' if 'BAD' in p else ('handmade layer (rectangles expected)' if any(h in b for h in HAND) else 'figure')
    aud.setdefault(cell, []).append(r_)
summ = {}
for cell, L in aud.items():
    F = [x for x in L if x.get('kind') == 'figure' and not x.get('empty')]
    summ[cell] = {'figure_layers_audited': len(F), 'flag_rectangular_plate': [x['file'] for x in F if x['flag_rectangular_plate']], 'flag_straight_edge': [x['file'] for x in F if x['flag_straight_edge']],
                  'flag_hard_edge_only': len([x for x in F if x['flag_hard_edge_only']]), 'median_fractional_alpha_share': round(float(np.median([x['fractional_alpha_share'] for x in F])), 3) if F else None,
                  'median_bbox_fill': round(float(np.median([x['bbox_fill'] for x in F])), 3) if F else None}
neg = [x for L in aud.values() for x in L if 'negative' in x.get('kind', '')]
FROM_FRAMES = {
 'c1-knock': 'pale pieces of the white door survive beside the head and raised palm and beside the hand in the close shot; grey strip under the cuff in some frames; front of the face bitten away in profile frames (cell proof r1, and the editor\'s film sheet)',
 'c2-show-of-hands': 'pale flecks of the 1937 screen at the head line in the arms-down row; blocky arms with green holes in the arms-up row (critic; visible in the editor\'s film sheet as pale flecks)',
 'c3-slide': 'pale wall patch between the legs on most frames; grey patch at the hip in some close frames; grey smear at the hand around f110-113 (cell proof r1)',
 'c4-another-comes-in': 'a hard-edged rectangle of street with a woman\'s arm and satchel behind the girls; a dark slab of door beside the youth; a white post and black block of door above the toddler (critic; all three visible in the editor\'s film sheet)',
 'c5-second-gap': 'dark scraps by the boy\'s shoes around f204-213 and f231-234; blocky traced fist f212-219; walker soft, head discs placed from the collar on f17-23 (cell proof r1)'}
json.dump({'scions': 'B29 GrabCut, B31 Alpha Matting (audit only); B30 SAM 2 not installed, not used', 'method': 'every RGBA PNG under cells/*/layers: coverage, bounding-box fill (a plate fills its box), share of fractional alpha (edge softness), longest straight boundary run away from the image border. Source-background residue cannot be measured without ground truth; it is judged from frames and listed per cell.',
           'limits': 'the cells committed samples of their layers (every 8th frame or so), not every frame; no matting solver was run: edges are GrabCut masks feathered by blur, so "alpha matting" is audited, not enacted. No trimap, no foreground-colour decontamination.',
           'audit_catches_a_plate': {'negative_control_files': [x['file'] for x in neg], 'flagged': [bool(x.get('flag_rectangular_plate')) for x in neg]},
           'summary': summ, 'source_background_left_in_judged_from_frames': FROM_FRAMES,
           'verdict': 'B4 matte clause NOT MET: no figure layer is a full rectangular plate by the fill test, but source background survives inside or beside the mattes in every cell (worst: cell 4, where a rectangle of street travels with the girls).',
           'layers': aud}, open(os.path.join(ROOT, 'matte_audit.json'), 'w'), indent=1)
M['matte_audit'] = {'file': 'matte_audit.json', 'summary': summ, 'negative_control_flagged': [bool(x.get('flag_rectangular_plate')) for x in neg]}

# ---- S215 chain of reference: the boy's push, source frame 110
CL = '/home/user/hartswf0/cineosis-lab/lab/clips/46874a7c-ade8-50d9-bc08-229951262a4b.mp4'; c3 = os.path.join(ROOT, 'cells', 'c3-slide')
sf = frames(CL, 110, 110, 240)   # decoded source frame (square-scaled only for hashing a decode; geometry not used)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', CL, '-vf', 'select=eq(n\\,110)', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE).stdout
st = json.load(open(os.path.join(c3, 'streams', 'push1.json'))); e110 = [x for x in st['frames'] if x['src_frame'] == 110][0]
run = json.load(open(os.path.join(c3, 'records', 'run_film.json'))); rf = [x for x in run['frames'] if x['src_frame'] == 110 and x['shot'] == 'wide']
cellf = rf[0]['n'] if rf else None; filmf = SEG['S']['film_frames'][0] + cellf if cellf is not None else None
ff = frames(FILM, filmf, filmf)[0] if filmf is not None else None
open_w = None
if ff is not None:
    rowsamp = ff[100:300]; colpaper = is_paper(rowsamp).mean(0) > 0.95; xs_ = np.where(colpaper[40:920])[0]
    # widest run of paper columns inside the wall span
    best = (0, 0); i = 0; cp = colpaper[40:920]
    while i < len(cp):
        if cp[i]:
            j = i
            while j < len(cp) and cp[j]: j += 1
            if j - i > best[1] - best[0]: best = (i, j)
            i = j
        else: i += 1
    open_w = int(best[1] - best[0])
chain = {'scion': 'S215 Chain of Reference', 'chain': 'the boy\'s push, source frame 110 of Let Yourself Go (1940), clip 46874a7c', 'steps': [
 {'n': 1, 'id': 'source_frame', 'artifact': 'clip 46874a7c frame 110 (320x240, decoded rgb24)', 'sha256': hashlib.sha256(raw).hexdigest(), 'clip_sha256': sha(CL),
  'keeps': 'the boy, the sliding wall, the room, grain, the telecine cadence', 'adds': 'nothing (decode only)', 'discards': 'the film before and after the 11 s clip; the archive\'s context for it'},
 {'n': 2, 'id': 'matte', 'artifact': 'cells/c3-slide/layers/boy_f0110.png and hands_f0110.png', 'sha256': [sha(os.path.join(c3, 'layers', 'boy_f0110.png')), sha(os.path.join(c3, 'layers', 'hands_f0110.png'))],
  'keeps': 'his body and hands as photographed, ungraded', 'adds': 'an outline decided by GrabCut seeds and hand rules (a judgement about where he ends); a left-right mirror; a 3.8x enlargement',
  'discards': 'the room, the real wall, the floor, his shoes (black on a black floor), his cast shadow'},
 {'n': 3, 'id': 'edge_track', 'artifact': 'build/track.py reading the panel edge above his head', 'record': {k: e110[k] for k in ('src_frame', 'edge_src_px', 'travel_src_px', 'how')},
  'keeps': 'one number per frame: where the real panel\'s edge is', 'adds': 'the choice of band rows and of method (direct edge / interpolation / grain registration)', 'discards': 'everything else in the frame, including the wall\'s surface, weight and sound'},
 {'n': 4, 'id': 'stream', 'artifact': 'cells/c3-slide/streams/push1.json', 'sha256': sha(os.path.join(c3, 'streams', 'push1.json')),
  'keeps': 'the travel curve with its pause and spring-back', 'adds': '9 interpolated frames, 4 rescaled frames (g=%s), an extrapolated rest position: all marked in the stream' % st.get('g'), 'discards': 'the pixels; the stream can be trimmed without the footage'},
 {'n': 5, 'id': 'panel_transform', 'artifact': 'cells/c3-slide/records/run_film.json (K=%s screen px per source px, shared with the boy)' % run.get('K'), 'record': rf[0] if rf else None,
  'keeps': 'travel, scaled by one constant', 'adds': 'the green paper panel, its cut edge and shadow (handmade); the claim that this paper is "the wall he moves"', 'discards': 'the real wall entirely'},
 {'n': 6, 'id': 'film_frame', 'artifact': 'film.mp4 frame %s (cell frame %s of the wide shot)' % (filmf, cellf), 'sha256_of_decoded_frame': hashlib.sha256(ff.tobytes()).hexdigest() if ff is not None else None,
  'measured_in_film_frame': {'widest_run_of_paper_columns_in_wall_span_px': open_w, 'predicted_from_stream_travel_times_K_px': round(e110['travel_src_px'] * run.get('K', 0), 1) if rf else None},
  'keeps': 'the boy\'s pose and the opening width his push gave', 'adds': 'two generations of H.264 (cell encode, film encode); the editor\'s cut points', 'discards': 'sub-pixel travel; the frames the cell dropped (f52-69)'}],
 'consequential_step': 'step 5: the transform is where a measured edge becomes "the wall". Steps 1-4 can be checked against the footage; step 5 is an authored identification.',
 'reversibility': 'steps 4->3 and 6->5 are checkable by number; 2->1 is not reversible (the room is gone)', 'evidence': 'hashes and numbers measured; keeps/adds/discards are the editor\'s statement'}
json.dump(chain, open(os.path.join(ROOT, 'chain_of_reference.json'), 'w'), indent=1); M['chain_of_reference'] = chain['steps'][5]['measured_in_film_frame']

json.dump(M, open(os.path.join(HERE, 'measure.json'), 'w'), indent=1)
print(json.dumps({k: M[k] for k in ('format', 'B5_card', 'B3_second_gap', 'controls', 'chain_of_reference')})[:4000])
print(json.dumps(M['sound'], indent=None)[:1800]); print(M['cuts']['still_runs_of_12_frames_or_more'])
