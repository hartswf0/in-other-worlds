#!/usr/bin/env python3
"""Cut the puppet pieces of the knocker from Door to Heaven (1941), archive clip 9199c819.

Method (Bolas 29 GrabCut; no SAM model is installed, none is used):
 - a hand-placed polygon per piece (source pixel coordinates, read off gridded enlargements);
 - cv2.grabCut initialised from that polygon: eroded polygon = sure foreground, band = probable,
   outside the dilated polygon = sure background;
 - the result is clipped to the dilated polygon (hand correction) and, where the piece is a hinge
   end (shoulder, elbow), the hand polygon itself is the cut, as scissors would make it;
 - alpha = the binary matte softened over 1 px (Bolas 31: a plain feather, no learned matting).
Outputs layers/<piece>.png (RGBA, source resolution, own greys untouched) and layers/rig.json.
"""
import json, os, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CELL = os.path.dirname(HERE)
SRC = os.path.normpath(os.path.join(CELL, '..', '..', 'sources', 'knock'))
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/9199c819-2497-569f-80c0-9e096b58e8af.mp4'
FR = os.path.join(SRC, 'frames-src')
os.makedirs(FR, exist_ok=True)
os.makedirs(os.path.join(CELL, 'layers'), exist_ok=True)

FRAMES = {'torso': 326, 'head': 326, 'upper': 341, 'fore_fist': 341, 'fore_flat': 78}


def frame(n):
    p = os.path.join(FR, f'f_{n:04d}.png')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CLIP, '-vf', f"select='eq(n,{n})'",
                        '-vsync', '0', '-frames:v', '1', p], check=True)
    return cv2.imread(p)


# polygons in source pixels (x, y)
POLY = {
    'torso': [(292, 226), (336, 226), (342, 240), (358, 257), (385, 270), (400, 282), (406, 300), (407, 340),
              (406, 400), (398, 440), (386, 462), (378, 480), (208, 480), (212, 455), (205, 430), (200, 410),
              (190, 400), (180, 380), (178, 340), (180, 316), (196, 300), (198, 280), (204, 262), (228, 252),
              (262, 244), (278, 238)],
    'head': [(292, 138), (306, 132), (326, 132), (340, 138), (346, 160), (348, 172), (364, 171), (366, 178),
             (346, 188), (342, 200), (342, 212), (338, 222), (338, 240), (288, 240), (288, 222), (280, 212),
             (276, 198), (262, 194), (248, 188), (248, 181), (270, 178), (278, 172), (282, 150)],
    'upper': [(300, 246), (322, 242), (345, 243), (372, 252), (392, 262), (398, 280), (392, 298), (372, 306),
              (345, 310), (318, 312), (296, 306), (284, 290), (284, 268), (290, 254)],
    'fore_fist': [(366, 252), (392, 258), (406, 256), (408, 240), (410, 226), (420, 219), (436, 218), (452, 226),
                  (462, 240), (466, 262), (466, 290), (450, 295), (420, 299), (392, 305), (368, 306), (358, 296),
                  (354, 280), (358, 262)],
    'fore_flat': [(418, 200), (408, 190), (396, 180), (386, 168), (390, 162), (400, 166), (408, 172), (408, 150),
                  (410, 134), (418, 130), (428, 128), (438, 132), (446, 140), (450, 160), (450, 185), (454, 198),
                  (470, 226), (488, 258), (494, 280), (488, 296), (470, 302), (450, 298), (440, 284), (436, 262),
                  (428, 240), (422, 220)],
}
# pieces whose cut is trusted to GrabCut inside the polygon (others: polygon is the scissors line at hinge ends)
PINS = {
    # joint: (parent piece, point in parent's source frame, child piece, point in child's source frame)
    'neck': ('torso', (314, 234), 'head', (314, 232)),
    'shoulder': ('torso', (378, 292), 'upper', (306, 278)),
    'elbow_fist': ('upper', (378, 281), 'fore_fist', (378, 281)),
    'elbow_flat': ('upper', (378, 281), 'fore_flat', (468, 278)),
}
TIPS = {'fore_fist': (462, 252), 'fore_flat': (428, 132)}
SUPPORT = (300, 400)   # torso point pinned to the bottom edge of the film frame
LIMITS = {'torso': (-8, 8), 'neck': (-28, 28), 'shoulder': (-200, 60), 'elbow': (-150, 150)}


def cut(name):
    img = frame(FRAMES[name])
    h, w = img.shape[:2]
    poly = np.array(POLY[name], np.int32)
    pm = np.zeros((h, w), np.uint8)
    cv2.fillPoly(pm, [poly], 255)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    k2 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    sure = cv2.erode(pm, k)
    wide = cv2.dilate(pm, k2)
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    m[wide > 0] = cv2.GC_PR_BGD
    m[pm > 0] = cv2.GC_PR_FGD
    m[sure > 0] = cv2.GC_FGD
    x, y, bw, bh = cv2.boundingRect(wide)
    x0, y0, x1, y1 = max(0, x - 20), max(0, y - 20), min(w, x + bw + 20), min(h, y + bh + 20)
    roi = img[y0:y1, x0:x1].copy()
    mr = m[y0:y1, x0:x1].copy()
    bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    cv2.grabCut(roi, mr, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    gc = np.zeros((h, w), np.uint8)
    gc[y0:y1, x0:x1] = np.where((mr == cv2.GC_FGD) | (mr == cv2.GC_PR_FGD), 255, 0)
    # hand correction 1: nothing outside the widened polygon
    gc[wide == 0] = 0
    # hand correction 2: where figure and ground have the same grey (coat on dark wall, pale hand on
    # pale door, hinge ends cut through the coat) GrabCut has nothing to hold on to; the polygon decides.
    agree = (gc > 0).sum() / max(1, (pm > 0).sum())
    mode = 'grabcut'
    if name in ('upper',) or agree < 0.80 or agree > 1.25:
        gc = pm.copy(); mode = 'polygon (GrabCut result rejected: %.2f of polygon area)' % agree
    elif name == 'fore_flat':
        # keep GrabCut on the dark sleeve, the polygon on the pale hand above the cuff (y < 204)
        gc[:204] = pm[:204]; mode = 'grabcut on sleeve, polygon on hand (pale on pale)'
    elif name == 'torso':
        # left edge against the dark wall, and the bottom edge: polygon
        gc[:, :232] = pm[:, :232]; mode = 'grabcut right/top, polygon on left edge (dark on dark)'
    if name == 'fore_fist':
        # hand correction 3: the pale sliver of door caught between sleeve and fist is cut away
        grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        gc[(grey > 105)] = 0
        gc = cv2.morphologyEx(gc, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); mode = 'grabcut, pale door sliver removed by grey threshold 105'
    if name == 'upper':
        gc = cv2.erode(gc, np.ones((3, 3), np.uint8), iterations=2)   # hand correction 4: trim the pale door fringe off the scissors line
    # keep the largest component, fill holes
    n, lab, st, _ = cv2.connectedComponentsWithStats((gc > 0).astype(np.uint8), 8)
    if n > 2:
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        gc = np.where(lab == big, 255, 0).astype(np.uint8)
    cnts, _ = cv2.findContours(gc, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    filled = np.zeros_like(gc); cv2.drawContours(filled, cnts, -1, 255, -1)
    alpha = cv2.GaussianBlur(filled, (3, 3), 0)
    rgba = np.dstack([img, alpha])
    cv2.imwrite(os.path.join(CELL, 'layers', f'{name}.png'), rgba)
    cv2.imwrite(os.path.join(CELL, 'layers', f'{name}_matte.png'), filled)
    return {'piece': name, 'source_frame': FRAMES[name], 'source_time_in_clip_s': round(FRAMES[name] * 1001 / 30000, 3),
            'matte_method': mode, 'grabcut_vs_polygon_area': round(float(agree), 3),
            'matte_pixels': int((filled > 0).sum()), 'polygon': POLY[name]}


if __name__ == '__main__':
    rep = [cut(n) for n in POLY]
    rig = {'pieces': rep, 'pins': PINS, 'tips': TIPS, 'support_src': SUPPORT, 'limits_deg': LIMITS,
           'draw_order_back_to_front': ['head', 'torso', 'upper', 'forearm'],
           'replacement_profiles': {'forearm': ['fore_fist', 'fore_flat']},
           'segmentation': 'cv2.grabCut + hand polygons; SAM 2 not installed, not used'}
    json.dump(rig, open(os.path.join(CELL, 'layers', 'rig.json'), 'w'), indent=1)
    for r in rep:
        print(r['piece'], r['matte_method'], r['grabcut_vs_polygon_area'], r['matte_pixels'])
    # look sheet: pieces on paper
    tiles = []
    for n in POLY:
        im = cv2.imread(os.path.join(CELL, 'layers', f'{n}.png'), cv2.IMREAD_UNCHANGED)
        a = im[..., 3:4] / 255.0
        comp = (im[..., :3] * a + np.array([234, 243, 251]) * (1 - a)).astype(np.uint8)
        x, y, w, h = cv2.boundingRect((im[..., 3] > 0).astype(np.uint8))
        c = comp[max(0, y - 6):y + h + 6, max(0, x - 6):x + w + 6]
        c = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        pad = np.full((600, 520, 3), (234, 243, 251), np.uint8)
        c = c[:600, :520]; pad[:c.shape[0], :c.shape[1]] = c; tiles.append(pad)
    cv2.imwrite(os.path.join(SRC, 'pieces_look.jpg'), np.hstack(tiles))
