"""S017 Event Score Repertoire. A registry of this film's wordless event scores and their realisations.
Typed records: score (card id, wording, variant notes), realisation (id, score id, source witness, frame range, material choices, gaps, evidence).
Rules enforced here (the test): every score has >= 1 realisation with source, frame range and stated gaps; ids are unique;
competing realisations are appended, never merged; the two realisations of 'open for no one' are diffed field by field.
The score is a record. It is never drawn on screen. Writes records/score_registry.json."""
import json,os,hashlib
from common import *
run=json.load(open(os.path.join(CELL,'records','run_film.json'))); L=run['frames']
def rng(shot): 
    n=[l['n'] for l in L if l['shot']==shot]; return [min(n),max(n)]
A='via movingimagearchive.com'
SCORES=[
 {'id':'SC1','wording':'knock','note':'for one performer and a shut wall'},
 {'id':'SC2','wording':'raise arms','note':'for those who were watching'},
 {'id':'SC3','wording':'slide the wall','note':'from the side that owns it'},
 {'id':'SC4','wording':'come in','note':'for anyone'},
 {'id':'SC5','wording':'open for no one','note':'no one asks; no one comes'},
 {'id':'SC6','wording':'walk through','note':'in by one gap; the other stays'},
]
REAL=[
 {'id':'R1','score':'SC1','cell':'c1-knock','source':{'title':'Door to Heaven, The (1941)','clip':'9199c819','author':A},'source_frames':'about f40-f400 (plan.json; see cells/c1-knock/ledger.json)','film_frames':'72-336 (build/timeline.json)',
  'material_choices':'a man cut out frame by frame; green paper wall that flexes on measured blows; hand-made knock sound','gaps':'the fist pounding at film frames about 170-200 gave no measured blows (c1 amendment 5); source is silent','evidence':'attributed from another cell\'s records, not re-measured here'},
 {'id':'R2','score':'SC2','cell':'c2-show-of-hands','source':{'title':'Space Ship Takeoff, a Technical Fantasy (1937)','clip':'07a81b62','author':A},'source_frames':'f130-f598 in three ranges (c2 amendments 3, 4)','film_frames':'336-600 (cell boundary in build/timeline.json)',
  'material_choices':'silhouettes by luminance matte; two cuts down the wall in step with raised arms','gaps':'rights not checked; a raised arm in silhouette can be misread (c2 amendments 1, 2); five voters, not the hall','evidence':'attributed from another cell\'s records, not re-measured here'},
 {'id':'R3','score':'SC3','cell':'c3-slide','source':{'title':'Let Yourself Go (1940)','clip':'46874a7c','author':A},'source_frames':'f52-f125, shown mirrored','film_frames':'600-732 as delivered (132 frames)',
  'material_choices':'boy cut out by traced keys and GrabCut; paper panel on streams/push1.json','gaps':'his hands are on the trailing edge only from f88; first 51 source frames unused (c3 amendments 2, 4)','evidence':'attributed from another cell\'s records, not re-measured here'},
 {'id':'R4','score':'SC4','cell':'c4-another-comes-in','source':{'title':'several: see cells/c4-another-comes-in/registry/cast_manifest.json','clip':'6a336c56, 814e3e9c, a267fee7, and others','author':A},'source_frames':'see that registry','film_frames':'cell 4 (36-49 s planned)',
  'material_choices':'one plate, recast three times','gaps':'cell 4 was not finished when this registry was written: this realisation is a pointer, not a witness','evidence':'unknown'},
 {'id':'R5a','score':'SC5','cell':'c5-second-gap','level':'wall','source':{'title':'Let Yourself Go (1940)','clip':'46874a7c','author':A},'source_frames':'f150-f252, not mirrored','cell_frames':rng('wall'),
  'stream':'streams/push2.json (trailing edge of the real panel)','performer':'the boy, in frame','set':'green paper wall, inside camera','skin':'paper panel 494 px wide, plus a 150 px paper leaf whose cut edge is at the tracked leading pole (lead_src_px)',
  'material_choices':'boy cut out (7 traced keys, flow, GrabCut, hand-stated rules, hand-traced arm f185-193 and fist f212-219); rigid paper panel and leaf; sync sound of the clip; then 52 frames of the same wall with nobody (hold shot)','gaps':'the real panel folds, the paper one is two rigid sheets; he stands in front of part of the opening while he is in frame; 1.7 s of footage with the opening at least half open and him in frame (the source cuts), then 2.2 s with nobody','evidence':'measured (records/proofs.json)'},
 {'id':'R5b','score':'SC5','cell':'c5-second-gap','level':'plan','source':{'title':'Let Yourself Go (1940)','clip':'46874a7c','author':A},'source_frames':'f172-f232 (stream only; no picture from the clip)','cell_frames':rng('plan'),
  'stream':'streams/push2.json (same stream)','performer':'none in frame','set':'the card\'s ring from above (build/ring.py)','skin':'left gap piece of the ring',
  'material_choices':'displacement = stream travel x 1.6; no hands; the right gap is already open and its piece gone, only the left piece moves','gaps':'the push is seen twice (wall level, then plan): a replay of the same event on another set, not a second event; push1 is not replayed in this cell (c3 shows it; a records-only replay from a hashed copy is measured in records/proofs.json)','evidence':'measured (records/proofs.json)'},
 {'id':'R6','score':'SC6','cell':'c5-second-gap','source':{'title':'Third Avenue El','clip':'14c8b94b','author':A},'source_frames':'f0-f23, turned a quarter turn','cell_frames':rng('walk'),
  'material_choices':'man cut out frame by frame (colour rules + GrabCut) with his cast shadow kept; slid across the plan as a cut-out on a table at his measured walking speed','gaps':'24 frames (one stride cycle) repeated about 3.6 times; the seam 23 to 0 is measured in proofs.json and is larger than an ordinary step; frame 16 carries a scrap of step edge; on frames 17-23 the head is a small disc of source pixels placed from the collar','evidence':'measured (records/proofs.json)'},
]
# ---- tests
ids=[r['id'] for r in REAL]; assert len(ids)==len(set(ids)),'identity collision'
by={s['id']:[r for r in REAL if r['score']==s['id']] for s in SCORES}
tests={'every_score_has_realisation_with_source_frames_gaps':all(len(v)>=1 and all(r.get('source') and (r.get('source_frames')) and r.get('gaps') for r in v) for v in by.values()),
       'realisations_per_score':{k:len(v) for k,v in by.items()}}
a,b=by['SC5']; keys=sorted(set(a)|set(b)); diff={k:[a.get(k),b.get(k)] for k in keys if a.get(k)!=b.get(k)}; same=[k for k in keys if a.get(k)==b.get(k)]
tests['open_for_no_one']={'realisations':[a['id'],b['id']],'identical_fields':same,'differing_fields':sorted(diff),'diff':diff,
   'same_stream':a['stream'].split(' ')[0]==b['stream'].split(' ')[0],'same_source_clip':a['source']==b['source']}
quarantine=[r['id'] for r in REAL if r['evidence']=='unknown']
out={'scion':'S017 Event Score Repertoire','where':'records only; no score is drawn on screen','scores':SCORES,'realisations':REAL,'tests':tests,'quarantined_unwitnessed':quarantine,
     'open_question':'Which omissions or additions alter possible performances? Here: leaving out "no one comes" would let SC5 be realised by SC3; the plan realisation shows SC5 can be performed with no performer in frame.'}
s=json.dumps(out,indent=1); out['sha1']=hashlib.sha1(s.encode()).hexdigest()
json.dump(out,open(os.path.join(CELL,'records','score_registry.json'),'w'),indent=1)
print(json.dumps({k:v for k,v in tests.items() if k!='open_for_no_one'}),tests['open_for_no_one']['differing_fields'],quarantine)
