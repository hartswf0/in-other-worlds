"""S005: replays the choice from records/switchboard.json ALONE (no footage, no capture.json, no run.json).
Prints the branch graph, the tally per frame and the trigger frame of each branch as JSON."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__))
sw=json.load(open(os.path.join(HERE,'..','records','switchboard.json')))
T=sw['rule']['threshold']; hold=sw['rule']['hold_frames']; voters={v['pseudonym'] for v in sw['voters']}
assert T==len(voters)//2+1
out={'graph':{b:[sw['segment_id'],t['to']] for b,t in sw['transitions'].items()}}
for b,ballots in sw['ballots_per_film_frame'].items():
    run=0; trig=None; tally=[]
    for k,bl in enumerate(ballots):
        n=None if bl is None else len(set(bl)&voters); tally.append(n)
        run=run+1 if (n is not None and n>=T) else 0
        if run>=hold and trig is None: trig=k
    to=sw['transitions']['OPEN' if trig is not None else 'SHUT']['to']
    out[b]={'trigger_film_frame':trig,'resolves_to':to,'segment_exists':to in sw['segments'],'max_tally':max(t for t in tally if t is not None),'frames':len(tally)}
print(json.dumps(out))
