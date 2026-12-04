"""Ledger (foraged items, handmade items, derivation steps) and this cell's additions to the stratigraphic register."""
import json, os, hashlib
from common import *
P = json.load(open(os.path.join(CELL, 'state/prints.json'))); H = json.load(open(os.path.join(CELL, 'state/homography.json'))); L = json.load(open(os.path.join(CELL, 'state/render_log.json')))
LIC = 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified'
CLIP = '/home/user/hartswf0/cineosis-lab/lab/clips/b3ef2f32-ea89-5744-8940-c804848c95e0.mp4'
foraged = [dict(id='b3ef2f32-ea89-5744-8940-c804848c95e0', title='Command Performance', year=1942, author='via movingimagearchive.com', license=LIC,
    source_url='https://www.movingimagearchive.com/sources/command-performance-66691535?clip=b3ef2f32-ea89-5744-8940-c804848c95e0', start=103.003, end=120.954, local_path=CLIP,
    sha256=hashlib.sha256(open(CLIP, 'rb').read()).hexdigest(), what_it_shows='a man lifts a round lid off a bench and swings it over; a disc goes dark as the lid comes over it; a hand sets the lid down by its handle',
    used_as='shot 1 (clip frames 362-443), shot 2 (448-496), all sound (clip audio 4.0-17.95 s)')]
for p in P:
    foraged.append(dict(id=p['id'], pid=p['pid'], title=p['title'], year=p['year'], author='via movingimagearchive.com', license=LIC, source_url=p['source_url'], start=p['start'], end=p['end'],
        local_path=p['local_path'], sha256_16=p['sha256'], what_it_shows=p['name'] + ' (named by the maker from the cut; perceptually judged)', used_as='one print of the run, cut to its circle ' + str(p['crop_circle_px'])))
handmade = [
 dict(what='paper sheet', how='flat (249,241,230) in code'),
 dict(what='line ring 1 (ring B) and wheel line (ring A) in plan', how='circles drawn in code at fixed sheet coordinates, 9 px, (29,22,7), 4x supersampled coverage; ring 1 is the circle fit of contour C3_ring1 under state/homography.json; ring A is at the card geometry: the stored wheel contour C1 is far larger than the sheet at the shared scale (cell lift amendment), so in plan it is NOT derived from the footage by this cell'),
 dict(what='scissor line round the man', how='one fixed 10-point polygon set by hand in source px (04_render.py POLY)'),
 dict(what='disc edge', how='circle r 241 at the card disc position; pool stock from cell cover cut to it'),
 dict(what='filled sliver of ochre', how='where the fitted circle runs past the warped pool matte (IoU %.3f) the stock is continued by cv2.inpaint (Telea) from the stock itself' % H['pool_under_same_map']['iou_with_disc'])]
steps = [
 dict(step='d1', op='ffmpeg decode clip to PNG', parents=['b3ef2f32'], out='sources/press/src/%04d.png (538 frames, 320x240, 29.97 fps)'),
 dict(step='d2', op='fixed polygon cut, Lanczos x3.0, placed at (0,120) on paper', parents=['d1'], out='screen 1080-1151', clip_frames=[362, 443]),
 dict(step='d3', op='4 px edge trim, Lanczos x3.6, placed at (-96,48)', parents=['d1'], out='screen 1152-1175', clip_frames=[448, 496]),
 dict(step='d4', op='fit ellipse to C3_ring1 (cells/see-through/state/strata.json); affine to circle', parents=['C3_ring1', 'state/miss.json', 'ref/geometry.json'], out='state/homography.json', residual=H['ring_contour_residual_px']),
 dict(step='d5', op='warp cells/cover/layers/pool_final_ochre_rgba.png by d4; cut to disc circle', parents=['d4', 'cell cover pool stock'], out='layers/ochre_disc_plan.png', pool=H['pool_under_same_map']),
 dict(step='d6', op='measure.py cands() on each still; circle chosen nearest the kit\'s stored circle; cut to circle, Lanczos to r 241', parents=['stills', 'circles-still.json'], out='layers/print_Pnn.png, state/prints.json'),
 dict(step='d7', op='two orders (date; tonal chain)', parents=['d6'], out='state/atlas.json, panels/'),
 dict(step='d8', op='composite: paper, print masked by disc coverage, lines last', parents=['d5', 'd6', 'd7', 'build/contract.json'], out='screen 1176-1391', pulse='state/render_log.json'),
 dict(step='d9', op='sound: clip audio segments joined with 10 ms ramps; clip transient laid on each hold', parents=['b3ef2f32'], out='state/sound.json'),
 dict(step='d10', op='libx264 crf 18 + AAC 128k', parents=['d2', 'd3', 'd8', 'd9'], out='clip.mp4')]
json.dump(dict(cell='press', screen_frames=[1080, 1391], foraged=foraged, handmade=handmade, derivation=steps, segmentation='no SAM model installed; cv2.grabCut was tried on the man (sources/press/mat_try.jpg) and rejected: it ate the lid and the shirt; delivered cut is a fixed polygon',
    not_republished='no source film is republished: 82 + 49 frames of one clip and single stills, cut and recomposed'), open(os.path.join(CELL, 'ledger.json'), 'w'), indent=1)
add = dict(schema='strata/1 additions', appended_by='cell press', touches_earlier_contexts=False, contexts=[
 dict(id='C9_man_and_lid', type='deposit/temporary', what='man, bench and lid cut-out, Command Performance clip 362-443', first_screen_frame=1080, last_screen_frame=1151),
 dict(id='C10_lid_close', type='deposit/temporary', what='lid over the disc and landing, clip 448-496', first_screen_frame=1152, last_screen_frame=1175),
 dict(id='C11_plan_view', type='view change', what='oblique to plan by state/homography.json; C3_ring1 becomes circle', first_screen_frame=1176, ring=RING, disc=DISC, wheel=A, wheel_note='ring A placed at card geometry, not derived (see ledger handmade)'),
 dict(id='C12_prints', type='deposit/series', what='30 photographic prints on the disc area, one after another; ring 1 and wheel line over each', first_screen_frame=1182, last_screen_frame=L['pulse'][-1]['first_screen_frame'] - 1),
 dict(id='C13_disc', type='deposit', what='ochre disc: pool stock under the same map, cut to circle', first_screen_frame=L['pulse'][-1]['first_screen_frame'], last_screen_frame=1391)],
 relations=[dict(a='C3_ring1', b='C12_prints', relation='drawn over (line last); order under/over not asserted as physical'), dict(a='C4_pool', b='C13_disc', relation='same stock, mapped')])
json.dump(add, open(os.path.join(CELL, 'state/strata_additions.json'), 'w'), indent=1)
print('ledger', len(foraged), 'foraged')
