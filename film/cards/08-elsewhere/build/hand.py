"""Editor re-cut for repair r1 (B29 GrabCut, B31 feathered matte; no SAM model installed).
FORAGED: Garden Wise (Pt 2), cache clip 67cff112, picture only. Source frames 52-88 (close shot): a bare arm on dark soil;
frames 52-60 the hand palm-down with fingers curled, 61-64 it turns over, 65-88 the palm open and cupped round a handful of earth.
Cut per frame: skin seed by brightness, convex hull over the hand end (so the dark earth held in the palm stays with the hand),
cv2.grabCut refinement in a band, 1 px feather. No source pixel is altered. Writes editor/hand_masks.npz (alpha per frame) and a check sheet.
Rerun: python3 -B build/hand.py"""
import os, subprocess, glob, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/67cff112-72dc-5615-8856-9680d4cc2789.mp4'
SRC = os.path.join(CARD, 'sources', 'film', 'gw'); FRAMES = list(range(52, 89))
def decode():
    os.makedirs(SRC, exist_ok=True)
    if len(glob.glob(os.path.join(SRC, '*.png'))) < 100:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CLIP, '-start_number', '0', os.path.join(SRC, '%04d.png')], check=True)
def src(k): return cv2.imread(os.path.join(SRC, '%04d.png' % k))
def cut(k):
    im = src(k); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); g = im.max(2)
    skin = (g > 105).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(skin)
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); skin = (lab == big).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    xs = np.where(skin.any(0))[0]; x0 = xs.min(); hand = skin.copy(); hand[:, x0 + 62:] = 0
    hull = np.zeros_like(skin)
    if k >= 65:                                   # palm open: keep what lies in the cup of the hand
        pts = cv2.findNonZero(hand); cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
    fg = np.maximum(skin, hull)
    m = np.full(skin.shape, cv2.GC_BGD, np.uint8); m[cv2.dilate(fg, np.ones((5, 5), np.uint8)) > 0] = cv2.GC_PR_BGD
    m[fg > 0] = cv2.GC_PR_FGD; m[cv2.erode(fg, np.ones((3, 3), np.uint8)) > 0] = cv2.GC_FGD
    bg, fgm = np.zeros((1, 65)), np.zeros((1, 65)); cv2.grabCut(im, m, None, bg, fgm, 2, cv2.GC_INIT_WITH_MASK)
    a = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(a); a = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8) * 255
    return cv2.GaussianBlur(a, (3, 3), 0.6)      # B31: 1 px feather on the matte only (alpha), never on the picture
if __name__ == '__main__':
    decode(); out = {}; tiles = []
    for k in FRAMES:
        a = cut(k); out['f%04d' % k] = a
        rgb = cv2.cvtColor(src(k), cv2.COLOR_BGR2RGB); t = Image.new('RGB', (320, 240), (250, 242, 231)); t.paste(Image.fromarray(rgb), (0, 0), Image.fromarray(a)); tiles.append(t)
    np.savez_compressed(os.path.join(CARD, 'editor', 'hand_masks.npz'), **out)
    sh = Image.new('RGB', (320 * 7, 240 * 6), (250, 242, 231))
    for i, t in enumerate(tiles): sh.paste(t, ((i % 7) * 320, (i // 7) * 240))
    os.makedirs(os.path.join(CARD, 'frames-editor-r1'), exist_ok=True); sh.save(os.path.join(CARD, 'frames-editor-r1', 'hand_cut.jpg'), quality=88)
