"""Measured checks on the rendered frames + contact sheet + silent textless strip. Appends 'measured' to ../proof.json."""
from common import *
import stage, hashlib
FRD = os.path.join(SRC, 'frames-scene'); tr = json.load(open(os.path.join(CELL, 'trace.json'))); tl = tr['timeline']; lg = tr['frames']; P = json.load(open(os.path.join(CELL, 'proof.json')))
im = [cv2.imread(os.path.join(FRD, '%04d.png' % f)) for f in range(288)]
h = [hashlib.md5(i.tobytes()).hexdigest() for i in im]
yy, xx = np.mgrid[0:960, 0:960]; disc = (xx - stage.DISC_C[0]) ** 2 + (yy - stage.DISC_C[1]) ** 2 < (stage.DISC_R - 3) ** 2
wide = [f for f in range(288) if lg[f]['shot'] == 'wide']; ref = im[wide[0]][disc].astype(int)
runs = max(len(list(g)) for k, g in __import__('itertools').groupby(h))
balk = range(tl['app1'], tl['stand']); fwd = range(tl['app1'], tl['rock'])
close = [l for l in lg if l['shot'] == 'close']
M = dict(frames=288, distinct_frames=len(set(h)), longest_run_of_identical_frames=runs,
         disc_max_abs_diff_across_wide_frames=int(max(np.abs(im[f][disc].astype(int) - ref).max() for f in wide)), disc_pixel_std=float(im[wide[0]][disc].std(0).max()),
         disc_colour_bgr=[int(v) for v in np.median(ref, 0)], wide_frames=len(wide), close_frames=len(close),
         balk_distinct_frames_forward=len(set(h[f] for f in fwd)), balk_distinct_frames_total=len(set(h[f] for f in balk)), balk_distinct_sprites=len(set(lg[f]['body'] for f in balk)),
         close_body_len_px=dict(min=min(l['drawn_len'] for l in close), max=max(l['drawn_len'] for l in close), flight_min=min(l['drawn_len'] for l in close if l['act'] == 'flight')),
         max_filled_diving_bodies=max(l['filled_diving_bodies'] for l in lg), max_photographic_figures=max(l['filled_diving_bodies'] + l['waiting_photographs'] for l in lg),
         shown_joins=[dict(join=j, dist=d, under_threshold=bool(d < P['S064']['threshold'])) for j, d in zip(['%s>%s' % (a, b) for a, b in zip(P['S064']['shown_lines'], P['S064']['shown_lines'][1:])], P['S064']['shown_join_distances'])],
         boys_on_screen_in_dive=sorted(set(l['body'][0] for l in lg if l['frame'] >= tl['app2'])), ring_frame_local=tl['ring'], splash_frame_local=tl['splash'],
         entry_x_world=json.load(open(os.path.join(CELL, 'engine.json')))['entry'][P['S064']['shown']], disc_centre_x=stage.DISC_C[0])
P['measured'] = M; json.dump(P, open(os.path.join(CELL, 'proof.json'), 'w'), indent=1)
def sheet(fs, cols, path, sz=320, label=True):
    t = []
    for f in fs:
        a = cv2.resize(im[f], (sz, sz), interpolation=cv2.INTER_AREA)
        if label: cv2.putText(a, str(f), (6, 18), 0, 0.5, (40, 137, 191), 1, cv2.LINE_AA)
        t.append(a)
    while len(t) % cols: t.append(np.full_like(t[0], 255))
    cv2.imwrite(path, np.vstack([np.hstack(t[i:i + cols]) for i in range(0, len(t), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
sheet(list(range(0, 288, 9)), 8, os.path.join(CELL, 'sheet.jpg'))
sheet([tl['app2'], tl['app2'] + 8, tl['takeoff2'], tl['takeoff2'] + 10, tl['takeoff2'] + 20, tl['flight'], tl['flight'] + 5, tl['flight'] + 10, tl['entry'] + 2, tl['entry'] + 9, tl['wide'], tl['wide'] + 3, tl['splash'] + 6, tl['ring'] + 12], 7, os.path.join(CELL, 'strip_dive_silent.jpg'), 400, False)
sheet([0, tl['app1'] + 6, tl['takeoff1'], tl['takeoff1'] + 8, tl['rock'], tl['rock'] + 6, tl['rock'] + 12, tl['back'] + 4, tl['back'] + 12, tl['approach_back'] + 4, tl['approach_back'] + 12, tl['stand'] + 4], 6, os.path.join(CELL, 'strip_balk_silent.jpg'), 400, False)
print(json.dumps(M, indent=0))
