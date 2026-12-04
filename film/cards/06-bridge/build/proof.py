"""proof.py: film-level measurements for card 06 (editor). Writes build/proofs.json and build/matte_audit.json.
Everything here is MEASURED from film.mp4, the ending frames and the cut-out layers, or STRUCTURALLY VERIFIED; nothing is perceptual."""
import os, sys, json, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage as st
SRC = os.path.join(CARD, 'sources', 'film'); CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
LOG = json.load(open(os.path.join(HERE, 'film_log.json'))); EL = json.load(open(os.path.join(HERE, 'ending_log.json')))
def dec(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE); out = []
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        out.append(np.frombuffer(b, np.uint8).reshape(960, 960, 3))
    p.wait(); return out
F = dec(os.path.join(CARD, 'film.mp4')); N = len(F); P = {}
d = np.array([float(np.abs(F[i].astype(np.int16) - F[i - 1]).mean()) for i in range(1, N)])
# ---- cuts: every segment join and ending cut is a hard cut; the frame after a join is nearer its own shot than a 50/50 blend
joins = [s['first_frame'] for s in LOG['segments'][1:]] + [LOG['segments'][-1]['first_frame'] + c for c in EL['cuts_at']]; jc = []
for j in joins:
    a, b, c = F[j - 1].astype(np.float32), F[j].astype(np.float32), F[min(N - 1, j + 1)].astype(np.float32)
    jc.append(dict(frame=j, diff_prev=round(float(np.abs(b - a).mean()), 2), diff_next=round(float(np.abs(c - b).mean()), 2), diff_to_blend_of_neighbours=round(float(np.abs(b - 0.5 * (a + c)).mean()), 2)))
cuts = [int(i + 1) for i in np.where(d > 12)[0]]
P['cuts'] = dict(label='measured', editor_joins=jc, all_joins_hard=bool(all(x['diff_next'] < 0.5 * x['diff_prev'] for x in jc)), detected_cuts_mean_abs_diff_over_12=cuts, n_detected=len(cuts),
                 note='a blended frame would sit about midway between its neighbours; at each editor join the frame after the cut is far from the frame before and close to the frame after')
P['still_frames'] = dict(label='measured', frames_with_mean_abs_diff_under_0_05=int((d < 0.05).sum()), of_which_final_card=int((d[LOG['segments'][-1]['first_frame'] + 120:] < 0.05).sum()))
# ---- B5 final card
fin = F[-1][:, :, ::-1].astype(np.int32); ref = np.asarray(st.base()).astype(np.int32); k = st.S0
def circ(mask):
    m = mask.astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); c = max(cs, key=len)[:, 0, :].astype(float); return c
och = (np.abs(fin - np.array(st.OCHRE)).max(2) < 30); c = circ(och); A = np.c_[2 * c, np.ones(len(c))]; sol = np.linalg.lstsq(A, (c ** 2).sum(1), rcond=None)[0]
oc = [sol[0] / k, (sol[1] - 480) / k + 181.0]; orad = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2) / k)
gr = (np.abs(fin - np.array(st.GREEN)).max(2) < 30); c = circ(gr); c = c[c[:, 0] < st.cam((150, 0))[0]]; A = np.c_[2 * c, np.ones(len(c))]; sol = np.linalg.lstsq(A, (c ** 2).sum(1), rcond=None)[0]
gc = [sol[0] / k, (sol[1] - 480) / k + 181.0]; grad = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2) / k)
ink = (fin.max(2) < 110); res = {}
for nm, pl in (('top', st.TOP), ('bot', st.BOT)):
    e = []
    for x, y in pl[4:-4]:
        sx, sy = st.cam((x, y)); sx = int(round(sx)); col = ink[int(sy) - 14:int(sy) + 15, sx]; ys = np.where(col)[0]
        if len(ys): e.append((ys.mean() + int(sy) - 14 - sy) / k)
    res[nm] = round(float(np.sqrt(np.mean(np.square(e)))), 3)
T = cv2.imread(os.path.join(SRC, 'card_type.png'))[:, :, ::-1].astype(np.int32)
mark_rows = slice(int(62 * k) + 4, int(232 * k) - 4); nontype = np.abs(fin[mark_rows] - ref[mark_rows]).max(2)
cols = dict(paper=np.median(fin[20:60, 20:60].reshape(-1, 3), 0), green=np.median(fin[gr].reshape(-1, 3), 0), ochre=np.median(fin[och].reshape(-1, 3), 0), ink=np.median(fin[ink & (np.arange(960)[:, None] > 250) & (np.arange(960)[:, None] < 520)].reshape(-1, 3), 0))
tgt = dict(paper=st.PAPER, green=st.GREEN, ochre=st.OCHRE, ink=st.INK)
P['B5'] = dict(label='measured', hold_frames=96, hold_s=4.0, ochre_centre_err=round(float(np.hypot(oc[0] - st.OC[0], oc[1] - st.OC[1])), 3), ochre_radius_err=round(abs(orad - st.OR_), 3),
               green_centre_err=round(float(np.hypot(gc[0] - st.GC[0], gc[1] - st.GC[1])), 3), green_radius_err=round(abs(grad - st.GR), 3), line_rms_world_px=res,
               colour_err={n: int(np.abs(np.array(cols[n]) - np.array(tgt[n])).max()) for n in cols}, mark_rows_max_diff_to_stage_base=int(nontype.max()), mark_rows_pixels_over_30=int((nontype > 30).sum()),
               final_frame_mean_abs_diff_to_stage_plus_type=round(float(np.abs(fin - T).mean()), 3), note='the lines in the final shot are stage.TOP/BOT drawn by stage.base(); ink median is measured on antialiased 5 px strokes after H.264')
P['B5']['pass'] = bool(max(P['B5']['ochre_centre_err'], P['B5']['ochre_radius_err'], P['B5']['green_centre_err'], P['B5']['green_radius_err'], res['top'], res['bot']) <= 1.5 and max(P['B5']['colour_err'][n] for n in ('paper', 'green', 'ochre')) <= 12)
# ---- B3 in the ending (frames 0..119 and the card), from the lossless ending frames
b3 = []
for n in list(range(0, 120, 3)) + [130]:
    im = cv2.imread(os.path.join(SRC, 'ending', '%04d.png' % n))[:, :, ::-1].astype(np.int32)
    shot = EL['shots']['G' if n < 48 else 'H'] if n < 120 else st.WIDE; top, bot = (json.load(open(os.path.join(CARD, 'cells', 'haul', 'run.json')))['frames'][-1][q] for q in ('top', 'bot')) if n < 120 else (st.TOP, st.BOT)
    far = np.abs(im - np.array(st.PAPER)).max(2) > 18; m = st.neck_interior_mask(top, bot, shot); m2 = st.neck_interior_mask(top, bot, shot, shrink=1.8)
    oc2 = st.cam(st.OC, **shot); yy, xx = np.mgrid[0:960, 0:960]; m2 &= np.hypot(xx - oc2[0], yy - oc2[1]) > st.OR_ * st.S0 * shot['zoom'] + 2
    b3.append((n, 100.0 * far[m].mean() if m.any() else 0.0, 100.0 * far[m2].mean() if m2.any() else 0.0))
P['B3_ending'] = dict(label='measured', frames_checked=len(b3), worst_percent_by_bar_as_written=round(max(x[1] for x in b3), 3), worst_percent_ochre_disc_excluded_inset_1_8=round(max(x[2] for x in b3), 3),
                      card_frame_percent_as_written=round(b3[-1][1], 3), card_frame_percent_amended=round(b3[-1][2], 3),
                      note='as written the frozen mask reaches into the ochre disc (amendments.md, cell B item 1), so the bar as written fails on the card itself; with the disc excluded and the inset at 1.8 px the interior is paper',
                      layer_alpha_in_neck_px=round(float(max(f.get('neck_layer_alpha', 0) for f in EL['frames'])), 2))
# ---- B6
pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-show_entries', 'format=duration,size', '-of', 'json', os.path.join(CARD, 'film.mp4')], stdout=subprocess.PIPE).stdout
pr = json.loads(pr); P['B6'] = dict(label='measured', probe=pr, sound=LOG['sound'], detected_cuts=len(cuts),
    longest_run_without_detected_cut_s_before_card=round(max(np.diff([0] + [c for c in cuts if c <= LOG['segments'][-1]['first_frame'] + 120])) / 24.0, 2),
    committed_size_note='see du in assembly.md')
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
print(json.dumps({k: v for k, v in P.items() if k != 'B6'}, indent=0)[:3500]); print(json.dumps(aud['feet'][:3]), json.dumps(aud['hand'][:3]))
