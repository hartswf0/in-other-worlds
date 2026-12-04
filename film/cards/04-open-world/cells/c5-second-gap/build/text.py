"""S243 Work to Productive Text. The mark as a work; each use of it in this film as a reader action.
Typed records: work, fragment, reader_action, relation, derivative, rights. A traversal is an ordered list of gap events.
Two traversals from the same fragments are kept in separate branches: T1 (taken, rendered, measured) and T2 (not taken, kept).
Test: T1 needs the measured crossing (matte in the gap rectangle for >= 8 frames, then none); T2 must not be rendered (no frame log refers to it).
Writes records/productive_text.json."""
import json,os,hashlib
from common import *
P=json.load(open(os.path.join(CELL,'records','proofs.json'))); run=json.load(open(os.path.join(CELL,'records','run_film.json')))
def sha(p): return hashlib.sha1(open(p,'rb').read()).hexdigest()
work={'id':'W1','what':'card 04, The Open World: the mark (a green ring cut by one band of bare paper)','artifact':'ref/card.png','sha1':sha(os.path.join(CARD,'ref','card.png')),
      'geometry':'ref/geometry.json','rights':'the project\'s own plate (field-atlas/media/V057.webp); attribution kept; original untouched'}
frags=[{'id':'F-upper','of':'W1','what':'upper arc','built_by':'build/ring.py pieces()["upper"]'},{'id':'F-lower','of':'W1','what':'lower arc','built_by':'pieces()["lower"]'},
       {'id':'F-right','of':'W1','what':'right gap piece (absent on the card)','built_by':'pieces()["right"]'},{'id':'F-left','of':'W1','what':'left gap piece (absent on the card)','built_by':'pieces()["left"]'},
       {'id':'F-gapR','of':'W1','what':'right gap: bare paper, card rows 144-166','rect_tight_shot':run['constants']['gap_rect_tight']},{'id':'F-gapL','of':'W1','what':'left gap: bare paper, card rows 144-166'},
       {'id':'F-inside','of':'W1','what':'the inside of the ring: bare paper'}]
c=P['crossing']
actions=[
 {'id':'A1','reader':'the boy (Let Yourself Go, 1940), by way of stream push2 (push1 removed F-right earlier, in cell 3)','verb':'remove','on':['F-left'],'cell_frames':[run['constants']['plan_first'],run['constants']['walk_first']-1],'evidence':'measured','result':'the two gaps of the card exist as places a piece was taken from'},
 {'id':'A2','reader':'the man seen from above (Third Avenue El)','verb':'cross','on':['F-gapR'],'cell_frames':[c['first'],c['last']],'evidence':'measured',
  'measure':{'frames_in_gap':c['frames_with_man_matte_in_gap_rect'],'frames_after_with_overlap':c['frames_after_with_overlap'],'frames_after':c['frames_after']},
  'result':'the sign is used as a place: for %d frames a body is in the gap, and afterwards the gap is paper again'%c['frames_with_man_matte_in_gap_rect']},
 {'id':'A3','reader':'nobody','verb':'leave alone','on':['F-gapL'],'cell_frames':[P['second_opening']['plan_left_gap_clear_from_film_frame'],len(run['frames'])-1],'evidence':'measured','result':'the second gap is never entered'},
]
trav=[{'id':'T1','branch':'taken','events':[['outside'],['in','F-gapR'],['inside','F-inside'],['off frame, inward']],'rendered':True,'action':'A2',
       'reading':'a way in; he is not seen leaving, and the other gap stands open'},
      {'id':'T2','branch':'kept alternative, not taken','events':[['outside'],['in','F-gapR'],['inside','F-inside'],['out','F-gapR'],['outside']],'rendered':False,
       'reading':'a visit: in by one gap and back out by the same; the second gap would then be unused by construction rather than by anyone\'s choice',
       'why_not_taken':'only 24 usable frames of the walker, all walking one way; turning the cut-out round on the table mid-walk would be an invented action',
       'what_it_would_need':'footage of the same man from above walking the other way, or an honest table-turn shown as such'}]
rel=[{'from':'A2','to':'W1','type':'uses (turns a picture of a gap into the use of a gap; operative mark 76)'},{'from':'A1','to':'A2','type':'makes possible'},
     {'from':'T2','to':'T1','type':'counterexample kept beside the taken branch; not merged'},{'from':'A3','to':'F-gapL','type':'holds open without filling (operative mark 62)'}]
der=[{'id':'D1','of':'W1','what':'cells/c5-second-gap/clip.mp4, frames %d-%d (tight plan with the crossing)'%(run['constants']['walk_first'],run['constants']['walk_first']+run['constants']['n_walk']-1)+'','from_fragments':['F-upper','F-lower','F-gapR'],'from_actions':['A2']},
     {'id':'D2','of':'W1','what':'clip.mp4 last 24 frames: the ring, two gaps, nobody','from_fragments':['F-upper','F-lower','F-gapR','F-gapL','F-inside'],'from_actions':['A1','A3']}]
tests={'T1_crossing_measured':c['frames_with_man_matte_in_gap_rect']>=8 and c['frames_after_with_overlap']==0,
       'T2_in_records_and_not_rendered':(not trav[1]['rendered']) and all('T2' not in json.dumps(l) for l in run['frames']),
       'original_untouched_sha1':work['sha1']}
json.dump({'scion':'S243 Work to Productive Text','work':work,'fragments':frags,'reader_actions':actions,'traversals':trav,'relations':rel,'derivatives':der,'tests':tests,
  'limits':'Barthes\'s essay was not read here (no edition was fetched); "work" and "Text" are used only as this record defines them. One maker wrote both the graph and the film: the correlated blind spot stands.',
  'open_question':'Which operations distinguish work from Text? In this record: remove, cross, leave alone. Retrieval or display of the mark is not counted as an action.'},
  open(os.path.join(CELL,'records','productive_text.json'),'w'),indent=1)
print(tests)
