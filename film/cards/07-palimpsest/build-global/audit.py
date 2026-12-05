#!/usr/bin/env python3
"""Card 07 editor audit (r0). Writes ledger.json (S183 merge), state/strata.json (merged register + consistency
verdicts), state/audit.json (B54 layer parents, matte methods, format, shots, colours, sound), credits.json,
and readers/ strips (film and control). Run after build/film.py and build/film.py --control."""
import os, re, json, hashlib, subprocess, glob
import numpy as np, cv2
CARD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(CARD, *p)
CELLS = ['lift', 'put-back', 'cover', 'see-through', 'press']
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
edl = json.load(open(J('state', 'edl.json'))); FT = edl['frames_table']; N = len(FT)

# ---------- S183: merged ledger ----------
L = {c: json.load(open(J('cells', c, 'ledger.json'))) for c in CELLS}
entities = {}; activities = []
for c in CELLS:
    for f in L[c].get('foraged', []):
        k = f['id']; e = entities.setdefault(k, dict(id=k, kind=f.get('kind', 'foraged'), title=f.get('title'), year=f.get('year'), author=f.get('author'),
            license=f.get('license'), source_url=f.get('source_url'), start=f.get('start'), end=f.get('end'), sha256=f.get('sha256'), used_by=[]))
        e['used_by'].append(dict(cell=c, used_as=f.get('used_as'), what_it_shows=f.get('what_it_shows')))
    for i, h in enumerate(L[c].get('handmade', [])):
        activities.append(dict(id='%s/handmade/%d' % (c, i), cell=c, kind='handmade', what=h.get('what'), how=h.get('how')))
    der = L[c].get('derivation') or L[c].get('derivation_steps') or []
    for i, d in enumerate(der):
        activities.append(dict(id='%s/derivation/%d' % (c, i), cell=c, kind='derivation', step=d))
    activities.append(dict(id='%s/ledger' % c, cell=c, kind='cell-ledger', path='cells/%s/ledger.json' % c, sha256=sha(J('cells', c, 'ledger.json'))))
snd = json.load(open(J('state', 'sound.json')))
editor = [
 dict(id='E1', op='select', what='the five cells\' lossless build frames, in order, whole', parents=['%s/ledger' % c for c in CELLS],
      outputs=['state/edl.json'], params=dict(rows=edl['cells']), note='each film frame is a pixel copy of one cell build frame; sha256 of pixels per frame in state/edl.json'),
 dict(id='E2', op='lay sound', what='one bed + ten placed transients + one fade-out', parents=['acefc60e', '156dc09e', '3e715a85'], outputs=['state/sound.json', 'sources/edit/film.wav (not committed)'],
      params=dict(bed=snd['bed'], transients=snd['transients'])),
 dict(id='E3', op='encode', what='libx264 crf 19 slow yuv420p + AAC 112k mono', parents=['E1', 'E2'], outputs=['film.mp4'], sha256=sha(J('film.mp4'))),
 dict(id='E4', op='poster', what='last film frame as JPEG', parents=['E1'], outputs=['poster.jpg']),
 dict(id='E5', op='control cut', what='every warm-black line pixel removed (masked, widened 4 px, cv2.inpaint) from film frames 264-1391; silent', parents=['E1'],
      outputs=['sources/edit/control.mp4 (not committed)', 'readers/control-*.jpg'], note='handmade alteration for the S273/S198 control only; never in film.mp4'),
]
# editor's own foraged sound entities
idx = {e['id'][:8]: e for e in json.load(open('/home/user/bolas/tools/allways-forage/index.json'))}
for k, used in [('acefc60e', 'sound only: optical-track hiss and hum, the bed under the whole film (clip 0-18.9 s, laid 3.2 times with 0.5 s crossfades)'),
                ('156dc09e', 'sound only: two onsets (clip 0.355-0.755 s and 1.115-1.515 s) placed on the five cup acts in cells 1-2'),
                ('3e715a85', 'sound only: five onsets (0.32 s each, from clip 4.17-10.95 s) placed on the lid acts and the two holds in cell 5')]:
    x = idx[k]; e = entities.setdefault(x['id'], dict(id=x['id'], kind='foraged', title=x['title'], year=x.get('year'), author='via movingimagearchive.com',
        license='Rights as listed by movingimagearchive.com (largely public domain); not independently verified', source_url=x['page'], start=x.get('start'), end=x.get('end'), sha256=None, used_by=[]))
    e['used_by'].append(dict(cell='editor', used_as=used))
json.dump(dict(schema='ledger/merged-1', card='07 The Palimpsest', checkpoint='r0', entities=list(entities.values()), activities=activities, editor_steps=editor,
    dropped_at_assembly=['every cell\'s own sound track (cells/*/clip.mp4 audio): replaced by the one track of E2',
                         'Command Performance (1942) audio: measured as narration; not audible anywhere in film.mp4',
                         'Hotel and Restaurant Workers transients (cell see-through): they sat on cuts, not on acts; not audible in film.mp4'],
    evidence='structurally verified (hashes, parents); the cells\' own derivations are taken from their ledgers and not replayed here'), open(J('ledger.json'), 'w'), indent=1)

# ---------- B54: every on-screen layer has a parent in a ledger ----------
b54 = {}
for c in CELLS:
    txt = open(J('cells', c, 'ledger.json')).read()
    for extra in glob.glob(J('cells', c, 'layers', '*.json')) + glob.glob(J('cells', c, 'build', '*.json')): txt += open(extra).read()[:4000000]
    files = sorted(os.listdir(J('cells', c, 'layers'))); named = []; pattern = []; orphan = []
    for f in files:
        stem = re.sub(r'\d+', '', os.path.splitext(f)[0]).strip('_')
        if f in txt: named.append(f)
        elif 'layers/' in txt and (stem.split('_')[0] in txt): pattern.append(f)
        else: orphan.append(f)
    b54[c] = dict(layer_files=len(files), named_in_ledger_or_build_records=len(named), covered_by_a_family_pattern=len(pattern), not_named_anywhere=len(orphan), orphans=orphan[:6] + (['... %d more' % (len(orphan) - 6)] if len(orphan) > 6 else []))
frames_parent = sum(1 for r in FT if os.path.exists(J(r['src'])))

# ---------- mattes: method per cell (B29 / B31; B30 not installed) ----------
mattes = [
 dict(cell='lift', what='woman and cup, 87 + 60 cut-outs', method='B29 cv2.grabCut per frame, mask-initialised (brightness, bare-wheel plate difference, vignette model for hair); hair clipped to a hand-placed ellipse', matting='hard-edged matte with antialiased edge; no B31 trimap'),
 dict(cell='lift', what='ring 1, wheel contour', method='threshold matte of the resting foot (17 x 6 source px), lower edge measured, ellipse least-squares fit, upper arc inferred; wheel = GrabCut on the bare-wheel median', matting='n/a (lines)'),
 dict(cell='put-back', what='cup, hand, arm; older mark', method='difference matting against a bare-wheel plate in cv2/numpy; no GrabCut', matting='B31: fractional alpha, premultiplied compositing; tested on three delivered H.264 frames'),
 dict(cell='cover', what='pool outline, 152 frames; beaker, fingertips, stream', method='threshold + contour of the dark pool per frame; cut-outs by threshold mattes (see cells/cover/build/cutouts.json)', matting='opaque printing; no B31'),
 dict(cell='see-through', what='operator, desk; case and X-ray', method='cv2 flood fill plus propagated B29 GrabCut for the operator; one hand-made matte shared by case and X-ray', matting='hard matte'),
 dict(cell='press', what='man with lid; lid close; lid in plan; 26 stills', method='hand-traced 14-point polygon on 9 key frames, interpolated (GrabCut tried twice and rejected); brightness mattes for the lid; circles for the prints', matting='hard matte'),
 dict(cell='all', what='B30 SAM 2', method='NOT INSTALLED, NOT USED, NOT CLAIMED', matting=''),
]

# ---------- strata: merge and consistency ----------
s_lift = json.load(open(J('cells', 'lift', 'state', 'strata.json'))); s_st = json.load(open(J('cells', 'see-through', 'state', 'strata.json')))
s_pr = json.load(open(J('cells', 'press', 'state', 'strata_additions.json'))); g_pb = json.load(open(J('cells', 'put-back', 'state', 'geometry.json')))
hj = lambda o: hashlib.sha256(json.dumps(o, sort_keys=True).encode()).hexdigest()
lift_ctx = {c['id']: c for c in s_lift['contexts']}; st_ctx = {c['id']: c for c in s_st['contexts']}
same = {k: hj(lift_ctx[k]) == hj(st_ctx.get(k)) for k in lift_ctx}
ell = lift_ctx['C3_ring1']['ellipse_src']; pb_c = g_pb['ring1_centre']; pb_w = g_pb['ring1_width_px']
mp = np.array(g_pb['mark_polygon_source_px']); sc = s_lift['sheet']['source_to_sheet']
tosheet = lambda p: [round(sc['sheet_origin'][0] + (p[0] - sc['source_origin'][0]) * sc['scale'], 1), round(sc['sheet_origin'][1] + (p[1] - sc['source_origin'][1]) * sc['scale'], 1)]
contexts = list(s_st['contexts']) + [
 dict(id='C3b_ring1_as_drawn_by_put_back', type='interface/line', what='ring 1 as cell put-back draws it in film frames 264-575: its own measured contour of the cup-1 foot (front arc measured, back arc by point reflection), NOT lift\'s fitted ellipse',
      centre_src=pb_c, width_src_px=pb_w, first_screen_frame=264, last_screen_frame=575, registered_by='editor from cells/put-back/state/geometry.json; the cell did not append it', evidence='measured (by cell put-back)'),
 dict(id='C3c_older_mark', type='interface/line + photographic cut-out', what='pale oval mark already on the wheel head in the 1926 print (31 x 14 source px): its matte contour as a black line, its own greys inside',
      centre_src=[round(float(mp[:, 0].mean()), 2), round(float(mp[:, 1].mean()), 2)], centre_sheet=tosheet([float(mp[:, 0].mean()), float(mp[:, 1].mean())]), first_screen_frame=422, last_screen_frame=575,
      registered_by='editor from cells/put-back/state/geometry.json and amendments.md Amendment 2; the cell did not append it', evidence='measured (by cell put-back)'),
] + s_pr['contexts']
verdicts = [
 dict(check='see-through carries lift\'s contexts C0-C3 unchanged', result='pass', numbers=same, evidence='structurally verified (hash of each context record)'),
 dict(check='cover and see-through draw ring 1 from lift\'s stored contour', result='pass', numbers='both read cells/lift/state/strata.json by path and hash (their ledgers)', evidence='structurally verified from the cells\' ledgers; not re-derived'),
 dict(check='put-back draws the same ring 1 as lift', result='FAIL: reshaped and shifted', numbers=dict(lift_ellipse_src=ell, put_back_centre_src=pb_c, put_back_width_src_px=pb_w),
      consequence='between film frames 263 and 264 ring 1 changes shape; in sheet terms the trace is redrawn, which the stage contract forbids', evidence='measured (from the two cells\' records)'),
 dict(check='the older mark (laid down at film frame 422) is still on the sheet in cells 3-5', result='FAIL: deleted', numbers='absent from cells/cover, cells/see-through and cells/press (not in their strata or layers)',
      consequence='a context is laid down and then dropped at the cut to cell 3 (film frame 576)', evidence='structurally verified (records) and perceptually judged (frames 576-1391 show no third line of that shape)'),
 dict(check='cover/ring offset is the same vector in cells 3, 4 and 5', result='FAIL: moved', numbers=dict(cover_cell_sheet_px=21.9, see_through_reported_sheet_px=38.6, press_plan_px=118.3, press_direction='down-left, unrotated exploratory vector', card='0.47 radii to the right and slightly down'),
      consequence='ring 1 stands in a different place relative to the ochre in cell 5 than in cells 3-4; the film ends on the exploratory, not preregistered, vector while state/miss.json files H-hit (0.75 px)', evidence='measured by the cells; compared here'),
 dict(check='the large ring at the end is the wheel contour of cell 1', result='FAIL: replaced', numbers='cells/press/state/homography.json: stored contour reaches card ring A only by a second scale 0.149 and a shift',
      consequence='ring A and the disc circle in frames 1169-1391 are card geometry, not traces', evidence='structurally verified from the cell\'s own record'),
 dict(check='press touches no earlier context record', result='pass (records) ', numbers=dict(touches_earlier_contexts=s_pr.get('touches_earlier_contexts')), evidence='structurally verified'),
]
json.dump(dict(schema='strata/1 merged', merged_by='montage editor, r0', sheet=s_lift['sheet'], contexts=contexts, relations=s_st['relations'] + [dict(id='P%d' % i, **r) for i, r in enumerate(s_pr['relations'])],
    parents=dict(s_st['parents'], C3b_ring1_as_drawn_by_put_back=['C2_cup1_at_rest'], C3c_older_mark=[]), alternatives=s_st.get('alternatives'),
    consistency=verdicts,
    editor_ruling='The task says to refuse a cell that deletes or moves an earlier context. By that rule cells put-back (redraws ring 1), cover and see-through (drop the older mark) and press (moves ring 1 against the disc; replaces the wheel contour) are REFUSED in this register. '
                  'They are nevertheless in film.mp4 r0, because no cell can be re-rendered by the editor inside this checkpoint and a film with those cells cut out would not contain the card. B4 is therefore not met by r0; this is stated in assembly.md.',
    evidence='structurally verified'), open(J('state', 'strata.json'), 'w'), indent=1)

# ---------- film checks ----------
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', J('film.mp4')], capture_output=True, text=True).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
hashes = [r['sha256_pixels'] for r in FT]
# shot boundaries as the cells record them (their timelines and proofs); the run of stills in cell 5 is one shot
cuts = [0, 80, 104, 140, 168,  264, 348, 422, 434, 446, 486,  576, 642, 682, 716, 774,  840, 888, 918, 942, 960, 996, 1050,  1080, 1144, 1156, 1169, 1221, 1320]
shots = []
for i, s in enumerate(cuts):
    e = (cuts[i + 1] if i + 1 < len(cuts) else N) - 1; hs = hashes[s:e + 1]; seen = {}; recur = 0
    for j, h in enumerate(hs):
        if h in seen and seen[h] != j - 1: recur += 1
        seen[h] = j
    shots.append(dict(first=s, last=e, frames=e - s + 1, seconds=round((e - s + 1) / 24, 2), distinct_frames=len(set(hs)), frames_returning_to_an_earlier_non_adjacent_frame=recur))
# colours in the last 72 frames
pal = dict(paper=(249, 241, 230), black=(29, 22, 7), ochre=(188, 136, 46)); last72 = []
for k in (N - 72, N - 36, N - 1):
    im = cv2.cvtColor(cv2.imread(J('sources', 'edit', 'frames-film', '%04d.png' % k)), cv2.COLOR_BGR2RGB).astype(np.int16)
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    paper = (np.abs(im - np.array(pal['paper'])).max(-1) <= 6); warm = (R >= G) & (G >= B)
    greenish = (G > R + 6); reddish = (R > G + 90)
    neutral_grey = (np.abs(R - B) < 6) & ~paper
    last72.append(dict(film_frame=k, paper_share=round(float(paper.mean()), 4), not_paper_and_not_on_the_warm_paper_black_ochre_axis=int((~paper & ~warm).sum()), greenish_px=int(greenish.sum()), reddish_px=int(reddish.sum()), neutral_grey_px=int(neutral_grey.sum())))
audit = dict(
  format=dict(width=v['width'], height=v['height'], fps=v['r_frame_rate'], video_frames=int(v['nb_frames']), vcodec=v['codec_name'], acodec=a['codec_name'], duration_s=float(pr['format']['duration']), bytes=int(pr['format']['size']), evidence='measured'),
  frames_with_a_parent_build_frame=dict(have=frames_parent, of=N, evidence='structurally verified'),
  B54_layers=dict(per_cell=b54, method='a layer file counts as parented if its file name, or its family name (digits stripped) together with the layers/ path, appears in the cell ledger or build records', evidence='structurally verified (string match, not a replay)'),
  mattes=mattes,
  shots=dict(cut_list='from the cells\' timelines and proofs (hard cuts and changes of framing); not detected from pixels', count=len(shots), longest_shot_s=max(s['seconds'] for s in shots),
             shots_with_under_24_distinct_frames=[s for s in shots if s['distinct_frames'] < 24], shots_that_return_to_an_earlier_frame=[s for s in shots if s['frames_returning_to_an_earlier_non_adjacent_frame']], table=shots, evidence='measured'),
  last_72_frames=dict(samples=last72, evidence='measured on build frames'),
  sound=snd['measured'],
  not_measured_here=['B3 per-frame paper share inside ring 1 and the wheel contour for the whole film: taken from each cell\'s proof, not recomputed on the assembled frames',
                     'decisive object at least a third of the frame in each key shot: taken from the cells\' reports (lift close: cup foot one third; put-back shot c: foot about a third; cover: ring fills the close shots; see-through: case 529 x 949 px; press: disc radius 241 px)'])
json.dump(audit, open(J('state', 'audit.json'), 'w'), indent=1)

# ---------- reader strips: film and control, silent, textless ----------
os.makedirs(J('readers'), exist_ok=True)
def strip(src, first, last, n, name, tile=144, cols=8):
    ks = [int(round(first + (last - first) * i / (n - 1))) for i in range(n)]
    t = [cv2.resize(cv2.imread(J('sources', 'edit', src, '%04d.png' % k)), (tile, tile), interpolation=cv2.INTER_AREA) for k in ks]
    rows = [np.hstack(t[i:i + cols]) for i in range(0, n, cols)]
    cv2.imwrite(J('readers', name), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 72]); return ks
rs = {}
for c in edl['cells']:
    rs['film-' + c['cell']] = strip('frames-film', c['film_first'], c['film_last'], 32, 'film-%s.jpg' % c['cell'])
    if c['cell'] != 'lift': rs['control-' + c['cell']] = strip('frames-control', c['film_first'], c['film_last'], 32, 'control-%s.jpg' % c['cell'])
rs['film-cells3to5'] = strip('frames-film', 576, 1391, 48, 'film-cells3to5.jpg')
json.dump(rs, open(J('readers', 'strip_frames.json'), 'w'))

# ---------- credits ----------
cr = []
for e in entities.values():
    if e['kind'] == 'claim' or str(e['id']).startswith(('lift-strata', 'cover-pool', 'state/')) : continue
    uses = '; '.join('%s: %s' % (u['cell'], (u.get('used_as') or '')[:160]) for u in e['used_by'])
    if 'NOT on screen' in uses or str(e['id']).startswith('loc-nfr'): status = 'not on screen, not audible (consulted only)'
    elif e['id'].startswith('45ace48f'): status = 'not in film.mp4 (cell see-through used it; dropped at assembly)'
    else: status = 'in film.mp4'
    uses = uses + (' [editor: the cells\' use of this clip\'s SOUND is not in film.mp4; picture only]' if str(e['id']).startswith('b3ef2f32') else '')
    cr.append(dict(title=('%s (%s)' % (e['title'], e['year'])) if e.get('year') and str(e['year']) not in str(e['title']) else e['title'], author=e.get('author'), license=e.get('license'),
                   source_url=e.get('source_url'), start=e.get('start'), end=e.get('end'), used_as=uses, status=status))
json.dump(dict(card='07 The Palimpsest', checkpoint='r0', note='Command Performance (1942) is on screen (pour, press) but its sound is not used anywhere in film.mp4. Rights for archive-cache items are as listed by movingimagearchive.com and were not independently verified.',
               foraged=cr, handmade=['paper sheet, black lines and ochre printing, all in code (PIL, numpy, cv2)', 'cut-outs made from the foraged footage (methods in state/audit.json, mattes)', 'the edit and the sound lay (build/film.py, build/sound.py)'],
               not_used=['generated imagery', 'text-to-speech', 'SAM 2 (not installed)', 'synthesised sound']), open(J('credits.json'), 'w'), indent=1)
print(json.dumps(dict(format=audit['format'], b54={k:dict(v,orphans=len(v['orphans'])) for k,v in b54.items()}, shots=dict(count=len(shots), longest=audit['shots']['longest_shot_s'], under24=audit['shots']['shots_with_under_24_distinct_frames'], returning=audit['shots']['shots_that_return_to_an_earlier_frame']), last72=last72, credits=len(cr)), indent=0)[:6000])
print([(s['first'], s['last'], s['distinct_frames']) for s in shots])
