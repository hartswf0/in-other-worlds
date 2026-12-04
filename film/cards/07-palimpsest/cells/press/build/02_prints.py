"""Cut each chosen still to its own measured circle and register it to the disc (B4 material, S131 V1/V2).
Selection was made by LOOKING at contact sheets (sources/press/candD.jpg, candC*.jpg, candB*.jpg); names are the maker's."""
import sys, json, os, hashlib
from common import *
assert os.path.exists(os.path.join(HERE, 'contract.json')), 'contract first (S131)'
sys.path.insert(0, KIT); import measure   # the kit's measure.py: cands() = Hough circles scored by rim support
IDX = {e['id']: e for e in measure.IDX}
CS = {}
for c in json.load(open(os.path.join(KIT, 'circles-still.json'))): CS.setdefault(c['id'], []).append(c)
D = json.load(open(os.path.join(HERE, 'candD.json'))); C = json.load(open(os.path.join(HERE, 'candC.json'))); B = json.load(open(os.path.join(HERE, 'candB.json')))
PICK = [(D, 0, 'cartoon face on a round badge'), (D, 1, 'car seen through a round sight'), (D, 2, 'ship in a periscope'), (D, 3, 'white glare in a round opening'),
 (D, 4, 'clock face'), (D, 5, 'compass dial'), (D, 7, 'diagram of an eyeball'), (D, 8, 'eye, iris and pupil'), (D, 13, 'telephone dial'), (D, 19, 'lens in its mount'),
 (D, 24, 'girl in a round mirror'), (D, 31, 'round field of small white bodies'), (D, 37, 'round field of white grains'), (D, 38, 'round mirror or foil'),
 (D, 48, 'moon, part lit'), (D, 50, 'record or reel with a speckled centre'), (D, 52, 'dark mouth of a pot or pipe'), (D, 55, 'face in a round mirror'),
 (D, 74, 'half moon'), (D, 77, 'landscape in a round opening'), (D, 80, 'ant under a lens'), (D, 87, 'duck silhouette on a white disc'),
 (D, 99, 'round pale field with a crack'), (D, 104, 'black dish or lamp base'), (D, 107, 'round cells'), (D, 113, 'bowl'), (D, 12, 'white disc of light'),
 (C, 239, 'gauge dial'), (C, 196, 'tyre'), (B, 65, 'hubcap and tyre')]
YEAR_DOUBT = {}  # filled below: index years that cannot be right
R = DISC['r']; out = []; os.makedirs(os.path.join(CELL, 'layers'), exist_ok=True)
for k, (L, i, name) in enumerate(PICK):
    id_ = L[i]['id']; e = IDX[id_]
    if 'JFK' in e['title']: YEAR_DOUBT[id_] = 'the cache index gives %s; the title names an event of 1963, so the index year is wrong and the print is treated as undated' % e.get('year')
    img = None; img = cv2.imread(e['media']['still']); H, W = img.shape[:2]
    st = L[i] if 'cx' in L[i] else max(CS[id_], key=lambda c: c['sup'])
    cs = measure.cands(img)   # re-measure with measure.py, nearest to the stored circle and of similar radius
    cs = [c for c in cs if abs(c[3] - st['r']) < 0.25 * st['r']] or cs
    cs.sort(key=lambda c: np.hypot((c[1] - st['cx']) * W, (c[2] - st['cy']) * H) + abs(c[3] - st['r']) * H)
    sup, mx, my, mr = cs[0] if cs else (0, st['cx'], st['cy'], st['r'])
    resid = [round((mx - st['cx']) * W, 2), round((my - st['cy']) * H, 2), round((mr - st['r']) * H, 2)]
    if np.hypot(resid[0], resid[1]) > 3 or abs(resid[2]) > 3:   # looked at: larger disagreements were measure.py locking onto another circle
        sup, mx, my, mr = st['sup'], st['cx'], st['cy'], st['r']; used = 'stored circle (measure.py disagreed by more than 3 px; the stored circle is the one that was looked at)'
    else: used = 'measure.py circle'
    cx, cy, r = mx * W, my * H, mr * H
    s = R / r; M = np.float32([[s, 0, R - cx * s], [0, s, R - cy * s]])
    cut = cv2.warpAffine(img, M, (2 * R, 2 * R), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    yy, xx = np.mgrid[0:2 * R, 0:2 * R]; al = (np.hypot(xx + .5 - R, yy + .5 - R) <= R).astype(np.uint8) * 255
    pid = 'P%02d' % k; path = os.path.join(CELL, 'layers', f'print_{pid}.png'); cv2.imwrite(path, np.dstack([cut, al]))
    g = cv2.cvtColor(cut, cv2.COLOR_BGR2GRAY)[al > 0]
    out.append(dict(pid=pid, id=id_, name=name, title=e['title'], year=(None if id_ in YEAR_DOUBT else e.get('year')), year_note=YEAR_DOUBT.get(id_), source_url=e['page'], start=e.get('start'), end=e.get('end'),
        local_path=e['media']['still'], sha256=hashlib.sha256(open(e['media']['still'], 'rb').read()).hexdigest()[:16], source_size=[W, H],
        crop_circle_px=[round(cx, 1), round(cy, 1), round(r, 1)], stored_circle_norm=[st['cx'], st['cy'], st['r']], rim_support=round(float(sup), 2), circle_used=used,
        registration_residual_src_px=resid, scale=round(s, 3), mean_grey=round(float(g.mean()), 1), std_grey=round(float(g.std()), 1), layer=os.path.relpath(path, CELL)))
    print(pid, name, e['title'], e.get('year'), resid, used, round(s, 2))
json.dump(out, open(os.path.join(CELL, 'state', 'prints.json'), 'w'), indent=1)
t = [cv2.resize(cv2.imread(os.path.join(CELL, o['layer'])), (160, 160)) for o in out]
while len(t) % 9: t.append(np.zeros_like(t[0]))
cv2.imwrite(os.path.join(SRC, 'prints_look.jpg'), np.vstack([np.hstack(t[i:i + 9]) for i in range(0, len(t), 9)]))
