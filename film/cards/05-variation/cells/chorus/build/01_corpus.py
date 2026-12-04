"""S129: build the versioned corpus of pose assets from cells 1-3 (no copies: paths + sha1 of the files as they are on disk now).
Each asset: id, source cell, path, sha1, src clip, src frame, phase (0..1 of the flight cycle 300->kR), orientation tag, axis, length, pivot."""
import os, sys, json, math, hashlib, glob
import numpy as np, cv2
from score import *
CELLS = os.path.join(CARD, 'cells'); p = PARAMS; assets = []
def sha(path): return hashlib.sha1(open(path, 'rb').read()).hexdigest()
def alpha_of(path, mirrored):
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED); a = im[..., -1]; return a[:, ::-1] if mirrored else a
def measure(a):
    ys, xs = np.nonzero(a > 127); c = np.array([xs.mean(), ys.mean()]); d = np.stack([xs, ys], 1) - c
    w, v = np.linalg.eigh(np.cov(d.T)); ax = v[:, 1]; pr = d @ ax
    return c, math.degrees(math.atan2(ax[1], ax[0])) % 180.0, float(pr.max() - pr.min())
def tag(axis): return 'upright' if 60 <= axis <= 120 else ('flat' if axis < 25 or axis > 155 else 'tilted')
# cell 1: every flight cut-out 300..kR of the run-1 trace (FORAGED 55c605ed, mirrored on stage)
for k in sorted(kit.BY_K):
    if not (p['k0'] <= k <= p['kR']): continue
    t = kit.BY_K[k]; path = os.path.join(CELLS, 'as-it-was', t['sprite']); a = alpha_of(path, True); c, ax, L = measure(a)
    assets.append(dict(id='c1-' + t['id'], source='c1', cell='as-it-was', path=os.path.relpath(path, CARD), sha1=sha(path), clip='55c605ed', src_frame=k, mirrored=True,
                       phase=round((k - p['k0']) / (p['kR'] - p['k0']), 5), orientation=tag(ax), axis_deg=round(ax, 2), length_px=round(L, 1), pivot=[round(c[0], 2), round(c[1], 2)]))
# cell 2: the ten decoded poses (same footage, already flipped by cell 2)
for path in sorted(glob.glob(os.path.join(CELLS, 'let-go', 'layers', 'pose_*.png'))):
    k = int(os.path.basename(path)[5:8])
    if not (p['k0'] <= k <= p['kR']): continue
    a = alpha_of(path, False); c, ax, L = measure(a)
    assets.append(dict(id='c2-pose-%d' % k, source='c2', cell='let-go', path=os.path.relpath(path, CARD), sha1=sha(path), clip='55c605ed', src_frame=k, mirrored=False,
                       phase=round((k - p['k0']) / (p['kR'] - p['k0']), 5), orientation=tag(ax), axis_deg=round(ax, 2), length_px=round(L, 1), pivot=[round(c[0], 2), round(c[1], 2)]))
# cell 3: the boys' flight lines only (FORAGED 652e9a2d); phase = position within the boy's flight line, mapped into bins 2..9
eng = json.load(open(os.path.join(CELLS, 'other-bodies', 'engine.json')))
for lid in ('L-A3', 'L-B3', 'L-C3'):
    L_ = eng['lines'][lid]; fr = L_['src_frames']
    for j, k in enumerate(fr):
        path = os.path.join(CELLS, 'other-bodies', 'layers', 'boys', '%s_%03d.png' % (L_['boy'], k))
        if not os.path.exists(path): continue
        a = alpha_of(path, False); n, lab, stt, _ = cv2.connectedComponentsWithStats((a > 127).astype(np.uint8))
        if n < 2: continue
        big = stt[1:, 4].max(); frac = big / float((a > 127).sum())
        if frac < 0.9: continue                      # reject mattes that are not one body (spray, plank fragments)
        c, ax, L = measure(a); ph = 2 / 12.0 + (j + 0.5) / len(fr) * (8 / 12.0)
        assets.append(dict(id='c3-%s-%03d' % (L_['boy'], k), source='c3', cell='other-bodies', path=os.path.relpath(path, CARD), sha1=sha(path), clip='652e9a2d', src_frame=k, mirrored=False,
                           phase=round(ph, 5), orientation=tag(ax), axis_deg=round(ax, 2), length_px=round(L, 1), pivot=[round(c[0], 2), round(c[1], 2)], line=lid))
regions = {}
for n, a, z in REGIONS:
    pts = np.array([arc(p['k0'] + (b / 12.0) * (p['kR'] - p['k0'])) for b in range(a, z + 1)])
    regions[n] = dict(bins=[a, z], screen_box_wide=[round(float(pts[:, 0].min() - 70)), round(float(pts[:, 1].min() - 70)), round(float(pts[:, 0].max() + 70)), round(float(pts[:, 1].max() + 70))], weights=WEIGHTS[n])
man = dict(assets=assets, regions=regions, rule='see build/score.py select()', note='paths are relative to the card folder; assets are read in place, not copied')
man['version'] = hashlib.sha1(json.dumps([(a['id'], a['sha1']) for a in assets]).encode()).hexdigest()[:12]
json.dump(man, open(os.path.join(CELL, 'corpus.json'), 'w'), indent=0)
from collections import Counter
print('corpus', man['version'], Counter(a['source'] for a in assets), Counter(a['orientation'] for a in assets))
