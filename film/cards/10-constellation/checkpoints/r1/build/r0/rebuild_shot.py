#!/usr/bin/env python3
"""rebuild_shot.py (B54 / S183): rebuilds the film's last wide shot (SHOT-W-card-framing, 36 frames) from ledger.json alone:
for each frame the ledger gives the band nodes, the camera, and per layer the cut-out file, its hash and its 2x3 matrix.
Nothing is read from the scene package or the cell renderer. Each rebuilt frame is compared by hash with the hash recorded at
the film render, and with the frame decoded from film.mp4 (lossy, so a mean difference is reported). Writes build/rebuild_check.json."""
import numpy as np, json, os, sys, subprocess, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
import stagecam as SC
L = json.load(open(f'{CARD}/ledger.json')); shot = [n for n in L['nodes'] if n['id'] == 'SHOT-W-card-framing'][0]; ids = {n['id'] for n in L['nodes']}
out = dict(shot=shot['id'], frames=len(shot['frames']), parents_present=all(p in ids for p in shot['parents']), per_frame=[])
for rec in shot['frames']:
    img = SC.composite(rec); h = hashlib.sha256(img.tobytes()).hexdigest()[:16]
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'{CARD}/film.mp4', '-vf', f"select=eq(n\\,{rec['film_frame']})", '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'])
    enc = np.frombuffer(raw, np.uint8).reshape(960, 960, 3)
    out['per_frame'].append(dict(film_frame=rec['film_frame'], sim_frame=rec['sim_frame'], layers=len(rec['layers']), hash_equal=h == rec['frame_sha256_16'], mean_abs_diff_vs_encoded=round(float(np.abs(img.astype(int) - enc).mean()), 3)))
out['all_hash_equal'] = all(p['hash_equal'] for p in out['per_frame']); out['max_mean_abs_diff_vs_encoded'] = max(p['mean_abs_diff_vs_encoded'] for p in out['per_frame'])
json.dump(out, open(f'{HERE}/rebuild_check.json', 'w'), indent=1); print({k: v for k, v in out.items() if k != 'per_frame'})
