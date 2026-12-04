#!/usr/bin/env python3
"""r1 audit of the editor's re-made parts (measured on the lossless build frames listed in state/edl.json).
Writes state/audit-r1.json and reader strips readers/r1-*.jpg (silent, textless; no reader was run)."""
import os, sys, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheetlib import *
import cell5 as c5
E = json.load(open(os.path.join(CARD, 'state/edl.json'))); T = E['frames_table']
def fr(k): return cv2.imread(os.path.join(CARD, T[k]['src']))[..., ::-1].astype(np.int16)
def linepx(im): return (im.sum(2) < 200)
def paperpx(im): return (np.abs(im - np.array(PAPER)).max(2) <= 6)
first = {c['cell']: c['film_first'] for c in E['cells']}; last = {c['cell']: c['film_last'] for c in E['cells']}
out = dict(checkpoint='r1', evidence='measured on build frames unless stated')
# 1. registration of the line picture across every join the editor made
joins = [('lift -> move 1-2', last['lift'], first['move 1-2']), ('move 1-2 -> put-back', last['move 1-2'], first['put-back']), ('put-back -> move 2-3', last['put-back'], first['move 2-3']),
         ('move 2-3 -> cover', last['move 2-3'], first['cover']), ('see-through -> tilt', last['see-through'], first['tilt']), ('tilt -> press plan', last['tilt'], first['press'] + 89)]
J = []
for nm, a, b in joins:
    A_, B_ = linepx(fr(a)), linepx(fr(b)); J.append(dict(join=nm, frames=[a, b], line_iou=round(float((A_ & B_).sum() / max(1, (A_ | B_).sum())), 3)))
out['ring_registration_at_joins'] = dict(rows=J, note='IoU of dark line pixels in the two frames either side. A move starts one step in, so its first frame is not identical to the frame before. tilt -> press plan compares the tilt hold with the first plan frame, where the arriving lid covers part of the picture.')
# 2. cell 2
L = json.load(open(os.path.join(CARD, 'state/cell2-r1.json')))['frames']
vis = [x['ring1_visible_px'] for x in L]; run = best = 0; bi = 0
for i, x in enumerate(L):
    run = run + 1 if (x['src'] is not None and x['ring1_visible_px'] == 0) else 0
    if run > best: best, bi = run, i
rest2 = [x for x in L if x['tag'].startswith('c cup 2 at rest')]
out['cell2'] = dict(window_src=[86, 119, 50], ring_width_fraction_of_frame=round(2 * RING['a'] / 50, 3), ring1_px=L[0]['ring1_px'],
    longest_run_cup_present_zero_line_px=dict(frames=best, film_frames=[first['put-back'] + bi - best + 1, first['put-back'] + bi]),
    cup2_at_rest_visible_fraction=dict(min=round(min(x['ring1_visible_px'] for x in rest2) / L[0]['ring1_px'], 3), max=round(max(x['ring1_visible_px'] for x in rest2) / L[0]['ring1_px'], 3), frames=len(rest2)),
    distinct_frames=len({x['sha'] for x in L}),
    reading='the return by reversal hides the ring; the forward set-down by hand leaves part of it showing, more as the wheel carries the cup round. This is NOT a measured miss: state/miss.json files 0.75 px, inside the scatter. The line shows because the cut-out stands where the footage has it and the ring stays where cup 1 left it.')
# 3. reserved absences in plan (pressing, run, mark)
P1 = first['press']; S = json.load(open(os.path.join(CARD, 'state/plan-r1.json')))
inB = c5.fillmask(dict(cx=c5.B['cx'], cy=c5.B['cy'], r=c5.B['r'] - 7)) > 0.99; inA = c5.fillmask(dict(cx=c5.A['cx'], cy=c5.A['cy'], r=c5.A['r'] - 7)) > 0.99
outD = c5.fillmask(dict(cx=c5.DISC['cx'], cy=c5.DISC['cy'], r=c5.DISC['r'] + 3)) < 0.01
lB = c5.vline(c5.B, c5.CARDVIEW) > 0.02; lA = c5.vline(c5.A, c5.CARDVIEW) > 0.02
cresB = inB & outD & ~lA; cresA = inA & outD & ~lB
rows = []
seg = S['segments']; pulse = {p['first']: p for p in seg[2]['pulse']}
closefr = set(); 
for p in seg[2]['pulse']:
    if p['view'] != 'card': closefr |= set(range(p['first'], p['first'] + p['frames']))
for loc in range(seg[1]['first'] + 25, S['n']):     # from the lift of the lid on (before it the lid, a tool in the act, lies over the place)
    if loc in closefr: continue
    im = fr(P1 + loc); pp = paperpx(im)
    lid = np.zeros((960, 960), bool)
    if loc < seg[1]['first'] + 31: lid = ~pp & ~((im[..., 0] - im[..., 2]) > 60)   # the lifting lid: grey photograph pixels are the tool
    rows.append((P1 + loc, float(pp[cresB & ~lid].mean()), float(pp[cresA & ~lid].mean())))
out['plan_reserved_absence'] = dict(frames=len(rows), min_paper_fraction_in_B_outside_disc=round(min(r[1] for r in rows), 4), min_paper_fraction_in_A_outside_disc=round(min(r[2] for r in rows), 4),
    excluded='the lid while it is in the act (film frames %d-%d: lies; %d-%d: lifting, its grey pixels excluded) and the x2 close frames of the run (not measured against a mask)' % (P1 + seg[1]['first'], P1 + seg[1]['first'] + 24, P1 + seg[1]['first'] + 25, P1 + seg[1]['first'] + 30),
    ring_B_on_every_plan_frame='drawn last, over lid, print and ochre, from film frame %d' % (P1 + seg[1]['first']))
# 4. last frame against the card
G = c5.G
out['last_frame_vs_card'] = dict(A=c5.A, disc=c5.DISC, B={k: round(float(v), 1) for k, v in c5.B.items()}, card_B=G['B'],
    B_centre_off_card_px=round(S['B_centre_off_card_px'], 1), B_centre_off_card_fraction_of_frame=round(S['B_centre_off_card_px'] / 960, 3),
    offset_in_disc_radii=round(S['vector_ring_minus_ochre_plan']['in_disc_radii'], 3), card_offset_in_disc_radii=0.47, camera_turn_deg=round(S['plan_affine']['camera_turn_deg'], 2))
# 5. distinct frames per segment; longest hold
D = []
for c in E['cells']:
    hs = [T[k]['sha256_pixels'] for k in range(c['film_first'], c['film_last'] + 1)]
    run = best = 1
    for a, b in zip(hs, hs[1:]): run = run + 1 if a == b else 1; best = max(best, run)
    D.append(dict(segment=c['cell'], frames=len(hs), distinct=len(set(hs)), longest_hold=best))
out['distinct_frames'] = D
json.dump(out, open(os.path.join(CARD, 'state/audit-r1.json'), 'w'), indent=1)
print(json.dumps(out, indent=1)[:3800])
# reader strips: every 6th frame, 8 per row, no text
def strip(a, b, step, name, cols=8, sz=240):
    t = [cv2.resize(cv2.imread(os.path.join(CARD, T[k]['src'])), (sz, sz), interpolation=cv2.INTER_AREA) for k in range(a, b + 1, step)]
    while len(t) % cols: t.append(np.full_like(t[0], 255))
    cv2.imwrite(os.path.join(CARD, 'readers', name), np.vstack([np.hstack(t[i:i + cols]) for i in range(0, len(t), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
strip(first['move 1-2'], first['cover'] + 6, 6, 'r1-cell2-with-moves.jpg')
strip(last['see-through'] - 6, E['frames'] - 1, 6, 'r1-tilt-and-press.jpg')
strip(0, E['frames'] - 1, 12, 'r1-film.jpg', cols=10, sz=192)
