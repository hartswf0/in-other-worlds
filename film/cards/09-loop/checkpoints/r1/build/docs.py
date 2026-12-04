#!/usr/bin/env python3
"""Card 09 assembly: credits.json, ledger.json (S183 derivation ledger + B54 provenance graph + S215 chain of reference + matte log), from the cells' ledgers and build/film_measures.json."""
import os, json, hashlib
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda p: json.load(open(CARD + '/' + p))
m = J('build/film_measures.json'); run = J('build/film_run.json')
PD = 'Rights unknown at the archive cache: it holds no per-item rights statement and movingimagearchive.com could not be reached from this session. The r0 rights review found %s on archive.org carrying a public-domain dedication: an uploader assertion, not a legal determination.'
LICS = {'c3c494ef': PD % 'a Prelinger Archives copy', 'acefc60e': PD % 'a Prelinger Archives copy', '11bb2e14': PD % 'a Prelinger Archives copy', 'b3ef2f32': PD % 'a Prelinger Archives copy', '71e98a2b': PD % 'a Prelinger Archives copy',
        'e3bb83b5': PD % 'a Prelinger Archives copy', 'b9bbcf68': PD % 'Prelinger Archives and A/V Geeks copies', '8a8be5c4': PD % 'Prelinger Archives and A/V Geeks copies',
        'f1c85218': 'Rights unknown: no per-item rights statement in the archive cache, no archive.org record found by the r0 rights review, Wikimedia Commons and openbeelden.nl not reachable; the holding institution and any attribution it requires are not identified. Not verified as public domain.'}
LIC = None
credits = []; seen = {}
for c in ['round', 'stuck', 'cross', 'mend']:
    for f in J(f'cells/{c}/ledger.json')['foraged']:
        ua = f.get('used_as'); ua = '; '.join(ua) if isinstance(ua, list) else str(ua)
        title = f['title'] if '(' in f['title'] else f"{f['title']} ({f.get('year')})"
        credits.append(dict(id='F-%s-%s' % (c, f['id'][:8]), cell=c, title=title, author='via movingimagearchive.com', license=LICS[f['id'][:8]], source_url=f.get('source_url'), start=f.get('start'), end=f.get('end'), used_as=ua))
sp = [f for f in J('cells/mend/ledger.json')['foraged'] if f['id'].startswith('8a8be5c4')][0]; bd = [f for f in J('cells/mend/ledger.json')['foraged'] if f['id'].startswith('e3bb83b5')][0]
credits.append(dict(id='F-coda-8a8be5c4', cell='coda', title='Spider Engineers (1956)', author='via movingimagearchive.com', license=LICS['8a8be5c4'], source_url=sp['source_url'], start=sp['start'], end=sp['end'], used_as='picture only, film frames 1272-1319: the spider cut-outs of cell 4 (cells/mend/layers/spider, %d mattes used) walking off the line and out of frame' % m['B3_coda']['distinct_spider_mattes_used']))
credits.append(dict(id='F-coda-e3bb83b5', cell='coda', title='Going Steady? (1951)', author='via movingimagearchive.com', license=LICS['e3bb83b5'], source_url=bd['source_url'], start=bd['start'], end=bd['end'], used_as='sound only, film frames 1272-1439: the same 1.5 s of the clip sound cells 2-4 use (measures as noise-like; not listened to), laid forward and backward at -33 dBFS RMS'))
PLATE = dict(id='P-V057', cell='page only (not in film.mp4)', title='In Other Worlds sign-system plate V057, card 09 "The Loop" (project plate; the film is made for it)', author='unknown: not recorded in the project catalogue',
             license='unknown: no licence or statement of origin is recorded for the plate (field-atlas/catalogue.json gives only an image file name); not shown to be free, and not shown to be other than generated imagery',
             source_url='field-atlas/media/V057.webp (project file; crop ref/card.png)', start=None, end=None,
             used_as='reference for measurement (ref/geometry.json) and the left half of side-by-side.jpg, a review file that is NOT shown on index.html. No pixel of the plate is in film.mp4 or poster.jpg. Not handmade, not foraged from a credited archive.')
NOT_ENACTED = ['no listening and no viewing at speed by anyone in the build: sound statements are measurements, picture statements are from frames',
               'B30 SAM 2: no model installed; every cut-out is cv2.grabCut + alpha matte',
               'S274 Swarm System Instruction Foundry: the editor wrote and compiled no system instructions; named only',
               'silent textless cause runs past an outside reader before this assembly: not run (the editor has no way to field a reader); the r0 blind readers reports were used to restage, and the restaged causes have been read from frames by the editor only',
               'cell 4 (mend) not re-rendered for r1; its ink inputs are unchanged by content, its own upstream hash check will stop',
               'cell proofs (proof.md, sheets) of cells 2 and 3 not rewritten for the editor restaging; their simulation numbers stand, their picture descriptions are of the earlier cut',
               'plain X at the crossing: not achieved (the ring is round at the junction, so the two passes meet it in a knot); the hanging mended span and the weight of the thin pass were not changed',
               'per-item rights statements: none read; movingimagearchive.com, Wikimedia Commons and openbeelden.nl were not reachable']
json.dump(dict(film='Card 09, The Loop', checkpoint='r1', note='Every foraged item on screen or audible in film.mp4 r1, then the plate. No per-item rights statement exists in the archive cache: rights of every movingimagearchive.com item are unknown here; what the r0 rights review found on archive.org is quoted per item and is an uploader assertion. Type on screen: none.', credits=credits + [PLATE],
               handmade=['paper and its tooth (seeded noise, code)', 'the line (ink samples stamped by the cells; widths from nib models)', 'rigs, springs, oscillators, cell grid (code)', 'tones, scrapes, ticks, knocks, snap (synthesized from the line score and the simulations)'],
               not_used=['Command Performance (1942) sound track (speech-like statistics, never auditioned)', 'Caught Mapping (1940), Spider Engineers (1956), Back of the Mike (1938), Winter in Den Haag (1922) sound tracks: none is opened by any build script',
                         'Winter in Den Haag (1922) second boot and hem cut-outs: cut, no longer on screen', 'Surviving Forced Landings (2008): reference only'],
               generated_imagery='none in film.mp4 (verified for this build only; how the plate was made is not recorded)', text_to_speech='none', not_enacted=NOT_ENACTED), open(CARD + '/credits.json', 'w'), indent=1)
# matte log
mattes = {}
for c in ['cross', 'mend']:
    mj = J(f'cells/{c}/layers/mattes.json'); mattes[c] = dict(file=f'cells/{c}/layers/mattes.json', layers={k: (len(v['frames']) if isinstance(v, dict) and 'frames' in v else (len(v) if isinstance(v, list) else None)) for k, v in mj.items() if k != 'method'})
mattes['round'] = dict(file='cells/round/ledger.json derivation', count=116, method='luminance-seeded mask -> cv2.grabCut (4 it.) -> largest component -> alpha in the edge band from local fg/bg means')
mattes['stuck'] = dict(file='cells/stuck/ledger.json derivation', hammer=len(os.listdir(CARD + '/cells/stuck/layers/hammer')), arm=len(os.listdir(CARD + '/cells/stuck/layers/arm')), method='temporal-median difference seed / polygon seed -> cv2.grabCut -> Gaussian-feathered alpha')
mattes['coda'] = dict(file='cells/mend/layers/spider', count=m['B3_coda']['distinct_spider_mattes_used'], method='re-use of cell 4 spider mattes (GrabCut + feather); composited with a hard alpha threshold ramp 0.25-0.75; no new cut made by the editor')
sha = lambda p: hashlib.sha256(open(CARD + '/' + p, 'rb').read()).hexdigest()[:16]
SOUND_ONLY = {'acefc60e', 'e3bb83b5'}; STEM_SRC = dict(round={'acefc60e'}, stuck={'11bb2e14', 'e3bb83b5'}, cross={'e3bb83b5'}, mend={'e3bb83b5'})   # the only clips whose sound any build script opens for a stem
nodes = [dict(id='card', kind='reference (plate crop; origin unrecorded, see credits P-V057)', file='ref/card.png', sha=sha('ref/card.png')), dict(id='geometry', kind='measurement', file='ref/geometry.json', from_=['card'])]
for cr in credits: nodes.append(dict(id=cr['id'], kind='foraged', title=cr['title'], url=cr['source_url']))
for c in ['round', 'stuck', 'cross', 'mend']:
    nodes.append(dict(id='mattes-' + c, kind='mattes (cv2.grabCut + alpha; no SAM)', from_=[cr['id'] for cr in credits if cr['cell'] == c and cr['id'][-8:] not in SOUND_ONLY]))
    nodes.append(dict(id='frames-' + c, kind='cell frames', file=run['inputs'][c]['frames_dir'], n=run['inputs'][c]['frames'], from_=['mattes-' + c, 'ink'], clip_sha=run['inputs'][c]['clip_sha']))
    nodes.append(dict(id='stem-' + c, kind='cell sound stem', file=run['inputs'][c]['stem'], sha=run['inputs'][c]['stem_sha'], from_=[cr['id'] for cr in credits if cr['cell'] == c and cr['id'][-8:] in STEM_SRC[c]] + ['ink']))
nodes += [dict(id='ink', kind='line score', files=['state/line.json', 'cells/stuck/line_stuck.json', 'cells/cross/line_cross.json', 'cells/mend/line_mend.json'], merged='build/line_film.json', samples=m['line_index']['samples']),
          dict(id='final-mask', kind='ink mask after the mend', file=run['inputs']['final_mask']['file'], sha=run['inputs']['final_mask']['sha'], from_=['ink', 'frames-mend']),
          dict(id='coda', kind='editor frames 1272-1439', from_=['final-mask', 'F-coda-8a8be5c4', 'geometry']), dict(id='coda-sound', kind='editor sound', from_=['F-coda-e3bb83b5', 'ink']),
          dict(id='film', kind='film.mp4', sha=sha('film.mp4'), from_=['frames-round', 'frames-stuck', 'frames-cross', 'frames-mend', 'coda', 'stem-round', 'stem-stuck', 'stem-cross', 'stem-mend', 'coda-sound'])]
chain = [dict(step=1, what='plate V057 -> crop ref/card.png -> ref/geometry.json', by='director', evidence='measured'),
         dict(step=2, what='geometry -> state/x.json ring size and oscillator fit (cells 1, 3)', evidence='structurally verified in the cells proofs'),
         dict(step=3, what='ink samples laid by nibs in contact -> sheet masks -> cell frames', evidence='measured: every sample has nib id and frame (%d without)' % m['line_index']['samples_without_nib_or_frame']),
         dict(step=4, what='cell 4 final mask -> coda frames; bounding box mapped uniformly onto the card mark box', evidence='structurally verified (build/film.py card_view)'),
         dict(step=5, what='last decoded frame of film.mp4 measured against geometry', evidence='measured', numbers=m['B5_final_frame']),
         dict(step=6, what='side-by-side.jpg', evidence='perceptually judged by the editor only; no independent judge', broken_links=['needle run-out root is 46 sheet px from the present ring line: the needle is knocked that far in one frame, and the paper between is inked only later by the crossing pass', 'cell 4 was not re-rendered after the editor restaged cells 2 and 3 (ink inputs identical by content)'])]
json.dump(dict(scions=dict(B29='cv2.grabCut in every cell (see matte_log)', B30='not run: no SAM model is installed', B31='alpha mattes: edge-band estimate (cell 1), feather (cells 2, 4), local band matte (cell 3)', B54='provenance_graph', S183='derivations (cell ledgers) + assembly', S215='chain_of_reference'),
               not_enacted=NOT_ENACTED, matte_log=mattes, provenance_graph=dict(nodes=nodes), chain_of_reference=chain,
               assembly_derivation=['r1: cell 2 re-rendered by the editor on the present ring and restaged (one locked framing for both blows); cell 3 picture restaged (sheet-fixed junction framing for both returns; same boot mirrored as the second foot); cells 1 and 4 as they stood', 'cell PNG frames (sources/<cell>/frames-*) hard-linked in film order, unaltered', 'coda frames from sources/mend/final_mask.png + spider mattes (build/film.py coda)', 'cell stems concatenated sample-exact; coda sound from the 1951 bed + cells/round/build/score.py render_tone on line samples', 'two-pass libx264 770k + AAC 112k'],
               cell_ledgers=[f'cells/{c}/ledger.json' for c in ['round', 'stuck', 'cross', 'mend']]), open(CARD + '/ledger.json', 'w'), indent=1)
print(len(credits), 'credits')
