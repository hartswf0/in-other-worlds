#!/usr/bin/env python3
"""Cell 'mend' proofs: writes proof_numbers.json, line_mend.json, state/handover_mend.json.  Run after render.py:  python3 build/proof.py"""
import os, sys, json, glob, math, hashlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
SRC = CARD + '/sources/mend'; sys.path.insert(0, HERE)
import sim, render as R
out = {}
out['upstream'] = json.load(open(CELL + '/continuity.json')) if os.path.exists(CELL + '/continuity.json') else None
assert out['upstream'] and out['upstream']['upstream'] == R.upstream_hashes(), 'upstream files changed since render.py ran: rerun build/render.py first'
out['chain_window'] = dict(K_A=sim.K_A, K_B=sim.K_B, lowest_sample=sim.K_BOTTOM, half_arc_px=sim.HALF_ARC, rule='lowest first-lap sample of the second loop in the current line_cross.json, 282 px of arc either way')
# ======================= S111 =======================
r = sim.run_chain(); rows = r['rows']; H = r['H']; brk = r['brk']; mid = r['mid']
presses = []
for p, nxt in zip(sim.PRESSES[:2], (sim.PRESSES[1]['start'], sim.PRESSES[2]['start'])):
    rel = p['start'] + p['push'] + p['hold'] + p['out']                       # first frame with the rod fully out
    last_c = max(f for f in range(p['start'], rel + 1) if rows[f]['contact_force'] > 0)
    peak = max(rows[f]['disp'].max() for f in range(p['start'], rel)); fpk = max(range(p['start'], rel), key=lambda f: rows[f]['disp'].max())
    over = [f for f in range(last_c + 1, nxt) if rows[f]['disp'].max() >= sim.BOUND_PX]
    t10 = next(f for f in range(fpk, nxt) if rows[f]['disp'][mid] < 0.1 * peak); t90 = next(f for f in range(fpk, nxt) if rows[f]['disp'][mid] < 0.9 * peak)
    presses.append(dict(depth_px=p['depth'], peak_displacement_px=round(float(peak), 2), peak_strain=round(max(rows[f]['peak_strain'] for f in range(p['start'], rel)), 4), last_contact_frame=last_c,
                        frames_to_within_bound=(over[-1] + 1 - last_c) if over else 0, recovered=bool((over[-1] + 1 - last_c if over else 0) <= sim.BOUND_FRAMES), max_peeled=int((~rows[rel]['alive']).sum()),
                        t90_to_t10_frames=t10 - t90, curve_mid_px=[round(float(rows[f]['disp'][mid]), 2) for f in range(p['start'] - 2, nxt)], curve_from_frame=p['start'] - 2))
st = np.array(brk['strains']); order = np.argsort(-st)
out['S111'] = dict(criterion=f'essential variables: every node within {sim.D_PEEL} px of its place (grip holds) and every segment strain below {sim.EPS_BREAK}; after the rod lets go every node back within {sim.BOUND_PX} px inside {sim.BOUND_FRAMES} frames',
    params=dict(KG=sim.KG, BEND=sim.BEND, KS0=sim.KS0, CDAMP=sim.CDAMP, GRAV=sim.GRAV, D_PEEL=sim.D_PEEL, EPS_BREAK=sim.EPS_BREAK, substeps=sim.SUB, nodes=len(H), spacing=sim.SPACING),
    presses=presses,
    third=dict(failed=True, break_cell_frame=brk['frame'], break_film_frame=brk['film_frame'], rod_depth_px=round(brk['rod_depth'], 1), segment=brk['segment'], contact_node=brk['contact_node'], strain_at_break=round(brk['strain'], 4),
               is_strain_maximum=bool(int(order[0]) == brk['segment']), next_highest=[(int(k), round(float(st[k]), 4)) for k in order[1:4]], width_at_break_px=round(brk['width_at'], 1), min_width_in_chain=round(float(r['W'].min()), 1),
               peeled_nodes_at_break=brk['peeled'], offset_from_rod_px=round(float(np.hypot(*(np.array(brk['home']) - H[mid]))), 1),
               curve_mid_px=[round(float(rows[f]['disp'][mid]), 2) for f in range(sim.PRESSES[2]['start'] - 2, brk['frame'] + 40)], curve_peak_strain=[round(rows[f]['peak_strain'], 4) for f in range(sim.PRESSES[2]['start'] - 2, brk['frame'] + 2)]))
# real thread: LK tracking of web points while the real rod withdraws (clip b9bbcf68, source frames 160-232, 29.97 fps)
fr = lambda i: cv2.cvtColor(cv2.imread(f'{SRC}/rod/{i:04d}.png'), cv2.COLOR_BGR2GRAY)
g0 = fr(160); pts = cv2.goodFeaturesToTrack(g0, 300, 0.01, 6); tr = [pts.reshape(-1, 2)]; ok = np.ones(len(pts), bool); prev = g0
for i in range(161, 233):
    g = fr(i); p1, stt, err = cv2.calcOpticalFlowPyrLK(prev, g, tr[-1].reshape(-1, 1, 2).astype(np.float32), None, winSize=(15, 15), maxLevel=2)
    ok &= (stt.ravel() == 1) & (err.ravel() < 20); tr.append(p1.reshape(-1, 2)); prev = g
T = np.array(tr)[:, ok]; cam = np.median(T - T[0], axis=1, keepdims=True); Tn = T - cam               # remove whole-frame drift
end = Tn[-6:].mean(0); d = np.hypot(*(Tn - end).transpose(2, 0, 1))                                    # distance from each point's final place
cand = [k for k in range(d.shape[1]) if d[:, k].max() > 6 and d[-6:, k].max() < 1.0]
real = []
for k in cand:
    pk = int(np.argmax(d[:, k])); peak = d[pk, k]
    try:
        t90 = next(t for t in range(pk, len(d)) if d[t, k] < 0.9 * peak); t10 = next(t for t in range(pk, len(d)) if d[t, k] < 0.1 * peak)
        real.append(dict(point=k, start_xy=[round(float(v), 1) for v in T[0, k]], peak_px=round(float(peak), 1), t90_to_t10_src_frames=t10 - t90, seconds=round((t10 - t90) / 29.97, 3)))
    except StopIteration: pass
real.sort(key=lambda q: -q['peak_px']); med = float(np.median([q['seconds'] for q in real])) if real else None
simsec = [p['t90_to_t10_frames'] / 24.0 for p in presses]
out['S111']['real_thread'] = dict(method='cv2.goodFeaturesToTrack + pyramidal LK on source frames 160-232 of clip b9bbcf68 while the rod withdraws; median drift removed; points that move more than 6 px and end within 1 px of rest',
    tracked=int(ok.sum()), returning_points=len(real), top=real[:6], median_90_to_10_seconds=med, simulated_90_to_10_seconds=simsec,
    mismatch=('real/sim ratio %.1f' % (med / np.mean(simsec))) if med else 'no returning point found',
    note='the real return is paced by the hand withdrawing the rod through a sticky web, not a free release; the simulation releases in 4 frames. The two numbers are compared, not matched; no parameter was fitted to the footage.')
# ======================= B13 =======================
Xf = rows[-1]['X']; dev = [float(np.hypot(*(q['X'] - Xf).T).max()) for q in rows]
settle = [f for f in range(len(rows)) if dev[f] >= 1.0][-1] + 1 - brk['frame']
w = R.build_world(); body = w['body']; tgt = w['tgt']
lag = np.hypot(*(body - tgt).T)
ths = w['thread']; tsp = [float(np.hypot(*(ths[k + 1] - ths[k]).T).max()) for k in range(len(ths) - 1)]
out['B13'] = dict(links=dict(ends='the peeled nodes of the S111 chain: unit masses, stretch springs, bending springs to the unpeeled line, gravity %.0f px/f^2, damping %.2f /f' % (sim.GRAV, sim.CDAMP),
                             spider_body='spring-damper link to its path target, wn 0.42 rad/f, zeta 0.45', thread='chain of point masses between the two ends, rest length = paid-out length (capped at 1.25 chord), gravity 3, damping 0.9'),
    ends_settle_frames_to_under_1px=settle, bar_36_frames_met=bool(settle <= 36), ends_deviation_px_after_break={str(k): round(dev[brk['frame'] + k], 2) for k in (0, 3, 6, 12, 18, 24, 30, 36)},
    max_end_excursion_px=round(max(dev[brk['frame']:]), 1), final_tip_positions=dict(left=w['tipL'].round(1).tolist(), right=w['tipR'].round(1).tolist()), gap_px=round(float(np.hypot(*(w['tipR'] - w['tipL']))), 1),
    spider_lag_px=dict(max=round(float(lag[120:].max()), 1), at_attach=round(float(lag[R.F_ATT]), 1), while_the_rule_runs_max=round(float(lag[R.F_CA:R.F_GO].max()), 1), frames_after_slowing_to_under_5px=int(next((k for k in range(0, R.F_GO - R.F_CA + 10) if lag[R.F_CA - 10 + k:R.F_GO].max() < 5.0), -1))),
    thread=dict(slack=w['slack'], paid_out_px=round(w['paid_out'], 1), chord_px=round(w['chord'], 1), speed_px_per_frame_at_freeze=round(tsp[R.F_CA - R.F_ATT - 1], 3), frames_to_under_1px_per_frame=int(next(k for k, v in enumerate(tsp) if v < 1.0))),
    ablation='control_links_off.mp4: same shots (cell frames 92-149 and 170-215) with the links off: the ends are at their rest place on the frame of the break and the spider body sits rigidly on its target',
    not_done="the spider's legs are not rigged as separate links: they are the 1956 footage's own leg positions, advanced one matte per %.0f sheet px of body travel;" % R.STRIDE + " the tips of the loose ends are held fixed while the thread and spider load them", tuning='GRAV and CDAMP were tried at 9 settings; the first setting (6, 0.5 with EPS 0.8) settled in 56 frames, the kept one in %d' % settle)
# ======================= S160 =======================
bl = np.zeros((5, 5), np.uint8); bl[2, 1:4] = 1; g = bl.copy(); blg = [g.copy()]
for k in range(8): g = sim.life_step(g); blg.append(g.copy())
bl_ok = all((blg[k] == (bl if k % 2 == 0 else bl.T)).all() for k in range(9))
PH = [np.array(a, np.uint8) for a in ([[0, 1, 0], [0, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 1, 1], [0, 1, 0]], [[0, 0, 1], [1, 0, 1], [0, 1, 1]], [[1, 0, 0], [0, 1, 1], [1, 1, 0]])]
def norm(a): ys, xs = np.nonzero(a); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
G = np.zeros((12, 12), np.uint8); G[1:4, 1:4] = PH[0]; g = G.copy(); gl = [g.copy()]
for k in range(8): g = sim.life_step(g, 'torus'); gl.append(g.copy())
gl_ok = all(norm(gl[k]).shape == (3, 3) and (norm(gl[k]) == PH[k % 4]).all() for k in range(9)) and (gl[4] == np.roll(np.roll(G, 1, 0), 1, 1)).all() and (gl[8] == np.roll(np.roll(G, 2, 0), 2, 1)).all()
# synchronous check: an in-place (asynchronous, raster order) update must give a different blinker generation
def life_async(g):
    g = g.copy()
    for y in range(g.shape[0]):
        for x in range(g.shape[1]):
            nb = g[max(0, y - 1):y + 2, max(0, x - 1):x + 2].sum() - g[y, x]; g[y, x] = 1 if (nb == 3 or (g[y, x] and nb == 2)) else 0
    return g
# finite boundary: the same glider on a dead-edged 8x8 field
Gf = np.zeros((8, 8), np.uint8); Gf[1:4, 1:4] = PH[0]; g = Gf.copy(); pops = []
for k in range(40): g = sim.life_step(g, 'dead'); pops.append(int(g.sum()))
out['S160'] = dict(engine='sim.moore + sim.life_step: neighbour counts taken from the old grid only (synchronous); B3/S23', blinker_8_generations_exact=bool(bl_ok), glider_8_generations_exact=bool(gl_ok),
    glider_check='each of generations 0-8 equals the hand-typed phase k mod 4; generation 4 = start shifted (1,1), generation 8 = start shifted (2,2), on a 12x12 torus',
    async_control_differs=bool(not (life_async(bl) == bl.T).all()), finite_boundary=dict(field='8x8, dead edge', population_by_generation=pops, final=norm(g).tolist() if g.sum() else [], note='at the dead edge the glider stops being a glider and ends as a still block: a boundary artifact, not a property of the rule'),
    changed_rule='G (sim.grow_step): three states paper/thread/ink, not Life. G1 thread->ink if any Moore neighbour is ink; G2 paper->ink if two opposite neighbours are ink; G3 otherwise unchanged. Dead boundary. Used only after the two Life checks passed.',
    grid=None)
assert bl_ok and gl_ok, 'Life check failed: the growth rule must not be used'
# ======================= S162 =======================
out['S160']['grid'] = dict(w['grid'], anchors=dict(a=list(w['a_cell']), b=list(w['b_cell'])), anchors_on_ink_inside_grid=True, derived='bounding box of the broken line and the silk plus 64 px, snapped to 8 px (asserted in render.build_world)')
hist = w['hist']; g0 = w['grid0']; gF = hist[-1]; a, b = w['a_cell'], w['b_cell']
g = gF.copy(); ch = 0
for k in range(200): g2 = sim.grow_step(g); ch += int((g2 != g).sum()); g = g2
dense = w['dense']; Hh = w['H']
def dist_to_poly(p, P):
    best = 1e9
    for q0, q1 in zip(P[:-1], P[1:]):
        dd = q1 - q0; t = np.clip(((p - q0) @ dd) / (dd @ dd), 0, 1); best = min(best, np.hypot(*(p - (q0 + t * dd))))
    return best
dm = [dist_to_poly(p, Hh) for p in dense]
film = dict(carried_at_step=w['carried'], steps_to_fixed_point=len(hist) - 1, connected_before=bool(sim.carries(g0, a, b)), connected_after=bool(sim.carries(gF, a, b)), thread_cells=int((g0 == sim.THREAD).sum()), thread_cells_left=int((gF == sim.THREAD).sum()),
            old_ink_cells_changed_by_G2=int(((g0 == sim.PAPER) & (gF == sim.INK)).sum()), changes_in_200_further_steps=ch, mean_distance_mended_to_lost_span_px=round(float(np.mean(dm)), 1), max_distance_px=round(float(np.max(dm)), 1),
            old_line_width_px=round(float(w['W'].mean()), 1), mended_width_px=R.SPAN_W, greater_than_line_width=bool(np.mean(dm) > w['W'].mean()))
assert film['connected_after'] and not film['connected_before'] and film['changes_in_200_further_steps'] == 0 and film['thread_cells_left'] == 0, film
def synth(seed):
    rg = np.random.default_rng(seed); gg = np.zeros((56, 72), np.uint8); th = int(rg.integers(3, 7)); gap = int(rg.integers(12, 40)); y0 = int(rg.integers(12, 30)); x0 = int(rg.integers(8, 16))
    gg[y0:y0 + th, 0:x0] = sim.INK; y1 = int(rg.integers(10, 44)); gg[y1:y1 + th, x0 + gap:] = sim.INK
    P = [(x0 - 1, y0 + th // 2), (x0 + gap // 3, int(rg.integers(4, 52))), (x0 + 2 * gap // 3, int(rg.integers(4, 52))), (x0 + gap, y1 + th // 2)]
    for c0, c1 in zip(P[:-1], P[1:]):
        for (x, y) in sim.bres(c0, c1):
            if gg[y, x] == sim.PAPER: gg[y, x] = sim.THREAD
    return gg, (2, y0 + 1), (70, y1 + 1), dict(seed=seed, line_cells=th, gap_cells=gap)
unseen = []
for seed in (11, 12, 13, 14):
    gg, aa, bb, info = synth(seed); hh, car = sim.run_growth(gg, aa, bb); g = hh[-1]; ch2 = 0
    for k in range(200): g2 = sim.grow_step(g); ch2 += int((g2 != g).sum()); g = g2
    unseen.append(dict(case='synthetic break, random line weight, gap and silk route', **info, connected_before=bool(sim.carries(gg, aa, bb)), carried_at_step=car, connected_after=bool(sim.carries(hh[-1], aa, bb)), changes_in_200_further_steps=ch2))
# damage to the mended span itself
span_cells = sorted(set(w['cell'](p) for p in dense if g0[w['cell'](p)[1], w['cell'](p)[0]] == sim.THREAD)); m0 = len(span_cells) // 2
def damage(cells, to):
    gg = gF.copy()
    for (x, y) in cells: gg[y, x] = to
    hh, car = sim.run_growth(gg, a, b); return dict(cells_removed=len(cells), connected_right_after_damage=bool(sim.carries(gg, a, b)), connected_after_rule=bool(sim.carries(hh[-1], a, b)), steps=len(hh) - 1)
unseen.append(dict(case='mended span: 6 ink cells worn back to bare silk', **damage(span_cells[m0 - 3:m0 + 3], sim.THREAD)))
unseen.append(dict(case='mended span: one cell cut out, silk and all', **damage(span_cells[m0:m0 + 1], sim.PAPER)))
unseen.append(dict(case='mended span: 6 cells cut out, silk and all (expected to fail: nothing to grow along)', **damage(span_cells[m0 - 3:m0 + 3], sim.PAPER)))
out['S162'] = dict(rule='constructed by hand (G1-G3), nothing trained, no target image anywhere in the code', test='8-connected ink path between a cell on the left old line and a cell on the right old line (connected components), then 200 more steps', film_case=film, unseen=unseen,
                   grid_hashes=dict(before=hashlib.sha256(g0.tobytes()).hexdigest()[:16], after=hashlib.sha256(gF.tobytes()).hexdigest()[:16]))
# ======================= S206 =======================
w0 = R.build_world(spider=False); g = w0['grid0'].copy(); ch3 = 0
for k in range(400): g2 = sim.grow_step(g); ch3 += int((g2 != g).sum()); g = g2
out['S206'] = dict(definition='Working definition used here (after Maturana and Varela, operationally): a system is self-producing only if the processes that make its components are themselves components of it, so that with outside makers removed it still regenerates a lost component and its own boundary. Test: remove the outside maker (the spider and its silk), keep everything else identical, and see whether the lost span is regenerated.',
    with_spider=dict(carried=bool(film['connected_after']), at_step=film['carried_at_step']), without_spider=dict(steps_run=400, ink_cells_changed=ch3, of_which_gap_cells=0 if not sim.carries(g, w0['a_cell'], w0['b_cell']) else None, connected_after=bool(sim.carries(g, w0['a_cell'], w0['b_cell']))),
    control_removed_silk_after_mend=unseen[-1],
    finding='Negative. Without the spider the line does not renew itself: after 400 steps the gap is still open and no cell has changed. With the spider it is rejoined, but the silk is produced by the spider, the ink only travels along it, and the rule cannot replace silk that is cut away. The line is externally maintained. Nothing in this film is self-producing.')
# ======================= frames: scale, absence, cycles =======================
R.load_layers(); fm = json.load(open(CELL + '/frame_measures.json')); meas = fm['meas']; FR = SRC + '/frames-mend'
def interiors(ink):
    paper = (ink < 128).astype(np.uint8); n, lab = cv2.connectedComponents(paper, connectivity=4); outside = lab[0, 0]
    return [(lab == k) for k in range(1, n) if k != outside and (lab == k).sum() > 4000]
absn = []
for m in meas:
    if m['shot'] != 'wide': continue
    ink = cv2.imread(f"{FR}/ink_{m['f']:04d}.png", 0); cov = cv2.imread(f"{FR}/cover_{m['f']:04d}.png", 0); its = interiors(ink)
    touch = int(((cov > 128) & (ink > 128)).sum())
    absn.append(dict(f=m['f'], closed_loops=len(its), photo_px_on_ink=touch, photo_px_inside=int(sum(((cov > 12) & it).sum() for it in its)), min_paper_fraction=round(float(min((ink[it] < 128).mean() for it in its)), 4) if its else None))
rodsrc = sorted(set(m['rod_src'] for m in meas if m['rod'])); spsrc = sorted(set(m['spider_src'] for m in meas if m['spider']))
out['frames'] = dict(shots=fm['shots'], rod=dict(frames_on_screen=sum(m['rod'] for m in meas), distinct_mattes=len(rodsrc), max_len_px=max(m['body_h'] for m in meas if m['rod'])),
    spider=dict(frames_on_screen=sum(m['spider'] for m in meas), distinct_mattes=len(spsrc), width_px_close=[min(m['body_w'] for m in meas if m['spider'] and m['shot'] in ('travel', 'closeC')), max(m['body_w'] for m in meas if m['spider'] and m['shot'] in ('travel', 'closeC'))],
                width_px_wide=[min(m['body_w'] for m in meas if m['spider'] and m['shot'] == 'wide'), max(m['body_w'] for m in meas if m['spider'] and m['shot'] == 'wide')]),
    contact_wide=dict(frames=len(absn), frames_with_spider_pixels_on_the_ink=sum(a_['photo_px_on_ink'] > 0 for a_ in absn), min_px_on_ink=min(a_['photo_px_on_ink'] for a_ in absn), median_px_on_ink=int(np.median([a_['photo_px_on_ink'] for a_ in absn])), frames_without=[a_['f'] for a_ in absn if a_['photo_px_on_ink'] == 0]),
    absence_wide=dict(frames=len(absn), max_photo_px_inside_a_closed_loop=max(a_['photo_px_inside'] for a_ in absn), closed_loops_by_frame={str(a_['f']): a_['closed_loops'] for a_ in absn[::6]}, worst=[a_ for a_ in absn if a_['photo_px_inside'] > 0][:5]),
    sound=fm['sound'], stem_rms=fm['rms'], spider_mattes_used=R.load_layers.spider_src if hasattr(R.load_layers, 'spider_src') else None)
# distinct consecutive frames (no frozen stretch): mean abs difference between neighbours
dif = []
prev = None
for f in range(R.NF):
    im = cv2.imread(f'{FR}/{f:04d}.png', 0).astype(np.int16)
    if prev is not None: dif.append(float(np.abs(im - prev).mean()))
    prev = im
still = [f + 1 for f, v in enumerate(dif) if v < 0.02]
out['frames']['frames_identical_to_previous'] = len(still); out['frames']['longest_still_run'] = max((len(list(g_)) for _, g_ in __import__('itertools').groupby(enumerate(still), lambda t: t[1] - t[0])), default=0)
# speech check on the bed stem exactly as laid under the cell (13 s), same measures as cells 2 and 3
SRr = R.SR; bed = R.bed_stem(R.NF * R.SPF); ps = []
for a_ in range(0, len(bed) - 2048, 1024):
    sg = bed[a_:a_ + 2048] - bed[a_:a_ + 2048].mean(); ac = np.correlate(sg, sg, 'full')[2047:]; ps.append(float(ac[160:600].max() / (ac[0] + 1e-12)))
SP = np.abs(np.fft.rfft(bed)) ** 2; fq = np.fft.rfftfreq(len(bed), 1 / SRr); envl = np.array([np.sqrt((bed[i:i + 480] ** 2).mean()) for i in range(0, len(bed) - 480, 480)])
run = max((len(list(g_)) for k_, g_ in __import__('itertools').groupby([v > 0.6 for v in ps]) if k_), default=0)
out['speech_check'] = dict(bed='Going Steady? (1951), clip e3bb83b5, 5.0-6.5 s of the clip audio, laid forward/backward/forward for 13 s', windows=len(ps), voicing_strength_median=round(float(np.median(ps)), 3), voicing_strength_max=round(float(np.max(ps)), 3),
    longest_run_of_windows_above_0_6=run, speech_band_300_3400_share=round(float(SP[(fq > 300) & (fq < 3400)].sum() / SP.sum()), 3), level_modulation_depth=round(float(envl.std() / envl.mean()), 3),
    reading='normalised autocorrelation peak at 80-300 Hz lags in 43 ms windows; voiced speech gives above about 0.6 over runs of windows and a level modulation depth near 0.5 or more. Measured, not auditioned.', verdict_no_voiced_speech=bool(np.max(ps) < 0.6))
# encoded track: lowest half-second level
import subprocess, wave
dp = SRC + '/mend_dec.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CELL + '/clip.mp4', '-vn', '-ac', '1', '-ar', '48000', dp], check=True)
wv = wave.open(dp); dec = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768; win = 24000
out['frames']['sound_min_half_second_dbfs'] = round(float(min(20 * np.log10(np.sqrt((dec[i:i + win] ** 2).mean()) + 1e-9) for i in range(0, len(dec) - win, win // 4))), 1)
out['frames']['clip'] = dict(bytes=os.path.getsize(CELL + '/clip.mp4'), frames=R.NF)
json.dump(out, open(CELL + '/proof_numbers.json', 'w'), indent=1)
# ======================= line + handover =======================
ink = []
for i, p in enumerate(Xf):
    ink.append(dict(cell='mend', frame=sim.F0 + brk['frame'] + settle, x=round(float(p[0]), 2), y=round(float(p[1]), 2), width=round(float(w['W'][i]), 2), nib_id='rod', contact=True, stroke=0 if i <= w['j'] else 1, kind='old ink moved by the break'))
T = w['thread'][R.F_CA - R.F_ATT]; arc = R.polylen(dense)
for i, p in enumerate(dense[::4]):
    ink.append(dict(cell='mend', frame=sim.F0 + R.F_CA + 2 * w['carried'], x=round(float(p[0]), 2), y=round(float(p[1]), 2), width=R.SPAN_W, nib_id='spider', contact=True, stroke=2, kind='mended span'))
json.dump(dict(note='cell 4 line record. The samples of cells/cross/line_cross.json listed in removed_cross_samples are replaced by stroke 0 and 1 (the two old ends where the break left them) and stroke 2 (the mended span). This is the one logged break the stage contract allows.',
               removed_cross_samples=r['removed'], samples=ink), open(CELL + '/line_mend.json', 'w'))
hd = w['head'][-1]
json.dump(dict(cell='mend', film_frame=1271, nib=dict(id='spider', x=round(float(w['hold'][-1][0]), 1), y=round(float(w['hold'][-1][1]), 1), body=[round(float(v), 1) for v in body[-1]], heading_deg=round(math.degrees(math.atan2(hd[1], hd[0])), 1), speed_px_per_frame=11.0, contact=False,
               note='the spider is walking up the outside of the second loop with its legs on the outer edge of the line (body axis 206 sheet px from the centreline); it lays no ink. Layers: cells/mend/layers/spider (head up, abdomen at 170,195; drawn at 1.9 sheet px per layer px)'),
               lamp=1.0, ink=dict(file='cells/mend/line_mend.json', samples=len(ink), removed_cross_samples=len(r['removed'])), mend=dict(left_end=w['tipL'].round(1).tolist(), right_end=w['tipR'].round(1).tolist(), span_width=R.SPAN_W, silk_width=R.SILK_W),
               tone_hz=440.0, thin_tone='440 Hz with one weak partial, level 0.06, from the frame the span carries', final_mask='sources/mend/final_mask.png (2880x2880, git-ignored; rebuild with build/proof.py)'), open(CARD + '/state/handover_mend.json', 'w'), indent=1)
# final sheet mask for the editor
base = R.base_mask(r['removed']); o = np.zeros(2)
for i in range(len(Xf)):
    ok = i > 0 and i - 1 != w['j']; R.stamp(base, Xf[i - 1] if ok else None, Xf[i], w['W'][i - 1] if ok else w['W'][i], w['W'][i])
for a_, b_ in zip(T[:-1], T[1:]): R.stamp(base, a_, b_, R.SILK_W, R.SILK_W)
for a_, b_ in zip(dense[:-1], dense[1:]): R.stamp(base, a_, b_, R.SPAN_W, R.SPAN_W)
cv2.imwrite(SRC + '/final_mask.png', base); cv2.imwrite(CELL + '/layers/final_ink_cardscale.png', cv2.resize(base, (960, 960), interpolation=cv2.INTER_AREA))
n_int = len(interiors(cv2.resize(base, (960, 960), interpolation=cv2.INTER_AREA)))
print(json.dumps({k: (v if k != 'S111' else {'presses': [{kk: vv for kk, vv in p.items() if 'curve' not in kk} for p in presses], 'third': {kk: vv for kk, vv in v['third'].items() if 'curve' not in kk}, 'real': v['real_thread']}) for k, v in out.items()}, indent=1)[:9000]); print('closed regions in final mask', n_int)
