"""S273 Constraint Proof Studio: the frozen bar (plan.json acceptance) run as measurements on film.mp4 (repair r1), on the editor's
raw frames (sources/film/frames) and per-frame states (editor/states.json), and on the cells' records. Rerun: python3 -B build/bar.py
Every result carries an evidence label. Nothing here is watched or heard."""
import os, sys, json, subprocess, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, CARD)
import stage
J = lambda p: json.load(open(os.path.join(CARD, p))); SR = 48000
def decoded():
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', os.path.join(CARD, 'film.mp4'), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(960 * 960 * 3)
        if len(b) < 960 * 960 * 3: break
        yield np.frombuffer(b, np.uint8).reshape(960, 960, 3)
def main():
    R = {}; S = J('editor/states.json'); C = J('cuts.json'); NF = C['frames']; END0 = C['segments']['ending'][0]; shots = C['shots']
    raw_bad = []; dec_bad = []; n_stage = 0; prev = None; diffs = []; last = None; type_first = None
    for f, a in enumerate(decoded()):
        if prev is not None: diffs.append(float(np.abs(a[::4, ::4].astype(int) - prev).mean()))
        prev = a[::4, ::4].astype(int); last = a
        if type_first is None and f > 600:
            k = 960 / 361.0; band = np.concatenate([a[int(14 * k):int(40 * k)], a[int(236 * k):int(330 * k)]])
            if (band.astype(int).sum(2) < 200).sum() > 500 and S[f] and S[f]['cam'] == stage.CARD: type_first = f
        s = S[f]
        if s:
            n_stage += 1; dot = s['dot']; r = s['dot_r']
            k = stage.absence_report(Image.fromarray(a), s['cam'], s['shutter'], dot, r)['not_paper_px']
            if k: dec_bad.append([f, k])
            raw = Image.open(os.path.join(CARD, 'sources/film/frames/%04d.png' % f)).convert('RGB')
            k2 = stage.absence_report(raw, s['cam'], s['shutter'], dot, r)['not_paper_px']
            if k2: raw_bad.append([f, k2])
    minD = min(s['cam']['D'] for s in S if s); first_open = next(f for f in range(NF) if S[f])
    R['B3'] = dict(label='measured', first_frame_with_opening_uncovered=first_open, stage_frames=n_stage, raw_frames=dict(checked='every stage frame', frames_failing=raw_bad),
                   decoded_film=dict(frames_failing=len(dec_bad), max_px=max([k for _, k in dec_bad] or [0]), list=dec_bad[:200], note='H.264 bleed beside the dot or the rim; the raw frames are the measure'),
                   min_camera_D=minD, foraged_at_d_below_0='none drawn: the arm is not drawn wherever it lies over the uncovered opening (build/film.py draw(), opening mask dilated 1 px); stage.place asserts d >= 0 in the cells',
                   stage_ringing='the frozen stage leaves 1-2 px of ringing where the rim meets the frame edge at three editor stations; those pixels are reset to paper (build/film.py clean_wall), as the cells do beside the dot',
                   dot_radius_world=sorted({round(s['dot_r'], 3) for s in S if s and s['dot_r']}), passes=bool(not raw_bad and minD >= 1000))
    ref = np.asarray(Image.open(os.path.join(CARD, 'ref/card.png')).convert('RGB').resize((960, 960), Image.LANCZOS)).astype(int)
    def b5(a):
        a = a.astype(int); och = (np.abs(a - np.array(stage.OCHRE)).sum(2) < 60); yy, xx = np.nonzero(och); k = 960 / 361.0
        return dict(mean_abs_diff_per_channel=round(float(np.abs(a - ref).mean()), 3), dot_centre_card_px=[round(float((xx.mean() + 0.5) / k), 2), round(float((yy.mean() + 0.5) / k), 2)], dot_radius_card_px=round(float(np.sqrt(och.sum() / np.pi) / k), 2))
    br = b5(np.asarray(Image.open(os.path.join(CARD, 'sources/film/frames/%04d.png' % (NF - 1))).convert('RGB'))); bd = b5(last); g = stage.DOT
    okc = lambda b: b['mean_abs_diff_per_channel'] <= 6 and np.hypot(b['dot_centre_card_px'][0] - g['c'][0], b['dot_centre_card_px'][1] - g['c'][1]) <= 1 and abs(b['dot_radius_card_px'] - g['r']) <= 0.5
    R['B5'] = dict(label='measured', geometry=dict(c=g['c'], r=g['r']), raw_last_frame=br, decoded_last_frame=bd, last_96_frames_max_change_decoded=round(max(diffs[END0:]), 3), type_first_seen_in_decoded_frame=type_first, type_planned_from_frame=END0,
                   nothing_else='frames %d-%d are stage.card_type(stage.wall(CARD, 1.5, dot)): square, opening, dot, type only (structurally verified)' % (END0, NF - 1), passes=bool(okc(br) and okc(bd)))
    bounds = [s['film_frame'] for s in shots] + [NF]; lens = [(bounds[i + 1] - bounds[i]) / 24 for i in range(len(shots))]
    spikes = [f + 1 for f, d in enumerate(diffs) if d > 12.0]; planned = bounds[1:-2]
    cam = J('cells/approach/camera.json')['families']['straight']['poses']; Ds = [p['D'] for p in cam]
    over = [dict(shot=shots[i]['what'][:50], s=round(l, 2)) for i, l in enumerate(lens) if l > 5 and shots[i]['cell'] != 'approach']
    R['A2'] = dict(label='measured', shots=len(shots) - 1, scales=sorted({s['scale'] for s in shots}), shot_lengths_s=[round(x, 2) for x in lens], over_5s_other_than_approach=over,
                   planned_cuts_missing_from_frame_difference_spikes=[c for c in planned if c not in spikes], spikes_not_planned=[c for c in spikes if c not in bounds],
                   approach_program_D=[Ds[0], Ds[-1]], approach_program_monotone=bool(all(b < a for a, b in zip(Ds, Ds[1:]))), approach_program_max_step=round(max((a - b) / a for a, b in zip(Ds, Ds[1:])), 5),
                   approach_measured='not re-measured on the r1 frames (the cell measured the r0 frames: 274 of 287 pairs fall); the camera program is unchanged', passes=bool(len(shots) - 1 >= 14 and not over))
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', os.path.join(CARD, 'film.mp4')], capture_output=True, text=True).stdout)
    v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; au = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
    def du(paths):
        t = 0
        for p in paths:
            for root, ds, fs in os.walk(os.path.join(CARD, p)) if os.path.isdir(os.path.join(CARD, p)) else [(CARD, [], [p])]:
                ds[:] = [d for d in ds if d != 'sources' and not d.startswith('frames-') and d != '__pycache__' and not d.startswith('branch-') and d != 'superseded']
                t += sum(os.path.getsize(os.path.join(root, f)) for f in fs if not f.endswith('.wav'))
        return t
    committed = du(['.'])
    R['A3'] = dict(label='measured', width=v['width'], height=v['height'], fps=v['r_frame_rate'], vcodec=v['codec_name'], acodec=au['codec_name'], seconds=float(pr['format']['duration']), bytes=int(pr['format']['size']),
                   folder_bytes_outside_gitignore=committed, gitignore='sources/, frames-*/, *.wav, __pycache__/ are ignored (.gitignore): every wav and raw frame lives there', 
                   passes=bool(v['width'] == 960 and v['r_frame_rate'] == '24/1' and 54 <= float(pr['format']['duration']) <= 60 and int(pr['format']['size']) < 8e6 and committed < 50e6))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(CARD, 'film.mp4'), '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float); w = SR // 10; n = len(x) // w; rms = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    run = best = 0
    for q in rms[:-5] < -50: run = run + 1 if q else 0; best = max(best, run)
    def band(seg, lo, hi): X = np.abs(np.fft.rfft(seg)) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR); return float(X[(f >= lo) & (f < hi)].sum() / (X.sum() + 1e-20))
    seg = C['segments']; bands = {k: dict(below_400hz=round(band(x[a * SR // 24:b * SR // 24], 0, 400), 4), speech_band_300_3400hz=round(band(x[a * SR // 24:b * SR // 24], 300, 3400), 4)) for k, (a, b) in seg.items()}
    y = x[::12]; sr = SR // 12; hop = sr // 2; wins = [(i, y[i:i + sr] - y[i:i + sr].mean()) for i in range(0, len(y) - sr, hop)]; rep = []
    for a in range(len(wins)):
        for b in range(a + 3, len(wins)):
            u, vv = wins[a][1], wins[b][1]; den = np.sqrt((u ** 2).sum() * (vv ** 2).sum()) + 1e-12
            m = float(np.abs(np.fft.irfft(np.fft.rfft(u, 2 * sr) * np.conj(np.fft.rfft(vv, 2 * sr)))).max() / den)
            if m > 0.8: rep.append([round(wins[a][0] / sr, 1), round(wins[b][0] / sr, 1), round(m, 3)])
    t_tone = (seg['drift'][0] + 72 + 12) / 24.0; notone = [r for r in rep if r[1] < t_tone]
    R['A1'] = dict(label='measured (decoded AAC track; not heard)', min_100ms_rms_dbfs=round(float(rms[:-5].min()), 1), longest_run_below_minus50_db_s=round(best / 10, 1), last_half_second='the tone and bed reach nothing at the last frame, by design', energy_by_band=bands,
                   one_second_windows_correlating_over_0_8=dict(before_the_tones=notone, with_tones_present=len(rep) - len(notone), note='from %.1f s a steady or slowly rising sine is on the track; a pure tone correlates with itself at every lag' % t_tone),
                   foraged_bed=C['sound']['beds'], speech_and_music_check='all foraged sound is cut above 350 Hz (8th-order magnitude roll-off), where no formant structure can remain; the low part of music or voices in the source may. Perceptually judged from spectrograms in r0; not heard.',
                   passes=bool(best <= 5 and not notone), caveat='the beds are film soundtracks below 350 Hz, not room recordings in the plain sense')
    rp = J('cells/room/proofs.json'); dp = J('cells/drift/proofs.json'); rl = J('editor/reach_log.json')['frames']
    A = [r for r in rl if r['shot'] == 'A']; Hh = [r for r in rl if r['shot'] in ('H1', 'H2')]
    R['B2'] = dict(label='measured (i, iii by the cells, cited; ii by the editor on its own frames)',
                   i=dict(push1_max_world_px=rp['B41']['push1_max_px'], film_end_shutter=round(rp['S203']['film_end_shutter'], 4), control_max_shutter=round(rp['S203']['control_max_shutter'], 4)),
                   ii=dict(toddler_highest_point_below_rim_world_px_min=min(r['fingertip_below_rim_world_px'] for r in A), note_toddler='highest opaque pixel of the cut-out (hand or hair), on screen, divided by the wall scale',
                           hand_tip_inside_rim_world_px_max=max(r.get('tip_inside_rim_world_px', 0) for r in Hh), hand_modelled_tip_depth_min=min(r.get('modelled_tip_depth', 0) for r in Hh),
                           hand_px_not_drawn_max=max(r['swallowed_px'] for r in Hh), note_hand='the arm slides along the wall and is not drawn inside the opening; the depth is a stated model (plane leaning 0.3 px per px through the wall at the rim), not something seen'),
                   iii=dict(S119=dp['S119']['traversals'].get('harmonic'), not_at_rest_before_38s='cell drift: 17.8 world px from its place 11 s after its shot begins; in r1 that moment is at %.1f s' % ((seg['drift'][0] + 72) / 24 + 9.0), path='unchanged; only the radius is now constant'),
                   blind_reader='unknown: no fresh reader was run by the editor', passes=bool(min(r['fingertip_below_rim_world_px'] for r in A) >= 60 and max(r.get('tip_inside_rim_world_px', 0) for r in Hh) >= 15))
    R['A4'] = dict(label='measured by cell drift on its own frames, cited; the path and tones are unchanged in r1', picture=dp['B6'].get('picture_peaks_hz'), sound='220.01 and 329.96 Hz (cells/drift/proof.md)')
    R['B1'] = dict(label='unknown (reader part) / measured (type part)', result='No fresh reader was run by the editor (no tool to start one). Type: first seen in decoded frame %s; planned from frame %d = %.2f s; no cell or editor code draws type earlier (structurally verified).' % (type_first, END0, END0 / 24))
    R['B6'] = dict(label='measured (sizes) / unknown (reading)', toddler_px_high=[min(r['figure_px_high'] for r in A), max(r['figure_px_high'] for r in A)], toddler_shot_s=round(len(A) / 24, 2),
                   arm_with_earth_px_high_in_H1=[min(r['arm_px_high'] for r in Hh if r['shot'] == 'H1' and r['tip_world_x'] < 300), max(r['arm_px_high'] for r in Hh if r['shot'] == 'H1')], third_of_frame_px=320,
                   boy='576 px tall in MEDIUM (cell room, measured); his hands are mid-disc, not at its edge (not repaired)', shutter='lag 1 frame (cells/room/proofs.json); the 12 px jump limit was not re-measured',
                   state_changes_inside_cuts='the arm leaves the frame inside its shot; H1 ends and H2 begins with the hand at the same world place (tip x 287); the dot arrives on one frame inside a held shot after 36 empty frames; the boy steps back in six poses', reading='unknown: no fresh reader run')
    R['B4'] = dict(label='structurally verified', every_shot_change_a_cut=True, dissolves=0, ledger='ledger.json, chain.json',
                   exceptions=['drift A_eyes is a rectangular print, not a cut-out', 'the arm: 32 distinct source frames (57-88) in all; the earth-carrying run is 19 distinct frames on twos, forward then back; the empty return is 8 frames run backwards then 5 forward, on threes',
                               'approach: each watcher group is 24 distinct frames forward then backward', 'the girl is mirrored left to right (declared transform)', 'foraged sound is cut above 350 Hz (declared filter on sound)', 'E and the last 18 frames of H2 are a bare wall held 1.2 s and 0.75 s; O1 opens on 36 identical empty frames (1.5 s)',
                               'arm enlarged 4x and toddler 1.97x by Lanczos: soft, no blur filter applied'])
    hd = J('cells/drift/handoff.json'); a = np.asarray(Image.open(os.path.join(CARD, 'sources/film/frames/%04d.png' % (seg['room'][1] - 1))).convert('RGB'))
    R['handoffs'] = dict(label='measured / structurally verified',
        room_to_reach=dict(shutter=1.5, opening_not_paper_px=stage.absence_report(Image.fromarray(a), S[seg['room'][1] - 1]['cam'], 1.0)['not_paper_px'], note='reach stations do not include the parked cover or the rail'),
        reach_to_drift=dict(note='r1 has no seed and no crossing point: a handful of earth goes in at the right of the opening at mid-height (rim x 264.5, y about 146) and is not seen again. The dot is first seen at (181, 175) apparent, %d frames after the last frame with any arm in it. No fate is chosen; cells/reach/handoff.json describes the r0 seed and is superseded for the film.' % ((seg['drift'][0] + 84) - (seg['reach'][0] + 144 + 111))),
        drift_to_approach=dict(dot_distance_world_px=round(hd['dot']['distance_world_px'], 4), dot_radius='stage.DOT_R_WORLD on both sides of the cut'), approach_to_end=dict(max_diff=0))
    json.dump(R, open(os.path.join(CARD, 'bar.json'), 'w'), indent=1)
    L = ['# Card 08: the frozen bar, run as scripts (S273)', '', 'Made by `build/bar.py` on `film.mp4` (repair r1). Nothing here was watched at speed or heard. No fresh reader was run by the editor.', '', '| id | label | result | passes |', '|---|---|---|---|']
    def row(k, txt): L.append('| %s | %s | %s | %s |' % (k, R[k]['label'], txt, R[k].get('passes', 'not decided here')))
    row('B1', R['B1']['result'])
    row('B2', 'push 1 max %s px, film ends at shutter %s, control max %s; toddler stays at least %s world px below the rim; hand tip %s world px inside the rim; dot as cell drift. Reader: unknown.' % (R['B2']['i']['push1_max_world_px'], R['B2']['i']['film_end_shutter'], R['B2']['i']['control_max_shutter'], R['B2']['ii']['toddler_highest_point_below_rim_world_px_min'], R['B2']['ii']['hand_tip_inside_rim_world_px_max']))
    row('B3', 'raw frames failing: %d of %d stage frames; decoded H.264 frames with any non-paper pixel: %d (max %d px); least camera D %s; dot radius values %s' % (len(raw_bad), n_stage, len(dec_bad), R['B3']['decoded_film']['max_px'], minD, R['B3']['dot_radius_world']))
    row('B4', 'cuts only; exceptions listed in bar.json')
    row('B5', 'raw last frame diff %s, decoded %s; dot centre %s, radius %s (card %s, %s); type first seen at frame %s' % (br['mean_abs_diff_per_channel'], bd['mean_abs_diff_per_channel'], bd['dot_centre_card_px'], bd['dot_radius_card_px'], g['c'], g['r'], type_first))
    row('B6', 'toddler %s px high for %s s; arm with earth %s px high (a third is 320); reading unknown' % (R['B6']['toddler_px_high'], R['B6']['toddler_shot_s'], R['B6']['arm_with_earth_px_high_in_H1']))
    row('A1', 'lowest 100 ms level %s dBFS; longest run below -50 dB %s s; repeated 1 s stretches before the tones: %d' % (R['A1']['min_100ms_rms_dbfs'], R['A1']['longest_run_below_minus50_db_s'], len(notone)))
    row('A2', '%d shots; over 5 s besides the approach: %s' % (len(shots) - 1, over)); row('A3', '%s x %s, %s fps, %s s, %s bytes; folder outside .gitignore %.1f MB' % (v['width'], v['height'], v['r_frame_rate'], pr['format']['duration'], pr['format']['size'], committed / 1e6)); row('A4', 'cited from cell drift: %s' % R['A4']['picture'])
    open(os.path.join(CARD, 'bar.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__': main()
