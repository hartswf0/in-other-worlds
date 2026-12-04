#!/usr/bin/env python3
"""Card 03: audits on the final film. Writes proof/audit_results.json.
B3 reserved zones on decoded frames of film.mp4 (and on the pre-encode frames), geometry from the cells' event logs through build/edl.json.
B6 format, distinct frames, silence. B2 twin first frames and press length in the cut. B5 end-card figure fitted from decoded pixels.
All figures here are measured."""
import os, sys, json, subprocess, math, wave
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = lambda *p: os.path.join(CARD, *p)
GEO = json.load(open(C('ref', 'geometry.json'))); PAPER = np.array(GEO['colours']['paper'], np.int16)
BLACKC = np.array(GEO['colours']['black'], np.int16); OCHREC = np.array(GEO['colours']['ochre'], np.int16)
edl = json.load(open(C('build', 'edl.json'))); SEG = {s['id']: s for s in edl['segments']}; N = edl['frames']
DEC = C('sources', 'film', 'dec-final'); PRE = C('frames-film')
if '--nodecode' not in sys.argv:
    subprocess.run('rm -rf "%s"; mkdir -p "%s"' % (DEC, DEC), shell=True, check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', C('film.mp4'), '-start_number', '0', os.path.join(DEC, '%05d.png')], check=True)
yy, xx = np.mgrid[0:960, 0:960].astype(np.float32)
RR = GEO['stage_px']['radii']; RB, RH, RO, RM = RR
res = {}

# ---------------- geometry per film frame, from the event logs via build/geom.py and the EDL's frame map
sys.path.insert(0, C('build')); import geom as GM
FMAP = edl['frame_map']; geom = {}
for f, (cell, idx) in enumerate(FMAP):
    z = GM.zones(cell, idx)
    if z is not None: geom[f] = z
fm = GM.FM; runs = GM.RUNS
def film_frame(cell, idx): return [f for f, (c, i) in enumerate(FMAP) if c == cell and i == idx][-1]

def audit(im, g, edge, tol=6):
    f = im[..., ::-1].astype(np.int16); dev = np.abs(f - PAPER).max(2)
    d = lambda c: np.hypot(xx - c[0], yy - c[1])
    mid = d(g[3][0]) < g[3][1] - edge
    out = dict(middle_px=int(mid.sum()), middle_bad=int((dev[mid] > tol).sum()), middle_maxdev=int(dev[mid].max()) if mid.any() else 0)
    if g[4]:
        cres = (d(g[1][0]) < g[1][1] - edge) & (d(g[2][0]) > g[2][1] + edge)
        out.update(crescent_px=int(cres.sum()), crescent_bad=int((dev[cres] > tol).sum()), crescent_maxdev=int(dev[cres].max()) if cres.any() else 0)
    return out
def run_audit(folder):
    per = {}
    for f in sorted(geom):
        im = cv2.imread(os.path.join(folder, '%05d.png' % f)); g = geom[f]
        row = per.setdefault(g[0], dict(frames=0, **{'edge%d' % e: dict(middle_bad=0, crescent_bad=0, frames_bad=0, maxdev=0) for e in (2, 4, 6)}, zone_px_min=10 ** 9))
        row['frames'] += 1
        for e in (2, 4, 6):
            a = audit(im, g, e); r = row['edge%d' % e]; r['middle_bad'] += a['middle_bad']; r['crescent_bad'] += a.get('crescent_bad', 0)
            r['frames_bad'] += int(a['middle_bad'] + a.get('crescent_bad', 0) > 0); r['maxdev'] = max(r['maxdev'], a['middle_maxdev'], a.get('crescent_maxdev', 0))
            if e == 2: row['zone_px_min'] = min(row['zone_px_min'], a['middle_px'] + a.get('crescent_px', 0))
    return per
dec = run_audit(DEC); pre = run_audit(PRE)
tot = lambda per, e: sum(v['edge%d' % e]['middle_bad'] + v['edge%d' % e]['crescent_bad'] for v in per.values())
res['B3'] = dict(rule='paper within 6 levels per channel; zones shrunk by the edge tolerance; crescent audited where the ochre disc is falling, rocking or resting in the hollow (always in put, turn, end card)',
                 frames_audited=len(geom), per_shot_decoded_mp4=dec, per_shot_pre_encode=pre,
                 total_bad_decoded={'edge2': tot(dec, 2), 'edge4': tot(dec, 4), 'edge6': tot(dec, 6)}, total_bad_pre_encode={'edge2': tot(pre, 2), 'edge4': tot(pre, 4), 'edge6': tot(pre, 6)},
                 pass_as_written_edge2_on_mp4=bool(tot(dec, 2) == 0), pass_pre_encode_edge2=bool(tot(pre, 2) == 0),
                 control='the same audit run on a frame where the hand is known to cross the hollow region outside the audit rule is not available; negative control instead: audit of film frame P2+20 with the zones displaced 60 px must fail', )
f0 = SEG['P2']['film_frames'][0] + 120; g = geom[f0]; gbad = (g[0], ((g[1][0][0] + 60, g[1][0][1]), g[1][1]), g[2], ((g[3][0][0] + 60, g[3][0][1]), g[3][1]), True)
res['B3']['negative_control_displaced_zones_bad_px'] = audit(cv2.imread(os.path.join(DEC, '%05d.png' % f0)), gbad, 2)
# house: the sixth press ends on paper, in the set inside her room (H4) -- screen matte from build/film.py, eroded 5 px; look-in: the frame after the cap is the end card (audited above)
import film as F
m = cv2.erode((F.screen_matte() > 0.999).astype(np.uint8), np.ones((11, 11), np.uint8)).astype(bool)
hf = [f for f, (c, i) in enumerate(FMAP) if c == 'house_room' and i >= 192]; rows = []
for f in hf:
    dev = np.abs(cv2.imread(os.path.join(DEC, '%05d.png' % f))[..., ::-1].astype(np.int16) - PAPER).max(2); rows.append(int((dev[m] > 6).sum()))
fb = hf[0] - 1; devb = np.abs(cv2.imread(os.path.join(DEC, '%05d.png' % fb))[..., ::-1].astype(np.int16) - PAPER).max(2)
res['B3']['house_screen'] = dict(inset_px=int(m.sum()), frames_after_sixth_press=len(hf), non_paper_px=int(sum(rows)), max_per_frame=int(max(rows)), pass_=bool(sum(rows) == 0),
                                 control_frame_before_sixth_press_non_paper_px=int((devb[m] > 6).sum()))

# ---------------- B6 format and life
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', C('film.mp4')], capture_output=True, text=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
size = os.path.getsize(C('film.mp4')); dur = float(pr['format']['duration'])
hs = edl['frame_sha256']; W3 = 72; mins = min((len(set(hs[i:i + W3])), i) for i in range(0, N - W3 + 1))
low = [i for i in range(0, N - W3 + 1) if len(set(hs[i:i + W3])) < 24]
prevd = None; chg = [1]
for f in range(N):
    d = cv2.imread(os.path.join(DEC, '%05d.png' % f)).astype(np.int16)
    if prevd is not None: chg.append(int((np.abs(d - prevd).max(2) > 12).sum() > 40))
    prevd = d
chg = np.array(chg); dd = [int(chg[i + 1:i + W3].sum()) + 1 for i in range(0, N - W3 + 1)]; lowd = [i for i, v in enumerate(dd) if v < 24]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', C('film.mp4'), '-vn', '-ac', '1', '-ar', '48000', C('sources', 'film', 'dec.wav')], check=True)
w = wave.open(C('sources', 'film', 'dec.wav')); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
win = 2400; r = np.array([20 * math.log10(math.sqrt(float((x[i:i + win] ** 2).mean())) + 1e-9) for i in range(0, len(x) - win, win)])
runs_ = ''.join('1' if q < -60 else '0' for q in r).split('0'); zero = max(len(q) for q in runs_) * 0.05
cuts = [q['film_frames'][0] for q in edl['segments'][1:]]
res['B6'] = dict(width=v['width'], height=v['height'], fps=v['r_frame_rate'], vcodec=v['codec_name'], acodec=a['codec_name'], frames=int(v['nb_frames']), duration_s=dur, bytes=size,
                 format_pass=bool(v['width'] == 960 and v['height'] == 960 and v['r_frame_rate'] == '24/1' and v['codec_name'] == 'h264' and a['codec_name'] == 'aac' and 40 <= dur <= 75 and size < 8e6),
                 distinct_frames_min_in_any_3s_window=mins[0], at_film_frame=mins[1], windows_under_24=len(low), first_window_under_24_starts_s=(low[0] / 24 if low else None),
                 distinct_pass=bool(not low and not lowd), decoded_distinct_min_in_any_3s_window=min(dd), decoded_windows_under_24=len(lowd), longest_static_run_decoded_frames=int(max(len(q) for q in ''.join('1' if v == 0 else '0' for v in chg).split('0'))), distinct_note='two counts: pre-encode frame hashes, and decoded frames (a frame is new if more than 40 px change by more than 12 levels against the previous frame)',
                 audio_min_50ms_rms_db=float(r.min()), longest_run_below_minus60db_s=zero, silence_pass=bool(zero <= 0.25),
                 transitions='hard cuts only: build/film.py contains no blend between frames; editor cuts at film frames %s plus the cells\' internal cuts' % cuts)
# ---------------- B2 twin
A0 = [q for q in fm if q['run'] == 'A'][0]['frame']; B0 = [q for q in fm if q['run'] == 'B'][0]['frame']; FA0 = film_frame('refuse', A0); FB0 = film_frame('refuse', B0)
rdp = lambda d, f: cv2.imread(os.path.join(d, '%05d.png' % f)).astype(np.float32)
bt = runs['B']; shown = [q for q in fm if q['run'] == 'B']; modes = [bt['ticks'][q['tick']]['mode'] for q in shown]
ev = [(e['tick'], e['event'], e['object']) for e in bt['events'] if '.hollow' not in e['object']]
shots_at = {q['tick']: q['shot'] for q in shown}
aL = runs['A']['ticks'][[q for q in fm if q['run'] == 'A'][-1]['tick']]['objects']; bL = bt['ticks'][shown[-1]['tick']]['objects']
res['B2'] = dict(first_frame_mad_pre_encode=float(np.abs(rdp(PRE, FA0) - rdp(PRE, FB0)).mean()), first_frame_mad_decoded=float(np.abs(rdp(DEC, FA0) - rdp(DEC, FB0)).mean()),
                 runA_last_shown=dict(ochre=aL['ochre'], rest_error_px=abs(math.hypot(aL['ochre'][0] - aL['black.hollow'][0], aL['ochre'][1] - aL['black.hollow'][1]) - (RH - RO))),
                 runB_last_shown=dict(black=bL['black'], ochre=bL['ochre'], black_to_ochre_px=math.hypot(bL['black'][0] - bL['ochre'][0], bL['black'][1] - bL['ochre'][1])),
                 runB_frames_shown=len(shown), runB_frames_in_mode_bearing=modes.count('bearing'), runB_modes=sorted(set(modes)), runB_events=ev[:30],
                 shot_of_each_event={str(t): shots_at.get(t) for t, _, _ in ev}, falsifiers=dict(F1=bool(np.abs(rdp(PRE, FA0) - rdp(PRE, FB0)).mean() > 0), F3=bool(modes.count('bearing') < 12)))
# ---------------- B5 end card from decoded pixels
im = cv2.imread(os.path.join(DEC, '%05d.png' % (N - 1)))[..., ::-1].astype(np.int16)
def kasa(P):
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; c = np.linalg.lstsq(A, (P.astype(float) ** 2).sum(1), rcond=None)[0]; return float(c[0]), float(c[1]), float(math.sqrt(c[2] + c[0] ** 2 + c[1] ** 2))
blk = (np.abs(im - BLACKC).max(2) < 40).astype(np.uint8); blk[:150] = 0; blk[650:] = 0; lum_ = im.astype(np.float32).mean(2); och = ((lum_ > 65) & (lum_ < 170)).astype(np.uint8); och[:150] = 0; och[650:] = 0   # by lightness: the encode gives a 2-4 px rim beside paper paper chroma, so a colour mask reads the ochre 3 px small
fit = {}
for name, mk in (('black', blk), ('ochre', och)):
    cs = cv2.findContours(mk, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0]; c = max(cs, key=len)[:, 0, :]
    hull = cv2.convexHull(c)[:, 0, :]; up = lambda P: P[P[:, 1] < P[:, 1].min() + 0.6 * (P[:, 1].max() - P[:, 1].min())]; fit[name] = kasa(up(hull))
    filled = np.zeros_like(mk); cv2.drawContours(filled, [hull], -1, 1, -1); inner = (filled > 0) & (mk == 0)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inner.astype(np.uint8)); b = 1 + int(np.argmax(st[1:, 4])); ic = max(cv2.findContours((lab == b).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0, :]
    fit['hollow' if name == 'black' else 'middle'] = kasa(up(cv2.convexHull(ic)[:, 0, :]))
exp = dict(black=RB, hollow=RH, ochre=RO, middle=RM)
core = lambda mk: cv2.erode(mk, np.ones((13, 13), np.uint8)).astype(bool)
res['B5'] = dict(frame=N - 1, fitted={k: [round(q, 2) for q in v] for k, v in fit.items()}, radius_error_px={k: round(fit[k][2] - exp[k], 2) for k in exp},
                 bottom_y={k: round(fit[k][1] + fit[k][2], 2) for k in exp}, tangent_y=GEO['stage_px']['tangent_point'][1],
                 black_mean_rgb=[float(q) for q in im[core(blk)].mean(0)], ochre_mean_rgb=[float(q) for q in im[core(och)].mean(0)],
                 black_dev=float(np.abs(im[core(blk)].mean(0) - BLACKC).max()), ochre_dev=float(np.abs(im[core(och)].mean(0) - OCHREC).max()),
                 note='radii fitted on a 4:2:0 decoded frame; circles fitted (Kasa) on the upper 60 percent of each hull only, because all four are tangent at the bottom and the rings vanish there; "stronger than a held still of the card" is for an independent critic: unknown')
res['B5']['measured_pass'] = bool(all(abs(q) <= 2 for q in res['B5']['radius_error_px'].values()) and res['B5']['black_dev'] <= 8 and res['B5']['ochre_dev'] <= 8)
# type before the end card: structural (no type layer exists before E2 in build/film.py)
res['type'] = dict(first_type_frame=SEG['E']['first_type_frame'], t=SEG['E']['first_type_frame'] / 24.0, pieces=len(edl['end_card']['type']['pieces']), source='ink coverage of ref/card.png rows %s, enlarged x%.4f' % (GEO['type_rows_card_px'], GEO['stage_px']['scale']))
os.makedirs(C('proof'), exist_ok=True); json.dump(res, open(C('proof', 'audit_results.json'), 'w'), indent=1)
print(json.dumps({'B3_tot_dec': res['B3']['total_bad_decoded'], 'B3_tot_pre': res['B3']['total_bad_pre_encode'], 'house': res['B3']['house_screen'], 'neg': res['B3']['negative_control_displaced_zones_bad_px'], 'B6': res['B6'], 'B2': {k: v for k, v in res['B2'].items() if k not in ('runB_events',)}, 'B5': res['B5']}, indent=1))
for k, v in dec.items(): print(k, v['frames'], {e: (v[e]['middle_bad'], v[e]['crescent_bad'], v[e]['frames_bad'], v[e]['maxdev']) for e in ('edge2', 'edge4', 'edge6')}, 'PRE', {e: (pre[k][e]['middle_bad'], pre[k][e]['crescent_bad']) for e in ('edge2',)})
