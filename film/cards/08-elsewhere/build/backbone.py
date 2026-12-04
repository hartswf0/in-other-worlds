"""Backbone records for card 08, repair r1 (S183 Derivation Ledger, B54 Provenance Graph, S215 Chain of Reference, S274, S198).
Rerun after build/film.py and build/bar.py: python3 -B build/backbone.py -> ledger.json, credits.json, chain.json, briefs.json, s198.json"""
import os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
J = lambda p: json.load(open(os.path.join(CARD, p))); W = lambda p, d: json.dump(d, open(os.path.join(CARD, p), 'w'), indent=1)
sha = lambda p: hashlib.sha256(open(os.path.join(CARD, p), 'rb').read()).hexdigest()[:16]
C = J('cuts.json'); S = C['segments']; AU = 'via movingimagearchive.com'
BASE = 'Not independently verified. The local archive cache carries no rights field and movingimagearchive.com could not be reached from this session. '
PD = lambda ident: BASE + 'archive.org lists an item of the same title and year (%s) with a public-domain mark; title match only, not proven to be the same transfer.' % ident
UNK = BASE + 'No matching item was found elsewhere: rights unknown.'
U = lambda slug, cid: 'https://www.movingimagearchive.com/sources/%s?clip=%s' % (slug, cid)
t = lambda f: round(f / 24.0, 2)
cr = [
 dict(title='Let Yourself Go (1940)', author=AU, license=PD('LetYours1940, Prelinger'), source_url=U('let-yourself-go-d27b607b', '46874a7c-ade8-50d9-bc08-229951262a4b'), start=440.71, end=443.98,
      used_as='picture only: the boy who pushes the cover and the shelf (source frames 164-244, cut out frame by frame), and the bookshelf (frame 262, one crop tiled twice); film 0-%.2f s' % t(S['room'][1])),
 dict(title='[Amateur films: Ivan Besse collection: Britton, South Dakota 1938-39] (Part I) (1938)', author=AU, license=PD('sIvanBes1938_2, Prelinger'), source_url=U('amateur-films-ivan-besse-collection-britton-south-dakota-1938-39-part-i-24dfd9e6', 'cd47717f-5187-5c9f-a94b-4336c872ccf6'), start=91.19, end=94.70,
      used_as='picture only: the toddler who reaches up the wall and looks round (source frames 26-130, cut-outs from cells/reach/layers/toddler); film %.2f-%.2f s' % (t(S['reach'][0]), t(S['reach'][0] + 84))),
 dict(title='Garden Wise (Pt 2) (year not listed)', author=AU, license=UNK, source_url=U('garden-wise-pt-2-c8178a79', '67cff112-72dc-5615-8856-9680d4cc2789'), start=152.09, end=153.15,
      used_as='picture only: the bare arm with a handful of earth (source frames 57-88, cut out frame by frame by build/hand.py); film %.2f-%.2f s' % (t(S['reach'][0] + 84), t(S['reach'][0] + 256))),
 dict(title='A Place to Live (1948)', author=AU, license=PD('PlacetoL1948, Prelinger'), source_url=U('place-to-live-a-7f791137', '3f308fbb-c04f-53e9-974c-c55ad23a1adc'), start=259.99, end=261.96,
      used_as='picture only: a boy\'s lowered eyes lifting, as a rectangular print; film %.2f-%.2f s' % (t(S['drift'][0]), t(S['drift'][0] + 48))),
 dict(title='Duck and Cover (1951)', author=AU, license=PD('DuckandC1951, Prelinger; a US Federal Civil Defense Administration film'), source_url=U('duck-and-cover', '6389c954-c738-5c4a-b0a6-32f01aec4232'), start=275.29, end=280.41,
      used_as='picture only: the girl looking up (275.29-276.33, mirrored left to right) and the man who points (278.91-280.41), cut-outs; film %.2f-%.2f and %.2f-%.2f s' % (t(S['drift'][0] + 174), t(S['drift'][0] + 199), t(S['drift'][0] + 300), t(S['drift'][1]))),
 dict(title='Winter in Den haag / IJs in Den Haag (1922)', author=AU, license=UNK + ' A film of 1922.', source_url=U('winter-in-den-haag-ijs-in-den-haag', '3d19d212-9c63-5a8b-934c-6d5befdbc491'), start=246.12, end=247.04,
      used_as='picture only: the row of people and the woman seen from behind (source frames 49-72, cut-outs); film %.2f-%.2f s' % (t(S['approach'][0]), t(S['approach'][0] + 140))),
 dict(title='The Unique Contribution (Part II) (1959)', author=AU, license=PD('UniqueCo1959_2'), source_url=U('unique-contribution-the-part-ii-625b9677', 'acefc60e-aea6-533e-ab80-73a1daef5766'), start=120.79, end=138.79,
      used_as='sound only, cut above 350 Hz: clip seconds 0-13.43 under film 0-%.2f s and clip seconds 14-18 under film 52-56 s' % t(S['room'][1])),
 dict(title='Under Western Stars (year not listed)', author=AU, license=PD('UnderWesternStars, 1938'), source_url=U('under-western-stars', '233bd201-4769-5637-9c20-462a82689d3c'), start=1973.88, end=2025.38,
      used_as='sound only, cut above 350 Hz, no stretch used twice: clip seconds 1.5-14.2 (film %.2f-%.2f s), 28.6-29.65 (the added second at %.2f s), 40-53 (drift), 16.5-28.5 (approach)' % (t(S['reach'][0]), t(S['reach'][1]), t(S['drift'][0] + 48))),
 dict(title='In Other Worlds sign plate V057, card 08 "The Elsewhere"', author='maker not recorded (supplied file; field-atlas/catalogue.json gives no maker, method or licence)', license='Unknown: the project\'s own plate, supplied without a rights statement. Whether the plate is drawn, typeset or generated is not recorded and cannot be confirmed here.',
      source_url='field-atlas/media/V057.webp (crop x730-1091, y366-727 = ref/card.png)', start=None, end=None,
      used_as='the type in the last shot (film 52-56 s: "08 THE ELSEWHERE / in other worlds / A place for the possible."), taken pixel for pixel from the crop by stage.card_type; the same crop is the reference image on index.html; palette and geometry are measured from it'),
]
W('credits.json', dict(card='08 The Elsewhere', revision='r1', note='Every foraged item on screen or audible. No licence here is independently verified; each string says what evidence exists. Start and end are the seconds of the source film actually used. Victory Gardens (r0) is no longer used. The sound of the picture clips is not used.', credits=cr))
cells = {c: J('cells/%s/ledger.json' % c) for c in ('room', 'reach', 'drift', 'approach')}
ledger = dict(card='08 The Elsewhere', revision='r1', evidence='structurally verified: written by build/backbone.py; the four cell ledgers are kept whole below as the cells wrote them (they describe the cells\' own clips, including material the r1 film no longer uses: reach\'s hand, pan, seed and print; approach\'s boy and paper sheets)',
    segmentation='B29 cv2.grabCut: run by the cells and, in r1, by the editor (build/hand.py: 37 frames of the arm, skin seed + convex hull over the hand + grabCut, largest component). B30 SAM 2 was NOT run: no SAM model is installed. B31: 1 px feather on the alpha only; no closed-form matting solve.',
    editor=dict(foraged=cr, handmade=[
        dict(what='reach segment (toddler shot, arm shots, bare opening)', how='build/film.py reach(): stage.wall + cut-outs pasted with Lanczos scaling; the arm is not drawn where it lies over the uncovered opening', record='editor/reach_log.json'),
        dict(what='boy\'s six-pose return from the shelf (18 frames)', how='build/film.py room() calling cells/room/build/render.draw_frame', record='editor/room_return.json'),
        dict(what='drift stage frames with the dot at one radius; 24 added empty frames', how='build/film.py drift() from cells/drift/framelog.json'),
        dict(what='approach without sheets or boy', how='build/film.py approach() calling cells/approach/build/scene.render with SHEETS emptied and the boy standee removed', record='editor/approach_r1.json'),
        dict(what='ending frames', how='stage.wall(CARD, 1.5, dot) + stage.card_type (type pixels: the plate, credited as foraged)'),
        dict(what='sound: 0.375 s of room noise, two palm slaps, rising sine 110-220 Hz, 220 Hz carried over the cut and held to the end', how='build/film.py sound(), numpy'),
        dict(what='per-frame stage states', how='editor/states.json, used by build/bar.py'),
        dict(what='control segments (S198)', how='build/film_r0.py control_shelf(), control_gravity(); r0 renders, not part of the film')],
        derivation=['raw frames piped to libx264 crf 16 yuv420p (sources/film/picture.mp4), muxed with AAC 128k']),
    cells=cells, files={p: sha(p) for p in ('film.mp4', 'poster.jpg', 'build/film.py', 'build/hand.py', 'build/bar.py', 'stage.py', 'plan.json', 'editor/hand_masks.npz')})
W('ledger.json', ledger)
R, D, A, E = S['reach'][0], S['drift'][0], S['approach'][0], S['ending'][0]
chain = [
 dict(film_frames=[0, S['room'][1] - 1], element='boy (cut-out)', kind='FORAGED', ref='Let Yourself Go (1940) clip 46874a7c frames 164-244', via=['cells/room/build/cut.py', 'cells/room/layers/boy', 'cells/room/build/render.py', 'build/film.py room()']),
 dict(film_frames=[0, S['room'][1] - 1], element='bookshelf', kind='FORAGED', ref='same clip, frame 262, tiled twice', via=['cells/room/layers/shelf.png']),
 dict(film_frames=[0, S['room'][1] - 1], element='wall, cover, seam, rail, slot ticks', kind='HANDMADE', ref='stage.py wall(); cells/room/build/render.py draw_frame(); engine.py'),
 dict(film_frames=[R, R + 83], element='toddler (cut-out)', kind='FORAGED', ref='Ivan Besse amateur film (1938) clip cd47717f frames 26-130', via=['cells/reach/build/cut.py, cut2.py', 'cells/reach/layers/toddler', 'build/film.py reach()'], per_frame='editor/reach_log.json frames[].src'),
 dict(film_frames=[R + 84, R + 255], element='arm with a handful of earth (cut-out)', kind='FORAGED', ref='Garden Wise (Pt 2) clip 67cff112 frames 57-88', via=['build/hand.py', 'editor/hand_masks.npz', 'build/film.py reach() draw()'], per_frame='editor/reach_log.json frames[].src'),
 dict(film_frames=[R, D - 1], element='wall and bare opening', kind='HANDMADE', ref='stage.py wall() via build/film.py clean_wall()'),
 dict(film_frames=[D, D + 47], element='print of a boy\'s eyes', kind='FORAGED', ref='A Place to Live (1948) clip 3f308fbb source frames 50-109', via=['cells/drift/build/render.py'], per_frame='cells/drift/framelog.json'),
 dict(film_frames=[D + 174, D + 198], element='girl (cut-out, mirrored)', kind='FORAGED', ref='Duck and Cover (1951) clip 6389c954 frames 113-137', via=['cells/drift/build/cut.py', 'layers/girl_mattes.npz', 'build/film.py drift()']),
 dict(film_frames=[D + 300, D + 335], element='man and girl (cut-out)', kind='FORAGED', ref='Duck and Cover (1951) clip 6389c954 frames 200-235', via=['cells/drift/build/cut.py', 'layers/man_mattes.npz']),
 dict(film_frames=[D + 48, D + 299], element='wall, opening, ochre dot', kind='HANDMADE', ref='stage.py wall(); cells/drift/build/path.py (positions); radius stage.DOT_R_WORLD', per_frame='editor/states.json'),
 dict(film_frames=[A, E - 1], element='row and woman (cut-outs)', kind='FORAGED', ref='Winter in Den Haag (1922) clip 3d19d212 frames 49-72', via=['cells/approach/build/cut.py', 'layers/row, woman', 'scene.py']),
 dict(film_frames=[A, E - 1], element='wall, dot, parked cover, rail stub, camera', kind='HANDMADE', ref='stage.py; cells/approach/build/scene.py, camera.json'),
 dict(film_frames=[E, C['frames'] - 1], element='wall, opening, dot', kind='HANDMADE', ref='stage.py wall(CARD)'),
 dict(film_frames=[E, C['frames'] - 1], element='type', kind='FORAGED (the plate)', ref='ref/card.png, crop of field-atlas/media/V057.webp, through stage.card_type; credited in credits.json'),
] + [dict(film_s=b['film_s'], element='sound bed', kind='FORAGED, cut above 350 Hz', ref='clip %s, clip seconds %s' % (b['clip'], b['clip_s'])) for b in C['sound']['beds']] + [dict(element=h, kind='HANDMADE sound', ref='build/film.py sound(); cells/room/build/render.py sound(); cells/drift/build/sound.py') for h in C['sound']['handmade']] + [
 dict(film_s=[t(A), 56.0], element='rising sine 110-220 Hz, 220 Hz carried and held', kind='HANDMADE sound', ref='build/film.py sound()')]
W('chain.json', dict(card='08', revision='r1', evidence='structurally verified from the build scripts and per-frame logs', law='B54/S215: each link names the file or code that carries the reference one step; raw frames live in sources/ (git-ignored) and are remade by the build scripts', chain=chain))
P = J('plan.json')
W('briefs.json', dict(note='S274: the cell briefs exactly as the director issued them in plan.json (frozen); kept unedited. Repairs and departures are in amendments.md, each cell\'s proof.md and assembly.md.', cells=P['cells'], editor_task=P['editor_task'], not_enacted=P['not_enacted']))
s = J('s198.json'); s['status'] = 'controls built at r0 and kept; the blind comparison itself was NOT run (the editor has no way to start fresh readers)'
s['r1_note'] = 'The control pairs are the r0 segments. The room pair matches r1 except for the boy\'s six-pose return. The drift pair still shows the r0 dot (growing radius, 12 empty frames), not the r1 dot.'
W('s198.json', s); print('ok', len(cr), 'credits', len(chain), 'links')
