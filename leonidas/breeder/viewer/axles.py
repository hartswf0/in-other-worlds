"""axles.py: a cross-shaped axle fits a cross-shaped hole only in quarter turns. check(stages) returns (axles, joints, wrong joints).
usage: python3 axles.py name=file.json ..."""
import sys,json,re,os,functools,importlib.util
import numpy as np
from build_data import DEFAULT_LIB, Library
lib=Library(DEFAULT_LIB)
def find(n):
    p=lib.find(n.lower().replace('\\','/')); return str(p) if p else None
@functools.lru_cache(None)
def prims(n,depth=0):
    """axle holes in a part: (kind, origin, axis dir y, x dir), and axles (kind 'axle')"""
    p=find(n); out=[]
    if not p or depth>4: return out
    for l in open(p,errors='replace'):
        t=l.split()
        if len(t)<15 or t[0]!='1': continue
        q=' '.join(t[14:]).lower().replace('\\','/'); b=os.path.basename(q)
        v=np.array(t[2:14],float); T,R=v[:3],v[3:].reshape(3,3)
        if re.match(r'(axlehol|axleho|axlhol|axl2ho|axl3ho|axlhl)',b): out.append(('hole',T,R)); continue
        if re.match(r'(axle\.dat|axleend|axle2|axl2end)',b): out.append(('axle',T,R)); continue
        for k,T2,R2 in prims(q,depth+1): out.append((k,R@T2+T,R@R2))
    return out
def merge(ps,kind):
    """distinct lines: (point, unit axis, unit x, lo, hi)"""
    L=[]
    for k,T,R in ps:
        if k!=kind: continue
        a=R[:,1]; n=np.linalg.norm(a)
        if n<1e-6: continue
        a=a/n; x=R[:,0]; x=x-a*(x@a); m=np.linalg.norm(x)
        if m<1e-6: x=R[:,2]-a*(R[:,2]@a); m=np.linalg.norm(x)
        x/=m; e=[T,T+R[:,1]]
        for o in L:
            if abs(o[1]@a)>.999 and np.linalg.norm(np.cross(T-o[0],o[1]))<1:
                for q in e: s=(q-o[0])@o[1]; o[3]=min(o[3],s); o[4]=max(o[4],s)
                break
        else:
            s=[(q-T)@a for q in e]; L.append([T,a,x,min(s),max(s)])
    return L
@functools.lru_cache(None)
def lines(n,kind): return merge(prims(n),kind)
def check(stages):
    P=[]
    for k,_,ls in stages:
        for l in ls:
            t=l.split(); v=np.array(t[2:14],float); P.append((k,' '.join(t[14:]).lower(),v[:3],v[3:].reshape(3,3)))
    H=[(i,R@p+T,R@a,R@x,lo,hi) for i,(k,n,T,R) in enumerate(P) for p,a,x,lo,hi in lines(n,'hole')]
    bad=[];n=0;ax=0
    for i,(k,nm,T,R) in enumerate(P):
        for p,a,x,lo,hi in lines(nm,'axle'):
            ax+=1
            p,a,x=R@p+T,R@a,R@x
            for j,q,b,y,l2,h2 in H:
                if j==i or abs(a@b)<.995 or np.linalg.norm(np.cross(q-p,a))>2: continue
                s=sorted([(q+b*l2-p)@a,(q+b*h2-p)@a])
                if min(hi,s[1])-max(lo,s[0])<1.5: continue
                n+=1; ang=np.degrees(np.arctan2(np.cross(x,y)@a,x@y))%90; ang=min(ang,90-ang)
                if ang>2: bad.append((round(float(ang),1),k,nm[:-4],P[j][0],P[j][1][:-4]))
    return ax,n,bad
if __name__=='__main__':
    for arg in sys.argv[1:]:
        name,f=arg.split('=',1)
        if '.py:' in f:
            f,fn=f.rsplit(':',1); sys.path.insert(0,os.path.dirname(f)); sp=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); st=getattr(m,fn)()[1]
        else: st=json.load(open(f))['stages']
        ax,n,bad=check(st); print(f"{name}: {ax} axles, {n} axle-in-hole joints, {len(bad)} WRONG",*bad[:12],sep='\n   ' if bad else ' ')
