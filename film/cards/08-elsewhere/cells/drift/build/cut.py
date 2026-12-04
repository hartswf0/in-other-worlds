"""Cut the girl and the man (with the girl beside him) out of Duck and Cover (1951), frame by frame.
B29 GrabCut: cv2.grabCut, a hand-set polygon on the first frame of each shot, then each frame seeded from the
previous frame's matte (eroded = sure figure, dilated ring = undecided, beyond = sure background).
B30 SAM 2: no SAM model is installed; not used. B31 Alpha Matting: the matte edge is a 1.2 px Gaussian feather
of the binary GrabCut result, no matting solve is run.
Output: layers/<name>_mattes.npz (uint8 alpha at source-crop resolution, one per source frame) and a few RGBA samples."""
import os, sys, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(FILM, 'sources', 'drift')
SPEC = dict(
    girl=dict(frames=(113, 137), crop=(40, 0, 1080), work=0.5, grow=20, bg=[(117, 120, (0, 0, 360, 600)), (121, 143, (0, 0, 440, 660)), (121, 143, (0, 600, 330, 850)), (128, 143, (1012, 380, 1080, 740))],     # crop: x0, y0, size in 1440 x 1080 source px; bg: hand-set sure-background boxes (first frame, last frame, x0 y0 x1 y1 in crop px)
              poly=[(200,180),(215,120),(260,80),(330,70),(390,95),(420,140),(450,190),(430,240),(440,290),(470,330),(530,370),(560,420),(570,540),(110,540),(130,440),(150,400),(190,360),(200,320),(185,260)]),
    man=dict(frames=(200, 235), crop=(400, 190, 560), work=1.0, grow=7, bg=[],
             # hand-set skyline (everything below it, to the bottom of the crop, is the two figures), at six key frames,
             # 28 corresponding points each, read off a gridded 600 px view of the crop (so divided by 600/560 here);
             # between key frames the points are interpolated linearly, then GrabCut decides a 7 px band either side.
             keys={190: [(0,262),(60,222),(45,190),(40,100),(75,30),(130,8),(190,25),(225,75),(258,150),(250,205),(238,238),(205,262),(240,330),(262,420),(300,440),(320,436),(340,438),(350,465),(372,470),(400,440),(440,338),(422,290),(420,240),(440,195),(480,172),(530,180),(580,240),(600,330)],
                   206: [(0,292),(95,235),(90,185),(85,95),(110,35),(160,12),(215,20),(250,65),(265,172),(255,215),(237,246),(215,275),(250,350),(272,440),(300,452),(320,448),(338,446),(345,470),(365,480),(400,440),(440,348),(410,292),(400,235),(428,188),(480,170),(540,185),(580,240),(600,340)],
                   218: [(0,300),(100,228),(88,185),(85,110),(120,45),(165,25),(220,35),(250,85),(258,205),(245,238),(218,262),(198,292),(215,380),(228,440),(250,438),(265,440),(285,446),(290,470),(330,490),(400,440),(430,360),(395,300),(385,240),(410,195),(465,172),(530,185),(575,240),(600,330)],
                   223: [(0,420),(118,300),(108,240),(112,170),(150,105),(215,85),(275,105),(300,155),(302,275),(275,305),(232,332),(200,345),(215,400),(270,440),(300,405),(360,395),(420,400),(430,440),(440,430),(450,400),(470,335),(400,300),(385,240),(405,195),(455,172),(520,185),(570,235),(600,320)],
                   227: [(0,430),(128,305),(125,245),(130,175),(170,115),(245,95),(300,112),(322,165),(322,285),(300,310),(255,338),(215,350),(240,400),(300,400),(325,290),(360,268),(400,290),(410,340),(425,330),(420,300),(400,280),(392,255),(388,235),(408,195),(455,172),(520,185),(570,235),(600,320)],
                   231: [(0,440),(132,320),(135,270),(140,205),(185,135),(245,125),(310,140),(332,190),(337,288),(312,312),(300,330),(330,335),(380,330),(420,320),(425,235),(455,180),(530,148),(525,200),(522,215),(535,205),(545,205),(555,210),(560,215),(565,222),(570,230),(575,238),(580,246),(600,320)],
                   233: [(0,300),(125,262),(150,235),(150,170),(190,120),(250,105),(310,125),(340,165),(345,300),(330,320),(300,350),(330,380),(380,360),(415,345),(425,225),(445,195),(520,165),(505,215),(520,230),(540,225),(560,235),(575,250),(585,270),(590,290),(595,310),(598,330),(600,350),(600,360)],
                   235: [(0,330),(115,300),(140,270),(148,200),(190,150),(250,135),(310,150),(340,200),(345,320),(325,350),(300,380),(330,400),(380,385),(415,370),(410,260),(440,225),(530,168),(500,235),(505,250),(520,250),(540,255),(560,262),(575,275),(585,290),(592,310),(597,330),(600,350),(600,370)]}))
def key_mask(sp, i, shape):
    ks = sorted(sp['keys']); a = max(k for k in ks if k <= i); b = min(k for k in ks if k >= i); u = 0 if a == b else (i - a) / (b - a)
    p = (np.array(sp['keys'][a], float) * (1 - u) + np.array(sp['keys'][b], float) * u) * 560 / 600.0
    p = np.vstack([p, [[shape[1] + 5, shape[0] + 5], [-5, shape[0] + 5]]]); m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [p.astype(np.int32)], 255); return m
def run(name):
    sp = SPEC[name]; x0, y0, n = sp['crop']; k = sp['work']; out = {}; prev = None; g = int(sp['grow'] * k * 2)
    for i in range(sp['frames'][0], sp['frames'][1] + 1):
        full = cv2.imread(os.path.join(SRC, 'dc', f'{i:04d}.png')); im = full[y0:y0 + n, x0:x0 + n]
        w = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k != 1 else im
        if 'keys' in sp: prev = key_mask(sp, i, w.shape[:2])
        elif prev is None:
            prev = np.zeros(w.shape[:2], np.uint8)
            pts = np.array([[(px * 2 - x0) * k, (py * 2 - y0) * k] for px, py in sp['poly']], np.int32); cv2.fillPoly(prev, [pts], 255)
        ker = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
        m = np.full(w.shape[:2], cv2.GC_BGD, np.uint8)
        m[cv2.dilate(prev, ker(g)) > 0] = cv2.GC_PR_BGD
        m[cv2.dilate(prev, ker(max(2, g // 5))) > 0] = cv2.GC_PR_FGD
        m[cv2.erode(prev, ker(max(3, g // 3))) > 0] = cv2.GC_FGD
        if 'keys' in sp:     # the hand-set skyline is rough (about 15 px): trust only its deep interior, let GrabCut decide a wide band
            m[:] = cv2.GC_BGD; m[cv2.dilate(prev, ker(10)) > 0] = cv2.GC_PR_BGD; m[prev > 0] = cv2.GC_PR_FGD; m[cv2.erode(prev, ker(9)) > 0] = cv2.GC_FGD
        for fa, fb, (bx0, by0, bx1, by1) in sp['bg']:
            if fa <= i <= fb: m[int(by0 * k):int(by1 * k), int(bx0 * k):int(bx1 * k)] = cv2.GC_BGD
        bg, fg = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(w, m, None, bg, fg, 4, cv2.GC_INIT_WITH_MASK)
        r = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
        r = cv2.morphologyEx(r, cv2.MORPH_OPEN, ker(3)); r = cv2.morphologyEx(r, cv2.MORPH_CLOSE, ker(5))
        nl, lab, st, _ = cv2.connectedComponentsWithStats(r)                       # keep the largest piece; fill holes
        if nl > 1: r = np.where(lab == 1 + st[1:, cv2.CC_STAT_AREA].argmax(), 255, 0).astype(np.uint8)
        inv = 255 - r; nl, lab, st, _ = cv2.connectedComponentsWithStats(inv)
        for j in range(1, nl):
            if st[j, cv2.CC_STAT_AREA] < 0.004 * r.size: r[lab == j] = 255
        if 'keys' not in sp: prev = r
        a = cv2.resize(r, (n, n), interpolation=cv2.INTER_LINEAR) if k != 1 else r
        a = cv2.GaussianBlur(np.where(a > 127, 255, 0).astype(np.uint8), (0, 0), 1.2 if k == 1 else 2.0)
        out[f'{i:04d}'] = a; print(name, i, int((a > 127).sum()), flush=True)
    np.savez_compressed(os.path.join(CELL, 'layers', f'{name}_mattes.npz'), **out)
    json.dump(dict(source='Duck and Cover (1951), clip 6389c954', source_frames=list(sp['frames']), crop_x0_y0_size=list(sp['crop']), first_frame_polygon_halfres=sp.get('poly'), keyframed_skyline_600px_view=sp.get('keys'), hand_set_background_boxes=sp['bg'],
                   method='cv2.grabCut seeded from the previous matte; feathered edge; no SAM'), open(os.path.join(CELL, 'layers', f'{name}_cut.json'), 'w'), indent=1)
def rgba(name, i, mattes=None):
    sp = SPEC[name]; x0, y0, n = sp['crop']
    mattes = mattes if mattes is not None else np.load(os.path.join(CELL, 'layers', f'{name}_mattes.npz'))
    im = cv2.cvtColor(cv2.imread(os.path.join(SRC, 'dc', f'{i:04d}.png'))[y0:y0 + n, x0:x0 + n], cv2.COLOR_BGR2RGB)
    return np.dstack([im, mattes[f'{i:04d}']])
if __name__ == '__main__':
    os.makedirs(os.path.join(CELL, 'layers'), exist_ok=True)
    for name in sys.argv[1:] or ['girl', 'man']:
        run(name); mt = np.load(os.path.join(CELL, 'layers', f'{name}_mattes.npz')); ks = sorted(mt.files)
        tiles = []
        for kf in ks[::max(1, len(ks) // 8)][:8]:
            a = rgba(name, int(kf), mt).astype(float); al = a[:, :, 3:4] / 255
            t = (a[:, :, :3] * al + np.array([250, 242, 231]) * (1 - al)).astype(np.uint8); tiles.append(cv2.resize(t, (360, 360), interpolation=cv2.INTER_AREA))
        cv2.imwrite(os.path.join(SRC, f'cut_{name}.jpg'), cv2.cvtColor(np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:8])]), cv2.COLOR_RGB2BGR))
