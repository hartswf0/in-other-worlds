#!/usr/bin/env python3
"""S091 Forking History Machine: both branches from one snapshot, as typed records, and a consistency probe.
Reads trace.json (the executed state). Writes fork.json. No claim is made about the 1941 text; it was not retrieved."""
import json, os, hashlib
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tr=json.load(open(os.path.join(CELL,'trace.json')))
def branch(name, hidden):
    fr=[f for f in tr['frames'] if f['section']==name]; fo=tr['first_overlap_frame'][name]
    ev=[]; prev=None
    def E(n,prop,val=True,**k): ev.append({'id':'%s.e%02d'%(name,len(ev)),'n':n,'proposition':prop,'value':val,**k})
    for f in fr:
        n=f['n']; op=f['op'].split('(')[0]
        if n==0: E(n,'boy_stares_at_disc')
        if op=='SLIDE': E(n,'ring_slides',dx=round(f['ring_cx']-prev['ring_cx'],2),ring_cx=f['ring_cx'])
        if op=='SNAP': E(n,'ring_snaps_to_registration',dx=round(f['ring_cx']-prev['ring_cx'],2),ring_cx=f['ring_cx'])
        if prev and f['contact']!=prev['contact']: E(n,'boy_plants_foot',contact=f['contact'])
        if n==fo:
            E(n,'first_contact_ring_disc'); E(n,'lens_open',f['lens_area']>0); E(n,'rim_lost_under_disc',f['lens_area']==0)
            E(n,'sound_cut_to_silence',name=='B')
        if prev and prev['boy_in_lens_frac']<1 and f['boy_in_lens_frac']>=0.999: E(n,'boy_wholly_in_lens_not_shown')
        if prev and prev['phase']!='drop' and f['phase']=='drop': E(n,'boy_drops_arms',shown=f['boy_in_lens_frac']<0.999)
        prev=f
    E(len(fr)-1,'held_pose_end')
    rel=[{'a':a['id'],'rel':'before' if a['n']<b['n'] else 'simultaneous','b':b['id']} for a,b in zip(ev,ev[1:])]
    def ws(f): return {'n':f['n'],'ring_cx':f['ring_cx'],'disc_transform':f['disc_transform'],'boy_src':f['boy_src'],'contact':f['contact'],
                       'lens_open':f['lens_area']>0,'lens_area':f['lens_area'],'boy_shown_px':round(f['boy_photo_px']+f['boy_contour_px'],1),'frame_sha256':f['sha256']}
    return {'branch':name,'branch_condition':{'variable':'ring_in_front','value':hidden,'read_by':['compositor','sound'],'not_read_by':['simulation']},
            'events':ev,'temporal_relations':rel,'world_states':{'fork':ws(fr[0]),'before_first_contact':ws(fr[fo-1]),'first_contact':ws(fr[fo]),'end':ws(fr[-1])},
            'narrative_witness':{'film_frames':[fr[0]['g'],fr[-1]['g']],'frame_sha256_list_sha256':hashlib.sha256(''.join(f['sha256'] for f in fr).encode()).hexdigest()},
            '_frames':fr,'_fo':fo}
A=branch('A',False); B=branch('B',True)
strip=lambda e:{k:v for k,v in e.items() if k!='id'}
preA=[strip(e) for e in A['events'] if e['n']<A['_fo']]; preB=[strip(e) for e in B['events'] if e['n']<B['_fo']]
lo=lambda X:[e['value'] for e in X['events'] if e['proposition']=='lens_open']
probe={
 'P1_same_snapshot':A['world_states']['fork']==B['world_states']['fork'],
 'P2_events_before_first_contact_identical':preA==preB and len(preA)>0,
 'P2b_frames_before_first_contact_identical':[f['sha256'] for f in A['_frames'][:A['_fo']]]==[f['sha256'] for f in B['_frames'][:B['_fo']]],
 'P3_first_contact_at_same_time':A['_fo']==B['_fo'],
 'P4_lens_open_mutually_exclusive':lo(A)==[False] and lo(B)==[True],
 'P5_no_frame_of_A_has_lens_open':all(f['lens_area']==0 for f in A['_frames']),
 'P6_every_frame_of_B_from_contact_has_lens_open':all(f['lens_area']>0 for f in B['_frames'][B['_fo']:]),
 'P7_histories_never_reconverge':all(a['sha256']!=b['sha256'] for a,b in zip(A['_frames'][A['_fo']:],B['_frames'][B['_fo']:])),
 'P8_action_identical_all_the_way':[(f['op'],f['ring_cx'],f['boy_src'],f['contact']) for f in A['_frames']]==[(f['op'],f['ring_cx'],f['boy_src'],f['contact']) for f in B['_frames']],
 'P9_both_branches_kept_in_film':A['narrative_witness']['film_frames'][1]<B['narrative_witness']['film_frames'][0],
 'counts':{'events_before_contact':len(preA),'events_A':len(A['events']),'events_B':len(B['events'])}}
probe['pass']=all(v for k,v in probe.items() if k.startswith('P'))
for X in (A,B): X.pop('_frames'); X.pop('_fo')
json.dump({'snapshot':tr['snapshot'],'branches':[A,B],'consistency_probe':probe,
 'open_question':'What exactly does the narrative claim about mutually incompatible histories? Not answered: the 1941 text was not retrieved.'},
 open(os.path.join(CELL,'fork.json'),'w'),indent=1)
print(json.dumps(probe,indent=1))
