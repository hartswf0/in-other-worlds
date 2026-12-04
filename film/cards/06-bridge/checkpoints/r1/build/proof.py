"""proof.py: film-level measurements for card 06 (editor, repair r1). Writes build/proofs.json and build/matte_audit.json.
Everything here is MEASURED from film.mp4, build/frame_log.json (written while the lossless frames were drawn), build/span_run.json and the cut-out
layers, or STRUCTURALLY VERIFIED; nothing here is perceptual. Rule compliance (this file) is kept apart from recognition (readers/)."""
import os, sys, json, subprocess, hashlib, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage as st
SRC = os.path.join(CARD, 'sources', 'film'); CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
LOG = json.load(open(os.path.join(HERE, 'film_log.json'))); FL = json.load(open(os.path.join(HERE, 'frame_log.json'))); RUN = json.load(open(os.path.join(HERE, 'span_run.json')))
SEG = {s['segment']: s for s in LOG['segments']}
def dec(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); out = []
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        out.append(np.frombuffer(b, np.uint8).reshape(960, 960, 3))
    p.wait(); return out
F = dec(os.path.join(CARD, 'film.mp4')); N = len(F); P = {}
d = np.array([float(np.abs(F[i].astype(np.int16) - F[i - 1]).mean()) for i in range(1, N)])
# ---- cuts made by the editor: hard, not blends
jc = []
for j in LOG['cuts']:
    a, b, c = F[j - 1].astype(np.float32), F[j].astype(np.float32), F[min(N - 1, j + 1)].astype(np.float32)
    jc.append(dict(frame=j, diff_prev=round(float(np.abs(b - a).mean()), 2), diff_next=round(float(np.abs(c - b).mean()), 2)))
cuts = [int(i + 1) for i in np.where(d > 12)[0]]; card0 = SEG['card']['first_frame']
P['cuts'] = dict(label='measured', editor_cuts=jc, all_editor_cuts_hard=bool(all(x['diff_next'] < 0.5 * x['diff_prev'] for x in jc)), detected_cuts_mean_abs_diff_over_12=cuts, n_detected=len(cuts),
                 note='a blended frame would sit about midway between its neighbours; at each editor cut the frame after the cut is far from the frame before and close to the frame after')
P['still_frames'] = dict(label='measured', frames_with_mean_abs_diff_under_0_05_before_card=int((d[:card0] < 0.05).sum()), in_card_hold=int((d[card0:] < 0.05).sum()),
                         longest_still_run_before_card=int(max([0] + [len(r) for r in ''.join('s' if v < 0.05 else ' ' for v in d[:card0]).split()])))
# ---- B2: the same step, slack and taut
slack = json.load(open(os.path.join(CARD, 'cells', 'step', 'traces', 'take_H3.json'))); SL = slack['frames']; S2 = RUN['S2']; info = RUN['info']['step']
slog = json.load(open(os.path.join(CARD, 'cells', 'step', 'scene_log.json')))['per_frame']; s2log = [f for f in FL if f['seg'] == 'S2']
cmd_same = float(np.abs(np.array(slack['input_trace']['attempt_1'][:206]) - np.array(RUN['command'])).max())
def before_touch(fr): t = next(q['n'] for q in fr if q['state'] == 'touch'); return t, float(max(abs(q['line_y'] - fr[0]['line_y']) for q in fr[:t]))
def maxstep(fr, a, b): y = np.array([q['line_y'] for q in fr[a:b]]); return float(np.abs(np.diff(y)).max()), float(y.max() - fr[0]['line_y'])
ts, bs = before_touch(SL); tt, bt = before_touch(S2); ms, ds = maxstep(SL, 0, 262); mt, dt = maxstep(S2, 62, 190)
rel = next(q['n'] for q in SL if q['state'] == 'release'); settled = next(q['n'] for q in SL[rel:] if all(abs(r['line_y'] - SL[0]['line_y']) < 0.5 for r in SL[q['n']:q['n'] + 12]))
onl = [l['R_shoe_w_px'] for l, q in zip(slog, SL) if q['state'] in ('touch', 'bear', 'sink', 'release')]; ont = [l['R_shoe_w_px'] for l in s2log if l['state'] in ('touch', 'bear', 'hold')]
band_sha = hashlib.sha256(open(os.path.join(CARD, 'cells', 'step', 'band.py'), 'rb').read()).hexdigest()
P['B2'] = dict(label='measured', same_program='both steps run cells/step/band.py (sha256 %s) through build/oneband.OneBand; the slack take re-run on OneBand differs from cell step\'s saved take by %s' % (band_sha[:16], info['slack']['reproduced_on_oneband_max_abs_diff']),
    same_player='cells/step/play.play; commanded toe target (x, y, pitch) frames 0-205: max abs difference between the two takes %.6f' % cmd_same,
    same_camera_and_prints='both drawn by cells/step/build/render.draw with shot_of(n): 8x close, cx 161, cy 129; right-shoe rigid prints, cuff prints 130/131',
    slack=dict(tension=0.0, sink_world_px=info['slack']['max_sink'], line_disp_world_px=round(ds, 3), touch_frame=ts, line_motion_before_touch_px=round(bs, 4), max_single_frame_change_frac=round(ms / ds, 3),
               recoil_on_screen_s=round((settled - rel) / 24.0, 2), shoe_bbox_px_min_on_line=int(min(onl))),
    taut=dict(tension=1.0, sink_world_px=info['taut']['max_sink'], line_disp_world_px=round(dt, 3), touch_frame=tt, line_motion_before_touch_px=round(bt, 4), max_single_frame_change_world_px=round(mt, 3), shoe_bbox_px_min_on_line=int(min(ont)),
              shown='take frames 62-189 (reach, touch, bear to 85 percent of full weight); full weight and hold are in build/span_run.json (S2 frames 190-311), not on screen'),
    ratio_sink=info['ratio_sink'], ratio_line_disp=round(dt / ds, 3), tension_logged_per_frame='build/span_run.json M[*].tension, X[*].tension; build/frame_log.json',
    declared='the taut line rests 9 world px lower at the landing point than the slack line (stage.TOP against stage.SLACK_TOP), so the same command lowers the foot for 21 more frames before it touches; the foot path is the same command, the contact frame is the world\'s')
P['B2']['pass'] = bool(info['slack']['max_sink'] >= 12 and P['B2']['slack']['recoil_on_screen_s'] >= 1.5 and info['ratio_sink'] <= 1 / 3 and bs < 1e-6 and bt < 0.05 and ms / ds <= 0.15 and min(onl) >= 320 and min(ont) >= 320 and cmd_same < 1e-9)
# ---- B3: every frame in which both lines exist and whose curves the editor holds (lossless frames, measured while drawing)
rows = [f for f in FL if f.get('b3')]; worst = max(rows, key=lambda f: f['b3']['frac']); worst_w = max(rows, key=lambda f: f['b3']['frac_as_written'])
by = {}
for f in rows: by.setdefault(f['seg'], []).append(f['b3']['frac'])
P['B3'] = dict(label='measured', frames_measured=len(rows), frames_with_both_lines_not_measured='proposal cell frames 196-245 (the span being set on the green flat and settling: curves are in cells/proposal/build/morph.json, measured by that cell)',
    amended_mask='build/film.py neck_mask: polygon between the frame\'s own curves, minus the ink stroked perpendicular to each line (line weight + 0.4 world px + 3 screen px), minus both discs (0.6 world px). Filed in amendments.md.',
    worst_frac_amended=round(worst['b3']['frac'], 5), worst_frame_amended=worst['film_frame'], frames_over_0_005_amended=int(sum(f['b3']['frac'] > 0.005 for f in rows)), worst_by_segment={k: round(max(v), 5) for k, v in by.items()},
    worst_frac_mask_as_written=round(worst_w['b3']['frac_as_written'], 4), worst_frame_as_written=worst_w['film_frame'], frames_over_0_005_as_written=int(sum(f['b3']['frac_as_written'] > 0.005 for f in rows)),
    min_gap_world_px=round(min(f['b3']['gap'] for f in rows), 3), cutout_alpha_in_neck_px_max=round(float(max([f.get('neck_layer_alpha', 0) for f in FL] + [0])), 2),
    card_frame=next(f['b3'] for f in FL if f['seg'] == 'card'),
    not_fixed='18.6-19.6 s (proposal cell): the door notch and the left wall of the stretched house are inside what becomes the gap. The outline is still ONE closed curve there (a house being spent); the two edges count as lines from cell frame 215, when the end wall\'s ink has drawn back. The proposal cell was not re-rendered.')
P['B3']['pass_amended'] = bool(P['B3']['frames_over_0_005_amended'] == 0 and P['B3']['min_gap_world_px'] >= 3); P['B3']['pass_as_written'] = bool(P['B3']['frames_over_0_005_as_written'] == 0)
# ---- B4: distinct cut-out source frames on screen in the parts made here; hand pull
feet_ed = set([('R', f['fR']) for f in FL if 'fR' in f] + [('L', f['fL']) for f in FL if 'fL' in f] + [('R', f['src_R']) for f in FL if 'src_R' in f] + [('R', f['src_L']) for f in FL if 'src_L' in f])
hand_ed = set(f['hand_src'] for f in FL if 'hand_src' in f)
P['B4'] = dict(label='structurally verified', feet_distinct_cutouts_in_editor_segments=len(feet_ed), hand_distinct_cutouts_in_editor_segments=len(hand_ed), cells='bank: 180 distinct shoe cut-outs; proposal: 137 distinct hand cut-outs (cell ledgers)',
               ledger='ledger.json, validated by build/ledger.py (build/ledger_check.json)', arap_inverted_triangles=int(sum(f.get('arap_inverted', 0) for f in FL)), arap_protected_area_change_max=round(float(max([f.get('arap_prot_area', 0) for f in FL])), 4))
# ---- the haul, as one shot
M = RUN['M']; mi = RUN['info']['M']; m0 = SEG['M']['first_frame']; a, b = mi['pull_first'], mi['pull_last']
P['haul'] = dict(label='measured', shot_frames=[m0, m0 + len(M) - 1], cuts_inside=int(sum(m0 < c < m0 + len(M) for c in LOG['cuts'])), pull_frames=[m0 + a, m0 + b], pull_s=round((b - a + 1) / 24.0, 2),
                 nib_travel_world_px=round(M[b]['tip'][0] - M[a - 1]['tip'][0], 2), nib_travel_screen_px=round((M[b]['tip'][0] - M[a - 1]['tip'][0]) * st.S0 * LOG['shots']['T']['zoom'], 1),
                 waist_gap_before_after=[M[a - 1]['waist_gap'], M[-1]['waist_gap']], tension_before_after=[M[a - 1]['tension'], M[-1]['tension']], max_tension_step=round(max(abs(x['tension'] - y['tension']) for x, y in zip(M, M[1:])), 4),
                 rms_to_card_at_end_world_px=mi['rms_to_card_at_end'], A1='at tension 1 the band\'s lines are %.3f world px RMS from the card\'s curves, with no correction' % mi['rms_to_card_at_end'])
X = RUN['X']; xi = RUN['info']['X']; x0 = SEG['X']['first_frame']; yb = [(f['n'], f['yballL']) for f in X if f['yballL'] is not None]
e = {v['event']: v['n'] for v in xi['events'] if v['event'] in ('ease', 'dip', 'haul', 'up')}; ref = next(y for n, y in yb if n >= e['ease'])
down = [n for n, y in yb if n >= e['ease'] and y - ref > 1.0 and n <= e['up']]
P['dip'] = dict(label='measured', events_film_frames={k: x0 + v for k, v in e.items()}, line_under_standing_foot_more_than_1px_down_frames=[x0 + down[0], x0 + down[-1]], dip_s=round((down[-1] - down[0] + 1) / 24.0, 2),
                deepest_world_px=xi['deepest'], shots=[(x0 + f['n'], f['shot']) for i, f in enumerate(X) if i == 0 or f['shot'] != X[i - 1]['shot']],
                recovery_shot='T (two-shot: walker, both lines, hand) from the frame the hand starts to haul', control='build/span_run.json info.control_no_second_haul: with no second haul the walker stays down (stage at end: %s)' % RUN['info']['control_no_second_haul']['stage_at_end'])
# ---- B5 final card
fin = F[-1][:, :, ::-1].astype(np.int32); k = st.S0
def circ(mask):
    m = mask.astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=len)[:, 0, :].astype(float); return c
och = (np.abs(fin - np.array(st.OCHRE)).max(2) < 30); c = circ(och); c = c[c[:, 0] > st.cam((232, 0))[0]]; A = np.c_[2 * c, np.ones(len(c))]; sol = np.linalg.lstsq(A, (c ** 2).sum(1), rcond=None)[0]
oc = [sol[0] / k, (sol[1] - 480) / k + 181.0]; orad = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2) / k)
gr = (np.abs(fin - np.array(st.GREEN)).max(2) < 30); c = circ(gr); c = c[c[:, 0] < st.cam((150, 0))[0]]; A = np.c_[2 * c, np.ones(len(c))]; sol = np.linalg.lstsq(A, (c ** 2).sum(1), rcond=None)[0]
gc = [sol[0] / k, (sol[1] - 480) / k + 181.0]; grad = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2) / k)
ink = (fin.max(2) < 110); res = {}
for nm, pl in (('top', st.TOP), ('bot', st.BOT)):
    er = []
    for x, y in pl[6:-4]:
        sx, sy = st.cam((x, y)); sx = int(round(sx)); col = ink[int(sy) - 14:int(sy) + 15, sx]; ys = np.where(col)[0]
        if len(ys): er.append((ys.mean() + int(sy) - 14 - sy) / k)
    res[nm] = round(float(np.sqrt(np.mean(np.square(er)))), 3)
T = cv2.imread(os.path.join(SRC, 'card_type.png'))[:, :, ::-1].astype(np.int32)
cols = dict(paper=np.median(fin[20:60, 20:60].reshape(-1, 3), 0), green=np.median(fin[gr].reshape(-1, 3), 0), ochre=np.median(fin[och].reshape(-1, 3), 0), ink=np.median(fin[(fin.max(2) < 60) & (np.arange(960)[:, None] > 250) & (np.arange(960)[:, None] < 520)].reshape(-1, 3), 0))
tgt = dict(paper=st.PAPER, green=st.GREEN, ochre=st.OCHRE, ink=st.INK)
P['B5'] = dict(label='measured', hold_frames=SEG['card']['n_frames'], hold_s=SEG['card']['n_frames'] / 24.0, ochre_centre_err=round(float(np.hypot(oc[0] - st.OC[0], oc[1] - st.OC[1])), 3), ochre_radius_err=round(abs(orad - st.OR_), 3),
               green_centre_err=round(float(np.hypot(gc[0] - st.GC[0], gc[1] - st.GC[1])), 3), green_radius_err=round(abs(grad - st.GR), 3), line_rms_world_px=res,
               colour_err={n: int(np.abs(np.array(cols[n]) - np.array(tgt[n])).max()) for n in cols}, final_frame_mean_abs_diff_to_lossless_card=round(float(np.abs(fin - T).mean()), 3),
               end_mark=dict(LOG['card'], note='curves are stage.TOP/BOT unchanged; line weight raised from 2.0 to the plate\'s 2.8 world px; the green disc keeps its two small flares right of the chord outside the lines, as on the plate. Stage anchors were NOT re-derived (stage.py is frozen).'))
P['B5']['pass'] = bool(max(P['B5']['ochre_centre_err'], P['B5']['ochre_radius_err'], P['B5']['green_centre_err'], P['B5']['green_radius_err'], res['top'], res['bot']) <= 1.5 and max(P['B5']['colour_err'].values()) <= 12 and P['B5']['hold_s'] >= 2)
# ---- B6
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-show_entries', 'format=duration,size', '-of', 'json', os.path.join(CARD, 'film.mp4')], stdout=subprocess.PIPE).stdout)
ed = sorted(LOG['cuts']); P['B6'] = dict(label='measured', probe=pr, sound={k: v for k, v in LOG['sound'].items() if k != 'half_second_dbfs'}, detected_cuts=len(cuts),
    longest_run_without_detected_cut_s_before_card=round(max(np.diff([0] + [c for c in cuts if c <= card0] + [card0])) / 24.0, 2),
    editor_shot_scales=[('bank WIDE', 1.0), ('proposal close', 'cell'), ('proposal WIDE', 1.0), ('step close', 8.0), ('W1 WIDE', 1.0), ('M two-shot', LOG['shots']['T']['zoom']), ('S2 close', 8.0), ('X two-shot', LOG['shots']['T']['zoom']), ('X close', LOG['shots']['D']['zoom']),
                        ('X two-shot', LOG['shots']['T']['zoom']), ('X arrival', LOG['shots']['E']['zoom']), ('ending close', LOG['shots']['G']['zoom']), ('ending mid', LOG['shots']['H']['zoom']), ('card WIDE', 1.0)])
json.dump(P, open(os.path.join(HERE, 'proofs.json'), 'w'), indent=1)
# ---- B29 / B31 matte audit: re-cut spot-checked frames independently (grabCut seeded from an eroded/dilated band of the delivered matte) and compare
def frame_of(clip, i):
    cap = cv2.VideoCapture(CL + clip); cap.set(cv2.CAP_PROP_POS_FRAMES, i - 1); ok, fr = cap.read(); cap.release(); return fr
FEET = json.load(open(os.path.join(CARD, 'cells', 'bank', 'feet', 'feet.json'))); aud = dict(method='B29: cv2.grabCut (5 iterations) on the source frame, seeded sure-foreground = delivered matte eroded 3 px, sure-background = outside the matte dilated 7 px, the band between left to grabCut. B31: the delivered soft alpha is compared with the re-cut in that band. B30 SAM 2 is not installed and was not used. No ground-truth matte exists; these are agreement figures between two cuts, not error against truth.', feet=[], hand=[])
def recut(fr, a):
    ker = np.ones((3, 3), np.uint8); fg = cv2.erode((a > 128).astype(np.uint8), ker, iterations=3); bgz = cv2.dilate((a > 8).astype(np.uint8), ker, iterations=7) == 0
    m = np.full(a.shape, cv2.GC_PR_FGD, np.uint8); m[(a <= 128)] = cv2.GC_PR_BGD; m[fg > 0] = cv2.GC_FGD; m[bgz] = cv2.GC_BGD
    cv2.grabCut(fr, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); r = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD))
    band = (~bgz) & (fg == 0); d0 = (a > 128); iou = (r & d0).sum() / max(1, (r | d0).sum()); mae = np.abs(a[band].astype(float) / 255 - r[band]).mean() if band.any() else 0.0
    edge = (a > 40) & (a < 215); return float(iou), float(mae), int(band.sum()), edge
for f in (5, 40, 85, 110, 131, 160, 185):
    r = FEET['frames']['R'].get(str(f))
    if not r or not r['ok']: continue
    cut = cv2.imread(os.path.join(CARD, 'cells', 'bank', 'feet', 'R', '%04d.png' % f), -1); fr = frame_of('f97abd9f-8945-512b-adb5-dbf462ac3a40.mp4', f); x0, y0, x1, y1 = r['crop']
    a = np.zeros(fr.shape[:2], np.uint8); a[y0:y0 + cut.shape[0], x0:x0 + cut.shape[1]] = cut[:, :, 3]; sub = fr[y0:y0 + cut.shape[0], x0:x0 + cut.shape[1]]
    rgb_err = float(np.abs(sub.astype(int) - cut[:, :, :3])[cut[:, :, 3] > 200].mean()); iou, mae, nb, edge = recut(fr, a)
    floor = np.median(fr[(cv2.dilate((a > 8).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=9) > 0) & (a == 0)].reshape(-1, 3).mean(1)); el = fr[edge].mean(1) if edge.any() else np.array([0.0])
    aud['feet'].append(dict(shoe='R', source_frame=f, iou_delivered_vs_recut=round(iou, 4), band_mean_abs_alpha_diff=round(mae, 4), band_px=nb, rgb_mean_abs_diff_cutout_vs_decoded_source=round(rgb_err, 2),
                            soft_edge_px=int(edge.sum()), soft_edge_mean_luma=round(float(el.mean()), 1), surround_median_luma=round(float(floor), 1)))
for f in (20, 60, 110, 118, 150):
    cut = cv2.imread(os.path.join(CARD, 'cells', 'proposal', 'layers', 'hand', '%04d.png' % f), -1); fr = frame_of('c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b.mp4', f)
    if cut is None or fr is None or cut.shape[:2] != fr.shape[:2]: aud['hand'].append(dict(source_frame=f, note='size mismatch or missing: not audited', cut=None if cut is None else cut.shape, frame=None if fr is None else fr.shape)); continue
    a = cut[:, :, 3]; rgb_err = float(np.abs(fr.astype(int) - cut[:, :, :3])[a > 200].mean()); iou, mae, nb, edge = recut(fr, a)
    aud['hand'].append(dict(source_frame=f, iou_delivered_vs_recut=round(iou, 4), band_mean_abs_alpha_diff=round(mae, 4), band_px=nb, rgb_mean_abs_diff_cutout_vs_decoded_source=round(rgb_err, 2), soft_edge_px=int(edge.sum()),
                            matte_px_on_frame_top_row=int((a[0] > 128).sum()), matte_px_on_frame_right_col=int((a[:, -1] > 128).sum())))
aud['redone'] = 'none: the editor re-cut the spot frames for comparison only and did not replace any delivered cut-out; the straight source-frame edges of the hand (top row, right column) and of the trouser print are handled by cell haul\'s handmade torn edge and by framing, not by matting'
json.dump(aud, open(os.path.join(HERE, 'matte_audit.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in P.items() if k not in ('B6',)}, indent=0)[:6000])
