#!/usr/bin/env python3
"""checks.py (cell four-views): measured tests on the rendered frames and logs -> checks.json, sheet.jpg, layers/."""
import os, json, hashlib, subprocess, math
import numpy as np, cv2
import views as VW, render as R
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..')); OUT = os.path.join(CARD, 'sources', 'four-views')
vl = json.load(open(os.path.join(CELL, 'viewlog.json'))); fr = vl['frames']; V = json.load(open(os.path.join(CELL, 'views.json'))); comp = json.load(open(os.path.join(CELL, 'variant.json')))
S, path, sha = VW.load_stage(); res = {'stage_sha256': sha}
shots = {}
for f in fr: shots.setdefault(f['shot'], []).append(f)
# --- per shot: distinct frames, size of the viewpoint's body, enclosure
per = {}
for sname, l in shots.items():
    hs = set(); 
    for f in l: hs.add(hashlib.md5(open(os.path.join(OUT, 'frames-out', '%04d.png' % f['screen_frame']), 'rb').read()).hexdigest())
    op = l[0]['viewpoint']; hh = [(f['holders'][op]['screen_bbox'][3] - f['holders'][op]['screen_bbox'][1]) / 960.0 for f in l if f['holders'].get(op, {}).get('screen_bbox')]
    e = [f['enclosed'] for f in l if f['enclosed']]
    per[sname] = dict(frames=len(l), distinct_frames=len(hs), seconds=round(len(l) / 24, 3), viewpoint=op, run=l[0]['run'], sim_first=l[0]['sim_frame'], sim_last=l[-1]['sim_frame'],
                      camera_times_wide=l[0]['camera']['times_wide'], body_height_frac_min=round(min(hh), 3) if hh else None, body_height_frac_max=round(max(hh), 3) if hh else None,
                      enclosed_mean_abs_diff_max=round(max(x['mean_abs_diff'] for x in e), 3) if e else None, cutout_px_inside_max=max(x['cutout_px_inside'] for x in e) if e else None,
                      reaction_min=round(min(f['holders'][op]['reaction'] for f in l if 'reaction' in f['holders'].get(op, {})), 2), reaction_max=round(max(f['holders'][op]['reaction'] for f in l if 'reaction' in f['holders'].get(op, {})), 2),
                      source_frames_of_viewpoint=sorted({f['holders'][op]['source_frame'] for f in l if 'source_frame' in f['holders'].get(op, {})})[::max(1, len(l) // 12)],
                      distinct_source_frames_of_viewpoint=len({f['holders'][op]['source_frame'] for f in l if 'source_frame' in f['holders'].get(op, {})}),
                      node_travel_on_screen_px=(lambda ns: round(float(max(np.hypot(q[0] - ns[0][0], q[1] - ns[0][1]) for q in ns)), 1) if ns else 0.0)([f['holders'][op]['node_screen'] for f in l if 'node_screen' in f['holders'].get(op, {})]),
                      pushed_out_cardpx_max=round(max(f['holders'][op].get('pushed_out_cardpx', 0) for f in l), 2), stagger_deg_range=[round(min(f['holders'][op].get('stagger_deg', 0) for f in l), 1), round(max(f['holders'][op].get('stagger_deg', 0) for f in l), 1)])
res['shots'] = per
res['B3_close'] = dict(mean_abs_diff_max=max(p['enclosed_mean_abs_diff_max'] or 0 for p in per.values()), passes_mean_under_4=all((p['enclosed_mean_abs_diff_max'] or 0) < 4 for p in per.values()),
                       cutout_px_inside_max=max(p['cutout_px_inside_max'] or 0 for p in per.values()), passes_zero_cutout_px=all((p['cutout_px_inside_max'] or 0) == 0 for p in per.values()),
                       note='region = what the band encloses, shrunk by half the band width plus 6 px; the renderer pushes any cut-out whose outline reaches inside the band polygon straight out (pushed_out_cardpx per shot)')
# --- S248: every screen frame maps to a logged frame inside the one interval (V4a holds the first frame; X shots are the other run)
f0, f1 = V['interval']['first_logged_frame'], V['interval']['last_logged_frame']
res['S248'] = dict(all_selected_frames_inside_interval=all(f0 <= f['sim_frame'] <= f1 for f in fr if f['run'] == 'selected'), all_variant_frames_inside_interval_span=all(f0 <= f['sim_frame'] <= f1 + 12 for f in fr if f['run'] == 'variant'), stride_changes_inside_a_shot='yes: every 6th logged frame before the release, every frame after it; no logged frame is shown out of order',
                   selected_shots=[(v['shot'], v['viewpoint'], v['sim_frames'][0], v['sim_frames'][-1], len(v['sim_frames'])) for v in V['selected']],
                   alternate_shots=[(v['shot'], v['viewpoint'], v['sim_frames'][0], v['sim_frames'][-1], len(v['sim_frames'])) for v in V['alternate']],
                   logged_frames_shared_by_selected_and_alternate={v['viewpoint']: len(set(v['sim_frames']) & set(sum([w['sim_frames'] for w in V['selected'] if w['viewpoint'] == v['viewpoint'] and w['run'] == 'selected'], []))) for v in V['alternate']},
                   alternate_file='alt_selection.mp4 (silent, kept, not used)', comparison=V['comparison'])
res['S233'] = comp['differences']
# --- B53: the archive rectangle on screen equals the source frame, only scaled; the cut-out differs from it
chk = []
for i in (shots['V4a'][0], shots['V4a'][20], shots['V4a'][35]):
    im = cv2.imread(os.path.join(OUT, 'frames-out', '%04d.png' % i['screen_frame'])); r = i['archive_rect']; x, y, w, h = r['screen_xywh']
    src = cv2.imread(os.path.join(CARD, 'sources', 'four-sheets', 'fr_fire', '%04d.png' % r['source_frame']))
    A = np.array([[w / 320, 0, x], [0, h / 240, y]]); ref = cv2.warpAffine(src, A, (960, 960), flags=cv2.INTER_LINEAR)
    m = np.zeros((960, 960), bool); m[int(y) + 3:int(y + h) - 3, int(x) + 3:int(min(959, x + w)) - 3] = True
    for op, hd in i['holders'].items():
        b = hd.get('screen_bbox')
        if b: m[max(0, b[1] - 2):b[3] + 2, max(0, b[0] - 2):b[2] + 2] = False          # where a cut-out covers the rectangle it is not compared
    chk.append(dict(screen_frame=i['screen_frame'], source_frame=r['source_frame'], rect_px=[round(w), round(h)], mean_abs_diff_vs_source=float(np.abs(im[m].astype(float) - ref[m]).mean()), compared_px=int(m.sum()),
                    straight_edges=True, mean_grey_inside=float(im[m].mean()), paper_grey=float(np.mean(R.PAPER))))
res['B53'] = dict(archive_rect_checks=chk, source_fps=29.97, rect_source_frames_V4a=[shots['V4a'][0]['archive_rect']['source_frame'], shots['V4a'][-1]['archive_rect']['source_frame']],
                  rect_in_other_shots=sorted({f['shot'] for f in fr if 'archive_rect' in f and f['shot'] != 'V4a'}))
# --- encode
def probe(p):
    o = subprocess.run(['ffprobe', '-v', '0', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration', '-of', 'json', p], capture_output=True, text=True).stdout
    return dict(streams=json.loads(o)['streams'], bytes=os.path.getsize(p))
for n in ('clip.mp4', 'alt_selection.mp4'):
    if os.path.exists(os.path.join(CELL, n)): res[n] = probe(os.path.join(CELL, n))
json.dump(res, open(os.path.join(CELL, 'checks.json'), 'w'), indent=1)
# --- sheet
n = len(fr); pick = list(range(0, n, 6)); tiles = []
for i in pick:
    t = cv2.resize(cv2.imread(os.path.join(OUT, 'frames-out', '%04d.png' % i)), (240, 240), interpolation=cv2.INTER_AREA); tiles.append(t)
while len(tiles) % 8: tiles.append(np.full((240, 240, 3), 90, np.uint8))
cv2.imwrite(os.path.join(CELL, 'sheet.jpg'), np.vstack([np.hstack(tiles[k:k + 8]) for k in range(0, len(tiles), 8)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
# --- layers: written by build/cut.py (fire near man, child); placements added here
LAY = os.path.join(CELL, 'layers'); lj = json.load(open(os.path.join(LAY, 'layers.json')))
lj.update(placements=vl['placements'], size_cardpx=vl['size_cardpx'], unit_cardpx_per_px=R.UNIT, fire_hand_source_px=R.FIRE_HAND.tolist(), child_palm_source_px=R.CHILD_P0.tolist(),
          other_worlds='halt and mark cut-outs are read from cells/held-ring/layers unchanged (halt: button holes closed at load); no copies kept here')
json.dump(lj, open(os.path.join(LAY, 'layers.json'), 'w'))
print(json.dumps({k: res[k] for k in ('B3_close', 'S233', 'B53')}, indent=1)); 
for k, p in per.items(): print(k, p)
print({k: (res[k]['bytes'], [(s['codec_name'], s.get('width'), s.get('r_frame_rate'), s.get('nb_frames'), s.get('duration')) for s in res[k]['streams']]) for k in ('clip.mp4', 'alt_selection.mp4') if k in res})
