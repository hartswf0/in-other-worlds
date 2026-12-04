#!/usr/bin/env python3
"""Card 03: derivation ledger (B54 / S183 / S215), credits.json, proofs.json (S273 table + S274 registry).
Run after film.py, audit.py, matte_audit.py, cause_strips.py. Everything written here is read from files on disk or measured here;
verdicts quoted from cell makers and cell critics are marked as such."""
import os, sys, json, hashlib, glob, subprocess
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = lambda *p: os.path.join(CARD, *p)
sys.path.insert(0, C('build')); import film as F
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def shas(p): return sha(p) if os.path.isfile(p) else None
def dir_hash(d, pat='*'):
    fs = sorted(f for f in glob.glob(os.path.join(d, pat)) if os.path.isfile(f)); h = hashlib.sha256()
    for f in fs: h.update(os.path.basename(f).encode()); h.update(sha(f).encode())
    return h.hexdigest(), len(fs)
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
plan = json.load(open(C('plan.json'))); edl = json.load(open(C('build', 'edl.json'))); aud = json.load(open(C('proof', 'audit_results.json'))); mat = json.load(open(C('proof', 'matte_audit.json')))
snd = json.load(open(C('build', 'sound_report.json'))); CELLS = ['house', 'put', 'refuse', 'turn', 'look-in']
cl = {c: json.load(open(C('cells', c, 'ledger.json'))) for c in CELLS}
idx = {c['id']: c for c in json.load(open(C('sources', 'clips.json')))}
allidx = {c['id']: c for c in json.load(open('/home/user/bolas/tools/allways-forage/index.json'))}

# ------------------------------------------------------------------ credits
NOT_ON_SCREEN = {'6a336c56': 'cell house: room cut and built but not on screen (tour steps 1-2 fall before the shot)', '46874a7c': 'cell house: room cut and built but not on screen'}
cred = {}; unused = []
for c in CELLS:
    for f in cl[c]['foraged']:
        i8 = f['id'][:8]; meta = allidx.get(f['id']) or idx.get(f['id']) or {}
        year = f.get('year') or meta.get('year'); title = f['title'] if (not year or str(year) in f['title']) else '%s (%s)' % (f['title'], year)
        if i8 in NOT_ON_SCREEN:
            unused.append(dict(id=f['id'], title=title, reason=NOT_ON_SCREEN[i8])); continue
        e = cred.setdefault(i8, dict(title=title if year else title + ' (year not given by the archive)', author='via movingimagearchive.com', license=LIC, source_url=f['source_url'],
                                     start=meta.get('start', f.get('start')), end=meta.get('end', f.get('end')), times_are='range of the cached clip in the source film (s); frames and intervals actually used are in ledger.json and the cell ledgers',
                                     used_as=[], id=f['id']))
        e['used_as'].append('cell %s: %s' % (c, f['used_as']))
bed = allidx['156dc09e-7702-57c5-8610-362d27e1b980']
cred.setdefault('156dc09e', dict(title='All My Babies (1953)', author='via movingimagearchive.com', license=LIC, source_url=bed['page'], start=bed['start'], end=bed['end'], used_as=[], id=bed['id']))['used_as'].append(
    'editor: room tone 0.3-9.3 s of the clip, forward then backward, under the whole film and alone under the end card (sound only)')
credits = dict(card='03 The Nested World', note='Every foraged item on screen or audible in film.mp4. Rights were not checked per film by anyone in this swarm; the licence line is the archive-level statement. Nothing is marked copyrighted or non-free in the cache; cell turn records that Let\'s Go To The Movies (1948) is an RKO short sponsored by the Academy whose status it could not confirm.',
               foraged=[dict(v, used_as='; '.join(v['used_as'])) for v in cred.values()],
               handmade=['black and ochre discs with paper hollows (flat circles drawn in code; motion from cells/put/build/law.py)', 'hand rigs, pegs, crank, pulley, chain, sleeve outline, ground scraps (code, cells turn / put / house)',
                         'synthesised key click (cell house), rumble (cell refuse), rolling rattle, scrape and scrap ticks (cell turn)', 'end card figure drawn from cells/put/world.json'],
               from_the_plate=['three lines of type on the end card: ink coverage of ref/card.png (crop of field-atlas/media/V057.webp) rows 14-44, 248-292, 298-330, enlarged 2.6519x'],
               cut_but_not_in_the_film=unused, generated_imagery='none', text_to_speech='none')
json.dump(credits, open(C('credits.json'), 'w'), indent=1)

# ------------------------------------------------------------------ derivation graph
nodes = {}; edges = []
def node(i, **k): nodes[i] = dict(id=i, **k); return i
def edge(a, b, op, loss): edges.append(dict(used=a, generated=b, op=op, loss=loss))
for i8, v in cred.items():
    lp = (allidx.get(v['id']) or {}).get('media', {}).get('clip')
    node('src:' + i8, type='archive clip (cached)', title=v['title'], source_url=v['source_url'], start=v['start'], end=v['end'], rights=LIC, local_sha256=shas(lp) if lp else None)
node('plate', type='plate crop', file='ref/card.png', sha256=sha(C('ref', 'card.png')), rights='the project\'s own plate (field-atlas/media/V057.webp)')
stores = {'house': ('sources/house/frames-out', None), 'put': ('cells/put/frames-render', None), 'refuse': ('cells/refuse/frames-render', None), 'turn': (None, 'cells/turn/clip.mp4'), 'look-in': ('cells/look-in/frames-render', None)}
stem = dict(house='sources/house/house_mix.wav', put='sources/put/put.wav', refuse='sources/refuse/refuse_mix.wav', turn='sources/turn/turn_mix.wav', **{'look-in': 'sources/look-in/mix.wav'})
code = dict(house='cells/house/build', put='cells/put/build', refuse='cells/refuse/build', turn='cells/turn/build', **{'look-in': 'cells/look-in/build'})
for c in CELLS:
    lh, ln = dir_hash(C('cells', c, 'layers')); ch, cn = dir_hash(C(code[c]), '*.py')
    node('layers:' + c, type='cut-outs and mattes', dir='cells/%s/layers' % c, files=ln, sha256=lh, segmentation=mat['seeds'].get(c, {}).get('method') or 'see ' + mat['seeds'].get(c, {}).get('file', ''))
    node('code:' + c, type='handmade (code): rigs, laws, discs, scores', dir=code[c], files=cn, sha256=ch)
    if stores[c][0]:
        fh, fn = dir_hash(C(stores[c][0]), '*.png'); node('frames:' + c, type='cell frame store (pre-encode PNG)', dir=stores[c][0], files=fn, sha256=fh, committed=False)
    else:
        node('frames:' + c, type='cell clip (H.264), decoded by the editor', file=stores[c][1], sha256=sha(C(stores[c][1])))
    node('stem:' + c, type='cell sound mix (wav)', file=stem[c], sha256=sha(C(stem[c])), committed=False)
    for f in cl[c]['foraged']:
        i8 = f['id'][:8]
        if 'src:' + i8 in nodes:
            edge('src:' + i8, 'layers:' + c, 'ffmpeg frame extraction, crop, cv2.grabCut / polygon / analytic circle matte, scaling (cell ledger: cells/%s/ledger.json)' % c,
                 'frames outside the used interval; everything outside the matte; cache is already a 320x240 or 640x480 H.264 transcode of an unknown transfer; rescaling softens')
            edge('src:' + i8, 'stem:' + c, 'audio excerpt and gain (cell sound logs)', 'everything outside the excerpt; original level; sync where the excerpt is moved')
    edge('layers:' + c, 'frames:' + c, 'composite over paper by the cell renderer', 'none beyond 8-bit rounding' if stores[c][0] else 'H.264 4:2:0 encode of the cell clip (first generation)')
    edge('code:' + c, 'frames:' + c, 'render', 'none'); edge('code:' + c, 'stem:' + c, 'synthesised layers where logged as handmade', 'none')
node('world', type='retained world state', file='cells/put/world.json', sha256=sha(C('cells', 'put', 'world.json'))); edge('code:put', 'world', 'law run to rest, state written by render.py', 'history (kept separately in logs/events.json)')
node('code:film', type='handmade (code): assembly', file='build/film.py', sha256=sha(C('build', 'film.py')))
for s in edl['segments']:
    a, b = s['film_frames']; h = hashlib.sha256(''.join(edl['frame_sha256'][a:b]).encode()).hexdigest()
    node('seg:' + s['id'], type='film segment (pre-encode frames)', film_frames=[a, b], t=s['t'], sha256=h, note=s.get('note'))
    if s['cell'] == 'end':
        edge('world', 'seg:' + s['id'], 'four circles drawn at 4x and area-averaged', 'state "rocking" of the middle (0.72 px off rest) is kept as is')
        if s['id'] != 'E1': edge('plate', 'seg:' + s['id'], 'type rows cropped, ink coverage from luminance, Lanczos 2.6519x, composited in sampled ink colour', 'paper texture and JPEG grain of the plate; edges softened by enlargement; colour reduced to one ink value per row')
    else:
        edge('frames:' + s['cell'], 'seg:' + s['id'], 'cut %s' % s['span'] + (' and 1.4x Lanczos punch-in about (520,420)' if 'punch' in s else ''),
             ('frames outside the span' + ('; frame edges outside the crop; resampling blur' if 'punch' in s else '')) if s['cell'] != 'turn' else 'frames outside the span; decoded from a lossy clip, so this segment is second-generation after the final encode')
    edge('code:film', 'seg:' + s['id'], 'assembly', 'none')
node('src:156dc09e:bed', type='audio excerpt', sha256=shas(C('sources', 'film', '156dc09e.wav')), interval_s=[0.3, 9.3]); edge('src:156dc09e', 'src:156dc09e:bed', 'ffmpeg decode to mono 48 kHz, cut, reversed copy appended, gain %+.1f dB' % snd['bed']['gain_db'], 'picture; rest of the clip')
node('mix', type='film sound track (wav)', file='sources/film/film.wav', sha256=sha(C('sources', 'film', 'film.wav')), committed=False)
for c in CELLS: edge('stem:' + c, 'mix', 'cut to the picture cut, gain %+.1f dB, 4 ms declick at cuts' % snd['cell_gain_db'][c], 'trimmed frames; three stretches replaced by less voiced stretches of the same clips (build/sound_report.json), which loses sync there')
edge('src:156dc09e:bed', 'mix', 'summed under everything', 'none'); edge('code:film', 'mix', 'mix and peak scale', 'overall level scaled by %.2f to keep peaks under 0.89' % (0.89 / snd['peak_before_scale']))
for i8 in ('5c34a4f6', '77a0080e', '7102b861'): edge('src:' + i8, 'mix', 'replacement stretch taken from the clip\'s own track (build/sound_report.json)', 'sync')
node('film', type='final film', file='film.mp4', sha256=sha(C('film.mp4')), bytes=os.path.getsize(C('film.mp4')))
for s in edl['segments']: edge('seg:' + s['id'], 'film', 'libx264 crf %s yuv420p bt709' % edl['encode']['crf'], 'chroma 4:2:0; ringing at flat-colour edges (measured in proof/audit_results.json B3); first frames of the twin differ by %.3f after encode' % aud['B2']['first_frame_mad_decoded'])
edge('mix', 'film', 'AAC 112 kb/s mono', 'lossy audio coding')
# acyclicity (Kahn) + control with an injected back edge
def acyclic(E):
    ind = {n: 0 for n in nodes}; out = {n: [] for n in nodes}
    for e in E: ind[e['generated']] += 1; out[e['used']].append(e['generated'])
    q = [n for n in nodes if ind[n] == 0]; seen = 0
    while q:
        n = q.pop(); seen += 1
        for m in out[n]:
            ind[m] -= 1
            if ind[m] == 0: q.append(m)
    return seen == len(nodes)
dangling = [e for e in edges if e['used'] not in nodes or e['generated'] not in nodes]
nohash = [n['id'] for n in nodes.values() if not (n.get('sha256') or n.get('local_sha256'))]
reach = set(); stack = ['film']; back = {}
for e in edges: back.setdefault(e['generated'], []).append(e['used'])
while stack:
    n = stack.pop()
    if n in reach: continue
    reach.add(n); stack += back.get(n, [])
# rebuild check (B54): the end card from ledger records alone, and 40 sampled segment frames re-read from their stores
ef, _, _ = F.end_frames(); ok_end = all(hashlib.sha256(im.tobytes()).hexdigest() == edl['frame_sha256'][[s for s in edl['segments'] if s['id'] == sid][0]['film_frames'][0]] for sid, n, im in ef)
rng = np.random.RandomState(3); ok = 0; tried = 0
for s in [s for s in edl['segments'] if s['cell'] not in ('end', 'turn')]:
    for i in rng.choice(np.arange(*s['span']), 5, replace=False):
        im = cv2.imread(C(s['store'], '%04d.png' % i)); im = F.punch(im, s['punch']['k'], s['punch']['c']) if 'punch' in s else im
        tried += 1; ok += hashlib.sha256(im.tobytes()).hexdigest() == edl['frame_sha256'][s['film_frames'][0] + int(i) - s['span'][0]]
ledger = dict(card='03 The Nested World', scions='B54 Provenance Graph, S183 Derivation Ledger, S215 Chain of Reference', graph=dict(nodes=list(nodes.values()), edges=edges),
              checks=dict(acyclic=acyclic(edges), control_injected_back_edge_detected=not acyclic(edges + [dict(used='film', generated='src:5c34a4f6')]), dangling_edges=len(dangling), nodes=len(nodes), edges=len(edges),
                          nodes_without_hash=nohash, source_nodes_not_reaching_film=[n for n in nodes if n.startswith('src:') and n not in reach],
                          rebuild_end_card_from_records_matches_frame_hashes=bool(ok_end), rebuild_sampled_frames_from_stores=dict(tried=tried, identical=int(ok))),
              cell_ledgers={c: dict(file='cells/%s/ledger.json' % c, sha256=sha(C('cells', c, 'ledger.json'))) for c in CELLS}, cell_graph_refuse=dict(file='cells/refuse/graph.json', sha256=sha(C('cells', 'refuse', 'graph.json'))),
              segmentation='B30 SAM 2 not run: no SAM model is installed. Mask proposals are cv2.grabCut with hand-drawn polygons or hulls, thresholds, or analytic circles; seeds and corrections are in cells/*/layers/*.json and summarised in matte_audit.json. The editor cut no new matte.',
              limits=['Hashes of archive clips are of the cached transcodes, not of any archival master.', 'Frame stores and wavs are git-ignored; their hashes are recorded here but the files are not committed.',
                      'Layer-level lineage (which matte from which frame) is in the cell ledgers and cells/refuse/graph.json; this graph is at the level clip -> cell layers -> cell frames -> segment -> film.',
                      'Recorded provenance versus truthful provenance: titles, years and rights are the cache index\'s assertions, taken on trust (single witness).'])
json.dump(ledger, open(C('ledger.json'), 'w'), indent=1)
json.dump(mat, open(C('matte_audit.json'), 'w'), indent=1)

# ------------------------------------------------------------------ S274 registry
sw = json.load(open('/home/user/bolas/paeleo/scion/swarms.json'))
def walk(o):
    if isinstance(o, dict):
        if 'prompt' in o and 'id' in o: yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
BOL = {str(o['id']): hashlib.sha256(o['prompt'].encode()).hexdigest() for o in walk(sw)}
def inst(s):
    if s.startswith('B'): return dict(source='bolas/paeleo/scion/swarms.json id %s' % s[1:], prompt_sha256=BOL.get(s[1:]))
    g = glob.glob('/home/user/in-other-worlds/research/scion/instructions/%s-*.md' % s[1:]); return dict(source='research/scion/instructions/' + os.path.basename(g[0]), sha256=sha(g[0])) if g else dict(source='missing')
def art(*ps): return [dict(file=p, exists=os.path.exists(C(p)), sha256=shas(C(p))) for p in ps]
CRIT = dict(house='pass', put='pass', refuse='fail (verdict as handed to the editor; the cell report describes a repair r1; no critic verdict on r1 reached the editor)', turn='fail (same remark: r1 report, verdict not known to be on r1)', **{'look-in': 'pass (with eight listed failures)'})
R = [
 ('B20', 'house', art('cells/house/proof_results.json', 'cells/house/scene.json'), 'pass (maker, measured)', 'decoded-clip check 0.39/255; three-actor proof scene of the SCION not done'),
 ('S093', 'house', art('cells/house/tour.json'), 'pass (maker)', 'exception branch logged; 100x stress test not done'),
 ('S061', 'house', art('cells/house/score.json'), 'pass (maker), partial', 'different seed gives different result; sampler can only land on the 8 built quatrains'),
 ('B32', 'put', art('cells/put/logs/tests.json', 'cells/put/layers/hand_rig.json'), 'pass (maker, measured)', 'wrist +10 degree test pose'),
 ('S144', 'put', art('cells/put/logs/tests.json', 'cells/put/logs/events.json'), 'pass (maker, measured)', 'smaller disc accepted, radius-240 disc and non-holder move rejected'),
 ('S155', 'put', art('cells/put/world.json', 'cells/put/world.sha256', 'cells/put/logs/causal_history.json'), 'pass (maker, measured)', 'reload in a second process; three "no" rows in the event-truth table'),
 ('B54', 'refuse', art('cells/refuse/graph.json', 'cells/refuse/rebuild_result.json'), 'pass (maker, measured)', 'T3 rebuilt from graph records, 38/38 frame hashes'),
 ('S226', 'refuse', art('cells/refuse/world/fork_result.json'), 'pass claimed by maker in r1; failed by the critic verdict handed to the editor', 'original command into the restored world reproduces run A'),
 ('S086', 'refuse', art('cells/refuse/world/trials_result.json', 'cells/refuse/world/instrument_hash_twin.json'), 'partial: instrument edited after held-out looks (maker)', 'hand-set control composites'),
 ('B44', 'turn', art('cells/turn/proof_results.json'), 'partial: parallax measured pass; occlusion-order clause not shown in the film (critic: fail)', '50 px camera slide'),
 ('S179', 'turn', art('cells/turn/scene.json', 'cells/turn/world/consumer_pil.json'), 'partial: transforms agree; raster centroids differ up to 4.1 px (fail at 0.5 px)', 'two consumers'),
 ('S226', 'turn', art('cells/turn/world/retained_world_tick118.json', 'cells/turn/world/run_gentle.trace.json', 'cells/turn/world/run_hard.trace.json'), 'pass (maker, measured; critic protects it)', 'gentle versus hard from the same retained world'),
 ('B5', 'look-in', art('cells/look-in/logs/proof_results.json'), 'partial: planes, occlusion and reveal pass; diffusion and fog declared not enacted', 'nearer plane always on top, 0 violations'),
 ('S117', 'look-in', art('cells/look-in/logs/proof_results.json', 'cells/look-in/build/span_index.json'), 'pass (maker, measured)', 'revoked span leaves the glass as paper'),
 ('S122', 'look-in', art('cells/look-in/shot_record.json'), 'pass with a caveat: the trace test reads lens parameters from the renderer, not the record (critic)', 'difference 0.0 from the rendered frame'),
 ('B29', 'editor', art('matte_audit.json', 'build/matte_audit.py'), 'audit only: the editor cut no new matte; %d of %d layers pass the halo check' % (mat['summary']['layers'] - len(mat['summary']['halo_fail']), mat['summary']['layers']), 'interior share as the control for each edge band'),
 ('B30', 'editor', [], 'NOT RUN: no SAM model is installed', 'none'),
 ('B31', 'editor', art('matte_audit.json'), 'NOT ENACTED, audit only: no matting solver or decontamination pass was run by anyone; trimap statistics and halo widths are measured', 'none'),
 ('B54', 'editor', art('ledger.json', 'build/ledger.py'), 'pass (structurally verified here): acyclic %s, rebuild end card %s, %d/%d sampled frames identical' % (ledger['checks']['acyclic'], ok_end, ok, tried), 'injected back edge detected: %s' % ledger['checks']['control_injected_back_edge_detected']),
 ('S183', 'editor', art('ledger.json'), 'pass at clip/cell/segment level; layer-level lineage delegated to cell ledgers; nodes without hash: %d' % len(nohash), 'injected back edge'),
 ('S215', 'editor', art('ledger.json'), 'partial: a loss is written on every edge (%d edges); losses are stated, most are not measured; no alternative chain was built' % len(edges), 'none'),
 ('S273', 'editor', art('proofs.json', 'proof/audit_results.json', 'build/audit.py'), 'run: table below; blind reader verdicts absent', 'see each row'),
 ('S274', 'editor', art('proofs.json'), 'run: this registry; an entry without an existing artefact is listed as not run', 'artefact existence and hash checked by build/ledger.py'),
 ('S198', 'editor', art('build/prereg.json', 'proof/cause_strips.json', 'build/cause_strips.py'), 'run: falsifier preregistered before render and tested (F1 false, F3 false); cause strips read by the editor only, non-blind', 'decoded-frame difference reported separately'),
]
registry = [dict(scion=s, where=w, instruction=inst(s), artefacts=a, verdict=v if (a and all(x['exists'] for x in a)) or 'NOT' in v else 'ARTEFACT MISSING: not counted as run', control=c, cell_critic=CRIT.get(w)) for s, w, a, v, c in R]

# ------------------------------------------------------------------ S273 constraint-to-proof table
rel = [s for s in edl['segments'] if s['id'] == 'P2'][0]['film_frames'][0] + 82; p2e = [s for s in edl['segments'] if s['id'] == 'P2'][0]['film_frames'][1]
fall_distinct = len(set(edl['frame_sha256'][rel:p2e]))
im = cv2.imread(C('frames-film', '%05d.png' % rel)); och = (np.abs(im.astype(int) - np.array([40, 114, 160])).max(2) < 30)
puttests = json.load(open(C('cells', 'put', 'logs', 'tests.json')))
git_bytes = int(subprocess.run("cd '%s' && find . -type f -not -path './sources/*' -not -path '*/frames-*/*' -not -path '*/branch-*/*' -not -path '*/superseded/*' -not -name '*.wav' -not -path '*/__pycache__/*' -printf '%%s\\n' | awk '{s+=$1} END {print s}'" % CARD, shell=True, capture_output=True, text=True).stdout.strip() or 0)
B3 = aud['B3']
table = [
 dict(id='B1', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (segment P2, cell put): release at film frame %d' % (*[s for s in edl['segments'] if s['id'] == 'P2'][0]['t'], rel),
      measured=dict(distinct_frames_from_release_to_cut=fall_distinct, ochre_disc_width_fraction_at_release=round(float(np.ptp(np.nonzero(och.any(0))[0]) / 960), 3), hand_at_release='cell put reports about 0.10 of frame area and 0.4 of frame width (cells/put/proof.md)', type_before_end_card='none (first type at %.2f s)' % aud['type']['t']),
      control='silent textless strip frames-cause/put.jpg; cell refuse hand-set composites as the no-law control', verdict='NOT ESTABLISHED: fall and rocking clause met (measured); hand under a third of the frame by area (not met); stranger test not run by anyone (unknown)'),
 dict(id='B2', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (segment R, cell refuse runs A and B)' % tuple([s for s in edl['segments'] if s['id'] == 'R'][0]['t']),
      measured={k: aud['B2'][k] for k in ('first_frame_mad_pre_encode', 'first_frame_mad_decoded', 'runA_last_shown', 'runB_last_shown', 'runB_frames_in_mode_bearing', 'shot_of_each_event', 'falsifiers')},
      control='build/prereg.json falsifiers F1-F4, written before render; cells/refuse/world/fork_result.json', verdict='measured clauses met (first frames identical before encode, two end states, 36 bearing frames, grip failure and roll-off inside one shot); "blind readers describe both outcomes": unknown, no blind reader'),
 dict(id='B3', kind='blocking', label='measured', proof_scene='every film frame with a hollow or a middle: %d frames, per shot in proof/audit_results.json' % B3['frames_audited'],
      measured=dict(bad_px_decoded_mp4=B3['total_bad_decoded'], bad_px_pre_encode=B3['total_bad_pre_encode'], per_shot_edge2_decoded={k: [v['edge2']['middle_bad'], v['edge2']['crescent_bad'], v['edge2']['maxdev']] for k, v in B3['per_shot_decoded_mp4'].items()},
                    house_screen=B3['house_screen'], note='pre-encode figure is dominated by cell turn, whose only store is its own H.264 clip; apart from turn the pre-encode frames have 17 px, all in refuse A1 (the thumb tip, reported by the cell). Worst turn frame inspected: isolated specks next to moving edges, nothing drawn in a zone (frames-check/turn_worst.jpg).'),
      control='zones displaced 60 px on one frame: %s bad px, so the audit can fail' % (B3['negative_control_displaced_zones_bad_px']['middle_bad'] + B3['negative_control_displaced_zones_bad_px']['crescent_bad']),
      verdict='FAIL as written on the mp4 (2 px edge, 6 levels): codec ringing and chroma bleed at flat edges. No object, hand, picture, tint or type is in either zone in any frame audited before encode, except 17 antialiased thumb pixels in one frame. The cap cut lands on the end card (paper); the sixth press shows paper (12 px over 36 frames at the matte edge, 1 per frame).'),
 dict(id='B4', kind='blocking', label='structurally verified', proof_scene='ledger.json; cells/*/ledger.json; build/film.py',
      measured=dict(ledger=ledger['checks'], rest_contact_error_px=dict(put=puttests.get('rest', puttests).get('ochre_rest_error_px', 'see cells/put/logs/tests.json (0.009 reported)') if isinstance(puttests, dict) else None, refuse_runA=aud['B2']['runA_last_shown']['rest_error_px'], turn='0.71 max on decoded frames (cells/turn/proof_results.json, one-sided form; equality fails on 5 ticks per the critic)'),
                    dissolves='none: film.py writes whole frames only', generated_imagery='none', text_to_speech='none'),
      control='injected back edge is detected; end card rebuilt from records matches', verdict='pass, with two declared weaknesses: the descent of the hand in cell house is the real lift played backwards, and three sound stretches were replaced by other stretches of the same clips'),
 dict(id='B5', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (end card)' % (edl['segments'][-4]['t'][0], edl['segments'][-1]['t'][1]), measured=aud['B5'],
      control='frames-check/end_vs_card.jpg (last frame beside ref/card.png enlarged)', verdict='measured part pass (radii within 0.4 px, colours within 2 levels, tangent bottoms within 0.8 px, no other element); "stronger than a still of the card": unknown, for the independent critic'),
 dict(id='B6', kind='blocking', label='measured', proof_scene='film.mp4', measured={k: v for k, v in aud['B6'].items()},
      control='ffprobe; hashes of pre-encode frames', verdict='format pass; silence pass; hard cuts only; FAIL on the distinct-frames clause in the end card only (it is four held images over 5 s, as the task specifies); shot scale changes at least twice in every cell (house only through the editor\'s punch-in)'),
 dict(id='A1', kind='advisory', label='perceptually judged', proof_scene='frames-cause/turn.jpg', measured='cells/turn/proof_results.json', control='gentle versus hard', verdict='from frames, non-blind: the ochre disc trails and swings, and under the hard crank goes once round; the round happens at the start of the hard crank in WIDE with the disc small; no blind reader'),
 dict(id='A2', kind='advisory', label='perceptually judged', proof_scene='cells/*/sheet.jpg', measured=None, control=None, verdict='thumb: not met (the act is fingers flat on keys; hands soft at 6.8x); girl\'s face: legible; capping hand: legible; fist in cell turn: pale and ragged (maker and critic)'),
 dict(id='A3', kind='advisory', label='structurally verified', proof_scene='this file, registry', measured=dict(entries=len(registry), with_missing_artefact=[r['scion'] + '@' + r['where'] for r in registry if any(not a['exists'] for a in r['artefacts'])]), control='existence and hash check', verdict='artefacts are under cells/<cell>/ (proof.md, proof_results.json, logs/, world/), not under a folder named proof; failures are listed, not dropped'),
 dict(id='A4', kind='advisory', label='measured', proof_scene='folder', measured=dict(committed_bytes=git_bytes, sound='a foraged track is present for the whole duration; handmade layers (key click, rumble, rattle, scrape, ticks) are mixed over it; share by duration of handmade-only sound: 0', halo=mat['summary']['by_cell'], halo_fail=mat['summary']['halo_fail']),
      control=None, verdict='size %s; halo: %d of %d layers pass, cells/look-in/layers/ring_R3.png has a 3 px dark edge band' % ('under 50 MB' if git_bytes < 50e6 else 'OVER 50 MB', mat['summary']['layers'] - len(mat['summary']['halo_fail']), mat['summary']['layers'])),
]
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', C('film.mp4')], capture_output=True, text=True).stdout)
json.dump(dict(card='03 The Nested World', film='film.mp4', film_sha256=sha(C('film.mp4')), format=dict(width=960, height=960, r_frame_rate=aud['B6']['fps'], vcodec=aud['B6']['vcodec'], acodec=aud['B6']['acodec'], nb_frames=aud['B6']['frames'], duration_s=aud['B6']['duration_s'], bytes=aud['B6']['bytes']),
               labels=['measured', 'structurally verified', 'perceptually judged', 'unknown'], note='Nothing was played in real time with sound by anyone. Picture claims are from frames; sound claims are level and voicing measurements. No blind reader and no independent critic has seen this assembly.',
               constraint_proof_table=table, scion_registry=registry, preregistration='build/prereg.json', sound=snd), open(C('proofs.json'), 'w'), indent=1)
print(json.dumps(ledger['checks'], indent=1)); print('committed bytes', git_bytes, 'fall distinct', fall_distinct); print([r['scion'] + '@' + r['where'] for r in registry if 'MISSING' in r['verdict']]); print(len(credits['foraged']), [c['title'] for c in credits['foraged']])
