#!/usr/bin/env python3
"""Card 09 assembly: credits.json, ledger.json (S183 derivation ledger + B54 provenance graph + S215 chain of reference + matte log), from the cells' ledgers and build/film_measures.json."""
import os, json, hashlib
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda p: json.load(open(CARD + '/' + p))
m = J('build/film_measures.json'); run = J('build/film_run.json')
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
credits = []; seen = {}
for c in ['round', 'stuck', 'cross', 'mend']:
    for f in J(f'cells/{c}/ledger.json')['foraged']:
        ua = f.get('used_as'); ua = '; '.join(ua) if isinstance(ua, list) else str(ua)
        title = f['title'] if '(' in f['title'] else f"{f['title']} ({f.get('year')})"
        credits.append(dict(id='F-%s-%s' % (c, f['id'][:8]), cell=c, title=title, author='via movingimagearchive.com', license=f.get('license', LIC), source_url=f.get('source_url'), start=f.get('start'), end=f.get('end'), used_as=ua))
sp = [f for f in J('cells/mend/ledger.json')['foraged'] if f['id'].startswith('8a8be5c4')][0]; bd = [f for f in J('cells/mend/ledger.json')['foraged'] if f['id'].startswith('e3bb83b5')][0]
credits.append(dict(id='F-coda-8a8be5c4', cell='coda', title='Spider Engineers (1956)', author='via movingimagearchive.com', license=LIC, source_url=sp['source_url'], start=sp['start'], end=sp['end'], used_as='picture only, film frames 1272-1319: the spider cut-outs of cell 4 (cells/mend/layers/spider, %d mattes used) walking off the line and out of frame' % m['B3_coda']['distinct_spider_mattes_used']))
credits.append(dict(id='F-coda-e3bb83b5', cell='coda', title='Going Steady? (1951)', author='via movingimagearchive.com', license=LIC, source_url=bd['source_url'], start=bd['start'], end=bd['end'], used_as='sound only, film frames 1272-1439: the same 1.5 s of optical surface noise cells 2-4 use, laid forward and backward at -33 dBFS RMS'))
json.dump(dict(film='Card 09, The Loop', note='Every foraged item on screen or audible. All rights statements are as listed by the archive and were not independently verified. Type: none on screen. Card reference: field-atlas/media/V057.webp (project plate), used for measurement only, not on screen.', credits=credits,
               handmade=['paper and its tooth (seeded noise, code)', 'the line (ink samples stamped by the cells; widths from nib models)', 'rigs, springs, oscillators, cell grid (code)', 'tones, scrapes, ticks, knocks, snap (synthesized from the line score and the simulations)'],
               not_used=['Command Performance (1942) sound track (dropped by cells 2-4: speech-like statistics, never auditioned)', 'Surviving Forced Landings (2008): reference only']), open(CARD + '/credits.json', 'w'), indent=1)
# matte log
mattes = {}
for c in ['cross', 'mend']:
    mj = J(f'cells/{c}/layers/mattes.json'); mattes[c] = dict(file=f'cells/{c}/layers/mattes.json', layers={k: (len(v['frames']) if isinstance(v, dict) and 'frames' in v else (len(v) if isinstance(v, list) else None)) for k, v in mj.items() if k != 'method'})
mattes['round'] = dict(file='cells/round/ledger.json derivation', count=116, method='luminance-seeded mask -> cv2.grabCut (4 it.) -> largest component -> alpha in the edge band from local fg/bg means')
mattes['stuck'] = dict(file='cells/stuck/ledger.json derivation', hammer=len(os.listdir(CARD + '/cells/stuck/layers/hammer')), arm=len(os.listdir(CARD + '/cells/stuck/layers/arm')), method='temporal-median difference seed / polygon seed -> cv2.grabCut -> Gaussian-feathered alpha')
mattes['coda'] = dict(file='cells/mend/layers/spider', count=m['B3_coda']['distinct_spider_mattes_used'], method='re-use of cell 4 spider mattes (GrabCut + feather); composited with a hard alpha threshold ramp 0.25-0.75; no new cut made by the editor')
sha = lambda p: hashlib.sha256(open(CARD + '/' + p, 'rb').read()).hexdigest()[:16]
nodes = [dict(id='card', kind='reference', file='ref/card.png', sha=sha('ref/card.png')), dict(id='geometry', kind='measurement', file='ref/geometry.json', from_=['card'])]
for cr in credits: nodes.append(dict(id=cr['id'], kind='foraged', title=cr['title'], url=cr['source_url']))
for c in ['round', 'stuck', 'cross', 'mend']:
    nodes.append(dict(id='mattes-' + c, kind='mattes (cv2.grabCut + alpha; no SAM)', from_=[cr['id'] for cr in credits if cr['cell'] == c and 'sound' not in cr['used_as'][:12]]))
    nodes.append(dict(id='frames-' + c, kind='cell frames', file=run['inputs'][c]['frames_dir'], n=run['inputs'][c]['frames'], from_=['mattes-' + c, 'ink'], clip_sha=run['inputs'][c]['clip_sha']))
    nodes.append(dict(id='stem-' + c, kind='cell sound stem', file=run['inputs'][c]['stem'], sha=run['inputs'][c]['stem_sha'], from_=[cr['id'] for cr in credits if cr['cell'] == c] + ['ink']))
nodes += [dict(id='ink', kind='line score', files=['state/line.json', 'cells/stuck/line_stuck.json', 'cells/cross/line_cross.json', 'cells/mend/line_mend.json'], merged='build/line_film.json', samples=m['line_index']['samples']),
          dict(id='final-mask', kind='ink mask after the mend', file=run['inputs']['final_mask']['file'], sha=run['inputs']['final_mask']['sha'], from_=['ink', 'frames-mend']),
          dict(id='coda', kind='editor frames 1272-1439', from_=['final-mask', 'F-coda-8a8be5c4', 'geometry']), dict(id='coda-sound', kind='editor sound', from_=['F-coda-e3bb83b5', 'ink']),
          dict(id='film', kind='film.mp4', sha=sha('film.mp4'), from_=['frames-round', 'frames-stuck', 'frames-cross', 'frames-mend', 'coda', 'stem-round', 'stem-stuck', 'stem-cross', 'stem-mend', 'coda-sound'])]
chain = [dict(step=1, what='plate V057 -> crop ref/card.png -> ref/geometry.json', by='director', evidence='measured'),
         dict(step=2, what='geometry -> state/x.json ring size and oscillator fit (cells 1, 3)', evidence='structurally verified in the cells proofs'),
         dict(step=3, what='ink samples laid by nibs in contact -> sheet masks -> cell frames', evidence='measured: every sample has nib id and frame (%d without)' % m['line_index']['samples_without_nib_or_frame']),
         dict(step=4, what='cell 4 final mask -> coda frames; bounding box mapped uniformly onto the card mark box', evidence='structurally verified (build/film.py card_view)'),
         dict(step=5, what='last decoded frame of film.mp4 measured against geometry', evidence='measured', numbers=m['B5_final_frame']),
         dict(step=6, what='side-by-side.jpg', evidence='perceptually judged by the editor only; no independent judge', broken_links=['cell 2 renders an earlier ring than cells 1, 3, 4 (stale)', 'needle run-out root is 46 sheet px from the present ring'])]
json.dump(dict(scions=dict(B29='cv2.grabCut in every cell (see matte_log)', B30='not run: no SAM model is installed', B31='alpha mattes: edge-band estimate (cell 1), feather (cells 2, 4), local band matte (cell 3)', B54='provenance_graph', S183='derivations (cell ledgers) + assembly', S215='chain_of_reference'),
               matte_log=mattes, provenance_graph=dict(nodes=nodes), chain_of_reference=chain,
               assembly_derivation=['cell PNG frames (sources/<cell>/frames-*) hard-linked in film order, unaltered', 'coda frames from sources/mend/final_mask.png + spider mattes (build/film.py coda)', 'cell stems concatenated sample-exact; coda sound from the 1951 bed + cells/round/build/score.py render_tone on line samples', 'two-pass libx264 860k + AAC 112k'],
               cell_ledgers=[f'cells/{c}/ledger.json' for c in ['round', 'stuck', 'cross', 'mend']]), open(CARD + '/ledger.json', 'w'), indent=1)
print(len(credits), 'credits')
