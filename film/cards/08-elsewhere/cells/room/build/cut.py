"""B29/B31 (no SAM installed), REPAIR r1: the boy is cut out of clip 46874a7c frames 164-253 from HAND-DRAWN KEYFRAME MATTES.
Nine keyframes (164,176,188,200,212,220,228,240,253) were each read from a gridded 6x enlargement and drawn as the same
eight parts (head ellipse, neck, torso, leading arm, trailing arm, breeches, two legs) with fixed vertex counts. Between
keyframes the vertices are interpolated linearly; then cv2.grabCut may move the edge only inside a 2.5 source-px band round
the drawn matte (head, torso, arms, breeches). The LEGS are not snapped: they stand in shadow on a dark floor and grabCut
loses them, so the legs on screen are the drawn polygons filled with the source pixels (declared in proof.md).
Edge alpha: mask at 2x source px, gaussian feather pulled inside the edge. Writes layers/boy/NNNN.png (BGRA crop), track.json.
r0 (flow-carried mattes from two seeds + a cleaning rule, build/clean.py) is superseded and removed."""
import cv2, numpy as np, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
SRC = os.path.join(CELL, '..', '..', 'sources', 'room', 'f46874'); OUT = os.path.join(CELL, 'layers', 'boy'); os.makedirs(OUT, exist_ok=True)
K = 2
KEYS = {
164: dict(head=(167,68,11,12), neck=[(162,80),(174,80),(176,90),(164,92)],
  torso=[(165,88),(185,88),(196,100),(196,112),(192,135),(170,138),(158,130),(156,112),(157,98)],
  armL=[(157,108),(156,124),(146,129),(148,139),(166,140),(168,122)], armR=[(193,98),(200,106),(206,112),(203,120),(194,116)],
  br=[(162,137),(192,133),(198,155),(200,180),(199,198),(190,206),(181,209),(170,210),(160,204),(158,170)],
  legL=[(163,205),(175,209),(176,226),(178,235),(162,235),(164,222)], legR=[(182,207),(193,203),(196,226),(200,236),(184,236),(185,222)]),
176: dict(head=(173,69,11,12), neck=[(168,82),(180,82),(182,90),(168,92)],
  torso=[(168,87),(188,88),(198,97),(197,115),(193,133),(166,134),(161,120),(154,112),(158,98)],
  armL=[(156,108),(140,118),(120,119),(119,129),(140,129),(160,122)], armR=[(194,95),(206,90),(218,86),(218,97),(198,106)],
  br=[(163,134),(193,132),(196,155),(196,180),(195,196),(188,200),(182,206),(172,208),(162,202),(160,170)],
  legL=[(164,203),(175,207),(176,225),(178,235),(163,235),(165,222)], legR=[(181,203),(191,198),(194,224),(199,235),(184,235),(184,220)]),
188: dict(head=(171,68,11,13), neck=[(165,80),(178,80),(182,88),(165,90)],
  torso=[(166,86),(186,86),(197,95),(196,115),(191,130),(164,131),(162,115),(151,108),(155,95)],
  armL=[(152,103),(135,115),(111,120),(111,129),(138,126),(160,115)], armR=[(193,95),(200,90),(207,92),(207,115),(196,118)],
  br=[(163,131),(190,129),(196,155),(198,180),(198,193),(190,198),(178,196),(170,203),(157,196),(157,165)],
  legL=[(160,200),(172,202),(172,225),(174,235),(158,235),(161,222)], legR=[(184,198),(196,196),(198,225),(202,236),(186,236),(187,222)]),
200: dict(head=(159,68,11,13), neck=[(155,78),(172,78),(176,90),(152,92)],
  torso=[(156,88),(176,86),(189,95),(192,112),(186,131),(153,132),(150,115),(141,105),(146,95)],
  armL=[(143,100),(125,113),(96,118),(95,129),(126,125),(150,113)], armR=[(188,98),(194,108),(196,122),(191,130),(186,120)],
  br=[(153,132),(186,130),(192,150),(197,185),(194,197),(180,199),(171,180),(163,198),(147,201),(146,165)],
  legL=[(146,199),(160,198),(160,222),(162,233),(144,233),(147,215)], legR=[(183,196),(194,196),(197,226),(201,237),(185,237),(186,215)]),
212: dict(head=(134,69,11,13), neck=[(128,80),(142,80),(146,88),(130,90)],
  torso=[(132,88),(150,88),(160,98),(160,120),(158,134),(131,136),(130,120),(120,108),(126,95)],
  armL=[(122,103),(108,117),(72,119),(72,129),(108,127),(130,118)], armR=[(150,100),(156,104),(156,116),(152,120),(148,110)],
  br=[(131,135),(158,133),(163,155),(164,185),(160,197),(152,203),(143,206),(133,204),(128,190),(129,160)],
  legL=[(134,204),(145,206),(147,225),(150,236),(134,236),(137,222)], legR=[(148,203),(158,198),(163,220),(168,234),(152,236),(153,220)]),
220: dict(head=(115,70,11,13), neck=[(110,82),(122,82),(126,90),(112,92)],
  torso=[(113,90),(132,88),(143,100),(145,125),(144,135),(120,138),(112,122),(101,115),(106,100)],
  armL=[(103,108),(96,120),(75,120),(76,128),(98,129),(110,122)], armR=[(112,124),(118,126),(116,142),(111,142),(109,130)],
  br=[(120,138),(146,134),(150,155),(149,180),(148,198),(142,204),(132,206),(124,202),(121,185),(120,160)],
  legL=[(125,203),(134,206),(131,222),(128,236),(114,236),(120,222)], legR=[(134,205),(146,200),(150,222),(152,236),(138,236),(138,222)]),
228: dict(head=(101,70,11,13), neck=[(96,82),(108,82),(112,90),(98,92)],
  torso=[(100,90),(118,88),(127,100),(128,125),(126,133),(105,138),(95,125),(90,112),(93,100)],
  armL=[(91,112),(88,124),(72,128),(74,137),(90,137),(97,125)], armR=[(96,126),(104,130),(102,140),(92,141),(90,132)],
  br=[(104,138),(127,132),(134,160),(134,185),(138,198),(132,206),(118,208),(106,200),(104,185),(104,160)],
  legL=[(110,204),(120,208),(120,224),(122,236),(106,236),(110,222)], legR=[(124,206),(136,202),(142,222),(146,236),(130,236),(130,222)]),
240: dict(head=(81,69,11,13), neck=[(76,82),(88,82),(94,88),(80,92)],
  torso=[(82,88),(98,86),(104,98),(105,122),(102,131),(84,135),(73,125),(70,110),(72,98)],
  armL=[(72,105),(66,115),(58,122),(60,135),(74,136),(76,122)], armR=[(74,124),(80,128),(78,136),(70,136),(68,128)],
  br=[(83,135),(102,130),(112,150),(113,185),(110,198),(102,205),(92,206),(84,198),(82,185),(82,160)],
  legL=[(88,204),(97,206),(97,224),(99,236),(84,236),(88,222)], legR=[(100,203),(110,199),(118,220),(124,236),(108,236),(108,220)]),
253: dict(head=(66,71,12,13), neck=[(67,84),(77,84),(80,90),(68,93)],
  torso=[(70,88),(82,86),(90,96),(91,120),(90,130),(72,137),(62,128),(58,112),(60,98)],
  armL=[(60,108),(55,118),(50,124),(52,136),(66,137),(66,122)], armR=[(62,124),(70,128),(70,137),(60,137),(58,128)],
  br=[(72,137),(90,130),(97,150),(97,170),(92,190),(88,203),(80,205),(73,198),(70,180),(70,155)],
  legL=[(74,202),(82,204),(82,222),(84,235),(70,235),(73,222)], legR=[(82,202),(90,198),(105,212),(120,222),(116,231),(100,226)]),
}
KF = sorted(KEYS)
def parts(i):
    a = max(k for k in KF if k <= i); b = min(k for k in KF if k >= i); t = 0.0 if a == b else (i - a) / (b - a)
    return {n: (1 - t) * np.array(KEYS[a][n], float) + t * np.array(KEYS[b][n], float) for n in KEYS[a]}
def raster(P, names, shape):
    m = np.zeros(shape, np.uint8)
    for n in names:
        if n == 'head':
            cx, cy, rx, ry = P[n]; cv2.ellipse(m, (int(round(cx * K)), int(round(cy * K))), (int(round(rx * K)), int(round(ry * K))), 0, 0, 360, 1, -1)
        else: cv2.fillPoly(m, [np.round(P[n] * K).astype(np.int32)], 1)
    return m
ker = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
def load(i): return cv2.resize(cv2.imread(os.path.join(SRC, '%04d.png' % i)), None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4)
track = {}; rejected = []
for i in range(164, 254):
    img = load(i); P = parts(i); shape = img.shape[:2]
    upper = raster(P, ['head', 'neck', 'torso', 'armL', 'armR', 'br'], shape); legs = raster(P, ['legL', 'legR'], shape)
    band = 4; grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    g = np.zeros(shape, np.uint8); g[cv2.dilate(upper, ker(band)) == 1] = 2; g[upper == 1] = 3; g[cv2.erode(upper, ker(band)) == 1] = 1
    bg = np.zeros((1, 65)); fg = np.zeros((1, 65)); cv2.grabCut(img, g, None, bg, fg, 3, cv2.GC_INIT_WITH_MASK)
    out = ((g == 1) | (g == 3)).astype(np.uint8); out = cv2.morphologyEx(out, cv2.MORPH_OPEN, ker(2))
    out = np.maximum(out, raster(P, ['neck'], shape)); cv2.line(out, (int(P['head'][0] * K), int(P['head'][1] * K)), (int(P['neck'][:, 0].mean() * K), int(P['neck'][:, 1].mean() * K)), 1, 10)   # the neck always joins head to collar
    n, lab, st, _ = cv2.connectedComponentsWithStats(out)
    if n > 2: out = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    if abs(int(out.sum()) - int(upper.sum())) > 0.12 * upper.sum(): out = upper; rejected.append(i)       # runaway solve: keep the drawn matte
    link = np.zeros_like(out); cv2.line(link, (int(P['head'][0] * K), int(P['head'][1] * K)), (int(P['neck'][:, 0].mean() * K), int(P['neck'][:, 1].mean() * K)), 1, 10)
    out[(upper == 0) & (grey > 140) & (link == 0)] = 0                              # the solve may add only dark pixels outside the drawn matte (no pale panel)
    legs = cv2.dilate(legs, np.ones((13, 1), np.uint8), anchor=(0, 12)) if False else legs
    lt = np.zeros_like(legs); lt[:-8] = legs[8:]; legs = np.maximum(legs, lt & cv2.dilate(upper, ker(2)) | lt & legs)   # legs reach 4 source px up into the breeches (no gap)
    legs[(grey > 125) & (upper == 0)] = 0                             # inside the drawn legs, pale pixels are the panel seen between them, not him
    legs = cv2.morphologyEx(legs, cv2.MORPH_OPEN, ker(1))
    m = np.maximum(out, legs)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 2: m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    al = cv2.GaussianBlur((m * 255).astype(np.uint8), (0, 0), 0.9); al = np.clip((al.astype(float) - 70) * 255 / 150, 0, 255).astype(np.uint8)
    ys, xs = np.where(m > 0); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    cv2.imwrite(os.path.join(OUT, '%04d.png' % i), np.dstack([img[y0:y1, x0:x1], al[y0:y1, x0:x1]]))
    hand = P['armL'][2:4].mean(0); foot_bottom = float(np.where(m.any(1))[0].max() + 1) / K
    track[i] = dict(bbox=[int(x0), int(y0), int(x1), int(y1)], hand=[float(hand[0]), float(hand[1])], hand_tip_x=float(P['armL'][2:4, 0].min()),
                    foot_contact_y=foot_bottom, matte_bottom_y=y1 / K, top=y0 / K, area=int(m.sum()), keyframe=i in KEYS)
for f in os.listdir(OUT):
    if f.endswith('.png') and int(f[:4]) < 164: os.remove(os.path.join(OUT, f))
json.dump(dict(k=K, frames=track, rejected=rejected, keyframes=KF, note='coordinates in source px (320x240); png crops are at k x source px; bbox in k x px; hand = centre of the drawn leading hand; foot_contact_y = lowest drawn leg vertex'), open(os.path.join(OUT, 'track.json'), 'w'))
print('rejected band solves', rejected)
