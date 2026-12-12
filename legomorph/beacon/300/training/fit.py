"""Build the in-browser backoff model and a whole-kit holdout report.
Usage: python3 fetch_corpus.py then python3 fit.py . The source manifest includes the exact Git blob IDs.
No network, libraries or training service needed once the sources are present.
"""
from pathlib import Path
from collections import Counter,defaultdict
import json, re, hashlib, math
import os
os.chdir(Path(__file__).parent)
Path('pub').mkdir(exist_ok=True)
data=lambda k:json.load(open('build/'+k+'.json'))
cat=data("catalog")
aliases={'3023':'3023b','3070':'3070b','3068':'3068b','3069':'3069b','3068a':'3068b','3069a':'3069b','3070a':'3070b','4032':'4032a','3062':'3062b'}
test_ids={item['file'].split('.')[0].split('-')[0] for item in json.load(open('corpus.json')) if item['split']=='holdout'}
def read(f):
 # Delimit models on FILE. A .dat definition contains primitive references, never training data.
 raw=f.read_text().replace('\r','')
 num=0;seqs=[]
 for k,section in enumerate(re.split(r'(?im)^0\s+FILE\s+',raw)):
  lines=section.splitlines()
  if not lines or k and not lines[0].strip().lower().endswith(('.ldr','.mpd')):continue
  if not k: # Some packed main models also contain LDConfig.ldr
   if re.search(r'(?im)^0 (?:Name:\s+.*\.dat|!LDRAW_ORG (?:Part|Subpart|Primitive))',section):continue
  seq=[]
  for line in lines:
   p=line.split(maxsplit=14)
   if len(p)!=15 or p[0]!='1' or not p[-1].lower().endswith('.dat'):continue
   n=p[-1].lower().replace('\\','/').removeprefix('parts/')[:-4]
   num+=1;n=aliases.get(n,n)
   if n not in cat:continue
   seq.append((n,p[1],*map(float,p[2:14])))
  if seq:seqs.append(seq)
 return num,seqs
def heads(seq):
 for i in range(1,len(seq)):
  yield seq[i-2][0] if i>1 else '_',seq[i-1][0],seq[i][0]
def box(p):
 n,c,x,y,z,a,b,r,d,e,f,g,h,i=p;v=cat[n];u,o,w=v["offset"]
 if e!=1 or b or f or d or h or abs(a)+abs(r)!=1:return
 return ((x+a*u+r*w)/20,(-y-o)/8,(z+g*u+i*w)/20,v['d'] if r else v['w'],v['w'] if r else v['d'],v['h'])
def train(sources):
 prior=Counter();bi=defaultdict(Counter);tri=defaultdict(Counter);support=defaultdict(Counter);inks=defaultdict(Counter)
 for seq in sources:
  seen=defaultdict(list)
  for p in seq:
   n,c=p[:2];prior[n]+=1
   if c.isdigit() and c!='16':inks[n][c]+=1
   b=box(p)
   if b:
    x,y,z,w,d,h=b
    for t,xx,zz,ww,dd in seen[y]:
     if abs(xx-x)*2<w+ww and abs(zz-z)*2<d+dd and cat[t]['up']:support[t][n]+=1
    seen[y+h].append((n,x,z,w,d))
  for a,b,c in heads(seq):
   bi[b][c]+=1
   if a!='_':tri[a+' '+b][c]+=1
 return dict(prior=prior,bi=bi,tri=tri,support=support,ink={k:t.most_common(1)[0][0] for k,t in inks.items()})
# Fit a candidate scorer from out-of-fold predictions. All rows from one kit
# stay together. Holdouts are not used for feature estimation or optimisation.
import numpy as np
from sklearn.linear_model import LogisticRegression
from threadpoolctl import threadpool_limits
from functools import lru_cache
labels=sorted(cat);ix={k:i for i,k in enumerate(labels)}
def features(m,seqs):
 lookup=lambda d:np.array([d.get(k,0) for k in labels],dtype=float)
 prior=lookup(m['prior'])+.1;prior/=prior.sum()
 @lru_cache(maxsize=5000)
 def context(a,b):
  big=lookup(m['bi'].get(b,{}));big=(big+prior*8)/(big.sum()+8)
  tri=lookup(m['tri'].get(a+' '+b,{}));tri=(tri+big*12)/(tri.sum()+12)
  return np.log([prior,big,tri]).T
 size=sum(len(x)-1 for x in seqs)
 X=np.zeros((size,len(labels),14),np.float32);Y=np.zeros(size,np.int32);j=0
 for seq in seqs:
  memory=defaultdict(Counter);hist=[]
  for a,b,target in heads(seq):
   hist.append(ix[b]);z=X[j];z[:,:3]=context(a,b)
   for offset,t in enumerate(hist[-16:][::-1]):
    if offset<4:z[t,3+offset]=1
    if offset<5:z[t,7]+=1
    z[t,8]+=1
   z[hist[-1],9]=int(a==b)
   z[hist[-1],10]=int(len(hist)>=3 and hist[-3]==hist[-2]==hist[-1])
   for t,f in memory[b].items():z[t,11]=np.log1p(f)
   for t,f in memory[a,b].items():z[t,12]=np.log1p(f)
   if len(hist)>3 and hist[-3]==hist[-1] and hist[-4]==hist[-2]:z[hist[-2],13]=1
   Y[j]=ix[target];j+=1
   memory[b][ix[target]]+=1;memory[a,b][ix[target]]+=1
 return X,Y
def fit_ranker(train_sets):
 folds=[]
 for i in range(5):
  train_fold=[];valid=[]
  for j,group in enumerate(train_sets):(valid if j%5==i else train_fold).extend(group)
  folds.append(features(train(train_fold),valid))
 X=np.concatenate([x for x,y in folds]);Y=np.concatenate([y for x,y in folds])
 with threadpool_limits(limits=2):
  # Ridge regularisation on candidate logits. The intercept cancels in the ranking.
  clf=LogisticRegression(C=.2,solver='lbfgs',max_iter=160,tol=1e-6)
  clf.fit(X.reshape((-1,X.shape[2])),(np.arange(len(labels))[None,:]==Y[:,None]).ravel())
 return clf.coef_[0].round(7).tolist()
def evaluate(m,seqs):
 X,Y=features(m,seqs)
 order=np.argsort(-(X@np.array(m['weights'])),axis=1,kind='stable')
 guess=np.argsort(-X[:,:,0],axis=1,kind='stable')
 rep=(np.argmax(X[:,:,3],axis=1)==Y)
 r=Counter(predictions=len(Y),repeat=int(rep.sum()),changes=int((~rep).sum()))
 for n in (1,3):
  correct=(order[:,:n]==Y[:,None]).any(axis=1)
  r['rank'+str(n)]=int(correct.sum())
  r['prior'+str(n)]=int((guess[:,:n]==Y[:,None]).any(axis=1).sum())
  r['changeRank'+str(n)]=int((correct&~rep).sum())
 return r
manifest=json.load(open('corpus.json'))
files=[Path('local',item['file']) for item in manifest]
for path,info in zip(files,manifest):
 if hashlib.sha256(path.read_bytes()).hexdigest()!=info['sha256']:raise ValueError(path)
report=[];tr=[];te=[];seen=set();eval_by_file={};train_sets=[]
for f in files:
 id=f.stem.split('-')[0]
 num,seqs=read(f)
 assert seqs,(f,num)
 split='holdout' if id in test_ids else 'train'
 report.append(dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),partLines=num,tokens=sum(map(len,seqs)),sequences=len(seqs),split=split))
 if split=='train':
  train_sets.append(seqs)
  for s in seqs:seen.add(tuple(s));tr.append(s)
 else:eval_by_file[id]=seqs
model=train(tr)
model['weights']=fit_ranker(train_sets)
for k,seqs in eval_by_file.items():
 seqs=[s for s in seqs if tuple(s) not in seen];te.extend(seqs)
 next(v for v in report if v['file'].startswith(k))['evaluation']=evaluate(model,seqs)
meta=dict(kitCount=len(files),trainingKits=len(files)-len(test_ids),holdoutKits=len(test_ids),trainingTokens=sum(map(len,tr)),sequences=len(tr),observedDesigns=len(model['prior']),observedPairs=sum(map(len,model['bi'].values())),evaluation=evaluate(model,te))
print(meta)
model['stats']=meta
Path('build/next.json').write_text(json.dumps(model,sort_keys=True,separators=(',',':')))
Path('pub/training.json').write_text(json.dumps(dict(summary=meta,files=report,aliases=aliases),indent=2))
