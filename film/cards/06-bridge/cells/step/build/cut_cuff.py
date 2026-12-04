"""Cut two trouser prints from clip f97abd9f, one per leg, each with its creases and turn-up (repair r1; replaces the flat r0 cuff).
  L (trailing leg): source frame 131, the hand-set polygon cells A and D use for their trouser print (so the walker keeps his cloth across the cuts).
  R (leading leg): the same polygon on source frame 130, the only other frame in which that polygon holds cloth alone (measured: under 10 percent dark pixels only in frames 130 and 131).
  A first try at the other trouser leg (frame 190, polygon x brightness matte) failed: the matte kept a sliver. Not used.
  Polygon cut, antialiased at 4x; no grabCut is needed for a straight-edged print.
cv2 only. SAM 2 is not installed and is not used."""
import cv2, numpy as np, os, json, hashlib
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); S = os.path.join(C, '..', '..', 'sources', 'bank', 'shoes')
SPEC = dict(R=dict(frame=130, poly=[(146, 4), (198, 4), (198, 96), (197, 139), (145, 139), (144, 100)], thresh=None, hem=(171.5, 138.0)),
            L=dict(frame=131, poly=[(146, 4), (198, 4), (198, 96), (197, 139), (145, 139), (144, 100)], thresh=None, hem=(171.5, 138.0)))
out = {}
for k, sp in SPEC.items():
    im = cv2.imread(os.path.join(S, '%04d.png' % sp['frame'])); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    m = np.zeros((240 * 4, 320 * 4), np.uint8); cv2.fillPoly(m, [np.round(np.array(sp['poly'], float) * 4).astype(np.int32)], 255); a = cv2.resize(m, (320, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
    if sp['thresh']:
        b = (g > sp['thresh']).astype(np.uint8); b[a < 128] = 0; n, lab, stats, _ = cv2.connectedComponentsWithStats(b); b = (lab == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
        b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); b = cv2.morphologyEx(b, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); a = np.minimum(a, cv2.GaussianBlur(b.astype(np.float32) * 255, (0, 0), 0.6))
    ys, xs = np.where(a > 8); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    rgba = np.dstack([im[y0:y1, x0:x1], a[y0:y1, x0:x1].astype(np.uint8)]); p = os.path.join(C, 'layers', 'cuff_%s_%04d.png' % (k, sp['frame'])); cv2.imwrite(p, rgba)
    cv2.imwrite(os.path.join(C, 'layers', 'cuff_%s_%04d_matte.png' % (k, sp['frame'])), rgba[:, :, 3])
    out[k] = dict(file=os.path.basename(p), source_frame=sp['frame'], clip='f97abd9f-8945-512b-adb5-dbf462ac3a40', crop=[int(x0), int(y0), int(x1), int(y1)], polygon=sp['poly'], brightness_threshold=sp['thresh'],
                  hem_pivot=[sp['hem'][0] - float(x0), sp['hem'][1] - float(y0)], sha256=hashlib.sha256(open(p, 'rb').read()).hexdigest(), grey_std=float(g[a > 200].std()))
json.dump(out, open(os.path.join(C, 'layers', 'cuff.json'), 'w'), indent=1); print(json.dumps({k: (v['crop'], v['grey_std']) for k, v in out.items()}))
