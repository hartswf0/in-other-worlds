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
LIC = 'No per-film rights statement held (the cache index has no rights field); movingimagearchive.com describes its holdings as largely public domain; not independently verified'
plan = json.load(open(C('plan.json'))); edl = json.load(open(C('build', 'edl.json'))); aud = json.load(open(C('proof', 'audit_results.json'))); mat = json.load(open(C('proof', 'matte_audit.json')))
snd = json.load(open(C('build', 'sound_report.json'))); CELLS = ['house', 'put', 'refuse', 'turn', 'look-in']
cl = {c: json.load(open(C('cells', c, 'ledger.json'))) for c in CELLS}
idx = {c['id']: c for c in json.load(open(C('sources', 'clips.json')))}
allidx = {c['id']: c for c in json.load(open('/home/user/bolas/tools/allways-forage/index.json'))}

# ------------------------------------------------------------------ credits
NOT_ON_SCREEN = {'6a336c56': 'cell house: room cut and built but not on screen (tour steps 1-2 fall before the shot)', '46874a7c': 'cell house: room cut and built but not on screen',
                 '11bb2e14': 'cell refuse trial 2 (the record): built by the cell, cut from the film in repair r1 because it could not be named from frames'}
# what the film as assembled actually carries, where the cells' own used_as lines are stale or need the source time (review r0)
SUBST = {('house', 'establishing shot, frames 0-47, picture cropped x50-290 and its own sound'): 'establishing shot, frames 0-47, picture cropped x50-290; under it the film carries the clip\'s own track seconds 12.80-14.80 (least voiced window), out of sync',
         ('look-in', 'camera-room stem in sync'): 'under it the film carries the clip\'s own track seconds 4.40-8.23 (least voiced window), sync lost',
         ('turn', 'with its own sound in sync (this includes the pitched bursts at 1.3-2.4 s)'): 'own sound in sync for 0-1.05 s; 1.05-2.5 s is the clip\'s crank sound 0.234-1.034 s repeated, so the pitched bursts are not in the film',
         ('refuse', 'trial 3 host (still cut-out; mouth radius 50 px)'): 'trial 3 host: NOT IN THE FILM (trial cut in r1); frame 120 of the cached clip',
         ('refuse', 'trial 1 guest (fits the ring) and trial 3 guest (refused by the cup)'): 'trial 1 guest, the hand mirror with a face, fits the ring (frame 60 of the cached clip, about 2.0 s in); trial 3 is not in the film',
         ('refuse', 'trials 1 and 2 host (opening left as paper)'): 'trial 1 host, the port ring, opening left as paper (frame 60 of the cached clip, about 2.0 s in); trial 2 is not in the film',
         ('refuse', 'the hinged hand in every shot;'): 'the hinged hand in every shot (frame 598 of the cached clip, one still);',
         ('refuse', 'sound: knock at each strike'): 'sound only (clip seconds 1.07-1.37 for the knock): knock at each strike'}
EXTRA = {'5c34a4f6': 'editor (r1): the same shot, whole frames 745-778 of the cached clip (crop x50-290, 4x Lanczos), is her room in film segments H2 and H4; only the set\'s screen is replaced, through a hand-fitted superellipse matte'}
RISK = {'7102b861': 'one archive.org copy carries "Copyright 1952, Chevrolet Motor Division of General Motors Corporation" (renewal unknown); another Prelinger copy is marked public domain',
        'd2156bef': 'a 1970 work; its only free marking found is an uploader\'s CC0 on archive.org',
        '77a0080e': 'RKO short sponsored by the Academy (1948); a Prelinger copy on archive.org carries a public-domain dedication; status not confirmed',
        '163bcd54': 'not found by title search on archive.org by the rights reviewer', 'e617813e': 'not found by title search on archive.org by the rights reviewer (a 1965 NASA facility film by its title)'}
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
        ua = str(f['used_as'])
        for (cc, old), new in SUBST.items():
            if cc == c: ua = ua.replace(old, new)
        e['used_as'].append('cell %s: %s' % (c, ua))
for i8, t in EXTRA.items(): cred[i8]['used_as'].append(t)
for i8, t in RISK.items():
    if i8 in cred: cred[i8]['rights_note'] = t
bed = allidx['156dc09e-7702-57c5-8610-362d27e1b980']
cred.setdefault('156dc09e', dict(title='All My Babies (1953)', author='via movingimagearchive.com', license=LIC, source_url=bed['page'], start=bed['start'], end=bed['end'], used_as=[], id=bed['id']))['used_as'].append(
    'editor: room tone 0.3-9.3 s of the clip, forward then backward, under the whole film and alone under the end card (sound only)')
credits = dict(card='03 The Nested World', note='Every foraged item on screen or audible in film.mp4 (repair r1). No per-film rights statement is held: the cache index carries no rights field, and "largely public domain" is the archive\'s own general description. The rights reviewer of checkpoint r0 queried the archive.org search API and found public-domain-dedicated Prelinger copies for twelve of the titles, an NFPF copy with a Public Domain Mark for All My Babies and an uploader CC0 for Toute La Bande; these are uploader assertions, not legal determinations. Per-title risks are in rights_note.',
               foraged=[dict(v, used_as='; '.join(v['used_as'])) for v in cred.values()],
               handmade=['black and ochre discs with paper hollows (flat circles drawn in code; motion from cells/put/build/law.py)', 'hand rigs, pegs, crank, pulley, chain, sleeve outline, ground scraps (code, cells turn / put / house)',
                         'synthesised key click (cell house), rumble (cell refuse), rolling rattle, scrape and scrap ticks (cell turn)', 'end card figure drawn from cells/put/world.json'],
               from_the_plate=['three lines of type on the end card: ink coverage of ref/card.png (crop of field-atlas/media/V057.webp) rows 14-44, 248-292, 298-330, enlarged 2.6519x, laid piece by piece (column runs of ink). The plate is a user-supplied image; how it was made is not recorded, so "no generated imagery" is verified for this film\'s own build only.'],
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
stores = {'house': ('sources/house/frames-out', None), 'put': ('cells/put/frames-render', None), 'refuse': ('cells/refuse/frames-render', None), 'turn': ('sources/turn/frames-render', None), 'look-in': ('cells/look-in/frames-render', None)}
PIC_ONLY = {'put': {'163bcd54', 'e617813e'}, 'refuse': {'163bcd54', 'e617813e', '983d6d92', '11bb2e14', 'ce9c888a'}}; SND_ONLY = {'put': {'156dc09e', '6d8ef29d', 'd2156bef'}, 'refuse': {'764af7c9'}}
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
        if 'src:' + i8 in nodes and not any(e['used'] == 'src:' + i8 and e['generated'] in ('layers:' + c, 'stem:' + c) for e in edges):
          if i8 not in SND_ONLY.get(c, ()):
            edge('src:' + i8, 'layers:' + c, 'ffmpeg frame extraction, crop, cv2.grabCut / polygon / analytic circle matte, scaling (cell ledger: cells/%s/ledger.json)' % c,
                 'frames outside the used interval; everything outside the matte; cache is already a 320x240 or 640x480 H.264 transcode of an unknown transfer; rescaling softens')
          if i8 not in PIC_ONLY.get(c, ()):
            edge('src:' + i8, 'stem:' + c, 'audio excerpt and gain (cell sound logs)', 'everything outside the excerpt; original level; sync where the excerpt is moved')
    edge('layers:' + c, 'frames:' + c, 'composite over paper by the cell renderer', 'none beyond 8-bit rounding' if stores[c][0] else 'H.264 4:2:0 encode of the cell clip (first generation)')
    edge('code:' + c, 'frames:' + c, 'render', 'none'); edge('code:' + c, 'stem:' + c, 'synthesised layers where logged as handmade', 'none')
node('world', type='retained world state', file='cells/put/world.json', sha256=sha(C('cells', 'put', 'world.json'))); edge('code:put', 'world', 'law run to rest, state written by render.py', 'history (kept separately in logs/events.json)')
node('code:film', type='handmade (code): assembly', file='build/film.py', sha256=sha(C('build', 'film.py')))
node('scene:turn_r1', type='derived scene (editor)', file='build/turn_scene_r1.json', sha256=sha(C('build', 'turn_scene_r1.json'))); edge('code:turn', 'scene:turn_r1', 'cells/turn/scene.json copied; one edit list added (WIDE ticks 0-130, CLOSE 130-228)', 'none: prims, planes, cameras and time samples unchanged')
th, tn = dir_hash(C('sources', 'film', 'turn-r1'), '*.png'); node('frames:turn_r1', type='frames re-rendered by the editor with cells/turn/build/render.py (PNG, lossless)', dir='sources/film/turn-r1', files=tn, sha256=th, committed=False)
edge('scene:turn_r1', 'frames:turn_r1', 'render.py, edit film_r1, ticks 118-215', 'none'); edge('layers:turn', 'frames:turn_r1', 'composite over paper by the cell renderer', 'none beyond 8-bit rounding')
node('matte:house_screen', type='manual matte (editor): superellipse fitted by eye to the set screen in clip 5c34a4f6', params=edl['house_screen_matte'], sha256=hashlib.sha256(json.dumps(edl['house_screen_matte'], sort_keys=True).encode()).hexdigest())
edge('code:film', 'matte:house_screen', 'hand-fitted parameters in build/film.py', 'the screen edge is not traced from pixels; it sits a few px outside the glass')
for s in edl['segments']:
    a, b = s['film_frames']; h = hashlib.sha256(''.join(edl['frame_sha256'][a:b]).encode()).hexdigest()
    node('seg:' + s['id'], type='film segment (pre-encode frames)', film_frames=[a, b], t=s['t'], sha256=h, note=s.get('note'))
    if s['cell'] == 'end':
        edge('world', 'seg:' + s['id'], 'four circles drawn at 4x and area-averaged', 'state "rocking" of the middle (0.72 px off rest) is kept as is')
        edge('plate', 'seg:' + s['id'], 'type rows cropped, ink coverage from luminance, Lanczos 2.6519x, cut into column runs, each laid on a hard step in sampled ink colour', 'paper texture and JPEG grain of the plate; edges softened by enlargement; colour reduced to one ink value per row')
    elif s['kind'] == 'house_room':
        edge('src:5c34a4f6', 'seg:' + s['id'], 'whole frames 745-778 chosen by the cell hand column, crop x50-290, Lanczos 4x', 'frame edges outside the crop; real time (frames are substituted on twos); the set\'s own picture inside the matte')
        edge('matte:house_screen', 'seg:' + s['id'], 'screen replaced inside the matte', 'none'); edge('code:house', 'seg:' + s['id'], 'xsheet of cells/house/scene.json (room, room frame, hand drawing per frame)', 'none')
        for x in sorted({F.XS[i]['room'] for i in range(*s['span']) if F.XS[i]['room']}): edge('src:' + x, 'seg:' + s['id'], 'room frames cover-fitted to the screen box', 'scaled to a third of the frame width')
    elif s['kind'] == 'turn':
        edge('frames:turn', 'seg:' + s['id'], 'cut %s (ticks under 118)' % s['span'], 'frames outside the span'); edge('frames:turn_r1', 'seg:' + s['id'], 'ticks from 118', 'frames outside the span')
    else:
        edge('frames:' + s['cell'], 'seg:' + s['id'], 'cut %s' % s['span'] + (', held %d frames' % s['repeat'] if s.get('repeat') else '') + ('; thumb cut-out trimmed at the middle edge (%s)' % edl['matte_trims'] if s.get('trim_middle') else ''), 'frames outside the span')
    edge('code:film', 'seg:' + s['id'], 'assembly', 'none')
node('src:156dc09e:bed', type='audio excerpt', sha256=shas(C('sources', 'film', '156dc09e.wav')), interval_s=[0.3, 9.3]); edge('src:156dc09e', 'src:156dc09e:bed', 'ffmpeg decode to mono 48 kHz, cut, reversed copy appended, gain %+.1f dB' % snd['bed']['gain_db'], 'picture; rest of the clip')
node('mix', type='film sound track (wav)', file='sources/film/film.wav', sha256=sha(C('sources', 'film', 'film.wav')), committed=False)
for c in CELLS: edge('stem:' + c, 'mix', 'cut to the picture cut, gain %+.1f dB, 4 ms declick at cuts' % snd['cell_gain_db'][c], 'trimmed frames; cell level changed to bring the floors together; three stretches replaced by less voiced stretches of the same clips (build/sound_report.json), which loses sync there')
edge('src:156dc09e:bed', 'mix', 'summed under everything', 'none'); edge('code:film', 'mix', 'mix and peak scale', 'overall level scaled by %.2f to keep peaks under 0.89' % (0.89 / snd['peak_before_scale']))
for i8 in ('5c34a4f6', '77a0080e', '7102b861'): edge('src:' + i8, 'mix', 'replacement stretch taken from the clip\'s own track (build/sound_report.json)', 'sync')
node('film', type='final film', file='film.mp4', sha256=sha(C('film.mp4')), bytes=os.path.getsize(C('film.mp4')))
for s in edl['segments']: edge('seg:' + s['id'], 'film', 'BT.709 4:2:0 planes made in film.py (paper grown 4 px in chroma on paper-stage frames), libx264 crf %s' % edl['encode']['crf'], 'chroma 4:2:0; a 2-4 px rim next to paper carries paper chroma; residue within 6 levels of paper snapped to paper; quantisation (measured in proof/audit_results.json B3); first frames of the twin differ by %.3f after encode' % aud['B2']['first_frame_mad_decoded'])
edge('mix', 'film', 'AAC 72 kb/s mono', 'lossy audio coding')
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
ef, _, _ = F.end_frames(); e0 = edl['segments'][-1]['film_frames'][0]; ok_end = all(hashlib.sha256(im.tobytes()).hexdigest() == edl['frame_sha256'][e0 + k] for k, im in enumerate(ef))
rng = np.random.RandomState(3); ok = 0; tried = 0
for s in [s for s in edl['segments'] if s.get('kind') in ('store', 'house_room') and not s.get('repeat') and not s.get('trim_middle')]:
    for i in rng.choice(np.arange(*s['span']), min(5, s['span'][1] - s['span'][0]), replace=False):
        im = cv2.imread(C(s['store'], s.get('pat', '%04d.png') % i)) if s['kind'] == 'store' else F.house_room(int(i))
        tried += 1; ok += hashlib.sha256(im.tobytes()).hexdigest() == edl['frame_sha256'][s['film_frames'][0] + int(i) - s['span'][0]]
ledger = dict(card='03 The Nested World', scions='B54 Provenance Graph, S183 Derivation Ledger, S215 Chain of Reference', graph=dict(nodes=list(nodes.values()), edges=edges),
              checks=dict(acyclic=acyclic(edges), control_injected_back_edge_detected=not acyclic(edges + [dict(used='film', generated='src:5c34a4f6')]), dangling_edges=len(dangling), nodes=len(nodes), edges=len(edges),
                          nodes_without_hash=nohash, source_nodes_not_reaching_film=[n for n in nodes if n.startswith('src:') and n not in reach],
                          rebuild_end_card_from_records_matches_frame_hashes=bool(ok_end), rebuild_sampled_frames_from_stores=dict(tried=tried, identical=int(ok))),
              cell_ledgers={c: dict(file='cells/%s/ledger.json' % c, sha256=sha(C('cells', c, 'ledger.json'))) for c in CELLS}, cell_graph_refuse=dict(file='cells/refuse/graph.json', sha256=sha(C('cells', 'refuse', 'graph.json'))),
              segmentation='B30 SAM 2 not run: no SAM model is installed. Mask proposals are cv2.grabCut with hand-drawn polygons or hulls, thresholds, or analytic circles; seeds and corrections are in cells/*/layers/*.json and summarised in matte_audit.json. The editor cut one new matte (the set screen in her room, a hand-fitted superellipse, parameters in build/edl.json) and trimmed the thumb cut-out at the middle edge on the frames listed in build/edl.json matte_trims.',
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
B3 = aud['B3']; B6 = aud['B6']; SG = {q['id']: q for q in edl['segments']}; b3ok = B3['pass_as_written_edge2_on_mp4']; hs = B3['house_screen']
table = [
 dict(id='B1', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (segment P2, cell put): release at film frame %d' % (*[s for s in edl['segments'] if s['id'] == 'P2'][0]['t'], rel),
      measured=dict(distinct_frames_from_release_to_cut=fall_distinct, ochre_disc_width_fraction_at_release=round(float(np.ptp(np.nonzero(och.any(0))[0]) / 960), 3), hand_at_release='cell put reports about 0.10 of frame area and 0.4 of frame width (cells/put/proof.md)', type_before_end_card='none (first type at %.2f s)' % aud['type']['t']),
      control='silent textless strip frames-cause/put.jpg; cell refuse hand-set composites as the no-law control', verdict='fall and rocking clause met (measured); hand under a third of the frame by area (not met as written); both blind readers of r0 said without help that a hand carried the small ring into the large one, let go, and it dropped, rocked and came to rest at the bottom (perceptually judged by them from frames). The shot is unchanged in r1'),
 dict(id='B2', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (segments R.A, R.hold, R.B; cell refuse runs A and B)' % (SG['R.A']['t'][0], SG['R.B']['t'][1]),
      measured={k: aud['B2'][k] for k in ('first_frame_mad_pre_encode', 'first_frame_mad_decoded', 'runA_last_shown', 'runB_last_shown', 'runB_frames_in_mode_bearing', 'shot_of_each_event', 'falsifiers')},
      control='build/prereg.json falsifiers F1-F4, written before render; cells/refuse/world/fork_result.json', verdict='measured clauses met (first frames identical before encode, two end states, 36 bearing frames, grip failure and roll-off inside one shot). Blind readers of r0 described both outcomes (small into large rests nested; large onto small fails and the large one leaves), and both found the press passage flickery: the black ring\'s hanging hollow swings frame to frame under the law. NOT REPAIRED in r1 (it needs a damped re-run of the cell\'s simulation and its whole proof chain). r1 adds a 14-frame hold of the identical start so the reset reads as a second try; no blind reader has seen r1'),
 dict(id='B3', kind='blocking', label='measured', proof_scene='every film frame with a hollow or a middle: %d frames, per shot in proof/audit_results.json' % B3['frames_audited'],
      measured=dict(bad_px_decoded_mp4=B3['total_bad_decoded'], bad_px_pre_encode=B3['total_bad_pre_encode'], per_shot_edge2_decoded={k: [v['edge2']['middle_bad'], v['edge2']['crescent_bad'], v['edge2']['maxdev']] for k, v in B3['per_shot_decoded_mp4'].items()},
                    house_screen=hs, matte_trims=edl['matte_trims'], encode=edl['encode'],
                    note='r1: cell turn is taken from lossless frames; the 4:2:0 planes are made in build/film.py so that no black or ochre chroma sample is averaged into a paper zone; bits are moved from the full-frame archive shots to the frames that hold the zones. The thumb tip in refuse A1 is trimmed at the middle edge (logged).'),
      control='zones displaced 60 px on one frame: %s bad px, so the audit can fail; house screen one frame before the sixth press: %s non-paper px' % (B3['negative_control_displaced_zones_bad_px']['middle_bad'] + B3['negative_control_displaced_zones_bad_px']['crescent_bad'], hs['control_frame_before_sixth_press_non_paper_px']),
      verdict=('PASS as written on the decoded mp4 (2 px edge, 6 levels): 0 non-paper px in %d audited frames. ' % B3['frames_audited'] if b3ok else 'FAIL as written on the mp4 (2 px edge, 6 levels): %d non-paper px remain. ' % B3['total_bad_decoded']['edge2'])
              + 'The cap cut lands on the end card (paper). The sixth press shows paper in the set inside her room: %d non-paper px over %d frames. ' % (hs['non_paper_px'], hs['frames_after_sixth_press'])
              + 'Outside the audited geometry and declared: trial 1 puts a mirror with a face inside a photographic ring (not the mark), and the mirror face in cell look-in now appears alone on paper, not at the bottom of the empty rings. Decoded with ffmpeg default swscale; another decoder\'s chroma upsampling may differ by a level or two.'),
 dict(id='B4', kind='blocking', label='structurally verified', proof_scene='ledger.json; cells/*/ledger.json; build/film.py',
      measured=dict(ledger=ledger['checks'], rest_contact_error_px=dict(put=puttests.get('rest', puttests).get('ochre_rest_error_px', 'see cells/put/logs/tests.json (0.009 reported)') if isinstance(puttests, dict) else None, refuse_runA=aud['B2']['runA_last_shown']['rest_error_px'], turn='0.71 max on decoded frames (cells/turn/proof_results.json, one-sided form; equality fails on 5 ticks per the critic)'),
                    dissolves='none: film.py writes whole frames only', generated_imagery='none', text_to_speech='none'),
      control='injected back edge is detected; end card rebuilt from records matches', verdict='pass, with two declared weaknesses: the descent of the hand in cell house is the real lift played backwards, and three sound stretches were replaced by other stretches of the same clips'),
 dict(id='B5', kind='blocking', label='perceptually judged', proof_scene='film %.2f-%.2f s (end card, %d frames)' % (edl['segments'][-1]['t'][0], edl['segments'][-1]['t'][1], edl['segments'][-1]['film_frames'][1] - edl['segments'][-1]['film_frames'][0]), measured=aud['B5'],
      control='frames-check/end_vs_card.jpg (last frame beside ref/card.png enlarged)', verdict=('measured part pass' if aud['B5']['measured_pass'] else 'measured part FAIL') + ' (radius errors %s px, black off by %.1f and ochre by %.1f levels, no other element; the figure is fixed and clean for the whole end card while the plate type is laid piece by piece). The r0 critic judged the film stronger than a held still of the card; r1 has not been judged' % (aud['B5']['radius_error_px'], aud['B5']['black_dev'], aud['B5']['ochre_dev'])),
 dict(id='B6', kind='blocking', label='measured', proof_scene='film.mp4', measured={k: v for k, v in aud['B6'].items()},
      control='ffprobe; hashes of pre-encode frames', verdict=('format pass' if B6['format_pass'] else 'FORMAT FAIL') + '; ' + ('silence pass' if B6['silence_pass'] else 'SILENCE FAIL') + '; hard cuts only; distinct-frames clause ' + ('PASS: minimum %d distinct frames in any 3 s window by hash, %d on decoded frames' % (B6['distinct_frames_min_in_any_3s_window'], B6['decoded_distinct_min_in_any_3s_window']) if B6['distinct_pass'] else 'FAIL: %d windows under 24 by hash, %d on decoded frames' % (B6['windows_under_24'], B6['decoded_windows_under_24'])) + '; shot scale changes at least twice in every cell (house: full room, paper close-up, full room)'),
 dict(id='A1', kind='advisory', label='perceptually judged', proof_scene='frames-cause/turn.jpg', measured='cells/turn/proof_results.json', control='gentle versus hard', verdict='from frames, non-blind: the ochre disc trails and swings, and under the hard crank goes once round; r1 cuts to CLOSE at tick 130, 12 ticks into the hard crank, so the once-round happens with the disc about half the frame wide. Both r0 readers said the inner ring is dragged up the wall and slips back, and is flung higher and turns over under the harder crank; no blind reader has seen r1'),
 dict(id='A2', kind='advisory', label='perceptually judged', proof_scene='cells/*/sheet.jpg', measured=None, control=None, verdict='thumb: not met as a thumb (no thumb press is resolvable in the source; r1 shows the real hand lifting to and from the keys in the whole shot at 4x, and the cut-out close-up for two presses); the face in the mirror: legible (r0 critic); capping hand: legible; the lens was read as a knob or peephole by both r0 readers, NOT REPAIRED; fist in cell turn: pale and ragged, NOT REPAIRED'),
 dict(id='A3', kind='advisory', label='structurally verified', proof_scene='this file, registry', measured=dict(entries=len(registry), with_missing_artefact=[r['scion'] + '@' + r['where'] for r in registry if any(not a['exists'] for a in r['artefacts'])]), control='existence and hash check', verdict='artefacts are under cells/<cell>/ (proof.md, proof_results.json, logs/, world/), not under a folder named proof; failures are listed, not dropped'),
 dict(id='A4', kind='advisory', label='measured', proof_scene='folder', measured=dict(committed_bytes=git_bytes, sound='a foraged track is present for the whole duration; handmade layers (key click, rumble, rattle, scrape, ticks) are mixed over it; share by duration of handmade-only sound: 0', halo=mat['summary']['by_cell'], halo_fail=mat['summary']['halo_fail']),
      control=None, verdict='size %s; halo: %d of %d layers pass, cells/look-in/layers/ring_R3.png has a 3 px dark edge band (NOT REPAIRED in r1: it needs the cell re-rendered; the ring is on screen for 13 frames)' % ('under 50 MB' if git_bytes < 50e6 else 'OVER 50 MB', mat['summary']['layers'] - len(mat['summary']['halo_fail']), mat['summary']['layers'])),
]
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', C('film.mp4')], capture_output=True, text=True).stdout)
json.dump(dict(card='03 The Nested World', film='film.mp4', film_sha256=sha(C('film.mp4')), format=dict(width=960, height=960, r_frame_rate=aud['B6']['fps'], vcodec=aud['B6']['vcodec'], acodec=aud['B6']['acodec'], nb_frames=aud['B6']['frames'], duration_s=aud['B6']['duration_s'], bytes=aud['B6']['bytes']),
               labels=['measured', 'structurally verified', 'perceptually judged', 'unknown'], note='Repair round 1. Nothing was played in real time with sound by anyone. Picture claims are from frames; sound claims are level and voicing measurements. Checkpoint r0 was read by two blind readers and one critic (verdict inconclusive); nobody independent has seen r1.',
               constraint_proof_table=table, scion_registry=registry, preregistration='build/prereg.json', sound=snd), open(C('proofs.json'), 'w'), indent=1)
print(json.dumps(ledger['checks'], indent=1)); print('committed bytes', git_bytes, 'fall distinct', fall_distinct); print([r['scion'] + '@' + r['where'] for r in registry if 'MISSING' in r['verdict']]); print(len(credits['foraged']), [c['title'] for c in credits['foraged']])
