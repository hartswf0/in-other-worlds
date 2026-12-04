"""Render the scene (global frames 1176-1415) from the blocks in grammar.py. Writes frames, trace.json, render_log.json, assets_used.json."""
from grammar import *
import cv2
OUT = os.path.join(SRC, 'frames-out'); os.makedirs(OUT, exist_ok=True)
sch = schedule(); assert len(sch) == CELL1 - CELL0, len(sch)
log = []; hashes = []
for s in sch:
    L = layer(s['f1'], s['template'], log=log, f=s['cell_frame'])
    s['layer_sha'] = hashlib.sha256(np.clip(L, 0, 255).astype(np.uint8).tobytes()).hexdigest()[:16]
    out = kit.finish(L, s['global_frame'], TEMPLATES[s['template']])
    s['cam'] = list(TEMPLATES[s['template']]); s['rings'] = len(stage.ring_state(s['global_frame'])); s['splash_t'] = max(-1, s['f1'] - T['splash_from'])
    s['frame_sha'] = hashlib.sha256(out.tobytes()).hexdigest()[:16]
    cv2.imwrite(os.path.join(OUT, '%04d.png' % s['cell_frame']), out[..., ::-1])
json.dump(dict(cell='world-otherwise', act_trace='cells/as-it-was/trace.json', act_trace_sha256=TRACE_SHA, blocks=[dict(b, f1=[b['f1'][0], b['f1'][-1]], n=len(b['f1'])) for b in scene()],
               frames=sch), open(os.path.join(CELL, 'trace.json'), 'w'), indent=0)
json.dump(dict(draws=log), open(os.path.join(CELL, 'render_log.json'), 'w'))
json.dump(dict(sprites_loaded=sorted(kit._cache.keys()), root='cells/as-it-was'), open(os.path.join(CELL, 'assets_used.json'), 'w'), indent=1)
print('rendered', len(sch), 'sprites', len(kit._cache))
