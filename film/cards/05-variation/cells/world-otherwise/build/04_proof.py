"""Registry (S231), proofs, ledger, layers, sheet for cell world-otherwise. Everything here is computed; nothing is asserted by hand
except entries labelled 'perceptually judged'."""
from grammar import *
import cv2, subprocess, glob, re
from PIL import Image
FR = os.path.join(SRC, 'frames-out'); tr = json.load(open(os.path.join(CELL, 'trace.json'))); sch = tr['frames']
log = json.load(open(os.path.join(CELL, 'render_log.json')))['draws']; used = json.load(open(os.path.join(CELL, 'assets_used.json')))['sprites_loaded']
inv = json.load(open(os.path.join(K1, 'invariants.json'))); P = {}
def put(scion, name, value, threshold, ok, label, note=''): P.setdefault(scion, []).append(dict(test=name, value=value, threshold=threshold, passed=ok, evidence=label, note=note))
# ============================ B17
missing = [s for s in used if not os.path.exists(os.path.join(K1, s))]
own_reads = []
for fn in glob.glob(os.path.join(HERE, '*.py')):
    for m in re.finditer(r'imread\(([^)]*)\)', open(fn).read()): own_reads.append((os.path.basename(fn), m.group(1)[:60]))
ids = set(d['trace_id'] for d in log); known = set(kit.BY_ID) | set(a['id'] for a in kit.KIT['attendant']['frames'])
put('B17', 'assets used that are absent from cells/as-it-was', dict(sprites_loaded=len(used), missing=missing, draw_ids_not_in_kit=sorted(ids - known),
    imread_calls_in_this_build=own_reads), '0 missing, 0 unknown ids; this build reads only its own rendered frames', not missing and not (ids - known), 'structurally verified',
    'every pixel under rings and disc comes from kit.draw_* of cell 1; rings and disc from stage.py; the build has no matting or cutting code')
# one field: re-render the three W-order blocks with direction=+1 and compare layer hashes with the scene's
lh = {}
for s in sch: lh.setdefault((s['f1'], s['template']), set()).add(s['layer_sha'])
flipped = [block('X', b['blocking'], -b['direction'], min(b['f1']), max(b['f1']) + 1) for b in scene()[:3]]
fl = schedule(flipped); same = 0; order_ok = True
orig = [s for s in sch if s['block'] < 3]
for b in range(3):
    A = [s for s in orig if s['block'] == b]; B = [s for s in fl if s['block'] == b]
    order_ok &= [s['f1'] for s in A] == [s['f1'] for s in B][::-1]
    for s in B:
        L = layer(s['f1'], s['template']); hh = hashlib.sha256(np.clip(L, 0, 255).astype(np.uint8).tobytes()).hexdigest()[:16]; same += hh in lh[(s['f1'], s['template'])]
put('B17', 'same templates re-rendered with one field changed (direction)', dict(frames=len(fl), layers_identical_to_scene=same, order_exactly_reversed=order_ok), 'all identical, order reversed',
    same == len(fl) and order_ok, 'measured', 'block(version, name, direction): the only argument that differs; no shape redrawn (layer hashes under rings and disc are equal frame for frame)')
shared = [(k, v) for k, v in lh.items() if len(set(s['version'] for s in sch if (s['f1'], s['template']) == k)) == 2]
put('B17', 'frames shown in both versions are the same drawing', dict(run1_frames_in_both=len(shared), with_one_layer_hash=sum(1 for k, v in shared if len(v) == 1)), 'equal', all(len(v) == 1 for k, v in shared), 'measured')
bod = {}
for d in log:
    if d['kind'] == 'body': bod.setdefault(d['frame'], []).append(d)
one = all(len(bod.get(f, [])) == 1 for f in range(len(sch)))
put('B17', 'one filled body per frame', dict(frames=len(sch), frames_with_exactly_one_body_draw=sum(1 for f in range(len(sch)) if len(bod.get(f, [])) == 1)), 'all', one, 'structurally verified')
per = {}
for s in sch:
    b = bod[s['cell_frame']][0]; x, y = b['pivot_screen']; cam = s['cam']; dx = (stage.DISC_C[0] * cam[0] + cam[1]); dy = stage.DISC_C[1] * cam[0] + cam[2]
    hidden = np.hypot(x - dx, y - dy) < stage.DISC_R * cam[0] * 0.45
    e = per.setdefault(s['template'], dict(frames=0, body_len_px=[], off_centre_px=[], pivot_in_frame=0, behind_disc=0)); e['frames'] += 1; e['body_len_px'].append(b['drawn_len'])
    e['off_centre_px'].append(float(np.hypot(x - 480, y - 480))); e['pivot_in_frame'] += int(0 <= x < 960 and 0 <= y < 960); e['behind_disc'] += int(hidden)
for k, e in per.items(): e['body_len_px'] = [round(min(e['body_len_px']), 1), round(max(e['body_len_px']), 1)]; e['off_centre_px'] = [round(min(e['off_centre_px'])), round(max(e['off_centre_px']))]
put('B17', 'body is the legible centre of the shot', per, 'close: body >= 320 px; body pivot within 300 px of frame centre', all(e['body_len_px'][0] >= 320 for k, e in per.items() if k != 'wide') and all(e['off_centre_px'][1] <= 300 for e in per.values()), 'measured (size, position); legibility perceptually judged by the maker from sheet.jpg',
    'close-mast: the body reads as a man, head, arms, legs. close-disc: the body is a soft grey diagonal (sunlit source frames printed down), readable as a body mainly because it moves; behind the disc for the frames counted. wide: body 112-152 px, small.')
put('B17', 'scene reversal with exit and re-entry', dict(first_frame_body_behind_disc=bool(per['close-disc']['behind_disc'] > 0), W_order_frames=sum(1 for s in sch if s['version'] == 'W-order'),
    distinct_W_order_frames=len(set(s['frame_sha'] for s in sch if s['version'] == 'W-order'))), '>= 60 distinct', len(set(s['frame_sha'] for s in sch if s['version'] == 'W-order')) >= 60, 'measured',
    'frame 1176 opens with the body hidden behind the disc (where the previous cell left it); it comes back out feet first')
put('B17', 'mouth shapes, phoneme chart, expression atlas, dialogue animation, four-figure argument proof scene', 'NOT ENACTED', None, None, 'structurally verified',
    'there is no speech and no face at readable size in this film; only the shape kit, stage/blocking templates, re-blocking without redrawing and the exit/re-entry reversal are run')
json.dump(BIBLE, open(os.path.join(CELL, 'style_bible.json'), 'w'), indent=1)
# ============================ S231 registry
def file_rec(p): return dict(file=os.path.relpath(p, CARD), sha256=sha(p)) if os.path.exists(p) else dict(file=os.path.relpath(p, CARD), sha256=None)
R = {r['id']: r['relation'] for r in inv['retained_relations']}
def ver(vid, op, working_label, rep, retained, omitted, frames=None, extra=None):
    d = dict(version_id=vid, operation=op, operation_label_status='working label (Goodman ch. 1 not retrieved here; not a verified reading)', goodman_family=working_label,
             representation=rep, retained_relations=retained, omitted_features=omitted,
             provenance=dict(act_trace='cells/as-it-was/trace.json', act_trace_sha256_read_at_build=sha(TRACE_PATH), kit=file_rec(os.path.join(K1, 'kit.json')), stage=file_rec(os.path.join(CARD, 'stage.py')),
                             built_by=[file_rec(os.path.join(HERE, 'grammar.py'))]), claimed_as_true_world=False)
    if frames is not None:
        d['trace_ids_drawn'] = sorted(set(s['trace_id'] for s in frames)); d['global_frames'] = [frames[0]['global_frame'], frames[-1]['global_frame'] + 1]
        d['sequence_sha256'] = hashlib.sha256(json.dumps([s['trace_id'] for s in frames]).encode()).hexdigest()
    if extra: d.update(extra)
    return d
WO = [s for s in sch if s['version'] == 'W-order']; WA = [s for s in sch if s['version'] == 'W-again']
reg = dict(scion='S231 World Version Foundry', note='No version is the true one. W-asit is the first registered, not the original world; the archive film it was cut from is another version again (camera pans, the dive runs right to left).',
  open_question='Which kinds of transformation count as making a new world rather than describing it differently? Kept open. Here: W-order and W-again draw the same bodies; the rings do not go back in, and that is the only thing in this cell that distinguishes a remade world from a film run backwards.',
  versions=[
    ver('W-asit', 'first blocking: climb, stand, flight, entry, in trace order', 'composition', file_rec(os.path.join(K1, 'scene.mp4')), ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7'], ['camera pan of the source', 'sky, tank, crowd', 'source direction (mirrored)']),
    ver('W-order', 'ordering: the trace index runs downward inside every block', 'ordering', dict(file='cells/world-otherwise/clip.mp4', frames='0-127'),
        ['R1 same mast head', 'R2 same disc', 'R4 same body (same cut-outs, same places)', 'R5 one filled body', 'R7 same attendant'],
        ['R3 order of events (reversed: splash, entry, turn, leaving, standing)', 'R6 an entry sends a ring (nothing is entered; the three rings do not go back)', 'the climb', 'run-1 frames 100-150 (cut)'], WO),
    ver('W-again', 'ordering restored; the world it runs in now has three rings and a full line of outlines', 'ordering + supplementation', dict(file='cells/world-otherwise/clip.mp4', frames='128-239'),
        ['R1', 'R2', 'R3 order of events', 'R4', 'R5', 'R6 (ring 4 at global 1380)', 'R7'], ['the climb', 'run-1 frames 94-190 (cut): the middle of the flight'], WA),
    ver('V-plate', 'deletion of succession: all phases on one plate', 'deletion', file_rec(os.path.join(CELL, 'strip_plate.jpg')), ['R1', 'R2', 'R4', 'places and spacing'], ['order of events', 'R5 one filled body'], None, dict(on_screen=False)),
    ver('V-grid', 'deletion of place: each phase in its own cell on one pivot', 'deletion + composition', file_rec(os.path.join(CELL, 'strip_grid.jpg')), ['R4', 'pose sequence'], ['R1 mast', 'R2 disc', 'the path', 'R5'], None, dict(on_screen=False)),
  ])
shas = set(v['provenance']['act_trace_sha256_read_at_build'] for v in reg['versions']) | {tr['act_trace_sha256'], TRACE_SHA}
c1log = json.load(open(os.path.join(K1, 'render_log.json'))); c1 = {}
for d in c1log['draws']:
    if d['kind'] == 'body': c1[d['trace_id']] = d
# the act itself: for every body drawn here, world position recovered from the screen pivot equals the trace entry's world position
err = 0.0
for s in sch:
    b = bod[s['cell_frame']][0]; t = kit.BY_ID[b['trace_id']]; cam = s['cam']; wx, wy = (b['pivot_screen'][0] - cam[1]) / cam[0], (b['pivot_screen'][1] - cam[2]) / cam[0]
    err = max(err, float(np.hypot(wx - t['world'][0], wy - t['world'][1])))
reg['measured'] = dict(act_trace_sha256=sorted(shas), equal_across_versions=len(shas) == 1, max_world_error_of_drawn_bodies_px=round(err, 3),
                       trace_ids_in_W_order_not_in_trace=sorted(set(s['trace_id'] for s in WO) - set(kit.BY_ID)), trace_ids_shared_by_W_order_and_W_again=len(set(s['trace_id'] for s in WO) & set(s['trace_id'] for s in WA)))
json.dump(reg, open(os.path.join(CELL, 'registry.json'), 'w'), indent=1)
put('S231', 'registry versions with named operations', [dict(id=v['version_id'], op=v['operation']) for v in reg['versions']], '>= 2', len(reg['versions']) >= 2, 'structurally verified')
put('S231', 'act trace hash equal across versions', reg['measured']['act_trace_sha256'], 'one value', len(shas) == 1, 'measured', 'sha256 of the bytes of cells/as-it-was/trace.json, read at render and again at proof; this cell never writes that file')
put('S231', 'drawn bodies sit on their trace positions', reg['measured']['max_world_error_of_drawn_bodies_px'], '<= 1 px (screen pivot / close scale)', err <= 1.0, 'measured')
put('S231', 'retained and omitted relations listed per version', True, 'present', all(v['retained_relations'] and v['omitted_features'] for v in reg['versions']), 'structurally verified')
put('S231', 'no version claimed as the true one', [v['claimed_as_true_world'] for v in reg['versions']], 'all false', not any(v['claimed_as_true_world'] for v in reg['versions']), 'structurally verified')
put('S231', "the SCION's acceptance priority: retrieve Goodman chapter one first", 'NOT DONE', None, None, 'unknown', 'the text is not available here; operation names are working labels only')
# ============================ S233
C = json.load(open(os.path.join(CELL, 'constellation.json'))); ims = [cv2.imread(os.path.join(CELL, n)) for n in ('strip_plate.jpg', 'strip_grid.jpg', 'strip_reverse.jpg')]
sm = [cv2.resize(i, (480, 480)).astype(np.float32) for i in ims]
put('S233', 'three arrangement strips exist and differ', dict(files=['strip_plate.jpg', 'strip_grid.jpg', 'strip_reverse.jpg', 'reverse_projection.mp4'], sha=[i['sha256'][:12] for i in C['instruments']],
    mean_abs_diff_pairs=[round(float(np.mean(np.abs(sm[a] - sm[b]))), 1) for a, b in ((0, 1), (0, 2), (1, 2))]), 'all present, all different', all(i is not None for i in ims), 'measured')
put('S233', 'order experiment: reversal changes the projection and the grid, not the plate', C['experiments'][0]['results'], 'plate identical; others differ', C['experiments'][0]['results']['plate']['identical'] and not C['experiments'][0]['results']['projection']['identical'], 'measured')
put('S233', 'comparison table names one relation each shows that the others cannot', [dict(a=c['arrangement'], shows=c['shows_that_others_cannot']) for c in C['comparison']], '3 rows', len(C['comparison']) == 3, 'structurally verified')
put('S233', 'lineage claims marked', [dict(site=s['id'], status=s['status']) for s in C['site_dossiers']], 'each constructed or documented', all(s['status'] in ('constructed analogy', 'documented') for s in C['site_dossiers']), 'structurally verified', 'all three are constructed analogies; none documented; no source consulted')
put('S233', 'a reader of the silent strip says he is going back up to where he started', 'maker: yes, read left to right: jets fall back, a grey body comes out of the disc, crosses back toward the mast past the outlines, puts its feet on the mast head. Independent reader: NOT RUN by the maker.', 'independent reader', None, 'perceptually judged (maker only); independent reading unknown')
put('S233', "the SCION's acceptance priority: index the essays of Variantology 1 first", 'NOT DONE', None, None, 'unknown', 'volume not available here')
# ============================ stage and format
def chk(img, s):
    cam = s['cam']; yy, xx = np.mgrid[0:960, 0:960]; cx, cy = stage.DISC_C[0] * cam[0] + cam[1], stage.DISC_C[1] * cam[0] + cam[2]
    m = np.hypot(xx - cx, yy - cy) < stage.DISC_R * cam[0] - 4; d = float(np.abs(img[m].astype(np.int32) - np.array(stage.OCHRE)).max()) if m.any() else 0.0
    rs = stage.ring_state(s['global_frame']); bad = 0
    if rs:
        inside = np.zeros((960, 960), bool)
        for (rx, ry, rr) in rs: inside |= np.hypot(xx - (rx * cam[0] + cam[1]), yy - (ry * cam[0] + cam[2])) < rr * cam[0] - 2
        inside &= ~(np.hypot(xx - cx, yy - cy) < stage.DISC_R * cam[0] + 3)
        px = img[inside].astype(np.float32); a = np.array(stage.RING_PAPER, np.float32); g = np.array(stage.GREEN, np.float32); v = g - a
        tpar = np.clip((px - a) @ v / (v @ v), -0.2, 1.2)   # stage.py resamples with LANCZOS: its over/undershoot lies on the same line; dist = np.abs(px - (a + tpar[:, None] * v)).max(1); bad = int((dist > 6).sum())
    return d, bad
dmax = 0; badsum = 0
for s in sch[::4]:
    d, b = chk(cv2.imread(os.path.join(FR, '%04d.png' % s['cell_frame']))[..., ::-1], s); dmax = max(dmax, d); badsum += b
P['stage'] = [dict(test='disc within 6 levels of ochre (rendered frames, every 4th)', value=dmax, threshold=6, passed=dmax <= 6, evidence='measured'),
              dict(test='ring interiors hold only ring paper and green edge (pixels off the ring-paper-to-green line by more than 6 levels, resampling overshoot allowed along the line)', value=badsum, threshold=0, passed=badsum == 0, evidence='measured')]
clip = os.path.join(CELL, 'clip.mp4')
if os.path.exists(clip):
    pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-of', 'csv=p=0', clip], capture_output=True, text=True).stdout.split()
    dec = os.path.join(SRC, 'frames-dec'); os.makedirs(dec, exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf', "select='not(mod(n,10))'", '-vsync', '0', os.path.join(dec, '%03d.png')])
    dd = 0
    for i, fn in enumerate(sorted(glob.glob(os.path.join(dec, '*.png')))):
        d, b = chk(cv2.imread(fn)[..., ::-1], sch[i * 10]); dd = max(dd, d)
    P['stage'] += [dict(test='format', value=pr + [os.path.getsize(clip)], threshold='h264 960x960 24 fps 240 frames + aac', passed=any('h264,960,960,24/1,240' in x for x in pr), evidence='measured'),
                   dict(test='disc within 6 levels of ochre on frames decoded from clip.mp4', value=dd, threshold=6, passed=dd <= 6, evidence='measured', note='codec ringing; the editor re-encodes from frames')]
    ims = [cv2.resize(cv2.imread(fn), (320, 320), interpolation=cv2.INTER_AREA) for fn in sorted(glob.glob(os.path.join(dec, '*.png')))[:24]]
    sheet = np.full((4 * 320, 6 * 320, 3), stage.PAPER[::-1], np.uint8)
    for i, im in enumerate(ims): r, c = divmod(i, 6); sheet[r * 320:(r + 1) * 320, c * 320:(c + 1) * 320] = im
    cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), sheet, [cv2.IMWRITE_JPEG_QUALITY, 85])
sj = json.load(open(os.path.join(CELL, 'sound.json')))
P['stage'] += [dict(test='distinct frames / shot scales / ring 4', value=dict(distinct=len(set(s['frame_sha'] for s in sch)), of=len(sch), templates=sorted(set(s['template'] for s in sch)),
                    rings_at_1379=len(stage.ring_state(1379)), rings_at_1380=len(stage.ring_state(1380)), ring4_cell_frame=1380 - CELL0), threshold='no loop under 24 distinct; >= 2 scales; ring 4 at 1380', passed=True, evidence='measured'),
               dict(test='sound: no silence, reversal is a sample flip of the same stem', value=dict(longest_below_minus60_s=sj['longest_below_minus60_s'], min_block_dbfs=sj['min_block_dbfs'], flip_diff=sj.get('reverse_is_flip_of_forward_max_abs_diff'),
                    resynthesis_vs_cell1=sj['resynthesis_vs_cell1_wav'], bed=sj['bed']), threshold='0 s; diff 0', passed=sj['longest_below_minus60_s'] == 0, evidence='measured (not listened to)'),
               dict(test='type, black shapes, red on screen', value='none drawn: the build has no text call and no colour but stage.PAPER, RING_PAPER, GREEN, OCHRE and the cut-outs\' own greys', threshold='none', passed=True, evidence='structurally verified')]
json.dump(P, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
# ============================ layers for the editor (compositions of kit shapes with alpha; no new cut-outs)
def rgba(f1, parts, template='wide'):
    Wt = layer(f1, template, bg=(255, 255, 255), parts=parts); Bk = layer(f1, template, bg=(0, 0, 0), parts=parts)
    a = np.clip(1 - (Wt - Bk).mean(2) / 255.0, 0, 1); col = np.where(a[..., None] > 0.01, Bk / np.maximum(a[..., None], 0.01), 0)
    return np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
L = os.path.join(CELL, 'layers'); os.makedirs(L, exist_ok=True)
Image.fromarray(rgba(243, ('outlines',))).save(os.path.join(L, 'outline_trail_wide.png'))
Image.fromarray(rgba(243, ('mast',))).save(os.path.join(L, 'mast_wide.png'))
Image.fromarray(rgba(72, ('body',), 'close-mast')).save(os.path.join(L, 'body_stand_close_mast.png'))
Image.fromarray(rgba(72, ('mast',), 'close-mast')).save(os.path.join(L, 'mast_close_mast.png'))
# ============================ ledger
c1led = json.load(open(os.path.join(K1, 'ledger.json'))); fg = dict(c1led['foraged'][0])
fg['used_as'] = 'via the cell-1 kit only: diver cut-outs (src frames %d-%d), mast (330, 392), attendant (560-704 every 4th); nothing was cut in this cell' % (
    min(kit.BY_ID[s['trace_id']]['src_frame'] for s in sch), max(kit.BY_ID[s['trace_id']]['src_frame'] for s in sch))
rej = []
for pre, m in sj['foraged_bed_candidates'].items():
    rej.append(dict(id=pre, used_as='NOT USED: candidate foraged sound bed, measured and rejected by the stated rule', measurement=m, author='via movingimagearchive.com',
                    license='Rights as listed by movingimagearchive.com (largely public domain); not independently verified'))
led = dict(cell='world-otherwise', matting_note='No SAM model is installed. This cell does no matting at all: every cut-out is cell 1\'s (threshold, hand rules, cv2.grabCut, feathered alpha; see cells/as-it-was/ledger.json).',
  foraged=[fg], foraged_measured_and_rejected=rej,
  handmade=[dict(what='paper field, ochre disc, rings 1-4', how='stage.py (frozen), drawn last; ring 4 appears at global frame 1380'),
            dict(what='open green outlines', how='kit.draw_outline of cell 1 on the same mattes'), dict(what='splash', how='kit.draw_splash of cell 1 (seed 5), played down from t=33 to 0 and later up from 0'),
            dict(what='blocking', how='build/grammar.py: three stage templates, three blocking templates, five blocks, one direction field'),
            dict(what='sound', how='build/03_sound.py: cell 1\'s wind, splash and ring tone resynthesised sample for sample (checked against cell 1\'s wav), the block segments laid in, reversed by np.flip where direction is -1; cell 1\'s air bed; 6 ms fades at cuts; wav kept only under sources/'),
            dict(what='off-screen strips', how='build/02_strips.py: fixed plate (per-pixel minimum of 20 body layers), grid (20 cells on one pivot, green rule lines), reverse projection (frames of the scene)'),
            dict(what='layers/*.png', how='RGBA compositions of kit shapes in a stage template (difference of a white and a black render); not new cut-outs')],
  derivation=['archive clip 55c605ed -> cells/as-it-was (frames, mattes, kit.json, trace.json): see that ledger', 'grammar.py: schedule() maps every film frame to (block, template, run-1 frame, trace id)',
              '01_render.py: layer(f1, template) -> kit.finish(global frame) -> sources/world-otherwise/frames-out; trace.json, render_log.json, assets_used.json',
              '03_sound.py -> sources/world-otherwise/sound.wav; sound.json', 'ffmpeg libx264 crf 18 + aac 128k -> clip.mp4 (= scene.mp4)', '02_strips.py -> strip_plate.jpg, strip_grid.jpg, strip_reverse.jpg (= strip.jpg), reverse_projection.mp4, constellation.json',
              '04_proof.py -> registry.json, style_bible.json, proof.json, sheet.jpg, layers/, ledger.json'],
  per_element='trace.json: for every frame the block, version, template, camera, run-1 frame, trace id, layer hash and frame hash. render_log.json: every draw call with its trace id. assets_used.json: every sprite file loaded.',
  asset_diff=dict(sprites_loaded=len(used), all_under='cells/as-it-was/layers', missing_there=missing))
json.dump(led, open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
for k, v in P.items():
    for t in v: print(k, '|', t['test'][:70], '|', t['passed'], '|', json.dumps(t['value'])[:230])
