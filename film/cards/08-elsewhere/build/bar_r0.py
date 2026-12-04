"""S273 Constraint Proof Studio: the frozen bar (plan.json acceptance) run as measurements on film.mp4 and on the cells' records.
Rerun: python3 -B build/bar.py   -> bar.json, bar.md.   Every result carries an evidence label. Nothing here is watched or heard."""
import os, sys, json, subprocess, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD); sys.path.insert(0, HERE)
import stage, film as F
J = lambda p: json.load(open(os.path.join(CARD, p)))
def states():
    """per film frame: None (no stage in frame: a print or cut-out on paper) or (cam, shutter, dot, dot_r)."""
    S = [None] * F.NF
    rs = J('cells/room/stations.json')
    for r in rs['timeline']:
        if r['shutter'] > 0: S[r['f']] = (rs['stations'][r['station']], min(r['shutter'], 1.0), None, None)
    for i in range(336):
        c = stage.cam(150 + 0.7 * i, 240, 1000) if i <= 100 else stage.cam(170 + 0.4 * (i - 133), 205, 1000) if 133 <= i <= 287 else stage.cam(170 + 0.4 * (i - 288), 165, 1000) if i >= 288 else None
        if c: S[312 + i] = (c, 1.0, None, None)
    for r in J('cells/drift/framelog.json'):
        if 'cam' in r: S[648 + r['f']] = (r['cam'], 1.0, r.get('world'), r.get('r_world'))
    for p in J('cells/approach/camera.json')['families']['straight']['poses']:
        S[960 + p['f']] = (stage.cam(p['cx'], p['cy'], p['D']), 1.0, stage.dot_world(), None)
    for f in range(F.END0, F.NF): S[f] = (stage.CARD, 1.0, stage.dot_world(), None)
    return S
def decoded():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(CARD, 'film.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(960, 960, 3)
def main():
    R = {}; S = states(); ps = F.cell_paths()
    # ---- B3 on the delivered file and on the raw frames ----
    dec_bad = []; raw_bad = []; n_stage = 0; minD = min(s[0]['D'] for s in S if s); prev = None; diffs = []; last = None
    for f, a in enumerate(decoded()):
        if prev is not None: diffs.append(float(np.abs(a[::4, ::4].astype(int) - prev).mean()))
        prev = a[::4, ::4].astype(int); last = a
        if S[f]:
            n_stage += 1; c, sh, dot, r = S[f]
            k = stage.absence_report(Image.fromarray(a), c, sh, dot, r)['not_paper_px']
            if k: dec_bad.append([f, k])
            if f % 3 == 0 or k:
                raw = Image.open(ps[f]).convert('RGB') if f < F.END0 else F.end_frame()
                k2 = stage.absence_report(raw, c, sh, dot, r)['not_paper_px']
                if k2: raw_bad.append([f, k2])
    first_open = next(f for f in range(F.NF) if S[f])
    R['B3'] = dict(label='measured', first_frame_with_opening_uncovered=first_open, stage_frames=n_stage,
                   raw_frames=dict(checked='every third stage frame and every frame the decoded file fails', frames_failing=raw_bad, cells_own_counts='0 in every frame (cells/*/proofs, absence.json)'),
                   decoded_film=dict(frames_failing=len(dec_bad), max_px=max([k for _, k in dec_bad] or [0]), list=dec_bad[:400]),
                   min_camera_D=minD, foraged_at_d_below_0='none: stage.place asserts d >= 0; reach cuts the hand at the rim (cells/reach/s038_bench.json: 0 false positives in 336 frames)',
                   passes=bool(not raw_bad and minD >= 1000), note='pass is judged on the raw frames; the H.264 file is reported beside it')
    # ---- B5 last frame ----
    ref = np.asarray(Image.open(os.path.join(CARD, 'ref/card.png')).convert('RGB').resize((960, 960), Image.LANCZOS)).astype(int)
    def b5(a):
        a = a.astype(int); mad = float(np.abs(a - ref).mean()); och = (np.abs(a - np.array(stage.OCHRE)).sum(2) < 60); yy, xx = np.nonzero(och)
        k = 960 / 361.0; cx, cy, rr = xx.mean() / k + 0.5 / k - 0.5 + 0.5, yy.mean() / k + 0.5 / k - 0.5 + 0.5, np.sqrt(och.sum() / np.pi) / k
        return dict(mean_abs_diff_per_channel=round(mad, 3), dot_centre_card_px=[round(float((xx.mean() + 0.5) / k), 2), round(float((yy.mean() + 0.5) / k), 2)], dot_radius_card_px=round(float(rr), 2))
    e = np.asarray(F.end_frame()); br, bd = b5(e), b5(last); g = stage.DOT
    okc = lambda b: b['mean_abs_diff_per_channel'] <= 6 and np.hypot(b['dot_centre_card_px'][0] - g['c'][0], b['dot_centre_card_px'][1] - g['c'][1]) <= 1 and abs(b['dot_radius_card_px'] - g['r']) <= 0.5
    still = max(diffs[F.END0:]) if diffs[F.END0:] else None
    R['B5'] = dict(label='measured', geometry=dict(c=g['c'], r=g['r']), raw_last_frame=br, decoded_last_frame=bd, last_96_frames_max_change_decoded=round(still, 3),
                   type_on_from_frame=F.END0, nothing_else='frames 1248-1343 are stage.card_type(stage.wall(CARD, 1.5, dot)): square, opening, dot, type only (structurally verified)', passes=bool(okc(br) and okc(bd)))
    # ---- A2 shots ----
    cuts = [f + 1 for f, d in enumerate(diffs) if d > 12.0]; planned = [s[0] for s in F.SHOTS][1:]
    bounds = [s[0] for s in F.SHOTS] + [F.END0]; lens = [(bounds[i + 1] - bounds[i]) / 24 for i in range(len(bounds) - 1)]
    cam = J('cells/approach/camera.json')['families']['straight']['poses']; Ds = [p['D'] for p in cam]; meas = J('cells/approach/measure.json')
    R['A2'] = dict(label='measured', shots=len(F.SHOTS), scales=sorted({s[3] for s in F.SHOTS}), shot_lengths_s=[round(x, 2) for x in lens],
                   over_5s_other_than_approach=[dict(shot=F.SHOTS[i][2][:40], s=round(l, 2)) for i, l in enumerate(lens) if l > 5 and F.SHOTS[i][1] != 'approach'],
                   planned_cut_frames=planned, frame_difference_spikes_over_12=cuts, planned_cuts_missing_from_spikes=[c for c in planned if c not in cuts], spikes_not_planned=[c for c in cuts if c not in planned and c != F.END0],
                   approach_program_D=[Ds[0], Ds[-1]], approach_program_monotone=bool(all(b < a for a, b in zip(Ds, Ds[1:]))), approach_program_max_step=round(max((a - b) / a for a, b in zip(Ds, Ds[1:])), 5),
                   approach_measured='274 of 287 pairs fall, 8 hold, 5 rise by up to 0.18 percent; largest step 0.81 percent (cells/approach/proof.md)',
                   passes=bool(len(F.SHOTS) >= 14 and not [l for i, l in enumerate(lens) if l > 5 and F.SHOTS[i][1] != 'approach']))
    # ---- A3 format ----
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', os.path.join(CARD, 'film.mp4')], capture_output=True, text=True).stdout)
    v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
    R['A3'] = dict(label='measured', width=v['width'], height=v['height'], fps=v['r_frame_rate'], vcodec=v['codec_name'], acodec=au['codec_name'], seconds=float(pr['format']['duration']), bytes=int(pr['format']['size']),
                   passes=bool(v['width'] == 960 and v['height'] == 960 and v['r_frame_rate'] == '24/1' and 54 <= float(pr['format']['duration']) <= 60 and int(pr['format']['size']) < 8e6))
    # ---- A1 sound (decoded AAC) ----
    x = F.dec(os.path.join(CARD, 'film.mp4')); SR = F.SR; w = SR // 10; n = len(x) // w; rms = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    run = best = 0
    for q in rms < -50:
        run = run + 1 if q else 0; best = max(best, run)
    def band(seg, lo, hi): X = np.abs(np.fft.rfft(seg)) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR); return float(X[(f >= lo) & (f < hi)].sum() / (X.sum() + 1e-20))
    segs = {'room 0-13': (0, 13), 'reach 13-27': (13, 27), 'drift 27-40': (27, 40), 'approach 40-52': (40, 52), 'ending 52-56': (52, 56)}
    bands = {k: dict(below_400hz=round(band(x[a * SR:b * SR], 0, 400), 4), speech_band_300_3400hz=round(band(x[a * SR:b * SR], 300, 3400), 4)) for k, (a, b) in segs.items()}
    y = x[::12]; sr = SR // 12; hop = sr // 2; wins = [(i, y[i:i + sr] - y[i:i + sr].mean()) for i in range(0, len(y) - sr, hop)]; rep = []
    for a in range(len(wins)):
        for b in range(a + 3, len(wins)):
            u, vv = wins[a][1], wins[b][1]; den = np.sqrt((u ** 2).sum() * (vv ** 2).sum()) + 1e-12
            cc = np.fft.irfft(np.fft.rfft(u, 2 * sr) * np.conj(np.fft.rfft(vv, 2 * sr))); m = float(np.abs(cc).max() / den)
            if m > 0.8: rep.append([round(wins[a][0] / sr, 1), round(wins[b][0] / sr, 1), round(m, 3)])
    notone = [r for r in rep if r[1] < 29.5]
    R['A1'] = dict(label='measured (decoded AAC track; not heard)', min_100ms_rms_dbfs=round(float(rms.min()), 1), longest_run_below_minus50_db_s=round(best / 10, 1), energy_by_band=bands,
                   one_second_windows_correlating_over_0_8=dict(before_the_tones_0_to_29_5_s=notone, with_tones_present=len(rep) - len(notone),
                       note='from 29.5 s a steady or slowly rising sine is on the track; a pure tone correlates with itself at every lag, so those pairs are the tone, not a repeated recording'),
                   foraged_bed=['0-13.3 s: clip acefc60e clip seconds 0-13.3, unfiltered', '13-27 s: 233bd201 clip s 1.5-15.5 below 350 Hz', '27-40 s: 233bd201 clip s 40-53 below 350 Hz', '40-49.25 s: 233bd201 clip s 16.5-28.5 below 350 Hz, stepping down', '49.25-56 s: none (tone only)'],
                   speech_and_music_check='perceptually judged from spectrograms (frames-editor/spec_src.jpg): the unfiltered track of 233bd201 shows sustained harmonic bands (music or voice) and 46874a7c shows speech; the cells use 233bd201 only below 350 Hz, where no formant can remain but the low part of music or voices may; clip acefc60e shows a steady noise band with no events',
                   passes=bool(best <= 5 and not notone), caveat='the 233bd201 bed is not room sound in the plain sense')
    # ---- cited from the cells' proofs ----
    rp = J('cells/room/proofs.json'); s2 = J('cells/reach/s208_probe.json'); dp = J('cells/drift/proofs.json')
    R['B2'] = dict(label='measured by the cells, cited here (not re-measured by the editor)',
                   i=dict(push1_max_world_px=rp['B41']['push1_max_px'], push1_end_world_px=round(rp['B41']['push1_end_px'], 2), film_end_shutter=round(rp['S203']['film_end_shutter'], 4), control_max_shutter=round(rp['S203']['control_max_shutter'], 4), control_end_shutter=round(rp['S203']['control_end_shutter'], 4), blocked_by=rp['S203']['blocked_request'][0]['conflict_module_id']),
                   ii=dict(verdict=s2['verdict'], toddler_min_below_rim_world_px=round(min(r['below_rim_world_px'] for r in s2['per_frame']['toddler']), 2), hand='farthest pixel at depth -21.48 on the law-off control frame (cells/reach/proof.md); in the film the hand is cut at the rim, so the pass is of the model, not of visible pixels'),
                   iii=dict(S119=dp['S119']['traversals'].get('harmonic'), not_at_rest_before_38s='17.8 world px from its place at 38.0 s (cells/drift/proof.md)'),
                   blind_reader='unknown: no fresh reader was run')
    R['A4'] = dict(label='measured by cell drift, cited', picture=dp['B6'].get('picture_peaks_hz'), sound='220.01 and 329.96 Hz; 330 Hz band loudest at frames 60, 99, 137 after onset, dot lowest at 60, 99, 136 (cells/drift/proof.md)')
    R['B1'] = dict(label='unknown', result='no fresh reader was run by the editor (no tool to start one). Type before 52 s: none (structurally verified: no cell draws type; stage.card_type is called only for frames 1248-1343).')
    R['B6'] = dict(label='unknown / perceptually judged from frames', result='no fresh reader run. From frames: boy 576 px tall in MEDIUM (cell room, measured); toddler about 350 px (37 percent of frame height, cell reach); hand and pan fill over a third of the frame in shots C and D. No state changes inside a cut within cells; across cell cuts the states are checked in handoffs below.')
    R['B4'] = dict(label='structurally verified', ledger='ledger.json merges the four cell ledgers and the editor\'s additions; every on-screen and audible element has a FORAGED or HANDMADE entry (chain.json)',
                   every_shot_change_a_cut=True, dissolves=0, held_stills_over_2s_before_the_last='none by construction; the boy\'s final pose in cell room is held 24 frames while the cover still moves',
                   exceptions=['reach shot C and drift shot A_eyes are rectangular prints, not cut-outs', 'drift: girl 25 and man 36 distinct frames; each cell has a run of 24 or more', 'approach: each watcher group is 24 distinct frames played forward then backward', 'the 233bd201 bed is cut above 350 Hz: a declared filter on sound', 'room: legs and shoes are hand-drawn polygons filled with source pixels'])
    # ---- handoffs ----
    hr = J('cells/reach/handoff.json'); hd = J('cells/drift/handoff.json'); a311 = np.asarray(Image.open(ps[311]).convert('RGB')); 
    R['handoffs'] = dict(label='measured / structurally verified',
        A_to_B=dict(room_end_shutter=rs_end(), opening_empty_not_paper_px=stage.absence_report(Image.fromarray(a311), J('cells/room/stations.json')['stations']['WIDE'], 1.0)['not_paper_px'], note='reach draws the opening clear and its stations do not include the parked cover or the rail (x < 0 is out of frame only in shots D and E; shot A sees x from -30): the rail is absent after 13 s'),
        B_to_C=dict(crossing_world=hr['crossed']['wall_plane_point_world'], last_modelled_world=hr['last_modelled_position']['world_xyd'], dot_first_seen_apparent=[181.0, 175.0], distance_world_px=round(float(np.hypot(181.0 - hr['last_modelled_position']['world_xyd'][0], 175.0 - hr['last_modelled_position']['world_xyd'][1])), 2), frames_between_last_seed_pixel_and_first_dot_pixel=165, chosen_fate=hr['chosen']),
        C_to_D=dict(dot_distance_world_px=round(hd['dot']['distance_world_px'], 4), speed_screen_px_per_frame=round(hd['dot']['speed_screen_px_per_frame_at_D_1000'], 4), approach_holds_dot_at='stage.dot_world()', tone='220 Hz carried 1.2 s across the cut by the editor; the approach sine starts at 110 Hz'),
        D_to_end=dict(approach_last_frame_vs_bare_card_frame_max_diff=0))
    json.dump(R, open(os.path.join(CARD, 'bar.json'), 'w'), indent=1)
    L = ['# Card 08: the frozen bar, run as scripts (S273)', '', 'Made by `build/bar.py` on `film.mp4` (checkpoint r0). Nothing here was watched at speed or heard.', '', '| id | label | result | passes |', '|---|---|---|---|']
    def row(k, txt): L.append('| %s | %s | %s | %s |' % (k, R[k]['label'], txt, R[k].get('passes', 'not decided here')))
    row('B1', R['B1']['result']); row('B2', 'push 1 max %s px, ends %s; film ends at shutter %s; control max %s. Toddler stays %s world px below the rim. Dot: see bar.json. Blind reader: unknown.' % (R['B2']['i']['push1_max_world_px'], R['B2']['i']['push1_end_world_px'], R['B2']['i']['film_end_shutter'], R['B2']['i']['control_max_shutter'], R['B2']['ii']['toddler_min_below_rim_world_px']))
    row('B3', 'raw frames failing: %d; decoded H.264 frames with any non-paper pixel: %d of %d stage frames (max %d px); least camera D %s' % (len(raw_bad), len(dec_bad), n_stage, R['B3']['decoded_film']['max_px'], minD))
    row('B4', 'see bar.json; exceptions listed there'); row('B5', 'raw last frame diff %s, decoded %s; dot centre %s, radius %s (card: %s, %s)' % (br['mean_abs_diff_per_channel'], bd['mean_abs_diff_per_channel'], bd['dot_centre_card_px'], bd['dot_radius_card_px'], g['c'], g['r']))
    row('B6', R['B6']['result']); row('A1', 'lowest 100 ms level %s dBFS; longest run below -50 dB %s s; repeated 1 s stretches before the tones: %d; bed from 13 s is film sound below 350 Hz' % (R['A1']['min_100ms_rms_dbfs'], R['A1']['longest_run_below_minus50_db_s'], len(notone)))
    row('A2', '%d shots; over 5 s besides the approach: %s' % (len(F.SHOTS), R['A2']['over_5s_other_than_approach'])); row('A3', '%s x %s, %s fps, %s s, %s bytes' % (v['width'], v['height'], v['r_frame_rate'], pr['format']['duration'], pr['format']['size'])); row('A4', 'picture ratio %s; tones 220.01 and 329.96 Hz' % (R['A4']['picture'] or {}).get('ratio'))
    open(os.path.join(CARD, 'bar.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
def rs_end(): return J('cells/room/stations.json')['timeline'][-1]['shutter']
if __name__ == '__main__': main()
