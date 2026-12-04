"""ledger.py -- B54 Provenance Graph + S183 Derivation Ledger for the assembled film, and credits.json.
Entities are files identified by sha256 computed NOW from disk (not copied from the cells' ledgers); activities are the scripts that ran;
edges are used / generated. The validator rejects a missing file, a missing hash, an edge to an unknown id, or a cycle.
Run after film.py and prove.py:  python3 build/ledger.py"""
import os, sys, json, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CLIPS = '/home/user/hartswf0/cineosis-lab/lab/clips/'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
EDL = json.load(open(os.path.join(HERE, 'edl.json'))); T = {s['seg']: s['t_s'] for s in EDL['segments']}
RIGHTS = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified (the archive site could not be reached from the build sessions)'
A = 'via movingimagearchive.com (the finder, not the maker; makers as listed at archive.org, not verified: Let Yourself Go: Jam Handy Organization; Space Ship Takeoff: German production Weltraumschiff I startet, NARA copy; Britton films: Ivan Besse)'
def tc(*segs): return [T[segs[0]][0], T[segs[-1]][1]]
SRC = [   # id, clip, title, page slug, used_as, film time ranges, picture/sound, source frames
 ('SRC-knocker', '9199c819-2497-569f-80c0-9e096b58e8af', 'Door to Heaven, The (1941)', 'door-to-heaven-the', 'the man outside who slaps and pounds the wall: picture only, cut out frame by frame', [tc('P2'), tc('K'), tc('X1'), tc('O')], 'picture', 'cell 1 layers (frames u0-39 mirrored in P2, u171-218 mirrored in X1, u171-205 in O); cell 1 ledger: clip s 361.1-371.3 of the source film'),
 ('SRC-hall', '07a81b62-169a-5b38-9d37-28979c87bbc3', 'Space Ship Takeoff, a Technical Fantasy (1937)', 'space-ship-takeoff-a-technical-fantasy', 'the people inside (row of backs, close shot of raised arms, row with arms up): picture; their hall: sound, low-passed under the prologue and cell 1, as recorded under cell 2', [tc('P1', 'P2'), tc('K'), tc('X1', 'H5')], 'picture and sound', 'clip f261-421, f423-479, f488-598 (picture; cell frames 0-47 keyed again for the plan collage, 48-263 re-ordered by the editor: arms down, arms up, arms down, close, arms up); clip s 0-14 (sound, prologue and cell 1); sync sound of the picture frames (cell 2)'),
 ('SRC-boy', '46874a7c-ade8-50d9-bc08-229951262a4b', 'Let Yourself Go (1940)', 'let-yourself-go-d27b607b', 'the boy who slides the wall, twice (first push mirrored, second not): picture; the measured travel of the real wall he moves; the sync sound of those frames', [tc('S1'), tc('O'), tc('S2'), tc('G1'), tc('G3')], 'picture, motion and sound', 'clip f98-112 and f106-134 (first push, from the grip); stream f100-134 drives the outside shot O, f150-252 (second push); tracked f0-146 and f150-252'),
 ('SRC-girls', '814e3e9c-8cee-567f-a8b8-63531e36fd1b', 'Duck and Cover (1951)', 'duck-and-cover', 'schoolgirls who come through the opening: picture only', [tc('E1')], 'picture', '24 frames (cell frames 18-41), cell 4 ledger: s 128.6-130.3 of the source film'),
 ('SRC-youth', 'a267fee7-4232-5d06-bef6-10f5d773c07f', "Dating: Do's and Don'ts (1949)", 'dating-do-s-and-don-ts', 'the young man with his hat in his hand who comes through: picture and his own sync sound (content not listened to)', [tc('E2')], 'picture and sound', '41 frames (cell frames 73-113), cell 4 ledger: s 151.2-153.0 of the source film'),
 ('SRC-toddler', 'cd47717f-5187-5c9f-a94b-4336c872ccf6', '[Amateur films: Ivan Besse collection: Britton, South Dakota 1938-39] (Part I) (1938)', 'amateur-films-ivan-besse-collection-britton-south-dakota-1938-39-part-i-24dfd9e6', 'the toddler who puts a palm up at the jamb, looks at us and does not come in: picture only', [tc('E3')], 'picture', '28 frames (cell frames 126-153), cell 4 ledger: s 92.1-94.5 of the source film'),
 ('SRC-el', '14c8b94b-5000-5c5d-af14-f107d31f34ef', 'Third Avenue El (1950 per archive.org listing; year not stated in the local index)', 'third-avenue-el', 'sound only in r1 (the overhead walker was cut): the clip\'s 3.2 s track laid end to end as a bed from the first opening to the end; content not listened to', [tc('S1', 'Z2')], 'sound', 'whole 3.2 s track (sound)')]
ent = {}; act = {}; edges = []
def E(i, path, kind, **kw):
    ent[i] = dict(id=i, path=os.path.relpath(path, ROOT) if path.startswith(ROOT) else path, kind=kind, sha256=sha(path) if os.path.exists(path) else None, **kw)
def Act(i, tool, used, gen, **kw):
    act[i] = dict(id=i, tool=tool, **kw)
    for u in used: edges.append({'activity': i, 'used': u})
    for g in gen: edges.append({'activity': i, 'generated': g})
credits = []
for i, clip, title, slug, used, times, ps, fr in SRC:
    url = 'https://www.movingimagearchive.com/sources/%s?clip=%s' % (slug, clip)
    E(i, CLIPS + clip + '.mp4', 'foraged source clip', title=title, author=A, license=RIGHTS, source_url=url, frames_used=fr)
    credits.append({'title': title, 'author': A, 'license': RIGHTS, 'source_url': url, 'start': times[0][0], 'end': times[-1][1], 'times_are': 'film seconds in which this source is on screen or audible (ranges: %s); source frame ranges: %s' % (times, fr), 'used_as': used, 'kind': ps})
E('SRC-plate', os.path.join(ROOT, 'ref', 'card.png'), 'project plate crop (V057, card 04)', title='In Other Worlds sign-system plate V057, card 04', author='unknown: not recorded in the project', license='unknown: no licence or statement of origin is recorded for the plate; not shown to be free, and not shown to be other than generated imagery', source_url='field-atlas/media/V057.webp')
credits.append({'title': 'In Other Worlds sign-system plate V057, card 04 "The Open World" (project plate; the film is made for it)', 'author': 'unknown: not recorded in the project', 'license': ent['SRC-plate']['license'], 'source_url': 'field-atlas/media/V057.webp', 'start': T['Z2'][0], 'end': T['Z2'][1], 'times_are': 'film seconds', 'used_as': 'the three lines of type on the end card: the plate\'s own glyph pixels, enlarged with Lanczos, used as a matte and filled with the sampled type ink. Not handmade. Also the right half of side-by-side.jpg.', 'kind': 'picture'})
for p in ('ring.py', 'wall.py', 'film.py', 'fitring.py', 'prove.py', 'timeline.json', 'ringfit.json', 'edl.json'): E('ED-' + p, os.path.join(HERE, p), 'editor script or record' if p not in ('ring.py', 'wall.py', 'timeline.json') else 'shared handoff written by a cell')
E('REF-geometry', os.path.join(ROOT, 'ref', 'geometry.json'), 'measured geometry of the card')
CELLSRC = {'c1-knock': ['SRC-knocker', 'SRC-hall'], 'c2-show-of-hands': ['SRC-hall'], 'c3-slide': ['SRC-boy', 'SRC-el'], 'c4-another-comes-in': ['SRC-girls', 'SRC-youth', 'SRC-toddler', 'SRC-el'], 'c5-second-gap': ['SRC-boy', 'SRC-el']}
for c, srcs in CELLSRC.items():
    cd = os.path.join(ROOT, 'cells', c); E('CELL-%s-clip' % c, os.path.join(cd, 'clip.mp4'), 'cell render'); E('CELL-%s-ledger' % c, os.path.join(cd, 'ledger.json'), 'cell ledger (frame ranges, operations, matte methods)')
    scripts = sorted(glob.glob(os.path.join(cd, 'build', '*.py')))
    for s in scripts: E('CELL-%s-%s' % (c, os.path.basename(s)), s, 'cell script')
    Act('ACT-%s-render' % c, 'python3 + cv2 (GrabCut, no SAM) + numpy + ffmpeg; the cell\'s build/*.py', srcs + ['ED-wall.py', 'REF-geometry'] + ['CELL-%s-%s' % (c, os.path.basename(s)) for s in scripts], ['CELL-%s-clip' % c],
        operations='see the cell ledger: decode, matte frame by frame, measure, drive the handmade wall, composite, encode', agent='cell maker (model agent)', asserted_by='cell ledger; hashes recomputed by the editor')
E('CTRL-broadcast', os.path.join(ROOT, 'cells', 'c1-knock', 'control.mp4'), 'control render'); E('CTRL-shut', os.path.join(ROOT, 'cells', 'c2-show-of-hands', 'records', 'shut.mp4'), 'control render'); E('CTRL-ease', os.path.join(ROOT, 'cells', 'c3-slide', 'records', 'run_wide_ease.json'), 'control run')
E('STREAM-push1', os.path.join(ROOT, 'cells', 'c3-slide', 'streams', 'push1.json'), 'tracked performance'); E('STREAM-push2', os.path.join(ROOT, 'cells', 'c5-second-gap', 'streams', 'push2.json'), 'tracked performance')
Act('ACT-fitring', 'build/fitring.py', ['SRC-plate', 'REF-geometry', 'ED-ring.py', 'ED-fitring.py'], ['ED-ringfit.json'], operations='coordinate descent, 12 numbers, IoU against the card ring', agent='editor')
E('FILM', os.path.join(ROOT, 'film.mp4'), 'the film'); E('POSTER', os.path.join(ROOT, 'poster.jpg'), 'still'); E('SBS', os.path.join(ROOT, 'side-by-side.jpg'), 'still')
Act('ACT-assemble', 'build/film.py (ffmpeg decode of cell clips, numpy, libx264 crf %s, aac)' % EDL['crf'], ['CELL-%s-clip' % c for c in CELLSRC] + ['SRC-hall', 'SRC-el', 'SRC-plate', 'ED-ring.py', 'ED-wall.py', 'ED-film.py', 'ED-ringfit.json', 'ED-timeline.json'], ['FILM', 'ED-edl.json'],
    operations='hard cuts on build/edl.json; no retime, grade or blend; prologue and end rendered from ring.py/wall.py; sound: cell tracks cut with picture, one fixed gain per cell, 4 ms declicks, 0.5 s final fade', agent='editor')
Act('ACT-measure', 'build/prove.py', ['FILM', 'SRC-plate', 'CTRL-broadcast', 'CTRL-shut', 'STREAM-push1', 'SRC-boy', 'ED-prove.py'], ['POSTER', 'SBS'], operations='decode and measure; poster is one film frame; side-by-side is the last frame beside the plate crop', agent='editor')
segs = [{'seg': s['seg'], 't_s': s['t_s'], 'film_frames': s['film_frames'], 'derived_from': ('CELL-%s-clip' % s['cell']) if s['cell'] else ('ED-ring.py + ED-wall.py' + (' + ED-ringfit.json' if s['seg'][0] == 'Z' else '') + (' + SRC-plate (type)' if s['seg'] == 'Z2' else '')),
         'cell_frames': s['cell_frames'], 'sound': [a['source'] for a in EDL['sound'] if a.get('seg') == s['seg']][0]} for s in EDL['segments']]
HAND = [{'what': 'green paper wall, paper ground, cut edges, contact shadow, wall flex, the two slits', 'how': 'build/wall.py and the cells\' renderers: seeded noise fibre on the plate colours'},
        {'what': 'the ring in plan and its gap pieces', 'how': 'build/ring.py from ref/geometry.json; end ring from build/fitring.py'},
        {'what': 'knock sounds, paper flutter', 'how': 'cell 1 and cell 2: damped sines and noise bursts on measured contacts (cell 2: stand-in times)'},
        {'what': 'state machine, permission tables, gate, switchboard, palace, registry, score and text records', 'how': 'cell build scripts; records only, never on screen'}]
# ---- validate
errs = []
for e in ent.values():
    if e['sha256'] is None: errs.append('missing file or hash: ' + e['id'])
ids = set(ent) | set(act)
for ed in edges:
    for k in ('used', 'generated'):
        if k in ed and ed[k] not in ent: errs.append('edge to unknown entity: %s' % ed)
gen = {ed['generated']: ed['activity'] for ed in edges if 'generated' in ed}; used = {}
for ed in edges:
    if 'used' in ed: used.setdefault(ed['activity'], []).append(ed['used'])
def cyc(e, seen):
    if e in seen: return True
    a = gen.get(e)
    return any(cyc(u, seen | {e}) for u in used.get(a, [])) if a else False
if any(cyc(e, frozenset()) for e in ent): errs.append('cycle')
# every cell clip input of the film must match the hash film.py recorded when it read it
for s in EDL['segments']:
    if s['cell'] and s['input_sha256'] != ent['CELL-%s-clip' % s['cell']]['sha256']: errs.append('stale input: %s changed since assembly' % s['cell'])
json.dump({'scions': 'B54 Provenance Graph, S183 Derivation Ledger', 'model': 'entity / activity / used / generated (after W3C PROV); hashes computed from disk by build/ledger.py',
           'validation': {'entities': len(ent), 'activities': len(act), 'edges': len(edges), 'errors': errs, 'acyclic': 'cycle' not in errs, 'all_hashed': not any('missing' in e for e in errs),
                          'film_inputs_unchanged_since_assembly': not any('stale' in e for e in errs)},
           'what_is_claim_not_log': 'frame ranges, matte operations and rights lines inside the cells are the cell makers\' assertions (cell ledgers, hashed here); the editor logged only its own activities. No tool event collector ran independently of the builders.',
           'not_logged': ['which GrabCut seeds were hand-set per frame', 'the two H.264 generations\' loss', 'what the foraged sound contains (nobody listened)', 'rights: asserted from the archive\'s corpus statement, not checked per film'],
           'film_segments': segs, 'handmade': HAND, 'entities': list(ent.values()), 'activities': list(act.values()), 'edges': edges}, open(os.path.join(ROOT, 'ledger.json'), 'w'), indent=1)
json.dump(credits, open(os.path.join(ROOT, 'credits.json'), 'w'), indent=1)
print('entities', len(ent), 'activities', len(act), 'edges', len(edges), 'errors', errs)
