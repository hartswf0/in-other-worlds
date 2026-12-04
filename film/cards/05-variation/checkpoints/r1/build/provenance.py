"""Card 05: provenance graph and derivation ledger (B54, S183, S215), built from files on disk, not from memory.
Entities carry sha256 (files) or a digest of sorted file hashes (folders, frame sequences). Activities are scripts with their own hash.
Edges are used / generated. The validator rejects: a derivative without a parent, a missing file, a cycle. Writes ledger.json and credits.json."""
import os, sys, json, hashlib, glob
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); P = lambda r: os.path.join(CARD, r)
M = json.load(open(os.path.join(HERE, 'film.json'))); T = json.load(open(P('film_trace.json')))
CACHE = '/home/user/hartswf0/cineosis-lab/lab/clips/'
RIGHTS = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'

def fsha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
def dsha(pat):
    fs = sorted(glob.glob(pat, recursive=True)); fs = [f for f in fs if os.path.isfile(f)]
    return hashlib.sha256(''.join(fsha(f) for f in fs).encode()).hexdigest(), len(fs)

E, A, edges = {}, {}, []
def ent(i, **k): E[i] = k
def act(i, **k): A[i] = k
def used(a, e): edges.append(dict(activity=a, used=e))
def gen(a, e): edges.append(dict(activity=a, generated=e))

SRC = {
 'F-55c605ed': dict(id='55c605ed-9ddd-563f-89b4-acf69aaed8f6', title='Century of Progress Exposition: Wings of a Century (1933)', start=490.057, end=519.786,
                    page='https://www.movingimagearchive.com/sources/century-of-progress-exposition-wings-of-a-century-95835f19?clip=55c605ed-9ddd-563f-89b4-acf69aaed8f6'),
 'F-652e9a2d': dict(id='652e9a2d-1bf9-57bb-9a49-33397e9432e5', title='Industry on Parade: Sylacauga Saga (year not given in the index)', start=187.087, end=193.66,
                    page='https://www.movingimagearchive.com/sources/industry-on-parade-sylacauga-saga-01dc2b3f?clip=652e9a2d-1bf9-57bb-9a49-33397e9432e5')}
for k, s in SRC.items():
    p = CACHE + s['id'] + '.mp4'
    ent(k, kind='FORAGED source clip', title=s['title'], page=s['page'], clip_seconds=[s['start'], s['end']], rights=RIGHTS, rights_tag='documented by the archive, not verified here',
        sha256=fsha(p) if os.path.exists(p) else None, cache_file=os.path.basename(p))
ent('F-card', kind='FORAGED plate crop', title='In Other Worlds sign system, plate V057, card 05', file='ref/card.png', sha256=fsha(P('ref/card.png')), rights='unknown: no licence or statement of origin is recorded for the plate (field-atlas/catalogue.json V057 gives only an original file name); not shown to be free, and not shown to be other than generated imagery', rights_tag='unknown', origin='field-atlas/media/V057.webp; field-atlas/catalogue.json record V057 names no author, licence or origin')
ent('H-stage', kind='HANDMADE', file='stage.py', sha256=fsha(P('stage.py')), what='paper field, ochre disc, green-edged paper rings')

cells = [('as-it-was', ['F-55c605ed'], 'threshold + hand rules + cv2.grabCut at 4x, feathered alpha (B29, B31; no SAM model installed, B30 not run)'),
         ('let-go', [], 'nothing cut here; draws through cell 1 kit'),
         ('other-bodies', ['F-652e9a2d'], 'pan-compensated background difference + cv2.grabCut + feathered alpha (B29, B31; no SAM)'),
         ('chorus', [], 'nothing cut here; outline edges from mattes of cells 1, 2, 3'),
         ('world-otherwise', [], 'nothing cut here; draws through cell 1 kit')]
deps = {'let-go': ['as-it-was'], 'other-bodies': ['as-it-was'], 'chorus': ['as-it-was', 'let-go', 'other-bodies'], 'world-otherwise': ['as-it-was']}
for s in M['shots'][:5]:
    c = s['cell']; srcs, how = next((b, d) for a, b, d in cells if a == c)
    ld, ln = dsha(P('cells/%s/layers/**' % c)); bd, bn = dsha(P('cells/%s/build/*' % c))
    hs = T['frame_sha256'][s['in']:s['out']]
    if ln: ent('L-' + c, kind='cut-out layers (derivative)', folder='cells/%s/layers' % c, files=ln, digest=ld, matte=how)
    ent('B-' + c, kind='HANDMADE build scripts', folder='cells/%s/build' % c, files=bn, digest=bd)
    ent('R-' + c, kind='rendered frame sequence (derivative)', pattern=s['frames'], frames=len(hs), distinct=len(set(hs)), digest=hashlib.sha256(''.join(hs).encode()).hexdigest(), global_frames=[s['in'], s['out']])
    wav = next(x for x in M['audio']['stems'] if x['at'] == s['in'])
    ent('W-' + c, kind='HANDMADE sound stem (synthesized from the cell trace)', file=wav['wav'], sha256=fsha(P(wav['wav'])), made_by=wav['made_by'], foraged_sound='none audible; candidates measured and rejected are listed in the cell ledger')
    if ln:
        act('cut-' + c, what=how, script='cells/%s/build' % c)
        for x in srcs: used('cut-' + c, x)
        gen('cut-' + c, 'L-' + c)
    act('render-' + c, what='cell renderer and sound script', script=s['rendered_by'], cell_ledger=s['ledger'])
    used('render-' + c, 'B-' + c); used('render-' + c, 'H-stage')
    if ln: used('render-' + c, 'L-' + c)
    for d in deps.get(c, []): used('render-' + c, 'L-' + d)
    if c == 'other-bodies': pass
    gen('render-' + c, 'R-' + c); gen('render-' + c, 'W-' + c)
ent('B-restage', kind='HANDMADE editor re-staging scripts (repair round 1)', files=['build/restage.py', 'build/restage_cell3.py', 'build/refit.json', 'build/tune_refit.py'],
    digest=hashlib.sha256(''.join(fsha(os.path.join(HERE, f)) for f in ('restage.py', 'restage_cell3.py', 'refit.json', 'tune_refit.py')).encode()).hexdigest(),
    what='re-renders every cell shot from the cells\' layers with in-memory changes to stage and kit; stage.py and cells/ are not edited')
md, mn = dsha(os.path.join(HERE, 'mattes_c4/*'))
ent('L-mattes-c4', kind='mattes only (derivative of F-652e9a2d, alpha channels of 20 superseded cell-3 cut-outs used by cell 4 as outline edges)', folder='build/mattes_c4', files=mn, digest=md)
act('keep-mattes-c4', what='alpha channels copied from cells/other-bodies/superseded/boys (the cut cell 4 was built on); colour channels zeroed', script='build/restage.py (comment in cell4)')
used('keep-mattes-c4', 'F-652e9a2d'); gen('keep-mattes-c4', 'L-mattes-c4'); used('render-chorus', 'L-mattes-c4')
for c in [s_['cell'] for s_ in M['shots'][:5]]: used('render-' + c, 'B-restage')
ent('E-stage', kind='HANDMADE ending frames 1416-1499', made_by='build/film.py compose() -> build/restage.py draw_rings_and_disc (stage.py schedule; ring places refitted on the plate crop, build/refit.json)')
ent('E-type', kind='the card\'s type, frames 1500-1535', made_by='build/film.py type_layer(): ink-density threshold alpha of ref/card.png inside card rows 0-48 and 243-360, scaled 960/360 (LANCZOS), composited in the sampled ink colour. FORAGED from the plate (glyph pixels of a plate of unknown origin), not handmade')
ent('A-bed', kind='HANDMADE continuous bed', made_by='build/film.py mix(): seeded band-limited noise 90-2200 Hz, -38 dBFS, one take for 64 s')
ent('A-rings', kind='HANDMADE ring travel tones', made_by='build/film.py mix(): one sine per ring from stage.ring_state, frames 1416-1484')
ent('X-manifest', kind='typed manifest', file='build/film.json', sha256=fsha(os.path.join(HERE, 'film.json')))
ent('X-film', kind='the film', file='film.mp4', sha256=fsha(P('film.mp4')), bytes=os.path.getsize(P('film.mp4')), frames_digest=T['frames_digest'], video_stream_md5=T['video_stream_md5'])
act('assemble', what='compile the manifest: hard cuts, ending, type, one sound track, x264 + AAC', script='build/film.py', sha256=fsha(os.path.join(HERE, 'film.py')))
for c in [s['cell'] for s in M['shots'][:5]]: used('assemble', 'R-' + c); used('assemble', 'W-' + c)
for x in ['H-stage', 'F-card', 'X-manifest']: used('assemble', x)
for x in ['E-stage', 'E-type', 'A-bed', 'A-rings', 'X-film']: gen('assemble', x)

# S215: what each transformation loses (stated, not hidden)
losses = [
 dict(step='archive film -> cached clip', loss='320x240, about 25 s of a longer film; 55c605ed is silent; the film print itself was not seen'),
 dict(step='clip frame -> cut-out', loss='background, ground and water discarded; edges feathered; hands and face not resolved at 60-150 source px; flight frames mirrored left-right; sunlit frames 446-503 printed down (0.55 in the cells; in the film every flight drawing is printed to one median level, never up); 21 entries reuse cut-out 476'),
 dict(step='cut-out -> stage', loss='the camera pan could not be undone over the flight: the path on the paper is a handmade ballistic curve, not the measured one'),
 dict(step='splash', loss='the photographed splash could not be matted; the splash on screen is handmade green jets'),
 dict(step='652e9a2d sound', loss='the pool track measured tonal (music or voice) and is not used; no foraged sound is audible anywhere'),
 dict(step='frames -> H.264 4:2:0', loss='chroma halved; colour within 4 px of edges is not exact (see checks.json)'),
 dict(step='card type', loss='cut from a 360 px crop and enlarged 2.67 times: soft edges')]

# validate
gen_by = {}; problems = []
for e in edges:
    if 'generated' in e: gen_by.setdefault(e['generated'], []).append(e['activity'])
for e in edges:
    for k in ('used', 'generated'):
        if k in e and e[k] not in E: problems.append('edge names unknown entity ' + e[k])
    if e['activity'] not in A: problems.append('unknown activity ' + e['activity'])
roots = [k for k in E if k not in gen_by]
orphans = [k for k in roots if not (k.startswith('F-') or k.startswith('H-') or k.startswith('B-') or k.startswith('X-manifest'))]
for k, v in E.items():
    for key in ('file', 'folder'):
        if key in v and not os.path.exists(P(v[key])): problems.append('missing on disk: ' + v[key])
    if k.startswith('F-') and 'sha256' in v and v['sha256'] is None: problems.append('source not hashed: ' + k)
# every sprite a renderer names must be on disk (r0's validator did not look inside the corpora and missed 28 moved or deleted mattes)
corp = json.load(open(P('cells/chorus/corpus.json'))); moved = []; c1src = {a['src_frame'] for a in corp['assets'] if a['source'] == 'c1'}
for a in corp['assets']:
    if not os.path.exists(P(a['path'])):
        alt = 'build/mattes_c4/' + os.path.basename(a['path']) if a['source'] == 'c3' else None
        ok = (alt and os.path.exists(P(alt))) or (a['source'] == 'c2' and a['src_frame'] in c1src)
        moved.append(dict(asset=a['id'], named=a['path'], resolved=alt or 'cell 1 matte of source frame %d' % a['src_frame']))
        if not ok: problems.append('sprite missing and not re-pointed: ' + a['path'])
import sys as _s; _s.path.insert(0, P('cells/as-it-was/build')); import kit as _k
for t in _k.TRACE:
    for key in ('sprite', 'ladder_sprite'):
        if key in t and not os.path.exists(P('cells/as-it-was/' + t[key])): problems.append('kit sprite missing: ' + t[key])
eng = json.load(open(P('cells/other-bodies/engine.json')))
for fid in eng['frames']:
    if not os.path.exists(P('cells/other-bodies/layers/cut/%s.png' % fid)): problems.append('cell 3 cut-out missing: ' + fid)
# cycle test (entities and activities as one digraph)
G = {}
for e in edges:
    if 'used' in e: G.setdefault(e['used'], []).append(e['activity'])
    else: G.setdefault(e['activity'], []).append(e['generated'])
state = {}
def dfs(n):
    state[n] = 1
    for m in G.get(n, []):
        if state.get(m) == 1: return True
        if state.get(m) is None and dfs(m): return True
    state[n] = 2; return False
cyc = any(dfs(n) for n in list(G) if state.get(n) is None)
# every frame of the film reaches a source: frame -> shot -> R-cell -> render -> layers -> cut -> F-*
def reach(n, seen=None):
    seen = seen or set(); out = set()
    for a in gen_by.get(n, []):
        for e in edges:
            if e['activity'] == a and 'used' in e and e['used'] not in seen:
                seen.add(e['used']); out.add(e['used']); out |= reach(e['used'], seen)
    return out
film_roots = sorted(x for x in reach('X-film') if x in roots)
V = dict(sprites_checked=dict(chorus_corpus=len(corp['assets']), kit_trace=len(_k.TRACE), cell3_engine=len(eng['frames'])), chorus_assets_re_pointed=moved, entities=len(E), activities=len(A), edges=len(edges), acyclic=not cyc, orphan_derivatives=orphans, problems=problems, roots_reached_from_film=film_roots,
         evidence='structurally verified by this script; hashes measured from files on disk at build time',
         not_covered='per-sprite hashes and source-frame numbers are in the cell ledgers (cells/*/ledger.json, trace.json), not repeated here; rights of the two clips are the archive\'s statement, not a verified clearance; the plate\'s origin and licence are unknown (B54: "ambiguous permissions block publication" is for the director to decide)')
json.dump(dict(card='05 The Variation', kind='provenance graph + derivation ledger (B54, S183, S215)', entities=E, activities=A, edges=edges, losses=losses, validation=V), open(P('ledger.json'), 'w'), indent=1)

credits = [
 dict(title=SRC['F-55c605ed']['title'], author='via movingimagearchive.com', license=RIGHTS, source_url=SRC['F-55c605ed']['page'], start=490.057, end=519.786,
      used_as='picture only (the clip is silent): the climbing man (source frames 206-248), the diver at the mast head and in flight (286-476, mirrored), the mast (330, 392), the attendant (560-704); cut out frame by frame and used in cells 1, 2, 4 and 5; his mattes are also the open outlines'),
 dict(title=SRC['F-652e9a2d']['title'], author='via movingimagearchive.com', license=RIGHTS, source_url=SRC['F-652e9a2d']['page'], start=187.087, end=193.66,
      used_as='picture only: three boys diving from one plank, 39 source frames cut out and recombined in cell 3; 20 flight mattes reused as outline edges in cell 4; the clip\'s sound was measured, found tonal and not used'),
 dict(title='In Other Worlds sign-system plate V057, card 05 "The Variation" (project plate; the film is made for it)', author='unknown: not recorded in the project catalogue',
      license='unknown: no licence or statement of origin is recorded for the plate (field-atlas/catalogue.json V057 gives only an original file name); not shown to be free, and not shown to be other than generated imagery', source_url='field-atlas/media/V057.webp (project file; crop ref/card.png)',
      start=None, end=None, used_as='the end-card type on the last 36 frames (1:02.5-1:04: header, wordmark and sentence are the plate\'s own glyph pixels, enlarged with Lanczos and used as a matte); the same crop is the right half of side-by-side.jpg; the disc and ring geometry and the colours were measured from it. Not handmade.')]
json.dump(credits, open(P('credits.json'), 'w'), indent=1)
print(json.dumps(V, indent=1))
