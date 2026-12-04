"""S212: write the predictions BEFORE any hypothesis is run. Refuses to overwrite: the first timestamp stands."""
import json, os, time, hashlib
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); p = os.path.join(C, 'predictions.json')
if os.path.exists(p): raise SystemExit('predictions.json exists (written %s); not overwritten' % json.load(open(p))['written_utc'])
pred = dict(written_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), written_unix=time.time(),
 band_py_sha256=hashlib.sha256(open(os.path.join(C, 'band.py'), 'rb').read()).hexdigest(),
 note='Written by the maker from hand estimates before band.py or any hypothesis was executed even once. Parameters at this moment: G 0.8, EA0 800, EA1 4000, H1 400, FOOT_FORCE 120, DAMP 0.10.',
 intervention=dict(id='I1', what='one foot load on the top line', load_x=171.0, force='ramp 0 to FOOT_FORCE over 40 frames, hold 80, ramp to 0 over 12, free 100', foot_target='descends 0.42 world px per frame from 6 px above the resting line, to 30 px below it'),
 predicted={
  'H1 picture': dict(line_displacement_px='0 (exactly; nothing in the program reads the foot)', foot='passes through; ends 30 px below the resting line', after_release='unchanged'),
  'H2 slack cord': dict(line_displacement_px='more than 30 at the end of the hold and still falling at more than 0.1 px per frame', foot='rides the line down without limit inside the window', after_release='stays down: paid-out cord does not come back'),
  'H3 band, tension 0': dict(line_displacement_px='bounded, about 14 (hand estimate from a V of two elastic limbs: 12 to 17)', foot='stops with the line; last 20 hold frames change under 0.2 px', after_release='returns to SLACK within 0.5 px after some swings'),
  'H3 band, tension 1': dict(line_displacement_px='bounded, about 3.4 (F a b / (H L) for a taut string: 2.5 to 4.5)', foot='stops with the line', after_release='returns to CARD within 0.5 px'),
  'rest': 'all three programs give the same top and bottom polylines before the load, within 0.5 world px (H1 and H2 exactly SLACK; H3 at tension 0 SLACK by calibration)'})
json.dump(pred, open(p, 'w'), indent=1); print('predictions written', pred['written_utc'])
