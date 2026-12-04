#!/usr/bin/env python3
"""Card 09 assembly: measurements and proofs for the finished film (run after build/film.py).
Writes build/film_measures.json, build/register.json (S128 film-wide), build/lamp_film.json (S015 measured),
build/s198_experiment.json, build/line_film.json (all ink samples, one index), side-by-side.jpg, cause sheets in sources/edit/."""
import os, sys, json, math, wave, subprocess, glob
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = CARD + '/sources'; ED = SRC + '/edit'; FR = ED + '/frames-film'
J = lambda p: json.load(open(CARD + '/' + p))
out = {}
fr = lambda i: cv2.imread(f'{FR}/{i:04d}.png')
# ---------------- decode the encoded film (what is delivered) ----------------
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CARD + '/film.mp4', '-ac', '1', '-ar', '48000', ED + '/film_dec.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CARD + '/film.mp4', '-vf', 'select=eq(n\\,1439)', '-vframes', '1', ED + '/last_dec.png'], check=True)
def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; w.close(); return x
# ---------------- B5: final frame against ref/geometry.json ----------------
g = J('ref/geometry.json'); last = cv2.imread(ED + '/last_dec.png'); rgb = last[..., ::-1].astype(int)
ink = (rgb.sum(2) < 300).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(ink, 8); comps = [int(st[i, 4]) for i in range(1, n) if st[i, 4] > 12]
n2, lab2, st2, _ = cv2.connectedComponentsWithStats(1 - ink, 4)
border = set(lab2[0]) | set(lab2[-1]) | set(lab2[:, 0]) | set(lab2[:, -1])
holes = sorted([(int(st2[i, 4]), i) for i in range(1, n2) if i not in border and st2[i, 4] > 150], reverse=True)
ys, xs = np.nonzero(ink); bw = int(xs.max() - xs.min() + 1); bh = int(ys.max() - ys.min() + 1)
dt = cv2.distanceTransform(ink, cv2.DIST_L2, 5)
def skeletonize(b):
    """Zhang-Suen thinning (numpy); no skimage is installed."""
    im = b.astype(np.uint8).copy()
    while True:
        ch = 0
        for it in (0, 1):
            P = np.pad(im, 1); n = [P[:-2, 1:-1], P[:-2, 2:], P[1:-1, 2:], P[2:, 2:], P[2:, 1:-1], P[2:, :-2], P[1:-1, :-2], P[:-2, :-2]]
            B = sum(n); A = sum(((n[k] == 0) & (n[(k + 1) % 8] == 1)).astype(np.uint8) for k in range(8))
            c1 = n[0] * n[2] * n[4] if it == 0 else n[0] * n[2] * n[6]; c2 = n[2] * n[4] * n[6] if it == 0 else n[0] * n[4] * n[6]
            kill = (im == 1) & (B >= 2) & (B <= 6) & (A == 1) & (c1 == 0) & (c2 == 0)
            ch += int(kill.sum()); im[kill] = 0
        if ch == 0: break
    return im > 0
sk = skeletonize(ink > 0); wd = 2 * dt[sk]
nb = cv2.filter2D(sk.astype(np.uint8), -1, np.ones((3, 3), np.float32)) - sk
junc = ((nb >= 3) & sk).astype(np.uint8); nj, jl, js, jc = cv2.connectedComponentsWithStats(cv2.dilate(junc, np.ones((9, 9), np.uint8)), 8)
ends = int(((nb == 1) & sk).sum())
paper_px = rgb[(dt == 0) & (cv2.distanceTransform(1 - ink, cv2.DIST_L2, 5) > 6)]; ink_px = rgb[dt > 2.5]
holes_info = []
for a, i in holes:
    m = (lab2 == i); me = cv2.erode(m.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    pp = rgb[me]; ok = (np.abs(pp - np.array(g['colours']['paper'])).max(1) <= 14).mean()
    holes_info.append(dict(area_px=a, paper_fraction_eroded3=round(float(ok), 4), bbox=[int(st2[i, 0]), int(st2[i, 1]), int(st2[i, 2]), int(st2[i, 3])]))
aspect = bw / bh
# box without the mended tail (rows where ink spans less than 4 % of the box width at the bottom are the hanging span)
rowspan = np.array([(np.nonzero(r)[0].max() - np.nonzero(r)[0].min() + 1) if r.any() else 0 for r in ink]); body_rows = np.nonzero(rowspan > 0.04 * bw)[0]
out['B5_final_frame'] = dict(evidence='measured on the last frame decoded from film.mp4 (ink = sum RGB < 300)',
    ink_components=len(comps), enclosed_paper_regions=len(holes), holes=holes_info,
    loop_area_ratio=round(holes[1][0] / holes[0][0], 3) if len(holes) >= 2 else None,
    bbox_px=[int(xs.min()), int(ys.min()), bw, bh], aspect=round(aspect, 3), card_aspect=g['mark_bbox_card_px']['aspect'], aspect_error_pct=round(100 * (aspect / g['mark_bbox_card_px']['aspect'] - 1), 1),
    aspect_without_hanging_span=round(bw / (body_rows.max() - ys.min() + 1), 3),
    stroke_width_px=dict(p2=round(float(np.percentile(wd, 2)), 1), p50=round(float(np.median(wd)), 1), p98=round(float(np.percentile(wd, 98)), 1), max_over_min_p98_p2=round(float(np.percentile(wd, 98) / max(1e-6, np.percentile(wd, 2))), 2)),
    skeleton_junction_clusters=nj - 1, junction_centres=[[round(float(c[0])), round(float(c[1]))] for c in jc[1:]], skeleton_free_ends=ends,
    paper_rgb_median=[int(v) for v in np.median(paper_px, 0)], ink_rgb_median=[int(v) for v in np.median(ink_px, 0)],
    paper_err=int(np.abs(np.median(paper_px, 0) - np.array(g['colours']['paper'])).max()), ink_err=int(np.abs(np.median(ink_px, 0) - np.array(g['colours']['black'])).max()))
# A1: weights at four places
cy = int(np.mean([h['bbox'][1] + h['bbox'][3] / 2 for h in holes_info[:2]])) if len(holes_info) >= 2 else int(ys.mean())
row = ink[cy]; runs = []; s = None
for x in range(960):
    if row[x] and s is None: s = x
    if not row[x] and s is not None: runs.append((s, x - s)); s = None
out['A1_weights'] = dict(row=cy, ink_runs_x_len=runs, note='far-left and far-right runs on the row through the loop centres; the two passes at the junction are judged from frames (sources/edit/coda.jpg): the lower-left to upper-right pass is the heavier, but the other is not a hairline')
# side by side
card = cv2.imread(CARD + '/ref/card.png'); card = cv2.resize(card, (960, 960), interpolation=cv2.INTER_CUBIC)
cv2.imwrite(CARD + '/side-by-side.jpg', np.hstack([card, np.full((960, 12, 3), 255, np.uint8), last]), [cv2.IMWRITE_JPEG_QUALITY, 88])
# ---------------- S128: film-wide cut register ----------------
sr = J('cells/stuck/register.json'); stuck_shots = sr['shots'] if isinstance(sr, dict) and 'shots' in sr else sr
P = J('cells/stuck/clock.json')['period_film_frames_24fps']
reg = []
def add(f0, f1, scale, what, source, rep): reg.append(dict(film_frames=[f0, f1 - 1], screen_frames=f1 - f0, screen_s=round((f1 - f0) / 24, 2), scale=scale, what=what, source=source, represented_time=rep))
for a, b, sc in [(0, 72, 'close'), (72, 146, 'wide'), (146, 231, 'close'), (231, 264, 'wide')]:
    add(a, b, sc, 'hand and pencil draw the ring', 'Caught Mapping (1940) cut-out + handmade line', 'continuous within the shot; 12 film frames stand for 26 at each of two re-plants (cuts at 72 and 146)')
for k, (r0, r1, sc, what) in enumerate([(0, 1, 'full-frame footage', 'the 1958 record, one revolution'), (1, 4, 'wide', 'ring turning under the pickup, three laps'), (4, 5, 'medium', 'hammer hand enters and holds'), (5, None, 'close', 'soft blow, dark lap, hard blow, escape')]):
    a = 264 + int(round(r0 * P)); b = 264 + int(round(r1 * P)) if r1 is not None else 600
    add(a, b, sc, what, '1958 record / 1938 pickup arm / 1942 hammer hand + line', f'revolutions {r0} to {r1 if r1 is not None else "end"} of the measured clock (period {P} film frames, unconfirmed: autocorrelation 0.20); cut-in error {round(abs((a - 264) - r0 * P), 2)} frame')
for a, b, sc in [(0, 50, 'close'), (50, 96, 'wide'), (96, 170, 'close'), (170, 236, 'wide'), (236, 312, 'close'), (312, 360, 'wide')]:
    add(600 + a, 600 + b, sc, 'skate lays the second loop; capture; change of foot; crossing', 'Winter in Den Haag (1922) cut-outs + line', 'continuous simulation time, one sim frame per film frame')
for a, b, t in J('cells/mend/ledger.json')['shots']:
    add(a, b + 1, 'wide' if t.startswith('whole') else 'close', t, 'Spider Engineers (1956) cut-outs + line', 'continuous; the growth rule advances one step per 2 film frames in the fourth shot')
add(1272, 1320, 'close', 'spider steps off the line and leaves the frame', 'Spider Engineers (1956) spider mattes + ink mask', 'continues from the handover')
add(1320, 1368, 'close travelling', 'camera goes back along the line to the crossing; no body', 'ink mask', 'no event time: a reading of the trace')
add(1368, 1440, 'whole sheet at card scale', 'line and paper only, held', 'ink mask', 'held')
# verify every registered cut against the picture (mean absolute frame difference at the cut vs its neighbours)
def mad(i): return float(np.abs(fr(i).astype(np.int16) - fr(i - 1).astype(np.int16)).mean())
for r in reg[1:]:
    c = r['film_frames'][0]; r['cut_frame_difference'] = round(mad(c), 2); r['difference_one_frame_before'] = round(mad(c - 1), 2)
holds = max(r['screen_s'] for r in reg)
# merge consecutive same-framing shots for the 6 s test: mend's last whole-sheet shot and nothing else share a framing across a cut
out['A2_register'] = dict(shots=len(reg), hard_cuts=len(reg) - 1, longest_shot_s=holds, longest_shot=[r for r in reg if r['screen_s'] == holds][0]['what'], dissolves=0,
                          cuts_weak_in_picture=[r['film_frames'][0] for r in reg[1:] if r['cut_frame_difference'] < 2 * max(0.3, r['difference_one_frame_before'])])
json.dump(dict(owner='editor, extending cells/stuck/register.json', clock='revolution of the 1958 record, measured by cell 2; unconfirmed beyond its stated error', shots=reg), open(CARD + '/build/register.json', 'w'), indent=1)
# ---------------- B4: distinct frames; still runs ----------------
d = np.array([0.0] + [mad(i) for i in range(1, 1440)])
still = d < 0.05; runs = []; s = None
for i in range(1440):
    if still[i] and s is None: s = i
    if (not still[i] or i == 1439) and s is not None: runs.append((s - 1, i - s + 1 + (1 if still[i] else 0))); s = None
out['B4_frames'] = dict(test='mean absolute difference between consecutive source frames below 0.05 of 255 counts as a repeated frame', repeated_frames_before_final_hold=int(still[:1368].sum()),
                        still_runs_longer_than_3=[(a, n) for a, n in runs if n > 3], distinct_frames=int((~still).sum()))
# shortest exact recurrence: any frame equal to an earlier frame within the last 48 (a loop) before the final hold
loops = 0
small = [cv2.resize(fr(i), (96, 96), interpolation=cv2.INTER_AREA).astype(np.int16) for i in range(1368)]
for i in range(24, 1368):
    for k in range(2, 24):
        if np.abs(small[i] - small[i - k]).mean() < 0.15 and not still[i - k + 1:i + 1].all(): loops += 1; break
out['B4_frames']['frames_equal_to_a_frame_2_to_23_earlier'] = loops
# ---------------- sound ----------------
x = rd(ED + '/film_dec.wav'); m = rd(ED + '/film_mix.wav')
hop = 4800; win = 24000; lv = [10 * np.log10(np.mean(x[i:i + win] ** 2) + 1e-12) for i in range(0, len(x) - win, hop)]
q = int(np.argmin(lv))
# offset after encode: cross-correlate decoded against the mix at three cues (the hard blow, the crossing, the break)
def lag(t):
    a = m[int(t * 48000) - 4800:int(t * 48000) + 9600]; best = None
    for L in range(-400, 401, 1):
        b = x[int(t * 48000) - 4800 + L:int(t * 48000) + 9600 + L]
        if len(b) != len(a): continue
        c = float(np.dot(a, b)); best = (c, L) if best is None or c > best[0] else best
    return best[1]
cues = {'hard blow (film frame 550)': 550 / 24, 'crossing (888)': 888 / 24, 'break (1059)': 1059 / 24}
out['sound'] = dict(evidence='measured on the track decoded from film.mp4; nothing was listened to', duration_s=round(len(x) / 48000, 3), quietest_half_second_dbfs=round(float(min(lv)), 1), quietest_at_s=round(q * hop / 48000, 1),
                    per_cell_min_dbfs={c: round(float(min(lv[int(a / 24 * 10):int(b / 24 * 10) - 5])), 1) for c, a, b in [('round', 0, 264), ('stuck', 264, 600), ('cross', 600, 960), ('mend', 960, 1272), ('coda', 1272, 1440)]},
                    encode_lag_samples={k: lag(t) for k, t in cues.items()}, note='the cell stems are laid sample-exact on the picture cuts (lengths asserted in film.py), so the cells own picture-to-sound offsets carry over; the encode lag above is added to them')
out['sound']['encode_lag_frames'] = {k: round(v / 2000, 3) for k, v in out['sound']['encode_lag_samples'].items()}
# ---------------- S015: the lamp, measured from the frames across the whole film ----------------
lamp = []
for i in range(1440):
    f_ = fr(i); gray = f_.mean(2); lamp.append(round(float(np.percentile(gray, 90)) / ((250 + 242 + 231) / 3), 4))
sl = J('state/lamp.json')['lamp']; a = np.array(lamp[311:600]); b = np.array(sl[47:336])
out['S015_lamp'] = dict(evidence='measured: 90th percentile of frame brightness over paper white, every frame (frames 264-310 are the full-frame record shot and are not lamp readings)',
    corr_with_state_lamp_in_cell_2=round(float(np.corrcoef(a, b)[0, 1]), 4), max_abs_difference_cell_2=round(float(np.abs(a - b).max()), 3),
    min_by_cell={c: round(float(min(lamp[s:e])), 3) for c, s, e in [('round', 0, 264), ('stuck', 311, 600), ('cross', 600, 960), ('mend', 960, 1272), ('coda', 1272, 1440)]},
    coda_min=round(float(min(lamp[1272:])), 3), at_cuts={str(c): [lamp[c - 1], lamp[c]] for c in (264, 600, 960, 1272)},
    note='the editor did not re-run the mapping: cell 3 computed its own lamp fall on the captured lap (see cells/cross/proof.md), cell 4 held 1.0 without importing the function (amendments.md), the coda is 1.0 by construction')
json.dump(dict(per_frame=lamp), open(CARD + '/build/lamp_film.json', 'w'))
# ---------------- the capture rule over the whole film ----------------
cap = J('state/capture.json'); th = cap['theta_c_deg']; hc = J('cells/cross/handover_cross.json'); hr = J('state/handover_round.json')
def capture_rule(angle_deg, theta_c=th): return 'capture' if angle_deg < theta_c else 'cross'
ev = [('pencil closing drag meets its first stroke (film 205-225)', hr['kink']['kink_deg'], 'capture', 'joins the old stroke and closes the ring'),
      ('soft blow (film ~500)', cap['derived_from']['soft']['theta_deg'], 'capture', 'needle falls back, one more lap'),
      ('hard blow (film 550)', cap['derived_from']['hard']['theta_deg'], 'cross', 'needle leaves across the groove wall'),
      ('skate, first return (film 733)', hc['capture']['angle_deg'], 'capture', 'carried round the second loop again'),
      ('second boot over the outgoing track (film 888)', hc['crossing']['angle_deg'], 'cross', 'goes straight across'),
      ('second boot meets the pencil ring (film 895)', hc['ring_capture']['angle_deg'], 'capture', 'glides along the ring line, then lifts')]
out['capture_rule'] = dict(theta_c_deg=th, events=[dict(event=e, angle_deg=round(a, 2), rule=capture_rule(a), on_screen=o, shown=s, agrees=capture_rule(a) == o) for e, a, o, s in ev])
out['capture_rule']['contradictions'] = sum(1 for e in out['capture_rule']['events'] if not e['agrees'])
out['capture_rule']['note'] = 'angles are the cells own measured or computed values; the pencil event was not decided by this rule when it was made (cell 1 predates theta_c) and is listed as a consistency check only. theta_c was derived on the earlier ring; the present ring would give 21.6 (amendments.md): every event falls the same way under either value.'
# ---------------- handovers ----------------
hs = J('state/handover_stuck.json'); lc = J('cells/cross/line_cross.json'); ls = J('cells/stuck/line_stuck.json'); hm = J('state/handover_mend.json'); fr_run = J('build/film_run.json')
ring = [q for q in J('state/line.json') if q.get('cell') == 'round']
out['handovers'] = [
 dict(cut=264, nib_out=[hr['nib']['x'], hr['nib']['y']], lamp=[lamp[263], lamp[311]], note='pencil lifted; cell 2 opens on the full-frame record, then the ring under the needle. STALE: cell 2 was rendered from the ring as it stood at 21:41; cell 1 rewrote the ring at 21:59 (larger, fewer and lighter knots). The ring seen in 311-599 is therefore not the ring seen in 0-263 and 600-1439. A rerun of cells/stuck/build/render.py against the present state/line.json stops with an IndexError at line 53 (the new line stops short of X and no longer overshoots); not repaired by the editor.'),
 dict(cut=600, nib_out=[hs['nib']['x'], hs['nib']['y']], nib_in=[lc[0]['x'], lc[0]['y']], gap_px=round(math.hypot(lc[0]['x'] - hs['nib']['x'], lc[0]['y'] - hs['nib']['y']), 1), heading_out_deg=hs['nib']['heading_deg'], lamp=[lamp[599], lamp[600]],
      note='the needle run-out root is 46 sheet px from the present ring line (cell 3 amendments); inked over by the crossing pass'),
 dict(cut=960, nib_out=[hc['nib']['x'], hc['nib']['y']], lamp=[lamp[959], lamp[960]], mask_continuity=J('cells/mend/continuity.json'), note='skate lifted at 919; cell 4 opens on the line alone'),
 dict(cut=1272, body_out=hm['nib']['body'], body_in='same point: the coda spider starts from state/handover_mend.json body and heading', lamp=[lamp[1271], lamp[1272]], note='cut from whole sheet to close; matte sequence restarts at source frame 398')]
# ---------------- one ink index for the film (B4/B5) ----------------
lm = J('cells/mend/line_mend.json'); rem = set(lm['removed_cross_samples'])
allink = []
for src, S in [('state/line.json', ring), ('cells/stuck/line_stuck.json', ls), ('cells/cross/line_cross.json', [q for k, q in enumerate(lc) if k not in rem]), ('cells/mend/line_mend.json', lm['samples'])]:
    for k, q in enumerate(S): allink.append(dict(q, film_i=len(allink), from_file=src))
missing = [q['film_i'] for q in allink if not q.get('nib_id') or 'frame' not in q]
json.dump(allink, open(CARD + '/build/line_film.json', 'w'))
M = np.zeros((2880, 2880), np.uint8); prev = None
for q in allink:
    p = (int(round(q['x'] * 16)), int(round(q['y'] * 16))); cv2.circle(M, p, int(round(q['width'] * 8)), 255, -1, cv2.LINE_AA, 4)
    if prev is not None and prev['from_file'] == q['from_file'] and prev.get('stroke') == q.get('stroke') and math.hypot(q['x'] - prev['x'], q['y'] - prev['y']) < 160:
        cv2.line(M, (int(round(prev['x'])), int(round(prev['y']))), (int(round(q['x'])), int(round(q['y']))), 255, max(1, int(round(min(q['width'], prev['width'])))), cv2.LINE_AA)
    prev = q
fm = cv2.imread(SRC + '/mend/final_mask.png', 0) > 127; MM = M > 127
out['line_index'] = dict(samples=len(allink), by_file={f: sum(1 for q in allink if q['from_file'] == f) for f in ['state/line.json', 'cells/stuck/line_stuck.json', 'cells/cross/line_cross.json', 'cells/mend/line_mend.json']},
    samples_without_nib_or_frame=len(missing), restamped_vs_final_mask_iou=round(float((fm & MM).sum() / (fm | MM).sum()), 4), final_mask_px_not_under_any_sample=round(float((fm & ~cv2.dilate(M, np.ones((25, 25), np.uint8)).astype(bool)).sum() / fm.sum()), 4),
    note='state/line.json itself still holds only cell 1 (cells 2-4 kept their ink in their own files and cell 4 proof stops if state/line.json changes); build/line_film.json is the merged index. The picture of the line in every shot is stamped by the cells from these files; the coda uses cell 4 final mask.')
# ---------------- coda body ----------------
cm = fr_run['coda_frames']
last_body = max([c['film'] for c in cm if c['body_px'] > 0] or [0])
out['B3_coda'] = dict(last_frame_with_any_photographic_pixel=last_body, frames_of_line_and_paper_only_at_end=1439 - last_body, spider_width_px=[min(c['body_w'] for c in cm[:30]), max(c['body_w'] for c in cm[:48])],
                      photographic_px_in_whole_sheet_coda_frames=0, distinct_spider_mattes_used=len(set(c['spider_src'] for c in cm if 'spider_src' in c)))
# ---------------- S198: one discriminating experiment ----------------
dm = cap['derived_from']; OM = 0.55; Z = 0.12; WALL = 30.0; Js, Jh = dm['soft']['J'], dm['hard']['J']
def needle(blows, gap=47):
    """the cell-2 needle model re-implemented from state/capture.json: lateral spring-damper in the groove; a blow adds lateral speed J; escape when the excursion passes the wall."""
    y = 0.0; v = 0.0; outc = []; sub = 50; t_blow = [10 + k * gap for k in range(len(blows))]; peak = 0.0; esc = None
    for f in range(10 + gap * len(blows) + 40):
        if f in t_blow:
            if esc is None and t_blow.index(f) > 0: outc.append(('capture', round(peak, 1)))
            v += blows[t_blow.index(f)]; peak = 0.0
        for _ in range(sub):
            a = -2 * Z * OM * v - OM * OM * y; v += a / sub; y += v / sub; peak = max(peak, abs(y))
            if abs(y) >= WALL and esc is None: esc = f; outc.append(('cross', WALL)); 
        if esc is not None: break
    if esc is None: outc.append(('capture', round(peak, 1)))
    return outc
orders = {'soft, hard (the film)': [Js, Jh], 'hard, soft (order reversed)': [Jh, Js], 'soft, soft (second blow no harder)': [Js, Js], 'hard alone': [Jh], 'soft x4 (persistence)': [Js] * 4}
res = {k: needle(v) for k, v in orders.items()}
out['S198'] = dict(weakest_claim='the second blow frees the needle because it is harder, not because it is the second (or the fourth-lap) blow',
    rivals=dict(H_force='outcome is decided by the blow speed against the capture threshold', H_order='the needle is freed on the second attempt whatever its force (a scripted release)'),
    predictions=dict(H_force='soft,soft -> never leaves; hard,soft -> leaves on the first; soft x4 -> never', H_order='soft,soft -> leaves on the second; hard,soft -> leaves on the second'),
    control='soft,soft from the same initial state (identical first blow)', result=res,
    verdict='H_force' if res['soft, soft (second blow no harder)'][-1][0] == 'capture' and res['hard, soft (order reversed)'][0][0] == 'cross' and all(o[0] == 'capture' for o in res['soft x4 (persistence)']) else 'undecided',
    soft_peak_matches_cell=[res['soft, soft (second blow no harder)'][0][1], dm['soft']['peak_excursion_px']],
    limits='run in the model only (re-implemented from the frozen parameters, 50 substeps per frame); the reversed and repeated orders are not rendered as picture, so on screen force and order remain confounded except through the visible wind-up and speed of the hammer (3.89 against 20.96 source px per frame, measured by cell 2). One gain in the model was hand-set by cell 2 so that the soft blow sits at 0.6 of critical.')
# ---------------- delivery ----------------
pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames', '-of', 'json', CARD + '/film.mp4'], capture_output=True, text=True)
out['A4_delivery'] = json.loads(pr.stdout)
json.dump(out, open(CARD + '/build/film_measures.json', 'w'), indent=1)
print(json.dumps({k: out[k] for k in ['B5_final_frame', 'A2_register', 'B4_frames', 'sound', 'S015_lamp', 'line_index', 'B3_coda']}, indent=1)[:6000]); print(json.dumps(out['capture_rule'])[:1500]); print(json.dumps(out['S198']['result']), out['S198']['verdict'])
