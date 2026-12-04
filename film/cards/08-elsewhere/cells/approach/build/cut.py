"""B29 GrabCut cut-outs for cell approach (no SAM model installed: B30 not run). Run with python3 -I.
Three standees, each a run of consecutive source frames cropped to ONE fixed box so that the people keep the
motion they were filmed with. Seeds are hand-set polygons read off gridded enlargements (sources/approach/*_grid.jpg);
inside the eroded polygon = sure figure, outside the dilated polygon = sure ground, the band between is solved by
cv2.grabCut per frame. Edge alpha is a 1 px feather pulled inside the edge (a feather, not a matting solve)."""
import os, sys, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(FILM, 'sources', 'approach'); ROOMF = os.path.join(FILM, 'sources', 'room', 'f46874')
DH = os.path.join(SRC, 'dh')
if not os.path.isdir(ROOMF) or len(os.listdir(ROOMF)) < 300:
    ROOMF = os.path.join(SRC, 'f46874'); os.makedirs(ROOMF, exist_ok=True)
    os.system('ffmpeg -v error -y -i /home/user/hartswf0/cineosis-lab/lab/clips/46874a7c-ade8-50d9-bc08-229951262a4b.mp4 %s/%%04d.png' % ROOMF)
if not os.path.isdir(DH) or len(os.listdir(DH)) < 72:
    os.makedirs(DH, exist_ok=True)
    os.system('ffmpeg -v error -y -i /home/user/hartswf0/cineosis-lab/lab/clips/3d19d212-9c63-5a8b-934c-6d5befdbc491.mp4 %s/%%04d.png' % DH)

GROUPS = dict(
    row=dict(dir=DH, frames=list(range(49, 73)), er=22, di=16, ymax=1050,
             poly=[(775, 1050), (775, 330), (768, 290), (790, 205), (900, 192), (948, 268), (960, 222), (1022, 222), (1042, 298), (1075, 288),
                   (1098, 268), (1207, 283), (1217, 350), (1267, 400), (1277, 742), (1242, 762), (1237, 1050)],
             hard_left=775),
    woman=dict(dir=DH, frames=list(range(49, 73)), er=14, di=14, ymax=1050,
               poly=[(0, 1050), (0, 300), (28, 268), (122, 262), (178, 330), (172, 380), (217, 480), (228, 640), (192, 780), (238, 850), (228, 902), (166, 882), (162, 1050)]),
    boy=dict(dir=ROOMF, frames=list(range(96, 126)), er=4, di=3, ymax=238, xmax=229, dark_below=(133, 97),
             poly=[(176, 60), (200, 58), (204, 80), (222, 96), (232, 100), (232, 126), (218, 128), (224, 200), (214, 204), (214, 238), (160, 238), (158, 196), (166, 128), (166, 100), (178, 84)]),
)

def run(name, g):
    out = os.path.join(CELL, 'layers', name); os.makedirs(out, exist_ok=True)
    first = cv2.imread(os.path.join(g['dir'], '%04d.png' % g['frames'][0])); h, w = first.shape[:2]
    pm = np.zeros((h, w), np.uint8); cv2.fillPoly(pm, [np.array(g['poly'], np.int32)], 255)
    k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    sure = cv2.erode(pm, k(g['er'])); maybe = cv2.dilate(pm, k(g['di']))
    ys, xs = np.where(maybe > 0); box = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, min(int(ys.max()) + 1, g['ymax'])]
    if 'hard_left' in g: box[0] = g['hard_left']
    if 'xmax' in g: box[2] = min(box[2], g['xmax'])
    stats = []
    for n in g['frames']:
        im = cv2.imread(os.path.join(g['dir'], '%04d.png' % n))
        m = np.full((h, w), cv2.GC_BGD, np.uint8); m[maybe > 0] = cv2.GC_PR_BGD; m[pm > 0] = cv2.GC_PR_FGD; m[sure > 0] = cv2.GC_FGD
        m[:, :box[0]] = cv2.GC_BGD; m[:, box[2]:] = cv2.GC_BGD; m[box[3]:] = cv2.GC_BGD
        x0, y0, x1, y1 = max(0, box[0] - 40), max(0, box[1] - 40), min(w, box[2] + 40), min(h, box[3] + 40)
        sub = im[y0:y1, x0:x1].copy(); sm = m[y0:y1, x0:x1].copy()
        bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
        cv2.grabCut(sub, sm, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
        a = np.zeros((h, w), np.uint8); a[y0:y1, x0:x1] = np.where((sm == cv2.GC_FGD) | (sm == cv2.GC_PR_FGD), 255, 0)
        if 'dark_below' in g:                                                          # rule: below the shirt hem the boy is dark cloth and socks; the lit wall is not
            yb, thr = g['dark_below']; grey = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); a[yb:][grey[yb:] >= thr] = 0
        a = cv2.morphologyEx(a, cv2.MORPH_OPEN, k(1 if 'dark_below' in g else 2)); a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, k(1 if 'dark_below' in g else 3))
        nlab, lab, st, _ = cv2.connectedComponentsWithStats(a)                       # keep the largest piece only
        if nlab > 1: a = np.where(lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])), 255, 0).astype(np.uint8)
        soft = cv2.GaussianBlur(cv2.erode(a, k(1)), (0, 0), 1.0)                      # feather pulled inside the edge
        soft = np.minimum(soft, a)
        rgba = np.dstack([im, soft])[box[1]:box[3], box[0]:box[2]]
        cv2.imwrite(os.path.join(out, '%04d.png' % n), rgba)
        stats.append(dict(frame=n, area=int((a > 0).sum())))
    json.dump(dict(group=name, box_source_xyxy=box, frames=g['frames'], polygon=g['poly'], method='cv2.grabCut GC_INIT_WITH_MASK, 4 iterations, hand polygon seed; largest component; 1 px inside feather', stats=stats),
              open(os.path.join(out, 'cut.json'), 'w'), indent=1)
    print(name, box, [s['area'] for s in stats][::6])

if __name__ == '__main__':
    for nm in (sys.argv[1:] or GROUPS): run(nm, GROUPS[nm])
