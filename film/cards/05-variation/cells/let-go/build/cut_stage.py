"""Cut the mast (frame 340 + lower section of frame 360), the attendant (48 frames, 600-788 step 4) and the run-1 splash
(frames 530-600 step 2) out of 55c605ed. Threshold + cv2.grabCut + feathered alpha. No SAM. Flipped horizontally like the diver."""
import cv2, numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '../../../sources/let-go'))
for d in ('mast', 'att', 'splash'): os.makedirs(SRC + '/' + d, exist_ok=True)
R = lambda k: cv2.imread(SRC + '/raw/f%04d.png' % k)
def up(crop, a, s=4, blur=1.4):
    big = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    ab = cv2.GaussianBlur(cv2.resize(a.astype(np.float32), None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR), (0, 0), blur)
    return np.dstack([big, (np.clip((ab - 0.35) / 0.3, 0, 1) * 255).astype(np.uint8)])[:, ::-1]
meta = {}
# ---- mast
def mastpiece(k, x0, x1, y0, y1):
    f = R(k); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    bg = cv2.medianBlur(g, 61).astype(np.int16); m = ((bg - g) > 22).astype(np.uint8); m[:, :x0] = 0; m[:, x1:] = 0; m[:y0] = 0; m[y1:] = 0
    return f, m
f, m = mastpiece(340, 262, 305, 0, 240); ys, xs = np.nonzero(m); print('mast340 bbox', xs.min(), xs.max(), ys.min(), ys.max())
x0, x1 = xs.min() - 2, xs.max() + 3; top = ys.min()
p1 = up(f[top:240, x0:x1], m[top:240, x0:x1])
f2, m2 = mastpiece(360, 268, 315, 0, 240); ys2, xs2 = np.nonzero(m2); print('mast360 bbox', xs2.min(), xs2.max())
cv2.imwrite(SRC + '/mast/mast_a.png', p1)
xa, xb = xs2.min() - 2, min(320, xs2.max() + 3); p2 = up(f2[150:240, xa:xb], m2[150:240, xa:xb]); cv2.imwrite(SRC + '/mast/mast_b.png', p2)
g340 = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
meta['mast'] = dict(a_src=[int(x0), int(top), int(x1), 240], frame_a=340, frame_b=360, b_src=[int(xa), 150, int(xb), 240])
# ---- attendant
ref = R(640); tpl = ref[58:112, 153:194]; box0 = (150, 54, 48, 124)      # x,y,w,h in frame 640
att = {}
for i, k in enumerate(range(600, 696, 2)):
    f = R(k); res = cv2.matchTemplate(f, tpl, cv2.TM_CCOEFF_NORMED); _, sc, _, loc = cv2.minMaxLoc(res)
    dx, dy = loc[0] - 153, loc[1] - 58; x, y, w, h = box0[0] + dx, box0[1] + dy, box0[2], box0[3]
    x = max(1, x); y = max(1, y); w = min(w, 319 - x); h = min(h, 239 - y)
    # hand-drawn body polygon (drawn on frame 640 at 3x, moved with the template match), refined by grabCut inside it
    P = np.array([(161,59),(173,59),(177,74),(190,83),(194,112),(187,126),(185,173),(159,173),(158,126),(153,112),(155,83),(163,75)], np.int32) + (dx, dy)
    poly = np.zeros((240, 320), np.uint8); cv2.fillPoly(poly, [P], 1)
    gc = np.where(cv2.dilate(poly, np.ones((5, 5), np.uint8)) > 0, cv2.GC_PR_BGD, cv2.GC_BGD).astype(np.uint8)
    gc[poly > 0] = cv2.GC_PR_FGD; gc[cv2.erode(poly, np.ones((9, 9), np.uint8)) > 0] = cv2.GC_FGD
    try: cv2.grabCut(f, gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 2, cv2.GC_INIT_WITH_MASK)
    except cv2.error: pass
    keep = ((gc == 1) | (gc == 3)).astype(np.uint8)
    cv2.imwrite(SRC + '/att/a%02d.png' % i, up(f[y:y + h, x:x + w], keep[y:y + h, x:x + w]))
    att[i] = dict(src_frame=k, match=float(sc), box=[int(x), int(y), int(w), int(h)], area=int(keep.sum()))
meta['att'] = att
# ---- splash (run 1 only)
sp = {}
for i, k in enumerate(range(524, 604, 2)):
    f = R(k); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); m = (g > 205).astype(np.uint8); m[:, :250] = 0; m[75:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n < 2: continue
    j = 1 + int(np.argmax(st[1:, 4])); m = (lab == j).astype(np.uint8); x, y, w, h = cv2.boundingRect(m)
    if st[j, 4] < 150: continue
    cv2.imwrite(SRC + '/splash/s%02d.png' % i, up(f[y:y + h, x:x + w], m[y:y + h, x:x + w])); sp[i] = dict(src_frame=k, box=[x, y, w, h], area=int(st[j, 4]))
meta['splash'] = sp
json.dump(meta, open(SRC + '/stage_cut.json', 'w'), indent=0); print(len(att), 'att', len(sp), 'splash', min(a['match'] for a in att.values()))
