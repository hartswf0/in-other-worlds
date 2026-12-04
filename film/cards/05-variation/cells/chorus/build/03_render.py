"""Render the cell from the score: frames -> sources/chorus/frames-out, trace.json (playback trace with frame hashes),
measurement layers (outline masks, wide) for the main run, the second selection seed, the detuned control and the zero-amplitude control."""
from draw import *
p = load_params(); corpus = load_corpus(); byid = {a['id']: a for a in corpus['assets']}
OUT = os.path.join(SRC, 'frames-out'); os.makedirs(OUT, exist_ok=True)
tr = compute(p, corpus); cov = []
for st in tr:
    im = render_frame(st, corpus, byid, p); cv2.imwrite(os.path.join(OUT, '%04d.png' % st['frame']), im[..., ::-1])
    st['sha'] = hashlib.sha256(im.tobytes()).hexdigest(); st['filled_bodies'] = 1
json.dump(dict(cell='chorus', global_frames=[G0, G0 + NF], corpus_version=corpus['version'], params=p, reunion_frame=reunion_frame(p),
               trace_sha_without_frame_hashes=trace_sha(compute(p, corpus)), frames=tr), open(os.path.join(CELL, 'trace.json'), 'w'))
# ---- measurement layers
def masks(pp, collapse=True):
    t = compute(pp, corpus, collapse); return t, [outline_mask(st, corpus, byid) for st in t]
runs = {'main': p, 'seed2': dict(p, select_seed=p['select_seed'] + 1), 'detuned': dict(p, rate_B=2.07), 'zero': dict(p, field_amp=0.0)}
M = {}
for n, pp in runs.items():
    t, m = masks(pp, collapse=(n != 'detuned')); M[n] = dict(cov=[int(x.sum()) for x in m])
    if n in ('main', 'seed2'): np.savez_compressed(os.path.join(SRC, 'masks_%s.npz' % n), m=np.packbits(np.array(m), axis=None))
    json.dump(t, open(os.path.join(SRC, 'trace_%s.json' % n), 'w'))
json.dump(M, open(os.path.join(SRC, 'coverage.json'), 'w'))
# ---- paired strips (silent, textless): locked over detuned; field over zero-amplitude control
def strip(pp, frames, collapse, cam):
    t = compute(pp, corpus, collapse); return np.hstack([cv2.resize(render_frame(t[f], corpus, byid, pp, cam=cam), (320, 320), interpolation=cv2.INTER_AREA) for f in frames])
Fr = reunion_frame(p); cam = cam_of('field', p)
fa = [Fr - 20, Fr - 12, Fr - 6, Fr - 3, Fr, Fr + 4]; cv2.imwrite(os.path.join(CELL, 'strip_locked_vs_detuned.jpg'), np.vstack([strip(p, fa, False, cam), strip(runs['detuned'], fa, False, cam)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
fb = [40, 70, 100, 122, 140, 160]; cv2.imwrite(os.path.join(CELL, 'strip_field_vs_zero.jpg'), np.vstack([strip(p, fb, True, cam), strip(runs['zero'], fb, True, cam)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
fc = [26, 44, 62, 80, 98, 106, 116, 134, 152, 170, 186, 214]; t = tr
cv2.imwrite(os.path.join(CELL, 'strip.jpg'), np.vstack([np.hstack([cv2.resize(cv2.imread(os.path.join(OUT, '%04d.png' % f)), (320, 320), interpolation=cv2.INTER_AREA) for f in fc[i:i + 6]]) for i in (0, 6)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print('rendered', len(tr))
