"""Local work-order selector. No network and no automatic API charges."""
import argparse,json,pathlib
p=argparse.ArgumentParser()
p.add_argument('--phase', choices=['pilot','expansion','all'],default='pilot')
p.add_argument('--company')
p.add_argument('--trial',type=int)
p.add_argument('--order')
p.add_argument('--ready',action='store_true',help='Hide tasks whose prerequisites have not been accepted')
p.add_argument('--accepted',type=pathlib.Path,help='JSON array of independently accepted task IDs')
p.add_argument('--jsonl',action='store_true')
a=p.parse_args()
jobs=[json.loads(l) for l in pathlib.Path(__file__).with_name('queue.jsonl').read_text(encoding='utf8').splitlines()]
done=set(json.loads(a.accepted.read_text())) if a.accepted else set()
assert done<={j['id'] for j in jobs},'Unknown order'
assert all(set(j['dependencies'])<=done for j in jobs if j['id'] in done),'Missing prerequisite'
for j in jobs:
 if j['id'] in done:continue
 if not (a.order or a.trial or a.company) and a.phase!='all' and j['phase']!=a.phase:continue
 if a.order and j['id']!=a.order:continue
 if a.trial and int(j['trial'])!=a.trial:continue
 if a.company and j['company']!=a.company.upper():continue
 if a.ready and not set(j['dependencies'])<=done:continue
 if a.ready and j['phase']=='expansion' and any(x['phase']=='pilot' and x['id'] not in done for x in jobs):continue
 print(json.dumps(j,ensure_ascii=False) if a.jsonl else j['prompt'])
