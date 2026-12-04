"""S131 contract, revision r1. contract.json (r0) stays on disk, unchanged and hashed. r1 changes one VALUE (where ring 1 stands relative to the disc) and adds clauses about the pressing event.
Written and hashed before 04_render.py r1 composited any print. The clause texts P1-P8 are carried over verbatim."""
import json, os, hashlib, time
from common import *
p0 = json.load(open(os.path.join(HERE, 'contract.json'))); p = os.path.join(HERE, 'contract-r1.json')
if os.path.exists(p): raise SystemExit('contract-r1.json exists; frozen.')
c = dict(p0); c['revision'] = 'r1'; c['supersedes'] = dict(file='contract.json', sha256=open(os.path.join(HERE, 'contract.sha256')).read().split()[0]); c['written'] = time.strftime('%Y-%m-%dT%H:%M:%S'); c['written_before'] = '04_render.py (r1), 06_test.py (r1)'
c['why_revised'] = 'r0 placed ring 1 at disc + 21.9 px in a rotated direction and called it the measured miss; the critic refused that. r1 takes the exploratory first-rest vector of state/miss.json, unrotated (amendment press-r1). Clauses unchanged; P1 value changed; E1-E3 added.'
for cl in c['must_preserve']:
    if cl['id'] == 'P1': cl['value'] = RING; cl['value_note'] = 'disc centre + (%.1f, %.1f) plan px: exploratory, not preregistered; 1 sd about (%.0f, %.0f) px' % (OFF[0], OFF[1], OFF_SD[0], OFF_SD[1])
    if cl['id'] == 'P7': cl['note'] = 'not automatable; this maker has no means of putting frames before a fresh reader, so P7 stays NOT RUN by the cell; a machine stand-in (what is pixel-identical across all prints) is reported and is not a reader'
c['must_preserve'] += [
 {"id": "E1", "clause": "ring 1 is not visible in plan view before the lid has been lifted from the first pull", "test": "ring core pixels in the first plan frame: 0 % line colour", "kind": "automated"},
 {"id": "E2", "clause": "the first pull is clean: the print lies on its mark (registered result H-hit, 0.75 px, below noise, drawn as zero) and no crescent of paper opens inside the ring", "test": "in the first-pull frame, paper pixels inside the ring's inner edge are only the even gap between disc edge (r 241) and line (r 248): the widest paper gap is under 6 px", "kind": "automated"},
 {"id": "E3", "clause": "the second pull is off its mark by the exploratory vector; the ring crosses the print in full black and the crescent holds paper", "test": "as P1-P3 on the second-pull frame; crescent area over 20000 px", "kind": "automated"},
 {"id": "E4", "clause": "the reader sees why the second pull is off: the lid is shoved while it is down", "test": "silent frame strip to a fresh reader", "kind": "judgement", "note": "not run by the cell"}]
c['may_vary'] += [{"id": "V5", "what": "which prints of the atlas are in the run (panel v3 drops four weakly nameable ones)"}]
json.dump(c, open(p, 'w'), indent=1)
open(os.path.join(HERE, 'contract-r1.sha256'), 'w').write(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '  contract-r1.json\n'); print('ok')
