"""Ledger (foraged items, handmade items, derivation steps) and this cell's additions to the stratigraphic register."""
import json, os, hashlib
from common import *
P = json.load(open(os.path.join(CELL, 'state/prints.json'))); H = json.load(open(os.path.join(CELL, 'state/homography.json'))); L = json.load(open(os.path.join(CELL, 'state/render_log.json')))
RUN = set(q['content'] for q in L['pulse'])
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'
S_ = json.load(open(os.path.join(CELL, 'state/sound.json'))); T_ = json.load(open(os.path.join(CELL, 'state/tests.json')))
foraged = [dict(id='b3ef2f32-ea89-5744-8940-c804848c95e0', title='Command Performance', year=1942, author='via movingimagearchive.com', license=LIC,
    source_url='https://www.movingimagearchive.com/sources/command-performance-66691535?clip=b3ef2f32-ea89-5744-8940-c804848c95e0', start=103.003, end=120.954, local_path=CLIP,
    sha256=hashlib.sha256(open(CLIP, 'rb').read()).hexdigest(), what_it_shows='a man bends to a bench, takes a flat round lid and swings it over; a press opening goes dark as the lid comes over it; a hand sets the lid down by its handle and lets go',
    used_as='picture only. Shot 1: clip frames 380-443 (64 frames, on ones). Shot 2a: 448-470 on twos (12 frames). Shot 2b: 472-496 on twos (13 frames). Lid in plan view: frames 480-508 (15 different frames, some used more than once). Distinct clip frames used in all: 64 + 12 + 13 + 6 further (498-508) = 95. Its sound is NOT used in r1 (narration by test).'),
  dict(id=S_['bed']['id'], title=S_['bed']['title'], year=S_['bed']['year'], author='via movingimagearchive.com', license=LIC, source_url=S_['bed']['source_url'], start=S_['bed']['start'], end=S_['bed']['end'],
    local_path='/home/user/hartswf0/cineosis-lab/lab/clips/%s.mp4' % S_['bed']['id'], what_it_shows='sound only: a demolition site, men shovelling rubble (index description; nobody listened)', used_as='all sound: its unvoiced stretches as the room bed, five of its onsets placed at the landings, the shove and the holds'),
  dict(id='loc-nfr-frank-film', title='National Film Registry listing, entry "Frank Film" (1973, inducted 1996)', year=1996, author='Library of Congress, National Film Preservation Board', license='US government text; quoted briefly as a citation',
    source_url='https://www.loc.gov/programs/national-film-preservation-board/film-registry/complete-national-film-registry-listing/', start=None, end=None, local_path='state/b51_segment_note.json (quotation only)', what_it_shows='a public catalogue description of Frank Film', used_as='B51 segment note; nothing on screen or in the sound')]
for p in P:
    foraged.append(dict(id=p['id'], pid=p['pid'], title=p['title'], year=p['year'], author='via movingimagearchive.com', license=LIC, source_url=p['source_url'], start=p['start'], end=p['end'],
        local_path=p['local_path'], sha256_16=p['sha256'], what_it_shows=p['name'] + ' (named by the maker from the cut; perceptually judged)', year_note=p.get('year_note'), used_as=('one print of the run' if p['pid'] in RUN else 'cut and kept in panels v1 and v2; NOT in the delivered run (panel v3)') + ', cut to its circle ' + str(p['crop_circle_px'])))
handmade = [
 dict(what='paper sheet', how='flat (249,241,230) in code'),
 dict(what='ring 1 (black line, r 248)', how='circle drawn in code, 9 px, (29,22,7); its SIZE and roundness are the circle fit of contour C3_ring1 under state/homography.json; its POSITION relative to the disc is the exploratory first-rest vector of state/miss.json carried through the same map (%.1f px, 1 sd about %.0f px in y): exploratory, not a registered measurement' % (MISS_LEN, OFF_SD[1])),
 dict(what='wheel line (ring A)', how='CARD GEOMETRY, not a trace. The stored wheel contour under the plan map fits a circle of radius %.0f px; reaching the card ring needs a second scale of %.3f and a shift, recorded in state/homography.json wheel_line' % (H['wheel_line']['stored_contour_under_same_map']['radius'], H['wheel_line']['second_factor']['scale'])),
 dict(what='disc circle (r 241) for every print', how='CARD GEOMETRY for centre and radius; the ochre is cell cover\'s pool stock carried to plan at r0 (layers/ochre_disc_plan.png), continued by cv2.inpaint where the circle ran past the pool matte'),
 dict(what='scissor line round the man, shot 1', how='14-point polygon traced by hand on 9 key frames from a gridded enlargement, linearly interpolated for each of the 64 frames (04_render.py KEYS); press ring and domed lid as three fixed outlines'),
 dict(what='mattes of shot 2', how='2a: one ellipse on the rim of the press opening; 2b: per-frame brightness matte of the lid and hand inside that ellipse'),
 dict(what='lid cut-out in plan view', how='close-shot frames 480-508 cut by a circle of radius 118 source px centred (170,120) and enlarged to r 270: the circle is the scissor\'s, the lid rim is out of frame in the source; the lid radius on the sheet is chosen (it has to cover the ring), not measured'),
 dict(what='pressing animation', how='52 frames set one by one: lid position, scale and source frame per frame (state/render_log.json press); the first pull is placed on the ring centre (registered result: 0.75 px, below noise, drawn as zero); the shove moves the lid by the exploratory vector with one overshoot'),
 dict(what='final 72 frames', how='the ochre stock re-laid 9 times under the fixed circle (shifts of up to 4 px), 8 frames each'),
 dict(what='sound edit', how='unvoiced stretches of one foraged clip crossfaded (20 ms); five onsets of the same clip placed by hand at picture events; no synthesis')]
steps = [
 dict(step='d1', op='ffmpeg decode clip to PNG', parents=['b3ef2f32'], out='sources/press/src/%04d.png (538 frames, 320x240, 29.97 fps)'),
 dict(step='d2', op='per-frame polygon cut, Lanczos x3.0, placed at (0,240) on paper', parents=['d1'], out='screen 1080-1143', clip_frames=[380, 443]),
 dict(step='d3', op='rim ellipse / per-frame lid matte, Lanczos x3.0, placed at (0,120)', parents=['d1'], out='screen 1144-1168', clip_frames=[448, 496]),
 dict(step='d4', op='fit ellipse to C3_ring1 (cells/see-through/state/strata.json); affine to circle; exploratory vector through the same affine', parents=['C3_ring1', 'state/miss.json', 'ref/geometry.json'], out='state/homography.json', residual=H['ring_contour_residual_px']),
 dict(step='d5', op='(r0, kept) warp cells/cover/layers/pool_final_ochre_rgba.png to plan; inpaint; stock for all ochre', parents=['cell cover pool stock'], out='layers/ochre_disc_plan.png'),
 dict(step='d6', op='measure.py cands() on each still; circle chosen nearest the kit\'s stored circle; cut to circle, Lanczos to r 241', parents=['stills', 'circles-still.json'], out='layers/print_Pnn.png, state/prints.json'),
 dict(step='d7', op='three panel versions (date; tonal chain of 30; tonal chain of 26)', parents=['d6'], out='state/atlas.json, panels/'),
 dict(step='d8', op='pressing: paper, print, lines, lid cut-out on top, frame by frame', parents=['d1', 'd4', 'd5', 'build/contract-r1.json'], out='screen 1169-1220', log='state/render_log.json press'),
 dict(step='d9', op='run and mark: paper, print masked by disc coverage, lines last', parents=['d5', 'd6', 'd7', 'build/contract-r1.json'], out='screen 1221-1391', pulse='state/render_log.json'),
 dict(step='d10', op='sound: voicing test, unvoiced stretches joined, onsets placed', parents=[S_['bed']['id']], out='state/sound.json, sources/press/sound.wav'),
 dict(step='d11', op='libx264 crf 18 + AAC 128k', parents=['d2', 'd3', 'd8', 'd9', 'd10'], out='clip.mp4')]
json.dump(dict(cell='press', screen_frames=[1080, 1391], foraged=foraged, handmade=handmade, derivation=steps, revision='r1', frame_counts=T_['distinct_frames'], segmentation='no SAM model installed. cv2.grabCut was tried twice on the man (r0 rectangle init; r1 background-difference init) and rejected both times: it ate the face and the shirt. Delivered: hand-traced polygons per frame (shot 1), brightness mattes per frame (shot 2b)',
    not_republished='no source film is republished: 95 distinct frames of one clip (about 3.2 s of its 18 s), 26 single stills and unvoiced fragments of one other clip\'s sound, cut and recomposed'), open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
add = dict(schema='strata/1 additions', revision='r1', appended_by='cell press', touches_earlier_contexts=False, contexts=[
 dict(id='C9_man_and_lid', type='deposit/temporary', what='man and lid cut-out, Command Performance clip 380-443', first_screen_frame=1080, last_screen_frame=1143),
 dict(id='C10_lid_close', type='deposit/temporary', what='press opening going dark, lid landing, clip 448-496', first_screen_frame=1144, last_screen_frame=1168),
 dict(id='C11_plan_view', type='view change', what='oblique to plan by state/homography.json', first_screen_frame=1169, ring=RING, disc=DISC, wheel=A, wheel_note='ring A and the disc circle are card geometry, not traces'),
 dict(id='C12_lid_plan', type='deposit/temporary', what='lid cut-out over the mark; covers ring 1 until lifted', first_screen_frame=1169, last_screen_frame=1215),
 dict(id='C13_first_pull', type='deposit', what='ochre print on the ring centre (registered result: on its mark)', first_screen_frame=1178, last_screen_frame=1196),
 dict(id='C14_second_pull_and_run', type='deposit/series', what='prints at the disc position, off the mark by the exploratory vector; ring 1 and wheel line over each', first_screen_frame=1210, last_screen_frame=1319),
 dict(id='C15_disc', type='deposit', what='ochre disc: the mark', first_screen_frame=1320, last_screen_frame=1391)],
 relations=[dict(a='C3_ring1', b='C14_second_pull_and_run', relation='drawn over (line last); order under/over not asserted as physical'), dict(a='C12_lid_plan', b='C3_ring1', relation='covers, then uncovers by moving (the shove)')])
json.dump(add, open(os.path.join(CELL, 'state/strata_additions.json'), 'w'), indent=1)
print('ledger', len(foraged), 'foraged')
