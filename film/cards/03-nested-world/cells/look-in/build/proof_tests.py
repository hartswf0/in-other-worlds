"""Proof tests for cell look-in (B5, S117, S122, reserved zone). Writes logs/proof_results.json and shot_record.json."""
import json, os, copy, hashlib, math, subprocess, sys
import numpy as np, cv2
from config import *
import render
out = {}
base_ix = json.load(open(SPAN_INDEX))
R = render.Renderer(copy.deepcopy(base_ix))
plog = json.load(open(os.path.join(LOGS, 'plane_log.json')))

# ---------------- B5 ----------------
samples = list(range(18, 230, 4))
worst = 0; rows = []; viol = 0; checked_px = 0
ZS = dict(PL)
for f in samples:
    im, info = R.frame(f)
    cy, cz = R.cam[f]
    own = info['owner']
    for n, p in info['planes'].items():
        if n == 'AP_frame': continue
        idx = info['names'].index(n) if n in info['names'] else None
        if idx is None: continue
        ys, xs = np.nonzero(own == idx)
        if len(xs) < 50: continue
        expect_s = F / (PL[n]['z'] - cz)                      # recomputed here, not read from the renderer
        c = (P[0], P[1] - expect_s * (PL[n]['Y'] - cy))
        d = np.hypot(xs - c[0], ys - c[1])
        r_exp = expect_s * PL[n]['W_out']
        # the outer edge must be visible inside the frame and not hidden by a nearer plane to be measured
        if r_exp < 100 or d.max() < r_exp - 1.5: continue
        edge_in_frame = (c[0] - r_exp > 2 or c[0] + r_exp < W - 2 or c[1] - r_exp > 2 or c[1] + r_exp < H - 2)
        if not edge_in_frame: continue
        meas_s = (d.max() + 0.25) / PL[n]['W_out']
        err = abs(meas_s - expect_s) / expect_s
        rows.append(dict(frame=f, plane=n, expected_scale=round(expect_s, 3), measured_scale=round(meas_s, 3), err_pct=round(100 * err, 3)))
        worst = max(worst, err)
    # occlusion: owner must be the nearest covering plane
    zmap = np.full((H, W), 1e9); who = np.zeros((H, W), np.uint8)
    for n, m in info['cover'].items():
        z = PL[n]['z']; i = info['names'].index(n)
        nearer = m & (z < zmap)
        zmap[nearer] = z; who[nearer] = i
    viol += int((who != own).sum()); checked_px += int(sum(m.sum() for m in info['cover'].values()))
out['B5'] = dict(scale_samples=len(rows), worst_err_pct=round(100 * worst, 3), pass_1pct=bool(worst < 0.01 and len(rows) > 20),
                 occlusion_violations=viol, covered_px_checked=checked_px, rows=rows[::6])
# reveal: when the face plane first has visible pixels and how many frames it is alive / large
vis = []; src_frames = set(); big = 0; papercut = 0
for row in plog:
    if row['shot'] != 'B': continue
    f = row['frame']
    im, info = R.frame(f) if f % 1 == 0 else (None, None)
    a = int((info['owner'] == info['names'].index('F')).sum()) if 'F' in info['names'] else 0
    full = a >= 0.98 * math.pi * row['planes']['M']['r_in'] ** 2
    vis.append((f, a, full))
    if a > 0: src_frames.add(row['planes']['F']['src_frame'])
    if full and row['planes']['M']['r_in'] * 2 >= 320: big += 1
    if full and not any(n in row['planes'] for n in ('R1', 'R2', 'R3')): papercut += 1
out['reveal'] = dict(first_frame_face_partly_seen=next(f for f, a, u in vis if a > 0), first_frame_face_wholly_seen=next(f for f, a, u in vis if u),
                     distinct_face_source_frames_seen=len(src_frames), frames_glass_diameter_ge_third_of_frame=big,
                     frames_mirror_alone_on_paper_as_paper_cut=papercut)
capsrc = sorted({r['planes']['FC']['src_frame'] for r in plog if r['shot'] == 'C'})
out['cap'] = dict(distinct_source_frames_in_shot_C=len(capsrc), source_interval=[capsrc[0], capsrc[-1]])

# ---------------- S117 ----------------
tf = [5, 60, 100, 130, 150, 200, 235]
base = {f: R.frame(f) for f in tf}
ix2 = copy.deepcopy(base_ix); ix2['spans']['S_face']['in_frame'] += 9; ix2['spans']['S_face']['out_frame'] += 9
R2 = render.Renderer(ix2); res = {}
for f in tf:
    im2, info2 = R2.frame(f); im, info = base[f]
    ch = np.any(im != im2, axis=2)
    ap = info.get('aperture_any', np.zeros((H, W), bool))
    res[f] = dict(changed_px=int(ch.sum()), changed_outside_aperture=int((ch & ~ap).sum()))
out['S117_inpoint'] = dict(change='S_face in_frame 40 -> 49', frames=res,
    pass_=bool(all(v['changed_outside_aperture'] == 0 for v in res.values()) and res[100]['changed_px'] > 0 and res[130]['changed_px'] > 0
               and res[5]['changed_px'] == 0 and res[150]['changed_px'] == 0 and res[200]['changed_px'] == 0))
ix3 = copy.deepcopy(base_ix); ix3['spans']['S_face']['permission']['status'] = 'revoked'
R3 = render.Renderer(ix3); res = {}
os.makedirs(os.path.join(SRC, 'tests'), exist_ok=True)
for f in (100, 130, 200):
    im3, info3 = R3.frame(f); im, info = base[f]
    ap = info3['aperture_full'] if f < 138 else np.zeros((H, W), bool)
    paper = np.all(im3 == np.array(PAPER[::-1], np.uint8), axis=2)
    res[f] = dict(aperture_px=int(ap.sum()), aperture_non_paper_px=int((ap & ~paper).sum()),
                  rim_still_drawn=bool('M' in info3['names']), changed_vs_baseline_px=int(np.any(im != im3, axis=2).sum()))
    cv2.imwrite(os.path.join(SRC, 'tests', 'revoked_%04d.png' % f), im3)
out['S117_revoke'] = dict(change='S_face permission revoked', frames=res, refusals_logged=len(R3.refusals), first_refusal=R3.refusals[0] if R3.refusals else None,
    pass_=bool(res[100]['aperture_non_paper_px'] == 0 and res[130]['aperture_non_paper_px'] == 0 and res[200]['changed_vs_baseline_px'] == 0 and len(R3.refusals) > 0))
# resolvability of every transclusion edge, by hash
edges = []
for e in base_ix['edges']:
    s = base_ix['spans'][e['span']]; d = base_ix['documents'][s['doc']]
    h = hashlib.sha256(open(d['path'], 'rb').read()).hexdigest()
    try: R.resolve(e['span'], 0); R.resolve(e['span'], s['out_frame'] - s['in_frame'] - 1); ok = True
    except render.Refused as ex: ok = False
    edges.append(dict(edge=e['id'], host=e['host'], span=e['span'], doc_hash_matches=h == d['sha256'], first_and_last_address_resolve=ok))
out['S117_resolve'] = dict(edges=edges, pass_=all(x['doc_hash_matches'] and x['first_and_last_address_resolve'] for x in edges),
                           files_opened_for_pixels=sorted(base_ix['documents'][k]['path'] for k in R._docs))

# ---------------- S122: shot record ----------------
def fh(f): return hashlib.sha256(open(os.path.join(FRAMES, '%04d.png' % f), 'rb').read()).hexdigest()[:16]
L = R.lens(); docs = base_ix['documents']
def interval(span, a, b):
    s = base_ix['spans'][span]; d = docs[s['doc']]
    return dict(span=span, doc=s['doc'], sha256=d['sha256'], title=d['title'], year=d['year'], source_frames=[a, b],
                clip_seconds=[round(a / SRC_FPS, 3), round(b / SRC_FPS, 3)],
                film_seconds=[round(d['clip_start_s'] + a / SRC_FPS, 3), round(d['clip_start_s'] + b / SRC_FPS, 3)], source_url=d['source_url'])
def srcs(shot, plane): 
    v = [r['planes'][plane]['src_frame'] for r in plog if r['shot'] == shot and plane in r['planes']]; return min(v), max(v)
rec = dict(
 note='Depicted apparatus (what the archive footage shows) is recorded separately from production apparatus (what made this clip). Camera operators of the archive films are not known here: unknown.',
 shots=[
  dict(id='A', film_frames=[0, 18], depicted_apparatus='a round port / lens housing with concentric rings; a truck wheel seen through it', camera_operator='unknown (archive)',
       source_interval=interval('S_port', *srcs('A', 'AP_frame')), edits=['crop square x33..273', 'scale 4.0 cubic', 'hard cut out'], render=dict(first=fh(0), last=fh(17))),
  dict(id='B', film_frames=[18, 138], depicted_apparatus='the port rings (three annuli); a round hand mirror with a face in its glass', camera_operator='unknown (archive)',
       source_interval=[interval('S_ring_R1', 270, 270), interval('S_ring_R2', 270, 270), interval('S_ring_R3', 270, 270), interval('S_rim', 60, 60), interval('S_face', *srcs('B', 'F'))],
       edits=['rings: annular crop of one sector each, mirror-repeated round the measured centre (collage; seams are part of the cut-out)',
              'rim: annular crop r114..126', 'face: disc crop r114, re-centred per frame by measured ECC translation of the rim',
              'each cut-out placed on a plane (z in config.PL) and projected by s = f/(z - cz)', 'the mirror stands as a paper cut on paper once the rings have left',
              'hard cut out: the glass content changes from S_face to S_box'], render=dict(first=fh(18), last=fh(137))),
  dict(id='C', film_frames=[138, 230], depicted_apparatus='a wooden box camera, its dark lens, a hand, a white lens cap', camera_operator='unknown (archive)',
       source_interval=interval('S_box', *srcs('C', 'FC')),
       edits=[dict(op='time', detail='source frame = 212 + round(k * 29.97 / 24); no retiming, frames dropped not blended'),
              dict(op='crop', detail='disc of screen radius 372 px about the measured cap centre (%.1f, %.1f) source px' % (L['cx'], L['cy'])),
              dict(op='scale', detail='anisotropic: x %.4f, y %.4f at rest, so the measured cap bounding ellipse (rx %.1f, ry %.1f) maps to radius %.1f' % (RAD[3] / L['rx'], RAD[3] / L['ry'], L['rx'], L['ry'], RAD[3]), declared_departure='vertical squeeze of %.1f percent relative to x' % (100 * (1 - L['rx'] / L['ry']))),
              dict(op='matte', detail='analytic disc alpha, 1 px edge; seen through the hole in the mirror sheet while the sheet is in front of the camera'),
              dict(op='plane', detail='z = %.2f, world radius %.3f; camera runs from z %.2f to %.2f in 16 frames and stops' % (PL['FC']['z'], PL['FC']['W_out'], R.cam[138][1], R.cam[229][1])),
              dict(op='cut', detail='hard cut at film frame 230 to the rest figure; cap disc -> paper middle at (%.1f, %.1f) r %.1f' % (CX, CYS[3], RAD[3]))],
       render=dict(first=fh(138), last=fh(229), frames_dir='frames-render/0138..0229.png')),
  dict(id='D', film_frames=[230, 240], depicted_apparatus=None, source_interval=None, edits=['handmade: four flat discs from ref/geometry.json'], render=dict(first=fh(230), last=fh(239))),
 ],
 production_apparatus=dict(renderer='build/render.py', index='build/span_index.json', camera='virtual pinhole, f=960 px, principal point (%.1f, %.1f)' % P,
                           segmentation='analytic annulus/disc mattes and cv2 ECC tracking; no SAM model installed, GrabCut not needed for round apertures',
                           encoder='ffmpeg libx264 crf 16 yuv420p, aac 160k', python=sys.version.split()[0], cv2=cv2.__version__, maker='one agent (maker of cell look-in); critic and reader run separately'))
json.dump(rec, open(os.path.join(CELL, 'shot_record.json'), 'w'), indent=1)
# trace check: rebuild a capped-lens frame from the record alone and compare with the rendered frame
f = 215; k = f - 138; sf = 212 + int(round(k * SRC_FPS / FPS))
cap = cv2.VideoCapture(docs['7102b861']['path']); cap.set(cv2.CAP_PROP_POS_FRAMES, 0); fr = None
for i in range(sf + 1): ok, fr = cap.read()
sx, sy = RAD[3] / L['rx'], RAD[3] / L['ry']
M = np.array([[sx, 0, P[0] - sx * L['cx']], [0, sy, P[1] - sy * L['cy']]], np.float32)
wr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(float)
ren = cv2.imread(os.path.join(FRAMES, '%04d.png' % f)).astype(float)
yy, xx = np.mgrid[0:H, 0:W]; inside = np.hypot(xx - P[0], yy - P[1]) < 370; outside = np.hypot(xx - P[0], yy - P[1]) > 374
out['S122_trace'] = dict(film_frame=f, source_frame=sf, mean_abs_diff_inside_disc=float(np.abs(wr - ren)[inside].mean()),
                         outside_disc_non_paper_px=int((np.abs(ren - np.array(PAPER[::-1]))[outside].max(axis=1) > 0).sum()))
out['S122_trace']['pass_'] = bool(out['S122_trace']['mean_abs_diff_inside_disc'] < 1.0 and out['S122_trace']['outside_disc_non_paper_px'] == 0)

# ---------------- the cut and the reserved zones ----------------
def audit(im):
    d = np.abs(im.astype(int) - np.array(PAPER[::-1])).max(axis=2) > 6
    mid = np.hypot(xx - CX, yy - CYS[3]) < RAD[3] - 2
    hol = (np.hypot(xx - CX, yy - CYS[1]) < RAD[1] - 2) & (np.hypot(xx - CX, yy - CYS[2]) > RAD[2] + 2)
    return int((d & mid).sum()), int((d & hol).sum())
pre = [audit(cv2.imread(os.path.join(FRAMES, '%04d.png' % f))) for f in range(230, 240)]
dec = os.path.join(SRC, 'tests', 'dec'); os.makedirs(dec, exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(CELL, 'clip.mp4'), '-start_number', '0', os.path.join(dec, '%04d.png')], check=True)
post = [audit(cv2.imread(os.path.join(dec, '%04d.png' % f))) for f in range(230, 240)]
a = cv2.imread(os.path.join(FRAMES, '0229.png'))
g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); near = np.hypot(xx - P[0], yy - P[1]) < 150
capm = (g > 185) & near; n, lab, st, cen = cv2.connectedComponentsWithStats(capm.astype(np.uint8))
b = max(range(1, n), key=lambda i: st[i, 4]); capm = lab == b
disc = np.hypot(xx - CX, yy - CYS[3]) < RAD[3]
out['cut'] = dict(reserved_bad_px_rendered_middle_hollow=[int(sum(p[0] for p in pre)), int(sum(p[1] for p in pre))],
                  reserved_bad_px_decoded_mp4_middle_hollow=[int(sum(p[0] for p in post)), int(sum(p[1] for p in post))],
                  cap_centroid=[float(cen[b][0]), float(cen[b][1])], middle_centre=[CX, CYS[3]], cap_equiv_radius=float(math.sqrt(st[b, 4] / math.pi)), middle_radius=RAD[3],
                  cap_vs_middle_iou=float((capm & disc).sum() / (capm | disc).sum()), cap_mean_bgr=[float(v) for v in a[capm].mean(axis=0)])
json.dump(out, open(os.path.join(LOGS, 'proof_results.json'), 'w'), indent=1)
for k, v in out.items(): print(k, json.dumps({a: b for a, b in v.items() if a not in ('rows', 'edges', 'files_opened_for_pixels')})[:900])
