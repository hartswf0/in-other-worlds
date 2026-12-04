"""ledger.py: film-level derivation ledger (S183), provenance graph (B54) and chain of reference (S215) for card 06, with a validator.
Writes ../ledger.json, ../chain.json, ../credits.json and build/ledger_check.json. Run after film.py. Exit code 1 if validation fails."""
import os, sys, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def rel(p): return os.path.relpath(p, CARD)
PLAN = json.load(open(os.path.join(CARD, 'plan.json'))); LOG = json.load(open(os.path.join(HERE, 'film_log.json'))); RIGHTS = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
FOOT = {f['id'][:8]: f for f in PLAN['footage']}
USED = {'f97abd9f': ('f97abd9f-8945-512b-adb5-dbf462ac3a40', 'Speech: Platform Posture and Appearance (1949)', 'clip frames 1-192 (29.97 fps), 0.0-6.4 s of the clip; clip sound', 'the walker: two black shoes cut out frame by frame, one trouser print (frames 130/131), and the clip sound under the feet shots and the ending'),
        '0f8a091e': ('0f8a091e-f966-5adb-831a-d3ad8f0eea94', 'Health: Your Posture (1953)', 'source frames 1010-1099, film 380.98-383.98 s', 'unmodified 3 s print of children crossing a log, with its own sound (0-3 s)'),
        '3a48bbc4': ('3a48bbc4-5fc6-51e8-9958-22c51ab9e758', 'Fundo in Chile (1949)', 'clip frames 290-361', 'the print of the house drawing that the hand traces (11-14 s); frame 340 is the source of the traced contour'),
        'c3c494ef': ('c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b', 'Caught Mapping (1940)', 'clip frames 1-182; clip sound 0-6.08 s', 'the draughtsman\'s hand with pencil, cut out frame by frame, and the clip sound under the hand shots')}
nodes = []; edges = []
def node(id, kind, label, **kw): nodes.append(dict(id=id, kind=kind, evidence=label, **kw))
for k, (cid, title, tc, used) in USED.items():
    p = CL + cid + '.mp4'; pf = FOOT.get(k, {})
    node('SRC-' + k, 'FORAGED', 'structurally verified', source_id=cid, title=title, author='via movingimagearchive.com', licence=RIGHTS, source_url=pf.get('source_url', 'https://www.movingimagearchive.com/ (clip ' + cid + ')'),
         film_start_s=pf.get('start'), film_end_s=pf.get('end'), timecode_used=tc, used_as=used, file_sha256=sha(p), transforms=[])
node('SRC-plate', 'FORAGED', 'structurally verified', source_id='field-atlas/media/V057.webp (this project\'s own plate), cropped to ref/card.png', title='In Other Worlds sign plate V057, card 06', licence='project\'s own plate', timecode_used='still',
     used_as='geometry and colours of the stage; the type in the last shot', file_sha256=sha(os.path.join(CARD, 'ref', 'card.png')), transforms=[])
def fnode(id, kind, label, path, transforms, parents, **kw):
    node(id, kind, label, path=rel(path), file_sha256=sha(path), transforms=transforms, **kw)
    for p in parents: edges.append([p, id])
C = os.path.join(CARD, 'cells')
fnode('STAGE', 'HANDMADE', 'measured', os.path.join(CARD, 'stage.py'), ['paper, two discs, two ink lines drawn in code from ref/geometry.json'], ['SRC-plate'], script='stage.py')
fnode('FEET', 'DERIVED', 'structurally verified', os.path.join(C, 'bank', 'feet', 'feet.json'), ['decode', 'cv2.grabCut', 'edge matte', 'crop', 'contact points'], ['SRC-f97abd9f'], script='cells/bank/build/cut_feet.py', detail='cells/bank/ledger.json, cells/bank/chain.json')
fnode('HAND', 'DERIVED', 'structurally verified', os.path.join(C, 'proposal', 'layers', 'hand', 'track.json'), ['decode', 'cv2.grabCut', 'pencil-tip track'], ['SRC-c3c494ef'], script='cells/proposal/build/cut_hand.py', detail='cells/proposal/ledger.json')
fnode('BAND-C', 'HANDMADE', 'measured', os.path.join(C, 'step', 'band.py'), ['two-edge band simulation with tension, load, rigid sole (r1)'], ['STAGE'], script='cells/step/band.py')
fnode('BAND-D', 'HANDMADE', 'measured', os.path.join(C, 'haul', 'build', 'band.py'), ['copy of cell C\'s r0 band with multi-foot loads; NOT the same program as BAND-C r1 (declared)'], ['BAND-C'], script='cells/haul/build/band.py')
for cell, par in (('bank', ['SRC-0f8a091e', 'SRC-f97abd9f', 'FEET', 'STAGE']), ('proposal', ['SRC-3a48bbc4', 'SRC-c3c494ef', 'HAND', 'STAGE']), ('step', ['FEET', 'HAND', 'BAND-C', 'STAGE', 'SRC-f97abd9f', 'SRC-c3c494ef']), ('haul', ['FEET', 'HAND', 'BAND-D', 'STAGE', 'SRC-f97abd9f', 'SRC-c3c494ef'])):
    fnode('LEDGER-' + cell, 'DERIVED', 'structurally verified', os.path.join(C, cell, 'ledger.json'), ['cell ledger: every element of the cell with source, timecode, transform chain, licence'], par)
    fnode('SCENE-' + cell, 'DERIVED', 'measured', os.path.join(C, cell, 'clip.mp4'), ['composite frame by frame', 'cell sound mix (clip sound + synthesised tone, creak, footfalls)', 'H.264 crf 16 + AAC'], ['LEDGER-' + cell] + par)
fnode('RUN-haul', 'HANDMADE', 'measured', os.path.join(C, 'haul', 'run.json'), ['closed-loop simulation run: hand sets tension, walker loads the band'], ['BAND-D'], script='cells/haul/build/sim.py')
fnode('ENDING', 'DERIVED', 'measured', os.path.join(HERE, 'ending_log.json'), ['walker gait as cell haul swing', 'hand drawn off right frame by frame (ARAP rig of cell haul, grip 0)', 'span = last state of RUN-haul', 'card type alpha cut from the plate crop, Lanczos x2.645', 'cuts only'],
      ['FEET', 'HAND', 'RUN-haul', 'STAGE', 'SRC-plate', 'SRC-f97abd9f'], script='build/ending.py')
fnode('ENDING-SOUND', 'DERIVED', 'measured', os.path.join(HERE, 'film.py'), ['shoes clip sound carried on', 'handmade footfalls on the ending\'s contact frames', 'handmade band tone at the last simulated pull, lowered under the card'], ['SRC-f97abd9f', 'RUN-haul', 'ENDING'], script='build/film.py ending_sound()')
fnode('FILM', 'DERIVED', 'measured', os.path.join(CARD, 'film.mp4'), ['decode cell scenes', 'concatenate frames (hard cuts, no blends)', 'join cell sound with 6 ms declick', 'H.264 crf 19 + AAC 112k'], ['SCENE-bank', 'SCENE-proposal', 'SCENE-step', 'SCENE-haul', 'ENDING', 'ENDING-SOUND'], script='build/film.py')
segmap = {s['segment']: (('SCENE-' + s['segment']) if s['segment'] != 'ending' else 'ENDING') for s in LOG['segments']}
ledger = dict(card='06 The Bridge', written_by='montage editor, build/ledger.py', scions='B54 Provenance Graph, S183 Derivation Ledger', not_used='B30 SAM 2: not installed; all segmentation is cv2.grabCut, polygon cuts and edge mattes',
              generation_note='the four cell scenes enter the film as their encoded clip.mp4 (decoded and re-encoded once), not re-rendered from layers by the editor; the ending is rendered from layers',
              nodes=nodes, edges=edges, segments=[dict(s, node=segmap[s['segment']]) for s in LOG['segments']])
json.dump(ledger, open(os.path.join(CARD, 'ledger.json'), 'w'), indent=1)
# ---- validate
errs = []; ids = {n['id'] for n in nodes}; par = {i: [] for i in ids}
for a, b in edges:
    if a not in ids or b not in ids: errs.append('edge to unknown node %s->%s' % (a, b))
    else: par[b].append(a)
indeg = {i: len(par[i]) for i in ids}; ch = {i: [] for i in ids}
for a, b in edges: ch[a].append(b)
q = [i for i in ids if indeg[i] == 0]; seen = 0
while q:
    i = q.pop(); seen += 1
    for c in ch[i]:
        indeg[c] -= 1
        if indeg[c] == 0: q.append(c)
if seen != len(ids): errs.append('graph has a cycle')
for n in nodes:
    if n['kind'] not in ('FORAGED', 'HANDMADE', 'DERIVED'): errs.append(n['id'] + ' bad kind')
    if n['evidence'] not in ('measured', 'structurally verified', 'perceptually judged', 'unknown'): errs.append(n['id'] + ' bad evidence label')
    if n['kind'] == 'FORAGED':
        for k in ('source_id', 'licence', 'timecode_used', 'file_sha256'):
            if not n.get(k): errs.append(n['id'] + ' missing ' + k)
        if par[n['id']]: errs.append(n['id'] + ' foraged node has parents')
    else:
        if not par[n['id']]: errs.append(n['id'] + ' has no parent')
        if not n.get('transforms'): errs.append(n['id'] + ' has no transforms')
        if n.get('path') and sha(os.path.join(CARD, n['path'])) != n['file_sha256']: errs.append(n['id'] + ' hash mismatch')
def roots(i, memo={}):
    if i not in memo: memo[i] = {i} if not par[i] else set().union(*[roots(p) for p in par[i]])
    return memo[i]
if not all(r.startswith('SRC-') for r in roots('FILM')): errs.append('film has a root that is not a source')
for s in ledger['segments']:
    if s['node'] not in ids: errs.append('segment without node ' + s['segment'])
cellchecks = {}
for cell in ('bank', 'proposal', 'step', 'haul'):
    L = json.load(open(os.path.join(C, cell, 'ledger.json'))); f = L.get('foraged'); cellchecks[cell] = dict(foraged_entries=len(f) if hasattr(f, '__len__') else None, handmade_entries=len(L.get('handmade', [])))
    if not f: errs.append('cell ledger %s has no foraged entries' % cell)
json.dump(dict(label='structurally verified', nodes=len(nodes), edges=len(edges), acyclic=seen == len(ids), film_roots=sorted(roots('FILM')), cell_ledgers=cellchecks, errors=errs, passed=not errs), open(os.path.join(HERE, 'ledger_check.json'), 'w'), indent=1)
# ---- S215 chain of reference for the two actors and the span
chain = dict(scion='S215 Chain of Reference (film level)', label='structurally verified where a hash or script is cited; the preserve/add/discard entries are the editor\'s account of each script',
 feet=[dict(link='clip f97abd9f (320x240, 29.97 fps)', preserves='the photographed shoes, their greys, their real gait', adds='nothing', discards='nothing', ref='SRC-f97abd9f'),
       dict(link='frame', preserves='pixels of one instant', adds='nothing', discards='motion between frames; the clip is later played at 24 fps (slower)', ref='cells/bank/chain.json'),
       dict(link='grabCut mask + edge matte', preserves='shoe body pixels unchanged (audit: 0.0 mean abs RGB difference to the decoded frame)', adds='an alpha edge that is a judgement; a 0.42 world px paper margin in cell A', discards='the speaker\'s body above the ankle, the floor, the left shoe (cut-outs failed; both legs wear the right shoe)', ref='build/matte_audit.json'),
       dict(link='contact points and floor', preserves='where the sole met the floor in the source', adds='a fitted floor line', discards='held-out frames with raised heels (cells/bank/proof.md)', ref='cells/bank/feet/feet.json'),
       dict(link='trouser print', preserves='one frame of trouser cloth (130/131)', adds='a polygon cut, a torn top (haul), creases laid twice (step); three different treatments across cells, not reconciled', discards='the cloth\'s own motion', ref='cells/*/layers'),
       dict(link='placed puppet', preserves='the cut-out, unredrawn', adds='position from the simulated line (step, haul), IK shin, settle; in the ending a gait copied from cell haul\'s swing', discards='the original floor and direction of walk', ref='cells/haul/build/render.py, build/ending.py'),
       dict(link='film frame', preserves='photographic greys against flat paper', adds='H.264 loss twice', discards='nothing further', ref='FILM')],
 hand=[dict(link='clip c3c494ef', preserves='a real draughtsman\'s hand and pencil', adds='nothing', discards='nothing', ref='SRC-c3c494ef'),
       dict(link='grabCut cut-out, tip track', preserves='hand pixels (audit: 0.0 mean abs RGB difference)', adds='alpha edge; pencil-tip coordinates', discards='the map it was drawing on; everything beyond the source frame (straight edges at top and right)', ref='cells/proposal/layers/hand/track.json'),
       dict(link='placed print (proposal)', preserves='the hand\'s own motion over 137 frames', adds='58 degree turn, 5-6x enlargement, an inked line that follows the tip', discards='its relation to the map', ref='cells/proposal/build/render.py'),
       dict(link='ARAP rig (haul, ending)', preserves='pencil and nail areas within 2.4 percent', adds='a lean that stands for the pull (the footage has no rightward pull); torn top edge; in the ending an authored exit to the right', discards='true knuckle positions (up to 1.49 source px)', ref='cells/haul/build/render.py'),
       dict(link='film frame', preserves='photographic greys', adds='H.264 loss twice', discards='the hand in cell step\'s WIDE is laid as in proposal r0 (untilted): the same hand appears in two orientations', ref='FILM')],
 span=[dict(link='plate mark', preserves='the two measured curves, the anchors, the gap', adds='nothing', discards='line weight variation at the waist', ref='ref/geometry.json'),
       dict(link='stage.SLACK / stage.TOP, BOT', preserves='anchors and card curves (quartic fit)', adds='the SLACK state (invented: 9 px belly)', discards='3 px sampling steps', ref='stage.py'),
       dict(link='drawn metamorphosis (proposal)', preserves='one closed curve from traced house to SLACK', adds='the house (traced from Fundo in Chile frame 340, levelled), 132 in-betweens', discards='the house', ref='cells/proposal/build/morph.json'),
       dict(link='band simulation (step: BAND-C r1; haul: BAND-D, a copy of r0)', preserves='SLACK at tension 0 and CARD within 2.5 px at tension 1', adds='tension, load, sole collider; all constants invented and hand-tuned', discards='nothing of the card; the two cells do not run the same program', ref='cells/step/band.py, cells/haul/build/band.py'),
       dict(link='ending', preserves='the last simulated state, then stage.TOP/BOT exactly', adds='nothing', discards='the 0.024 px residual', ref='build/ending.py')])
json.dump(chain, open(os.path.join(CARD, 'chain.json'), 'w'), indent=1)
credits = [dict(title=n['title'], author=n.get('author', 'In Other Worlds'), license=n['licence'], source_url=n.get('source_url', 'field-atlas/media/V057.webp'), start=n.get('film_start_s'), end=n.get('film_end_s'), clip_part_used=n['timecode_used'], used_as=n['used_as'], evidence='structurally verified (file hash in ledger.json); rights not independently verified') for n in nodes if n['kind'] == 'FORAGED']
json.dump(credits, open(os.path.join(CARD, 'credits.json'), 'w'), indent=1)
print('ledger', len(nodes), 'nodes', len(edges), 'edges', 'errors:', errs); sys.exit(1 if errs else 0)
