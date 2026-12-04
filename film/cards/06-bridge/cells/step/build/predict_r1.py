"""S212, repair round r1: predictions for the RIGID-SOLE collider, written BEFORE the collider exists in band.py.
Refuses to overwrite. The hash recorded is band.py as it stood (r0, no collider); proof.py records the hash of the final file."""
import json, os, time, hashlib
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); p = os.path.join(C, 'predictions_r1.json')
if os.path.exists(p): raise SystemExit('predictions_r1.json exists; not overwritten')
json.dump(dict(written_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), written_unix=time.time(),
 band_py_sha256_before_collider=hashlib.sha256(open(os.path.join(C, 'band.py'), 'rb').read()).hexdigest(),
 note='Written by the maker by hand before one line of the rigid-sole collider was written or run. Parameters carried from r0 and NOT to be retuned: G 0.8, EA0 250, EA1 4000, FOOT_FORCE 120, DAMP 0.06. EA0 250 and the 12.5 px abort were set by hand in r0 so that the step fails; that is tuning and stays disclosed.',
 intervention=dict(id='I2', what='a rigid shoe (the sole profile of the cut-out, toe at world x 180, about 18 px long) is set on the top line and loaded at the ankle (11 px behind the toe) with a ramp 0.05 to 1.0 x FOOT_FORCE over 60 frames; the shoe is free in height and pitch, the cord may not pass above the sole',
                   player_rule='abort (release) 3 frames after the ankle has gone down more than 12.5 px since touch, if full weight is not yet on'),
 predicted={
  'H1 picture': 'no contact, line displacement exactly 0, the foot goes through to the reach limit',
  'H2 slack cord': 'contact; the abort fires earlier than in H3 or within 5 frames of it; the line is left more than 1 px low for good',
  'H3 band, tension 0': dict(abort='fires: ankle sink passes 12.5 px before frame 60 of the ramp (hand estimate of full-weight sink 13 to 18 px, deeper at the heel than under the old spread load of 14.7)',
                             pitch_at_release_deg='+2 to +16, toe down (moment balance: heel reaction 0.61 F against a steep short left limb, toe 0.39 F against a long shallow right limb gives sin p about 0.16)',
                             contact='the cord lies along the sole: paper gap under 6 screen px (0.28 world px) along at least 70 percent of the sole in bear, sink and release. I am least sure of this one: the cut-out sole is not straight.',
                             after_release='line back within 0.5 px of SLACK inside 60 frames'),
  'H3 band, tension 1': 'same player bears full weight; no abort; ankle sink 1.0 to 2.5 px'}), open(p, 'w'), indent=1)
print(open(p).read()[:200])
