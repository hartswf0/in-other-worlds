"""B17 South Park repeatable grammar for card 05, cell world-otherwise.
The STYLE BIBLE as data (shape kit, stage templates, blocking templates, rules) and the one frame function every shot uses.
Nothing is cut or drawn here: every shape comes from cells/as-it-was (kit.py, kit.json, trace.json, layers/) and stage.py.
A scene is a list of BLOCKS: (version, template, run-1 frame interval, direction). Changing `direction` re-renders the same
template backwards; no shape is redrawn."""
import os, sys, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
K1 = os.path.join(CARD, 'cells', 'as-it-was'); SRC = os.path.join(CARD, 'sources', 'world-otherwise')
sys.path.insert(0, os.path.join(K1, 'build')); sys.path.insert(0, CARD)
import kit, stage
T = kit.KIT['timing']; O = kit.KIT['outline']
CELL0, CELL1 = 1176, 1416                       # global frames of this cell
TRACE_PATH = os.path.join(K1, 'trace.json')
def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()
TRACE_SHA = sha(TRACE_PATH)

# ---------------------------------------------------------------- run-1 schedule (copied from cells/as-it-was/build/04_render.py)
_climb = sorted(k for k in kit.BY_K if kit.BY_K[k]['event'] == 'climbs')
def src_k(f1):
    if f1 < 60: return _climb[min(len(_climb) - 1, int(round(f1 * (len(_climb) - 1) / 59.0)))]
    if f1 < 84: return 286 + int(round((f1 - 60) * 14 / 23.0))
    return min(503, 300 + int(round((f1 - 84) * T['src_per_frame'])))
def nearest(k):
    while k not in kit.BY_K: k -= 1
    return k
def trace_id(f1): return kit.BY_K[nearest(src_k(f1))]['id']

# ---------------------------------------------------------------- STYLE BIBLE
BIBLE = dict(
  title='Card 05 style bible: one plate, one filled body',
  shape_kit=[
    dict(shape='diver pose', count=sum(1 for t in kit.TRACE if t['event'] != 'climbs'), source='cells/as-it-was/layers/diver/*.png via trace.json',
         draw='kit.draw_body(trace_id)', rule='photographic grey cut-out, uniform scale and left-right flip only; pivot at matte centroid on the trace position'),
    dict(shape='outline', source='the same diver mattes', draw='kit.draw_outline(trace_id)',
         rule='open green contour, 0-3 px, heaviest on the trailing side, nothing on the leading side, bare paper inside'),
    dict(shape='mast', source='cells/as-it-was/layers/mast_top.png, mast_shaft.png', draw='kit.draw_mast()', rule='hold point world (176,140); never moves'),
    dict(shape='attendant', source='cells/as-it-was/layers/attendant/*.png', draw='kit.draw_attendant(f1//3)', rule='feet at world (520,505), on threes, faces the tank'),
    dict(shape='splash', source='handmade, kit.draw_splash seed 5', draw='kit.draw_splash(f1-212)', rule='open green jets from the top of the disc; under rings and disc'),
    dict(shape='ring', source='stage.py', draw='stage.draw_rings_and_disc(global frame)', rule='opaque ring paper, open green edge, drawn after every body, on twos'),
    dict(shape='disc', source='stage.py', draw='stage.draw_rings_and_disc', rule='flat ochre at (701.6,409.6) r 112, drawn last, never drawn on'),
  ],
  stage_templates={
    'wide':       dict(cam=[1.0, 0.0, 0.0], shows='whole stage: mast left, disc right, attendant, the arc', body_px='112-152'),
    'close-mast': dict(cam=[2.67, -187.5, 149.65], shows='mast head and the body standing on it / leaving it', body_px='about 356',
                       note='scale 2.67 is the close scale cell 1 published (close_climb_cam_scale); the translation is blocking, set here'),
    'close-disc': dict(cam=list(T['cams']['close_disc']), shows='the disc, the attendant, the last third of the arc', body_px='about 374'),
  },
  blocking_templates={
    'ENTRY': dict(template='close-disc', f1=[190, 276], beats='body comes down the arc, goes behind the disc edge at 212, splash 212-, ring at 240'),
    'ARC':   dict(template='wide', f1=[150, 190], beats='body crosses the middle of the arc past its own outlines'),
    'HEAD':  dict(template='close-mast', f1=[68, 100], beats='stands at the mast head (68-84), leaves (84-100)'),
  },
  rules=[
    'one filled body: exactly one kit.draw_body call per frame; every other diving body is kit.draw_outline',
    'layer order: paper, outlines, mast, attendant, body, splash, rings, disc',
    'a close is a uniform scale + translation of the whole stage; the disc never moves in the world',
    'hard cuts only; a block may be played with direction -1; nothing is redrawn for that',
    'no type, no black shape, no red, no shadow or grain',
    'timing: body on ones at the run-1 rate (1.2754 source frames per film frame); attendant on threes; rings on twos',
  ],
  not_enacted=['face direction states (the body turn is cell 1, B39)', 'mouth shapes', 'expression atlas', 'phoneme chart', 'dialogue animation',
               "the grammar's own proof scene (four figures arguing over a prop)", 'comic timing'],
)
TEMPLATES = {k: tuple(v['cam']) for k, v in BIBLE['stage_templates'].items()}

# ---------------------------------------------------------------- the one frame function
def layer(f1, template, bg=None, parts=('outlines', 'mast', 'attendant', 'body', 'splash'), log=None, f=None):
    """Everything under rings and disc at run-1 frame f1 in a stage template. Pure function of (f1, template)."""
    cam = TEMPLATES[template]; k = nearest(src_k(f1)); t = kit.BY_K[k]
    img = kit.canvas() if bg is None else np.full((stage.H, stage.W, 3), bg, np.float32)
    if 'outlines' in parts:
        for ko in range(O['first'], 477, O['every']):
            if k >= ko + 6 and f1 >= 84: kit.draw_outline(img, kit.BY_K[nearest(ko)]['id'], cam, log=log, f=f)
    if 'mast' in parts: kit.draw_mast(img, cam)
    if 'attendant' in parts: kit.draw_attendant(img, f1 // 3, cam, log=log, f=f)
    if 'body' in parts: kit.draw_body(img, t['id'], cam, log=log, f=f)
    if 'splash' in parts and f1 >= T['splash_from']: kit.draw_splash(img, f1 - T['splash_from'], cam)
    return img
def frame(f1, template, gf, log=None, f=None):
    return kit.finish(layer(f1, template, log=log, f=f), gf, TEMPLATES[template])

# ---------------------------------------------------------------- the scene as blocks. ONE field differs between the two versions.
def block(version, name, direction, f1_lo=None, f1_hi=None):
    b = BIBLE['blocking_templates'][name]; lo = b['f1'][0] if f1_lo is None else f1_lo; hi = b['f1'][1] if f1_hi is None else f1_hi
    seq = list(range(lo, hi)); seq = seq[::-1] if direction < 0 else seq
    return dict(version=version, blocking=name, template=b['template'], direction=direction, f1=seq)
def scene():
    return [block('W-order', 'ENTRY', -1, 190, 246),     # 56: the splash folds shut, he rises feet first out of the disc
            block('W-order', 'ARC', -1),                 # 40: back up through his own outlines
            block('W-order', 'HEAD', -1),                # 32: arrives at the mast head, stands
            block('W-again', 'HEAD', +1, 68, 94),        # 26: stands, leaves again
            block('W-again', 'ENTRY', +1)]               # 86: close on the entry; ring 4 at f1 240 = global 1380
def schedule(blocks=None):
    out = []; n = 0
    for bi, b in enumerate(blocks or scene()):
        for f1 in b['f1']:
            out.append(dict(cell_frame=n, global_frame=CELL0 + n, block=bi, version=b['version'], blocking=b['blocking'], template=b['template'],
                            direction=b['direction'], f1=f1, trace_id=trace_id(f1))); n += 1
    return out
