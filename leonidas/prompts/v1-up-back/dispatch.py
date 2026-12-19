"""Print Leonidas orders and check user-supplied receipts. Standard library only."""
import argparse,json,re
from pathlib import Path
root=Path(__file__).resolve().parent
jobs=[json.loads(x) for x in (root/'jobs.jsonl').read_text(encoding='utf8').splitlines()]
by_id={j['id']:j for j in jobs}
fields={'Observe':['interval','evidence','uncertainty'],'Build':['build','seed','variable','units','trace','paired_replays'],'Challenge':['order','values','counterexample','verdict','evidence']}
def validate():
 if len(jobs)!=300 or len(by_id)!=300:raise ValueError('Expect 300 distinct orders')
 for i,j in enumerate(jobs):
  prev=[] if i%3==0 else [jobs[i-1]['id']]
  if j['id']!='L-%03d'%(i+1) or j['trial']!='%03d'%(i//3+1) or j['depends']!=prev or j['role']!=list(fields)[i%3]:raise ValueError('Incorrect assignment '+j['id'])
 if len(set(j['url'].split('&')[0] for j in jobs))!=100:raise ValueError('Expected 100 distinct trials')
def receipts(path):
 done={}
 if not path.exists():return done
 for f in sorted(path.glob('*.json')):
  x=json.loads(f.read_text(encoding='utf8'))
  k=f.stem
  if k not in by_id or x.get('id')!=k:raise ValueError('Unknown receipt '+f.name)
  j=by_id[k];role=j['role']
  necessary=['worker','status']
  if x.get('status')=='complete':necessary+=fields[role]
  elif x.get('status')=='inconclusive' and role=='Observe':necessary+=['evidence','uncertainty']
  elif x.get('status')=='blocked':necessary+=['reason']
  else:raise ValueError('Invalid status '+k)
  for key in necessary:
   if not isinstance(x.get(key),str) or not x[key].strip():raise ValueError(k+' needs text for '+key)
  for dep in j['depends']:
   if dep not in done or done[dep]['status']=='blocked':raise ValueError('Missing prerequisite '+dep)
   if role=='Challenge' and done[dep]['worker'].strip().casefold()==x['worker'].strip().casefold():raise ValueError('Independent critic required for '+k)
  done[k]=x
 return done
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('command',choices=['check','next','order','template'])
 p.add_argument('id',nargs='?')
 p.add_argument('--team',choices=sorted(set(j['team'] for j in jobs)))
 p.add_argument('--limit',type=int,default=6)
 p.add_argument('--receipts',type=Path,default=root/'receipts')
 a=p.parse_args();validate();done=receipts(a.receipts)
 ready=[j for j in jobs if j['id'] not in done and all(k in done and done[k]['status']!='blocked' for k in j['depends'])]
 if a.command=='check':
  print('300 orders / 100 trials / 10 teams')
  print('   '.join(f"{sum(x['status']==s for x in done.values())} {s}" for s in ['complete','inconclusive','blocked']))
  print(len(ready),'ready,',300-len(ready)-len(done),'waiting')
 elif a.command=='next':
  priorities='050 072 022 045 063 001 002 021 051 054 092'.split()
  ready.sort(key=lambda j:(priorities.index(j['trial']) if j['trial'] in priorities else int(j['trial'])+20))
  print('\n'.join(j['id']+'  '+j['team']+'  '+j['role']+'  '+j['url'] for j in [r for r in ready if not a.team or r['team']==a.team][:max(0,a.limit)]))
 else:
  if a.id not in by_id:p.error('Use an order ID such as L-148')
  j=by_id[a.id]
  if a.command=='template':print(json.dumps(dict(id=j['id'],worker='',status='complete',**{k:'' for k in fields[j['role']]}),indent=2))
  else:
   print(j['prompt'])
   print('\nPrerequisites',', '.join(j['depends']) or 'none')
   if j['role']=='Build' and j['depends'][0] in done:print(json.dumps(done[j['depends'][0]],ensure_ascii=False))
   if j['role']=='Challenge' and j['depends'][0] in done:print('Blind pair',done[j['depends'][0]].get('paired_replays','missing'))
   print('\n'+(root/'master.md').read_text(encoding='utf8'))
if __name__=='__main__':
 try:main()
 except (ValueError,KeyError,OSError) as e:raise SystemExit(str(e))
