"""ledger.py: film-level derivation ledger (S183), provenance graph (B54) and chain of reference (S215) for card 06, with a validator.
Writes ../ledger.json, ../chain.json, ../credits.json and build/ledger_check.json. Run after film.py. Exit code 1 if validation fails."""
import os, sys, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); CL = '/home/user/hartswf0/cineosis-lab/lab/clips/'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def rel(p): return os.path.relpath(p, CARD)
PLAN = json.load(open(os.path.join(CARD, 'plan.json'))); LOG = json.load(open(os.path.join(HERE, 'film_log.json'))); RIGHTS = 'Rights as listed by movingimagearchive.com; rights status of this title unknown; not independently verified'
FOOT = {f['id'][:8]: f for f in PLAN['footage']}
USED = {'f97abd9f': ('f97abd9f-8945-512b-adb5-dbf462ac3a40', 'Speech: Platform Posture and Appearance (1949)', 'picture: clip frames 1-192 (29.97 fps), 0.0-6.4 s of the clip; sound: the whole 10 s clip (resampled 24/29.97 in 3-11 s; straight in 22-32.9 s; looped from 1.0, 1.9, 2.8, 3.7 and 4.6 s from 32.9 s on, except under the haul)', 'the walker: two black shoes cut out frame by frame, trouser prints from frames 130/131, and the clip sound under the feet shots, the crossing, the ending and (lowered) the card', (437.638, 447.681)),
        '0f8a091e': ('0f8a091e-f966-5adb-831a-d3ad8f0eea94', 'Health: Your Posture (1953)', 'source frames 1010-1099, film 380.98-383.98 s, picture and sound', 'unmodified 3 s print of children crossing a log, with its own sound (0-3 s)', (380.98, 383.98)),
        '3a48bbc4': ('3a48bbc4-5fc6-51e8-9958-22c51ab9e758', 'Fundo in Chile (1949)', 'clip frames 290-361 (film 762.16-764.56 s), picture only (its sound is not used)', 'the print of the house drawing that the hand traces (11-14 s); frame 340 is the source of the traced contour', (762.16, 764.56)),
        'c3c494ef': ('c3c494ef-dcb3-5ef5-8705-a1dd1b3bce5b', 'Caught Mapping (1940)', 'picture: clip frames 1-182; sound: 0-6.08 s under 11-22 s (plus a 0.4 s stretch from 1.15 s tiled as a room bed), and from 0.3 s under the haul', 'the draughtsman\'s hand with pencil, cut out frame by frame, and the clip sound under the proposal and the haul', (254.388, 260.46))}
nodes = []; edges = []
def node(id, kind, label, **kw): nodes.append(dict(id=id, kind=kind, evidence=label, **kw))
for k, (cid, title, tc, used, span) in USED.items():
    p = CL + cid + '.mp4'; pf = FOOT.get(k, {})
    node('SRC-' + k, 'FORAGED', 'structurally verified', source_id=cid, title=title, author='via movingimagearchive.com', licence=RIGHTS, source_url=pf.get('source_url', 'https://www.movingimagearchive.com/ (clip ' + cid + ')'),
         film_start_s=span[0], film_end_s=span[1], timecode_used=tc, used_as=used, file_sha256=sha(p), transforms=[])
node('SRC-plate', 'PROJECT', 'structurally verified', source_id='field-atlas/media/V057.webp, cropped to ref/card.png', title='In Other Worlds sign plate V057, card 06', author='supplied to the project; maker and method not recorded (field-atlas/catalogue.json)', licence='plate supplied to the project; maker not recorded; rights not independently verified', timecode_used='still',
     used_as='geometry and colours of the stage; the type in the last shot', file_sha256=sha(os.path.join(CARD, 'ref', 'card.png')), transforms=[])
def fnode(id, kind, label, path, transforms, parents, **kw):
    node(id, kind, label, path=rel(path), file_sha256=sha(path), transforms=transforms, **kw)
    for p in parents: edges.append([p, id])
C = os.path.join(CARD, 'cells')
fnode('STAGE', 'HANDMADE', 'measured', os.path.join(CARD, 'stage.py'), ['paper, two discs, two ink lines drawn in code from ref/geometry.json'], ['SRC-plate'], script='stage.py')
fnode('FEET', 'DERIVED', 'structurally verified', os.path.join(C, 'bank', 'feet', 'feet.json'), ['decode', 'cv2.grabCut', 'edge matte', 'crop', 'contact points'], ['SRC-f97abd9f'], script='cells/bank/build/cut_feet.py', detail='cells/bank/ledger.json, cells/bank/chain.json')
fnode('HAND', 'DERIVED', 'structurally verified', os.path.join(C, 'proposal', 'layers', 'hand', 'track.json'), ['decode', 'cv2.grabCut', 'pencil-tip track'], ['SRC-c3c494ef'], script='cells/proposal/build/cut_hand.py', detail='cells/proposal/ledger.json')
fnode('BAND', 'HANDMADE', 'measured', os.path.join(C, 'step', 'band.py'), ['two-edge band simulation with tension, load, rigid sole (r1)'], ['STAGE'], script='cells/step/band.py')
fnode('ONEBAND', 'HANDMADE', 'measured', os.path.join(HERE, 'oneband.py'), ['cells/step/band.py unchanged + a list of foot loads: the ONE band program for both steps, the haul and the crossing'], ['BAND'], script='build/oneband.py')
CRF = dict(bank='H.264 crf 15 + AAC; clip sound + handmade footfalls', proposal='H.264 crf 20 + AAC; clip sound, room bed, handmade pencil noise and band tone', step='H.264 crf 17 + AAC; clip sound + handmade band tone, creak, footfalls')
for cell, par in (('bank', ['SRC-0f8a091e', 'SRC-f97abd9f', 'FEET', 'STAGE']), ('proposal', ['SRC-3a48bbc4', 'SRC-c3c494ef', 'HAND', 'STAGE']), ('step', ['FEET', 'BAND', 'STAGE', 'SRC-f97abd9f'])):
    fnode('LEDGER-' + cell, 'DERIVED', 'structurally verified', os.path.join(C, cell, 'ledger.json'), ['cell ledger: every element of the cell with source, timecode, transform chain, licence'], par)
    fnode('SCENE-' + cell, 'DERIVED', 'measured', os.path.join(C, cell, 'clip.mp4'), ['composite frame by frame', CRF[cell]], ['LEDGER-' + cell] + par)
fnode('CUFF', 'DERIVED', 'structurally verified', os.path.join(C, 'step', 'layers', 'cuff.json'), ['decode frames 130/131', 'polygon cut + matte', 'hem pivot'], ['SRC-f97abd9f'], script='cells/step/build/cut_cuff.py')
fnode('RIG-step', 'HANDMADE', 'structurally verified', os.path.join(C, 'step', 'build', 'render.py'), ['cell step renderer: shoe and cuff placement, two-bone IK legs (cells/step/play.py), 8x close camera'], ['FEET', 'CUFF', 'STAGE'], script='cells/step/build/render.py')
fnode('RIG-haul', 'HANDMADE', 'structurally verified', os.path.join(C, 'haul', 'build', 'render.py'), ['cell haul renderer: ARAP hand rig (B9), rigid-MLS trouser cloth (B35) from frame 131, torn print edges'], ['FEET', 'HAND', 'STAGE', 'SRC-f97abd9f'], script='cells/haul/build/render.py; cell haul\'s own scene and band copy are NOT in the film')
fnode('SPAN-RUN', 'HANDMADE', 'measured', os.path.join(HERE, 'span_run.json'), ['M: tension ramp driven by the nib\'s travel', 'S2: cells/step/play.play at tension 1', 'X: crossing with slip, dip, second haul, arrival, let-go', 'control branch without the second haul'], ['ONEBAND', 'STAGE'], script='build/span.py')
fnode('FRAMES-editor', 'DERIVED', 'measured', os.path.join(HERE, 'frame_log.json'), ['WIDEs with the walker shifting (bank, proposal, W1)', 'M haul shot', 'S2 taut step', 'X crossing', 'ending walk-off', 'card: stage discs and curves, plate line weight and flare, type alpha cut from the plate crop (Lanczos x2.645)', 'cuts only'],
      ['RIG-step', 'RIG-haul', 'SPAN-RUN', 'STAGE', 'SRC-plate', 'FEET', 'HAND', 'CUFF'], script='build/film.py')
fnode('SOUND-editor', 'DERIVED', 'measured', os.path.join(HERE, 'film_log.json'), ['shoes clip sound under the walker, Caught Mapping clip sound under the haul', 'handmade band tone pitched by the simulated pull', 'handmade creak from the pull\'s rate of change', 'handmade pencil noise from the nib\'s speed', 'handmade footfalls on simulated contact frames'],
      ['SRC-f97abd9f', 'SRC-c3c494ef', 'SPAN-RUN'], script='build/film.py tail_sound()')
fnode('FILM', 'DERIVED', 'measured', os.path.join(CARD, 'film.mp4'), ['decode cell scenes bank (0-239), proposal (0-263), step (0-261)', 'concatenate with the editor\'s frames (hard cuts, no blends)', 'join sound with 6 ms declick', 'H.264 crf 19 + AAC 112k'],
      ['SCENE-bank', 'SCENE-proposal', 'SCENE-step', 'FRAMES-editor', 'SOUND-editor'], script='build/film.py')
segmap = {s['segment']: (('SCENE-' + s['segment']) if s['segment'] in ('bank', 'proposal', 'step') else 'FRAMES-editor') for s in LOG['segments']}
ledger = dict(card='06 The Bridge', written_by='montage editor, build/ledger.py', scions='B54 Provenance Graph, S183 Derivation Ledger', not_used='B30 SAM 2: not installed; all segmentation is cv2.grabCut, polygon cuts and edge mattes',
              generation_note='bank, proposal and the slack step enter the film as their encoded clip.mp4 (decoded and re-encoded once); everything from 32.9 s on, and the WIDEs at 10 s and 20 s, are rendered from layers by the editor',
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
    if n['kind'] not in ('FORAGED', 'PROJECT', 'HANDMADE', 'DERIVED'): errs.append(n['id'] + ' bad kind')
    if n['evidence'] not in ('measured', 'structurally verified', 'perceptually judged', 'unknown'): errs.append(n['id'] + ' bad evidence label')
    if n['kind'] in ('FORAGED', 'PROJECT'):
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
chain = dict(scion='S215 Chain of Reference (film level, repair r1)', label='structurally verified where a hash or script is cited; the preserve/add/discard entries are the editor\'s account of each script',
 feet=[dict(link='clip f97abd9f (320x240, 29.97 fps)', preserves='the photographed shoes, their greys, their real gait', adds='nothing', discards='nothing', ref='SRC-f97abd9f'),
       dict(link='frame', preserves='pixels of one instant', adds='nothing', discards='motion between frames; prints are later shown at 24 fps', ref='cells/bank/chain.json'),
       dict(link='grabCut mask + edge matte', preserves='shoe body pixels unchanged (audit: 0.0 mean abs RGB difference to the decoded frame)', adds='an alpha edge that is a judgement (a hand-written 1 px alpha ramp, not closed-form matting); a 0.42 world px paper margin in the bank close shots', discards='the speaker\'s body above the ankle, the floor; in the haul renderer both legs wear the right shoe', ref='build/matte_audit.json'),
       dict(link='contact points, floor, sole profile', preserves='where the sole met the floor in the source; the measured underside of the shoe', adds='a fitted floor line; a convex hull', discards='held-out frames with raised heels (cells/bank/proof.md)', ref='cells/bank/feet/feet.json, cells/step/layers/sole_profile.json'),
       dict(link='trouser prints', preserves='trouser cloth of frames 130/131', adds='polygon cuts; laid again up the shin so the leg leaves the frame (step renderer: 2 prints; haul renderer: up to 5, torn seam on the first); a paper margin in the bank close shots only', discards='the cloth\'s own motion; the knee', ref='cells/step/layers, cells/haul/build/render.py, build/film.py meshwarp2'),
       dict(link='placed puppet', preserves='the cut-out, unredrawn', adds='pose from the band (rigid sole in both steps; line height in the crossing), two-bone IK, an authored weight shift in the WIDEs, an authored gait on the ochre bank', discards='the original floor and direction of walk', ref='cells/step/play.py, build/span.py, build/film.py'),
       dict(link='film frame', preserves='photographic greys against flat paper', adds='H.264 loss (twice for the three cell scenes, once for the editor\'s frames)', discards='nothing further', ref='FILM')],
 hand=[dict(link='clip c3c494ef', preserves='a real draughtsman\'s hand and pencil', adds='nothing', discards='nothing', ref='SRC-c3c494ef'),
       dict(link='grabCut cut-out, tip track', preserves='hand pixels (audit: 0.0 mean abs RGB difference)', adds='alpha edge; pencil-tip coordinates', discards='the map it was drawing on; everything beyond the source frame (straight edges at top and right)', ref='cells/proposal/layers/hand/track.json'),
       dict(link='placed print (proposal)', preserves='the hand\'s own motion over 137 frames', adds='58 degree turn, 5-6x enlargement, an inked line that follows the tip', discards='its relation to the map', ref='cells/proposal/build/render.py'),
       dict(link='ARAP rig (haul shot, crossing, ending)', preserves='pencil and nail areas (protected triangles)', adds='the nib pinned to an authored path: down the ochre rim, to the middle of the end wall, 18 world px right and back; a lean that stands with the pull; torn top edge; framing that keeps the print\'s straight right edge off screen', discards='true knuckle positions; the footage has no rightward pull', ref='cells/haul/build/render.py, build/span.py'),
       dict(link='film frame', preserves='photographic greys', adds='H.264 loss', discards='the hand is no longer shown in any WIDE', ref='FILM')],
 span=[dict(link='plate mark', preserves='the two measured curves, the anchors, the gap', adds='nothing', discards='line weight variation', ref='ref/geometry.json'),
       dict(link='stage.SLACK / stage.TOP, BOT', preserves='anchors and card curves (quartic fit)', adds='the SLACK state (invented: 9 px belly)', discards='3 px sampling steps; the flare at the chord corners', ref='stage.py'),
       dict(link='drawn metamorphosis (proposal)', preserves='one closed curve from traced house to SLACK', adds='the house (traced from Fundo in Chile frame 340, levelled), 132 in-betweens', discards='the house', ref='cells/proposal/build/morph.json'),
       dict(link='band simulation (ONE program: cells/step/band.py r1 via build/oneband.py)', preserves='SLACK at tension 0 and CARD at tension 1 (0.18 px RMS after the haul)', adds='tension, load, sole collider, a list of foot loads; all constants invented and hand-tuned', discards='nothing of the card', ref='build/oneband.py, build/span_run.json'),
       dict(link='end wall and bridle on the ochre disc', preserves='the proposal\'s end wall (ink that drew back into the corners) as the thing the hand takes hold of', adds='two ink segments from the anchors to the nib, which lengthen with the pull and draw back into the corners at the let-go', discards='any account of why the tension stays when the ink is gone', ref='build/span.py tails()'),
       dict(link='end mark', preserves='stage.TOP/BOT exactly', adds='the plate\'s line weight (2.8 world px) and the green flare at the chord corners', discards='the 0.04 px residual of the last simulated state', ref='build/film.py card_image()')])
json.dump(chain, open(os.path.join(CARD, 'chain.json'), 'w'), indent=1)
credits = [dict(title=n['title'], author=n.get('author'), license=n['licence'], source_url=n.get('source_url', 'field-atlas/media/V057.webp'), start=n.get('film_start_s'), end=n.get('film_end_s'), used_span_note='start and end are the part of the source film that is shown or audible' if n['kind'] == 'FORAGED' else None, clip_part_used=n['timecode_used'], used_as=n['used_as'], evidence='file hash structurally verified (ledger.json); rights not independently verified' + ('' if n['kind'] == 'FORAGED' else '; maker of the plate not recorded, so whether its type was drawn, typeset or machine-made is unknown')) for n in nodes if n['kind'] in ('FORAGED', 'PROJECT')]
json.dump(credits, open(os.path.join(CARD, 'credits.json'), 'w'), indent=1)
print('ledger', len(nodes), 'nodes', len(edges), 'edges', 'errors:', errs); sys.exit(1 if errs else 0)
