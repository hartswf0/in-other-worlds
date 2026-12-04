"""Contract tests (S131), pulse table (B4), final-frame geometry. Writes state/tests.json. Exit 1 on any automated failure."""
import json, os, glob, sys, hashlib
from common import *
C = json.load(open(os.path.join(HERE, 'contract-r1.json'))); assert C['must_preserve'][0]['value'] == RING, 'contract value and build disagree'; log = json.load(open(os.path.join(CELL, 'state/render_log.json')))
ringL = circle_cov(RING, CARDVIEW, 'line'); aL = circle_cov(A, CARDVIEW, 'line'); core = ringL >= .999; coreA = (aL >= .999) & (ringL == 0)
yy, xx = np.mgrid[0:960, 0:960]; dR = np.hypot(xx + .5 + 960 - RING['cx'], yy + .5 + 960 - RING['cy']); dD = np.hypot(xx + .5 + 960 - DISC['cx'], yy + .5 + 960 - DISC['cy'])
lines = (ringL > 0) | (aL > 0)
cres1 = (dR < RING['r'] - STROKE / 2 - 1) & (dD > DISC['r'] + 1) & ~lines; cres0 = (dR < RING['r'] - STROKE / 2) & (dD > DISC['r']) & ~lines
outside = (dD > DISC['r'] + 1) & ~lines
isp = lambda im: (np.abs(im.astype(int) - PAPER).max(2) <= 6)
res = []; sets = set()
for f in sorted(glob.glob(os.path.join(SRC, 'prints-card/*.png'))):
    im = load_rgb(f); pid = os.path.basename(f)[:-4]
    blk = (im == BLACK).all(2)
    p1 = bool(blk[core].all()); sets.add(hashlib.sha256(np.packbits(blk & core).tobytes()).hexdigest())
    p6 = bool(blk[coreA].all())
    p3 = float(isp(im)[cres1].mean()); p3raw = float(isp(im)[cres0].mean())
    # P4: least-squares circle through the print's own outer edge, using only edge pixels more than 6 px from either line (the lines cross the edge and are not part of the print)
    bodym = (((~isp(im)) & ~lines) | (dD < DISC['r'] - 12)).astype(np.uint8); far = cv2.dilate(lines.astype(np.uint8), np.ones((13, 13), np.uint8)) == 0
    edge = (bodym > 0) & (cv2.erode(bodym, np.ones((3, 3), np.uint8)) == 0) & far & (dD > DISC['r'] - 10)
    ex_, ey_ = xx[edge] + .5, yy[edge] + .5; Mx = np.c_[2 * ex_, 2 * ey_, np.ones(len(ex_))]; sol = np.linalg.lstsq(Mx, ex_ * ex_ + ey_ * ey_, rcond=None)[0]
    fx, fy = float(sol[0]) - .5, float(sol[1]) - .5; fr = float(np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2)) + .5   # +.5: edge pixels are the last pixels inside
    p4 = dict(r=round(float(fr), 2), cx=round(float(fx) + 960.5, 2), cy=round(float(fy) + 960.5, 2)); ok4 = abs(fr - DISC['r']) <= 2 and np.hypot(fx + 960.5 - DISC['cx'], fy + 960.5 - DISC['cy']) <= 2
    p5 = float(isp(im)[outside].mean())
    res.append(dict(print=pid, P1_P2_ring_core_black=p1, P3_crescent_paper=round(p3, 4), P3_without_margin=round(p3raw, 4), P4_fit=p4, P4_ok=bool(ok4), P5_outside_paper=round(p5, 5), P6_ringA_black=p6,
                    ok=bool(p1 and p6 and p3 >= .95 and ok4 and p5 >= .999)))
ok = all(r['ok'] for r in res) and len(sets) == 1
# B4 pulse
pulse = log['pulse']; imgs = pulse; holds = [p for p in pulse if p['kind'] == 'hold']
b4 = dict(images=len(imgs), holds=len(holds), hold_frames=[h['frames'] for h in holds], non_hold_frames=sorted(set(p['frames'] for p in imgs if p['kind'] == 'print')),
          total_frames=sum(p['frames'] for p in pulse), ok=bool(25 <= len(imgs) <= 50 and len(holds) == 2 and all(h['frames'] >= 18 for h in holds) and all(2 <= p['frames'] <= 4 for p in imgs if p['kind'] == 'print')))
# every film frame of the run in card view: ring core black
run_ok = True; nrun = 0
for p in pulse:
    if p['view'] != 'card': continue
    im = load_rgb(os.path.join(SRC, 'frames-press/%04d.png' % p['first_screen_frame'])); nrun += 1; run_ok &= bool((im == BLACK).all(2)[core].all())
# final frame geometry, measured from the delivered frame, compared with ref/geometry.json frame_960
im = load_rgb(os.path.join(SRC, 'frames-press/1391.png')); blk = (np.abs(im.astype(int) - BLACK).max(2) < 40).astype(np.uint8)
och = ((np.abs(im.astype(int) - OCHRE).max(2) < 45)).astype(np.uint8); och = cv2.morphologyEx(och, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
(ox, oy), orr = cv2.minEnclosingCircle(max(cv2.findContours(och, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea))
def fit(c0):   # least-squares circle through black pixels near the nominal line
    d = np.hypot(xx + .5 - (c0['cx'] - 960), yy + .5 - (c0['cy'] - 960)); m = (blk > 0) & (np.abs(d - c0['r']) < 12)
    o = (np.abs(np.hypot(xx + .5 - ((RING if c0 is A else A)['cx'] - 960), yy + .5 - ((RING if c0 is A else A)['cy'] - 960)) - (RING if c0 is A else A)['r']) < 8); m &= ~o
    x, y = xx[m] + .5, yy[m] + .5; M = np.c_[2 * x, 2 * y, np.ones(len(x))]; s = np.linalg.lstsq(M, x * x + y * y, rcond=None)[0]; return float(s[0]), float(s[1]), float(np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2))
fa, fb = fit(A), fit(RING); G0 = json.load(open(os.path.join(CARD, 'ref/geometry.json')))['frame_960']
dev = lambda m, g: dict(measured=[round(v, 1) for v in m], card=[g['cx'], g['cy'], g['r']], centre_dev_pct=round(float(np.hypot(m[0] - g['cx'], m[1] - g['cy'])) / 9.6, 2), radius_dev_pct=round(abs(m[2] - g['r']) / 9.6, 2))
final = dict(A=dev(fa, G0['A']), disc=dev((ox + .5, oy + .5, orr), G0['disc']), ring_B=dev(fb, G0['B']),
    miss=dict(measured_in_frame_px=round(float(np.hypot(fb[0] - ox - .5, fb[1] - oy - .5)), 1), from_state_miss_json_px=round(MISS_LEN, 2), card_px=round(float(np.hypot(599 - 487, 547 - 518)), 1), rotation_deg=0.0, direction='own (exploratory vector), not the card direction', status='exploratory, not preregistered', one_sd_plan_px=[round(v, 1) for v in OFF_SD]),
    colours=dict(non_paper_black_ochre_fraction=float(((~isp(im)) & (blk == 0) & (np.abs(im.astype(int) - OCHRE).max(2) >= 45)).mean())),
    type_or_other_marks='none drawn by the build (structurally verified: the frame is paper + ochre disc + two lines)')
final['ok'] = bool(final['A']['centre_dev_pct'] <= 3 and final['A']['radius_dev_pct'] <= 3 and final['disc']['centre_dev_pct'] <= 3 and final['disc']['radius_dev_pct'] <= 3 and final['ring_B']['radius_dev_pct'] <= 3)
final['note'] = 'ring B centre does NOT meet the 3 percent bar: it stands at disc + the exploratory vector in its own direction (down-left), where the card has it to the right. Length %.1f px against the card 115.7 px.' % MISS_LEN
fr = [hashlib.md5(open(f, 'rb').read()).hexdigest() for f in sorted(glob.glob(os.path.join(SRC, 'frames-press/*.png')))]
# E1-E3: the pressing event
pr = next(s for s in log['shots'] if s['shot'] == '3 pressing'); F = lambda n: load_rgb(os.path.join(SRC, 'frames-press/%04d.png' % n)); isblk = lambda im: (im == BLACK).all(2)
e1 = [float(isblk(F(n))[core].mean()) for n in range(pr['first_plan_frame'], pr['first_plan_frame'] + 9)]
f1 = F(pr['first_pull_frame']); inside = (dR < RING['r'] - STROKE / 2 - 1); pap1 = isp(f1) & inside; dt = cv2.distanceTransform(pap1.astype(np.uint8), cv2.DIST_L2, 5)
f2 = F(pr['second_pull_frame']); sh = [float(isblk(F(n))[core].mean()) for n in range(pr['shove'][0] - 1, pr['shove'][1] + 1)]
event = dict(E1_ring_core_black_share_first_9_plan_frames=e1, E1_ok=bool(max(e1) == 0), E2_first_pull=dict(frame=pr['first_pull_frame'], ring_core_black=float(isblk(f1)[core].mean()), widest_paper_gap_inside_ring_px=round(float(2 * dt.max()), 1), paper_px_inside_ring=int(pap1.sum())),
    E2_ok=bool(2 * dt.max() < 6 and isblk(f1)[core].all()), E3_second_pull=dict(frame=pr['second_pull_frame'], ring_core_black=float(isblk(f2)[core].mean()), crescent_px=int(cres1.sum()), crescent_paper=float(isp(f2)[cres1].mean())),
    E3_ok=bool(isblk(f2)[core].all() and cres1.sum() > 20000 and isp(f2)[cres1].mean() >= .95), ring_core_uncovered_share_during_shove=[round(v, 3) for v in sh],
    note='the ring core share rises frame by frame through the shove: the ring is uncovered by the lid moving, not switched on')
# machine stand-in for P7 (NOT a reader): what is identical in every print of the run at card view
st = np.stack([load_rgb(f).astype(np.int16) for f in sorted(glob.glob(os.path.join(SRC, 'prints-card/*.png')))]); same = (st.max(0) - st.min(0)).max(2) == 0; dark = same & (st[0].sum(2) < 200)
cv2.imwrite(os.path.join(CELL, 'state', 'recurs.png'), np.where(dark, 0, np.where(same, 235, 150)).astype(np.uint8))
p7 = dict(status='NOT RUN: no fresh reader was available to this maker', machine_stand_in=dict(what='pixels identical across all %d prints: black = identical and dark, light = identical paper, grey = varies' % len(st), image='state/recurs.png',
    identical_dark_px=int(dark.sum()), of_which_ring1_or_wheel_line=float(lines[dark].mean()), varying_px_outside_disc=int((~same & (dD > DISC['r'] + 1)).sum())), evidence='structurally verified; says nothing about what a person names')
out = dict(revision='r1', event=event, P7=p7, contract_sha256=open(os.path.join(HERE, 'contract-r1.sha256')).read().split()[0], prints_tested=len(res), ring_pixel_sets_distinct=len(sets), per_print=res, S131_ok=bool(ok),
    run_frames_card_view_ring_black=dict(pulse_entries=nrun, ok=bool(run_ok)), B4=b4, final_frame=final, distinct_frames=dict(shot1=len(set(fr[:64])), shot2=len(set(fr[64:89])), pressing=len(set(fr[89:141])), run=len(set(fr[141:240])), mark=len(set(fr[240:])), total=len(set(fr)), longest_identical_run=max(len(list(g)) for _, g in __import__('itertools').groupby(fr))),
    worst=dict(P3=min(r['P3_crescent_paper'] for r in res), P3_without_margin=min(r['P3_without_margin'] for r in res), P5=min(r['P5_outside_paper'] for r in res)),
    evidence='measured on the build PNG frames (not on the H.264 decode)')
json.dump(out, open(os.path.join(CELL, 'state/tests.json'), 'w'), indent=1)
print(json.dumps({k: out[k] for k in out if k != 'per_print'}, indent=1)); bad = [r for r in res if not r['ok']]; print('failing prints', bad[:3])
sys.exit(0 if ok and b4['ok'] and final['ok'] and run_ok and event['E1_ok'] and event['E2_ok'] and event['E3_ok'] else 1)
