"""S233 Variant Constellation: the same act trace in three apparatus arrangements, each implemented, kept off screen.
A fixed plate (all phases on one plate), a grid (each phase in its own cell), reverse projection (phases in succession, order reversed).
Each is built twice, from the trace in ascending and in descending order, so that what each arrangement does with ORDER is measured."""
from grammar import *
import cv2
from PIL import Image
PH = list(range(84, 244, 8))                    # 20 phases of the flight, run-1 frames 84..236
def h(a): return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
def u8(x): return np.clip(x, 0, 255).astype(np.uint8)
# ---- A. fixed plate: every phase exposed on the same plate. Exposure accumulates as darkening (per-pixel minimum), like repeated
#         exposure of one negative, so the accumulation itself has no order.
def plate(order):
    acc = layer(PH[0], 'wide', parts=('mast', 'attendant'))
    for f1 in order: acc = np.minimum(acc, layer(f1, 'wide', parts=('body',)))
    return kit.finish(acc, CELL0, TEMPLATES['wide'])
pa, pd = plate(PH), plate(PH[::-1])
# ---- B. grid: each phase alone in its own cell, the body pivot at the cell centre, same scale; no mast, no disc, no path.
CW = 240
def cellimg(f1):
    t = kit.BY_K[nearest(src_k(f1))]; img = np.full((CW, CW, 3), stage.PAPER, np.float32)
    kit.draw_body(img, t['id'], (1.25, CW / 2 - 1.25 * t['world'][0], CW / 2 - 1.25 * t['world'][1])); return u8(img)
def grid(order):
    g = np.full((4 * CW, 5 * CW, 3), stage.PAPER, np.uint8)
    for i, f1 in enumerate(order):
        r, c = divmod(i, 5); g[r * CW:(r + 1) * CW, c * CW:(c + 1) * CW] = cellimg(f1)
        g[r * CW:(r + 1) * CW, c * CW] = stage.GREEN; g[r * CW, c * CW:(c + 1) * CW] = stage.GREEN      # cell edges: handmade rule lines
    return g
ga, gd = grid(PH), grid(PH[::-1])
# ---- C. reverse projection: one phase at a time, in succession; the film frames of W-order (cell frames 0-127). Shown here as a
#         12-frame silent, textless strip in screen order, with the same frames in ascending trace order as the control.
FR = os.path.join(SRC, 'frames-out')
def strip(idx, cols=6):
    ims = [cv2.imread(os.path.join(FR, '%04d.png' % i))[..., ::-1] for i in idx]; s = 320
    rows = (len(ims) + cols - 1) // cols; out = np.full((rows * s + (rows - 1) * 6, cols * s + (cols - 1) * 6, 3), stage.PAPER, np.uint8)
    for i, im in enumerate(ims):
        r, c = divmod(i, cols); out[r * (s + 6):r * (s + 6) + s, c * (s + 6):c * (s + 6) + s] = cv2.resize(im, (s, s), interpolation=cv2.INTER_AREA)
    return out
IDX = [2, 14, 26, 36, 46, 54, 60, 74, 90, 98, 112, 126]
sr, sf = strip(IDX), strip(IDX[::-1])
save = lambda n, a, q=88: Image.fromarray(a).save(os.path.join(CELL, n), quality=q)
save('strip_plate.jpg', pa); save('strip_grid.jpg', ga); save('strip_reverse.jpg', sr); save('strip.jpg', sr)
Image.fromarray(sf).save(os.path.join(SRC, 'strip_forward_control.jpg'), quality=88)
# reverse projection as a moving artifact (silent), off screen
import subprocess
lst = os.path.join(SRC, 'rev.txt'); open(lst, 'w').write(''.join("file '%s'\nduration %f\n" % (os.path.join(FR, '%04d.png' % i), 1 / 24) for i in range(128)))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'scale=480:480,fps=24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '26', '-an', os.path.join(CELL, 'reverse_projection.mp4')])
# ---- measurements: what each arrangement does with place, pose and order
sch = schedule(); P = [kit.BY_K[nearest(src_k(f))] for f in PH]
gaps = [float(np.hypot(P[i + 1]['world'][0] - P[i]['world'][0], P[i + 1]['world'][1] - P[i]['world'][1])) for i in range(len(P) - 1)]
ang = [P[i].get('angle_stage', None) for i in range(len(P))]
rev = [s for s in sch if s['version'] == 'W-order']; f1s = [s['f1'] for s in rev]
splash_before_body_out = sum(1 for s in rev if s['f1'] >= T['splash_from'])
def mad(a, b): return round(float(np.mean(np.abs(a.astype(np.float32) - b.astype(np.float32)))), 3)
small = lambda a: cv2.resize(a, (480, 480), interpolation=cv2.INTER_AREA)
C = dict(
  scion='S233 Variant Constellation Workshop', act_trace_sha256=TRACE_SHA, phases_run1_frames=PH,
  evidence_boundary='Variantology 1 was not available here and no essay was read. The three arrangements are instruments built for this film. Every named resemblance below is a constructed analogy made from general knowledge; none is a documented lineage and none was checked against a source.',
  site_dossiers=[
    dict(id='SITE-plate', resembles='chronophotography on a fixed plate (E.-J. Marey, 1880s)', status='constructed analogy', source_consulted=None),
    dict(id='SITE-grid', resembles='serial photographs mounted as a grid of separate frames (E. Muybridge, 1870s-80s)', status='constructed analogy', source_consulted=None),
    dict(id='SITE-reverse', resembles='a film strip run backwards through the projector (early cinema showmen, 1890s)', status='constructed analogy', source_consulted=None),
  ],
  instruments=[
    dict(id='INS-plate', site='SITE-plate', operation='accumulate every phase at its own place on one surface (per-pixel minimum = repeated exposure)', file='strip_plate.jpg', sha256=h(pa), implemented=True),
    dict(id='INS-grid', site='SITE-grid', operation='give every phase its own cell, pivot at the cell centre, cells in reading order', file='strip_grid.jpg', sha256=h(ga), implemented=True),
    dict(id='INS-reverse', site='SITE-reverse', operation='show one phase at a time in succession, order of succession reversed', file='reverse_projection.mp4 (128 frames, silent) and strip_reverse.jpg (12 of them)', sha256=h(sr), implemented=True),
  ],
  experiments=[
    dict(id='EXP-order', question='what happens to each arrangement when the same trace is fed in descending instead of ascending order?', results=dict(
      plate=dict(ascending_sha=h(pa)[:16], descending_sha=h(pd)[:16], identical=bool(h(pa) == h(pd)), mean_abs_diff=mad(pa, pd)),
      grid=dict(identical=bool(h(ga) == h(gd)), mean_abs_diff=mad(ga, gd), note='same 20 cells, places exchanged'),
      projection=dict(identical=bool(h(sr) == h(sf)), mean_abs_diff=mad(sr, sf), note='same frames, succession exchanged')), label='measured'),
    dict(id='EXP-place', question='where is the body in each?', results=dict(
      plate='20 different places; gap between neighbouring phases grows from %.1f to %.1f px (speed is legible as spacing)' % (gaps[0], gaps[-1]),
      grid='one place: every pivot at its cell centre (path removed by construction)',
      projection='one body per frame at its trace place; the path exists only across frames'), label='measured'),
    dict(id='EXP-pose', question='how readable is the turn?', results=dict(
      plate='bodies about 112-152 px, overlapping near the mast head', grid='body axis angle by cell (deg): %s' % [None if a is None else round(a) for a in ang],
      projection='one pose at a time, up to 374 px in the closes'), label='measured / perceptually judged'),
    dict(id='EXP-cause', question='can the arrangement show an effect before its cause?', results=dict(
      plate='no: there is no before', grid='only by the convention of reading order',
      projection='yes: in W-order %d frames show splash jets while the body has not yet come out of the disc; the run-1 frame index falls monotonically in each block: %s' % (
          splash_before_body_out, all(f1s[i + 1] < f1s[i] or sch[i + 1]['block'] != sch[i]['block'] for i in range(len(f1s) - 1)))), label='measured'),
  ],
  comparison=[
    dict(arrangement='fixed plate', shows_that_others_cannot='the whole path at once and speed as the spacing between bodies', cannot_show='which way time ran: the plate from the reversed trace is the same picture', breaks_rule='20 filled bodies at once (the one-filled rule), so it is not put on screen'),
    dict(arrangement='grid', shows_that_others_cannot='the turn of the body alone, pose against pose at one scale on one pivot', cannot_show='the path, the mast, the disc: where he is', breaks_rule='20 filled bodies; cells are a diagram'),
    dict(arrangement='reverse projection', shows_that_others_cannot='succession itself: the splash before the entry, the body arriving at the place it left', cannot_show='two phases side by side', breaks_rule='none: one filled body per frame'),
  ],
  scene_uses='reverse projection for W-order, over the film\'s standing plate of open outlines (cell 1\'s arrangement, which is a fixed plate with every phase but one emptied to an edge).',
  why='It is the only one of the three in which reversal makes a difference that can be seen (EXP-order: the plate is unchanged by it) and the only one that keeps one filled body. The grid is not used on screen at all.',
  disagreements_kept=['Whether the per-pixel minimum is a fair model of a multiply exposed plate was not tested against any plate.',
                      'The strip of 12 stills is read left to right; a reader who reads it right to left gets the control. Only the moving version fixes the direction.'],
  open_question='Which cases or traditions are privileged in the collection\'s construction? Not answerable here: the volume was not read.')
json.dump(C, open(os.path.join(CELL, 'constellation.json'), 'w'), indent=1)
print(json.dumps(C['experiments'], indent=1)[:2500])
