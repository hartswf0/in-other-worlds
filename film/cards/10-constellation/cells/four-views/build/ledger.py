#!/usr/bin/env python3
"""ledger.py (cell four-views): writes ledger.json from the logs of the last build (S183 / B54 form: sources, handmade, derivation)."""
import os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
vl = json.load(open(os.path.join(CELL, 'viewlog.json'))); sl = json.load(open(os.path.join(CELL, 'soundlog.json'))); A = json.load(open(os.path.join(CARD, 'cells', 'four-sheets', 'ledger.json')))
RIGHTS = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
FPS = dict(fire=29.97, mark=29.97, child=29.97, halt=24.0)
SHOWS = dict(
    fire='A row of helmeted men bent forward with both arms out, aiming and firing pistols; smoke from about clip frame 45. They are NOT firemen and there is no hose: the plan misread the clip. Place and event are not stated by the cache and are not guessed here.',
    mark='A bare forearm with a blue wristband draws on a white flip-chart with a marker.',
    child='A toddler by a dark door turns and lays a palm flat on the door panel. Amateur film, Britton, South Dakota, as titled by the archive.',
    halt='A policeman in a dark double-breasted coat raises a gloved hand, palm out, to traffic (first shot of the clip).')
USED = dict(
    fire='(1) the whole 320x240 frame, unmodified except for scale, shown as a rectangle in shot V4a only (clip frames from 34, played at the clip\'s own rate); (2) the NEAR man only, re-cut in this cell (build/cut.py, clip frames 34-57), turned over and set with his leading hand on the handmade band as the hauler. In the source that hand holds a pistol; the hauling is this film\'s fiction and the source frame is shown beside it. His back is cut by the left edge of the source frame, so the cut-out has one straight edge there.',
    mark='fist and forearm cut-outs (cut by cell drawn-trail, read from cells/held-ring/layers, clip frames 6-48), leading knuckle on the band at W2; which clip frame is exposed follows the distance the band has carried the node',
    child='child cut-outs re-cut in this cell (build/cut.py, clip frames 37-104). While the palm holds: frames 53-57 (the arm reaching up), chosen by the logged reaction on the palm; frames 37-52 were cut too but lose the head and are not used. From the logged release the footage runs FORWARD at 1.6 clip frames per logged frame (57-104): the child turns from the door to the camera and the hand comes away. Nothing is run backward (r0 did).',
    halt='policeman cut-outs (cut by cell held-ring, even clip frames 8-24: the arm coming up and thrusting out), palm on the band; alpha holes at the buttons closed in this cell; which frame is exposed follows the logged reaction on his pin')
frames_used = {}
for f in vl['frames']:
    for op, h in f['holders'].items():
        if h.get('source_frame') is not None and h.get('screen_bbox'): frames_used.setdefault(h['world'], set()).add(h['source_frame'])
    if 'archive_rect' in f: frames_used.setdefault('fire_rect', set()).add(f['archive_rect']['source_frame'])
foraged = []
for it in A['foraged']:
    w = it['world']; fr = sorted(frames_used.get(w, [])); extra = sorted(frames_used.get('fire_rect', [])) if w == 'fire' else []
    allf = sorted(set(fr) | set(extra)); c0 = it['clip_start_in_film']
    if not allf or w not in SHOWS: continue                     # a world cell A lists that is not on screen in this cell
    foraged.append(dict(id=it['id'], world=w, title=it['title'], year=it['year'], author='via movingimagearchive.com', license=RIGHTS, source_url=it['source_url'],
                        start=round(c0 + allf[0] / FPS[w], 3), end=round(c0 + (allf[-1] + 1) / FPS[w], 3), clip_start_in_film=c0, clip_end_in_film=it['clip_end_in_film'], clip_fps=FPS[w],
                        clip_frames_on_screen=dict(cutout=[fr[0], fr[-1]] if fr else None, whole_frame_rectangle=[extra[0], extra[-1]] if extra else None),
                        timecode_note='start/end are seconds in the source film as given by the cache index (clip start) plus clip frame / clip fps; the clip start itself is the cache\'s figure, not independently checked',
                        local_path=it['local_path'], what_it_shows=SHOWS[w], used_as=USED[w],
                        audio_used=[c for c in sl['clip_sound'] if c['world'] == w] or 'none (the 1938 source is silent)' if w == 'child' else [c for c in sl['clip_sound'] if c['world'] == w]))
stage = vl['stage']
L = dict(cell='four-views', card='10 The Constellation', scene='39-52 s: one logged interval seen from four places, and one variant order',
         evidence_note='measured = computed by build/checks.py or build/views.py; perceptually judged = from frames looked at as stills; nobody has seen this at speed or listened to it',
         foraged=foraged,
         handmade=[
             dict(what='the band (ink line)', how='polyline through the logged node positions of the simulation frame on screen, 1.6 card px wide, colour (30,30,24), cv2.polylines anti-aliased; no shadow'),
             dict(what='paper', how='flat (251,244,232)'),
             dict(what='band simulation', how='cell held-ring\'s LIVE stage.py, imported, not edited (sha256 %s at build time; build/views.py only renames three fields). Cell C was still rewriting that file while this cell was rebuilt: if its sha256 differs now, build/build.sh must be run again and every number in views.json, variant.json, graph.json, checks.json and proof.md will change' % stage['sha256']),
             dict(what='pose rule', how='AUTHORED in render.py pose_series: which clip frame of each cut-out is exposed is read from a logged quantity (reaction at the grip, distance the node has travelled, grip state). The log holds forces and positions, not posture: posture is the footage\'s own, the choice of frame is this cell\'s.'),
             dict(what='keep-out push', how='AUTHORED collision rule: a cut-out whose outline reaches inside the band polygon is moved straight out along the ring radius until it does not; amount logged per frame in viewlog.json'),
             dict(what='stagger (hauler only)', how='AUTHORED: lean = damped spring toward 14 deg * tanh(v / 0.6), v the logged outward speed of the hauler\'s node in card px per frame'),
             dict(what='step-out of the cut-out from the archive frame (V4a)', how='24 frames: the cut-out starts registered pixel-for-pixel over the man in the rectangle, crosses its left edge with three small hops, is turned over (x scale +1 to -1) and lands with its hand on the band node'),
             dict(what='arc pitches', how=sl['handmade'])],
         derivation=[
             'clip mp4 -> ffmpeg -> PNG frames + 48 kHz mono wav in sources/four-sheets/ (done by cell four-sheets; reused, not re-extracted)',
             'halt and mark: cv2.grabCut cut-outs made by cells held-ring and drawn-trail, read from cells/held-ring/layers/; alpha holes closed by flood fill (halt)',
             'fire (near man) and child: re-cut in this cell by build/cut.py with cv2 thresholds and cv2.grabCut -> layers/. No SAM model is installed and none was used. Nothing recoloured, tinted or filtered.',
             'build/views.py: stage.run() for the six circular orders -> graph.json, views.json, variant.json',
             'build/render.py: per screen frame (run, logged frame, camera) -> band + cut-outs by one affine each (scale, flip, rotation about the contact point), bilinear, premultiplied alpha -> sources/four-views/frames-out/*.png; viewlog.json records every frame',
             'build/sound.py -> sources/four-views/sound.wav; soundlog.json',
             'ffmpeg libx264 crf 20 + aac 128k -> clip.mp4; alternate selection -> alt_selection.mp4 (kept, not used)',
             'build/checks.py -> checks.json, sheet.jpg, layers/'],
         placements=vl['placements'], size_cardpx=vl['size_cardpx'],
         files={n: dict(bytes=os.path.getsize(os.path.join(CELL, n)), sha256=hashlib.sha256(open(os.path.join(CELL, n), 'rb').read()).hexdigest()) for n in ('clip.mp4', 'alt_selection.mp4', 'sheet.jpg')},
         sound_notes='V4a: fire clip sound from 34/29.97 s, the same instant as the first clip frame in the rectangle, and the rectangle plays the clip at its own rate, so picture and sound of the rectangle are in step (structurally verified from the frame numbers, not listened to). V4 carries the same track on without a break; its cut-outs cycle clip frames 34-57 and are NOT in step with it. Other cells also use these wavs: the ranges used here are in soundlog.json so the editor can check for a stretch used twice; this cell has not checked the other cells\' repaired ledgers. The child has no clip sound (the 1938 source is silent).')
json.dump(L, open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
for f in foraged: print(f['world'], f['start'], f['end'], f['clip_frames_on_screen'])
