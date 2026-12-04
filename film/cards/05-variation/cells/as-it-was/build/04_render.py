"""Render cell 1 (global frames 0-311) only from trace.json. Writes frames to sources/as-it-was/frames-out, render_log.json."""
from common import *
import kit, stage
OUT = os.path.join(SRC, 'frames-out'); os.makedirs(OUT, exist_ok=True)
T = kit.KIT['timing']; log = []; shots = []
climb = sorted(k for k in kit.BY_K if kit.BY_K[k]['event'] == 'climbs'); flight = sorted(k for k in kit.BY_K if k >= 286)
def src_k(f):
    if f < 60: return climb[min(len(climb) - 1, int(round(f * (len(climb) - 1) / 59.0)))]
    if f < 84: return 286 + int(round((f - 60) * 14 / 23.0))
    return min(503, 300 + int(round((f - 84) * T['src_per_frame'])))
def nearest(k):
    while k not in kit.BY_K: k -= 1
    return k
for f in range(312):
    k = nearest(src_k(f)); t = kit.BY_K[k]; img = kit.canvas()
    if f < 60: s = kit.KIT['close_climb_cam_scale']; cam = (s, 520 - s * t['world'][0], 480 - s * t['world'][1]); shot = 'close-climb'
    elif f < 200: cam = (1.0, 0.0, 0.0); shot = 'wide'
    else: cam = tuple(T['cams']['close_disc']); shot = 'close-disc'
    O = kit.KIT['outline']
    for ko in range(O['first'], 477, O['every']):                       # every sixth pose stays behind as an open outline once the body has left it
        if k >= ko + 6 and f >= 84: kit.draw_outline(img, kit.BY_K[nearest(ko)]['id'], cam, log=log, f=f)
    if f < 60: kit.draw_climb(img, t['id'], cam, log=log, f=f)
    else:
        kit.draw_mast(img, cam); kit.draw_attendant(img, f // 3, cam, log=log, f=f); kit.draw_body(img, t['id'], cam, log=log, f=f)
    if f >= T['splash_from']: kit.draw_splash(img, f - T['splash_from'], cam)
    out = kit.finish(img, f, cam)
    cv2.imwrite(os.path.join(OUT, '%04d.png' % f), out[..., ::-1])
    shots.append(dict(frame=f, shot=shot, cam=list(cam), body=t['id']))
json.dump(dict(shots=shots, draws=log), open(os.path.join(CELL, 'render_log.json'), 'w'))
print('rendered', len(shots))
