"""Backbone records for card 08 (S183 Derivation Ledger, B54 Provenance Graph, S215 Chain of Reference, S274, S198).
Rerun after build/film.py and build/bar.py: python3 -B build/backbone.py -> ledger.json, credits.json, chain.json, briefs.json, s198.json"""
import os, sys, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
import film as F
J = lambda p: json.load(open(os.path.join(CARD, p))); W = lambda p, d: json.dump(d, open(os.path.join(CARD, p), 'w'), indent=1)
sha = lambda p: hashlib.sha256(open(os.path.join(CARD, p), 'rb').read()).hexdigest()[:16]
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
bed = dict(id='acefc60e-aea6-533e-ab80-73a1daef5766', title='The Unique Contribution (Part II)', year=1959, author='via movingimagearchive.com', license=LIC,
           source_url='https://www.movingimagearchive.com/sources/unique-contribution-the-part-ii-625b9677?clip=acefc60e-aea6-533e-ab80-73a1daef5766', start=120.787, end=134.087,
           used_as='sound only: the steady noise of its track (no speech or music events in the spectrogram, perceptually judged) as the bed under film 0-13.3 s', derivation=['ffmpeg decode to 48 kHz mono', 'clip seconds 0-13.3', 'one gain (+11.6 dB), then the master gain 0.85', 'no filter', '50 ms in, 0.3 s out'], added_by='editor')
cells = {c: J('cells/%s/ledger.json' % c) for c in ('room', 'reach', 'drift', 'approach')}
ledger = dict(card='08 The Elsewhere', revision='r0', evidence='structurally verified: merged by build/backbone.py from the four cell ledgers, which are kept whole below; editor additions listed first',
    segmentation='B29 cv2.grabCut was run by the cells. B30 SAM 2 was NOT run: no SAM model is installed. B31: the cells use feathered edges, not a closed-form matting solve. The editor cut nothing new: the film is assembled from the cells\' rendered frames.',
    editor=dict(foraged=[bed], handmade=[dict(what='ending frames 1248-1343', how='build/film.py end_frame(): stage.card_type(stage.wall(CARD, 1.5, dot_world())); the type is the plate crop\'s own ink (stage.card_type)'),
        dict(what='220 Hz tone carried over the cut at 40.0 s (1.2 s)', how='build/film.py sound(): numpy sine, level and phase from cells/drift/handoff.json'),
        dict(what='220 Hz tone 52.0-56.0 s, ending with the last frame', how='build/film.py sound(): numpy sine, level and phase fitted to the approach sine\'s last 80 ms, held 2 s, raised-cosine to zero over 2 s'),
        dict(what='4 ms ramps at each cell\'s sound edges; master gain 0.85', how='build/film.py sound()'),
        dict(what='control segments', how='build/film.py control_shelf(), control_gravity(); not part of the film')],
        derivation=['cells\' raw frames (sources/<cell>/, PNG) piped unchanged to libx264 crf 16 yuv420p', 'cells\' wavs summed with the editor\'s bed and tones, AAC 128k']),
    cells=cells, files={p: sha(p) for p in ('film.mp4', 'poster.jpg', 'build/film.py', 'build/bar.py', 'stage.py', 'plan.json')})
W('ledger.json', ledger)
# credits: every foraged item on screen or audible, one line per use
cr = []
for c, L in cells.items():
    for f in L['foraged']:
        cr.append(dict(title='%s (%s)' % (f['title'], f.get('year') or 'year not listed'), author=f.get('author', 'via movingimagearchive.com'), license=f.get('license', LIC), source_url=f.get('source_url'),
                       start=f.get('start'), end=f.get('end'), used_as=f.get('used_as'), cell=c))
cr.append(dict(title='The Unique Contribution (Part II) (1959)', author=bed['author'], license=LIC, source_url=bed['source_url'], start=bed['start'], end=bed['end'], used_as=bed['used_as'], cell='editor'))
W('credits.json', dict(card='08 The Elsewhere', note='Every foraged item on screen or audible. Licence strings are the archive cache\'s listing; none was independently verified. Clip 46cd8d58 (plan reserve) and the sound of 46874a7c are not used.', credits=cr))
# chain of reference: each film segment -> element -> source frame or code
def fo(c, k): return [x for x in cells[c]['foraged'] if x.get('id', '').startswith(k)]
chain = [
 dict(film_frames=[0, 311], element='boy (cut-out)', kind='FORAGED', ref='Let Yourself Go (1940) clip 46874a7c frames 164-244', via=['cells/room/build/cut.py (hand keyframes + cv2.grabCut band)', 'cells/room/layers/boy', 'cells/room/build/render.py', 'sources/room/render/NNNN.png', 'build/film.py'], per_frame='cells/room/stations.json timeline[f].src'),
 dict(film_frames=[0, 311], element='bookshelf', kind='FORAGED', ref='same clip, frame 262, tiled twice', via=['cells/room/layers/shelf.png', 'render.py']),
 dict(film_frames=[0, 311], element='wall, cover, seam, rail, slot ticks', kind='HANDMADE', ref='stage.py wall(); cells/room/build/render.py draw_frame(); motion cells/room/build/engine.py'),
 dict(film_frames=[312, 412], element='toddler (cut-out)', kind='FORAGED', ref='Ivan Besse amateur film (1938) clip cd47717f frames 24-149', via=['cells/reach/build/cut.py, cut2.py', 'cells/reach/layers/toddler', 'render.py'], per_frame='cells/reach/s208_probe.json per_frame.toddler[].src'),
 dict(film_frames=[413, 444], element='print of hand in pan', kind='FORAGED', ref='Victory Gardens clip 4f70731f frames 172-211, crop x170-320 y60-210', via=['cells/reach/build/render.py']),
 dict(film_frames=[445, 599], element='hand with seed; pan (cut-outs)', kind='FORAGED', ref='Victory Gardens clip 4f70731f frames 16-57 (hand), 13-42 (pan)', via=['cells/reach/layers/hand, pan', 'render.py tilted plane, cut at the rim'], per_frame='cells/reach/b44_scene.json'),
 dict(film_frames=[312, 647], element='wall and bare opening', kind='HANDMADE', ref='stage.py wall()'),
 dict(film_frames=[648, 695], element='print of a boy\'s eyes', kind='FORAGED', ref='A Place to Live (1948) clip 3f308fbb source frames 50-109', per_frame='cells/drift/framelog.json[f].src'),
 dict(film_frames=[798, 822], element='girl (cut-out)', kind='FORAGED', ref='Duck and Cover (1951) clip 6389c954 frames 113-137', via=['cells/drift/build/cut.py', 'layers/girl_mattes.npz'], per_frame='cells/drift/framelog.json'),
 dict(film_frames=[924, 959], element='man and girl (cut-out)', kind='FORAGED', ref='Duck and Cover (1951) clip 6389c954 frames 200-235', via=['cells/drift/build/cut.py', 'layers/man_mattes.npz'], per_frame='cells/drift/framelog.json'),
 dict(film_frames=[696, 923], element='wall, opening, ochre dot', kind='HANDMADE', ref='stage.py wall(); cells/drift/build/path.py (oscillators and carrier)', per_frame='cells/drift/framelog.json[f].world'),
 dict(film_frames=[960, 1247], element='row and woman (cut-outs)', kind='FORAGED', ref='Winter in Den Haag (1922) clip 3d19d212 frames 49-72', via=['cells/approach/build/cut.py', 'layers/row, woman', 'scene.py']),
 dict(film_frames=[960, 1247], element='boy, back view (cut-out)', kind='FORAGED', ref='Let Yourself Go (1940) clip 46874a7c frames 96-119', via=['cells/approach/layers/boy']),
 dict(film_frames=[960, 1247], element='wall, dot, parked cover, rail stub, three paper sheets, camera', kind='HANDMADE', ref='stage.py; cells/approach/build/scene.py, camera.py', per_frame='cells/approach/camera.json poses'),
 dict(film_frames=[1248, 1343], element='wall, opening, dot', kind='HANDMADE', ref='stage.py wall(CARD)'),
 dict(film_frames=[1248, 1343], element='type: 08 THE ELSEWHERE / in other worlds / A place for the possible.', kind='FORAGED from the plate', ref='ref/card.png (crop of field-atlas/media/V057.webp x730-1091 y366-727) through stage.card_type'),
 dict(film_s=[0, 13.3], element='sound bed', kind='FORAGED', ref='The Unique Contribution (Part II) (1959) clip acefc60e clip s 0-13.3, unfiltered'),
 dict(film_s=[0, 13], element='room tone, rumble, scrape, knock, clicks, soft stop', kind='HANDMADE', ref='cells/room/build/render.py sound(), driven by engine.py'),
 dict(film_s=[13, 27], element='sound bed', kind='FORAGED, filtered', ref='Under Western Stars clip 233bd201 clip s 1.5-15.5, cut above 350 Hz'),
 dict(film_s=[13, 27], element='palm slaps, seed ticks', kind='HANDMADE', ref='cells/reach/build/sound.py'),
 dict(film_s=[27, 40], element='sound bed', kind='FORAGED, filtered', ref='Under Western Stars clip 233bd201 clip s 40-53, cut above 350 Hz'),
 dict(film_s=[29.5, 41.2], element='220 and 330 Hz tones', kind='HANDMADE', ref='cells/drift/build/sound.py; tail build/film.py'),
 dict(film_s=[40, 49.25], element='sound bed', kind='FORAGED, filtered', ref='Under Western Stars clip 233bd201 clip s 16.5-28.5, cut above 350 Hz, stepping down'),
 dict(film_s=[40, 56], element='rising sine 110-220 Hz, paper rustles, held 220 Hz', kind='HANDMADE', ref='cells/approach/build/sound.py; build/film.py'),
]
W('chain.json', dict(card='08', evidence='structurally verified from the build scripts and per-frame logs; the editor did not re-derive each cut-out pixel (cells/reach/s039_verify.json reports 0 altered pixels for its cut-outs)',
                     law='B54/S215: each link names the file or code that carries the reference one step; raw frames live in sources/ (git-ignored) and are remade by the cells\' build scripts', chain=chain))
P = J('plan.json')
W('briefs.json', dict(note='S274: the cell briefs exactly as the director issued them in plan.json (frozen); kept unedited. Repairs and departures are in amendments.md and each cell\'s proof.md.', cells=P['cells'], editor_task=P['editor_task'], not_enacted=P['not_enacted']))
key = J('controls/key.json')['key']
W('s198.json', dict(scion='S198 Discriminating Experiment Engine', status='controls built; the blind comparison itself was NOT run (the editor has no way to start fresh readers)', evidence='structurally verified (files exist, frames looked at as stills); reading outcome unknown',
  experiments=[
   dict(id='E1 shelf', claim='the cover opens because the shelf was moved', pair=['controls/pair_room_X.mp4', 'controls/pair_room_Y.mp4'], manipulation='shot 3 (the four shelf pushes) left out and shots 4-5 re-rendered from cells/room engine.simulate(leave_shelf); everything else identical',
        question='In each clip, does the round cover open? If the two differ, what is different beforehand?', prediction_if_cause_reads='readers say it opens only in the clip where the boy moves the shelf', prediction_if_not='readers describe both as a boy pushing at a wall, or cannot say why one opens',
        measured=dict(film_end_shutter=1.5, control_max_shutter=0.0263), reading_result='unknown'),
   dict(id='E2 gravity', claim='the dot does not behave as things in the room do', pair=['controls/pair_drift_X.mp4', 'controls/pair_drift_Y.mp4'], manipulation='same first frame and place for the dot; then free fall at 980 cm/s2 (1 world px = 1 cm), restitution 0.3, at rest at the bottom of the opening; faces unchanged',
        question='What does the yellow dot do in each clip? In which do the people\'s looks fit what it does?', prediction_if_cause_reads='readers say one dot drops and lies still and the other floats and climbs, and that the upward looks and the pointing fit only the second', prediction_if_not='readers do not distinguish the clips or call both a dot moving in a circle',
        measured='controls/gravity_track.json', reading_result='unknown')],
  key_file='controls/key.json (not to be shown to readers)', key_summary={k: v['what'] for k, v in key.items()},
  limits='the controls are the two changed segments (13 s each), silent, 480 px, not the whole film; the approach and ending were not re-rendered with a fallen dot'))
print('ok', len(cr), 'credits', len(chain), 'links')
