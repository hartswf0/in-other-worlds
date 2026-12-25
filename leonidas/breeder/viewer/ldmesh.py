"""LDraw part -> triangles with right winding. Disk cache."""
import os, tempfile, numpy as np, pickle
LOW=False   # True: the simple shapes with 8 sides, for a sculpture with many small parts
ROOT=os.environ.get('LDRAW_DIR','/home/user/ldraw/ldraw-parts-library/complete/ldraw')
CACHE=os.environ.get('LDMESH_CACHE',os.path.join(tempfile.gettempdir(),'ldmesh')); os.makedirs(CACHE,exist_ok=True)
_f={}
def find(n):
    n=n.replace('\\','/').lower()
    for d in (('parts/','p/8/','p/','p/48/') if LOW else ('parts/','p/','p/48/','models/')):
        for q in (ROOT+'/'+d+n,):
            if os.path.exists(q): return q
    raise FileNotFoundError(n)
def flat(n,depth=0):
    n=n.lower()
    if n in _f: return _f[n]
    V=[];C=[];ccw=True;cert=False;inv=False
    for ln in open(find(n),encoding='latin1'):
        t=ln.split()
        if not t: continue
        if t[0]=='0':
            if len(t)>1 and t[1]=='BFC':
                if 'NOCERTIFY' not in t: cert=True
                if 'CW' in t: ccw=False
                if 'CCW' in t: ccw=True
                if 'INVERTNEXT' in t: inv=True
            continue
        if t[0]=='1':
            c=int(t[1],0);M=np.array(t[2:14],float);T=M[:3];R=M[3:].reshape(3,3)
            v,cc=flat(' '.join(t[14:]),depth+1)
            if len(v):
                w=v@R.T+T
                if (np.linalg.det(R)<0)!=inv: w=w[:,::-1]
                V.append(w);C.append(np.where(cc==16,c,cc))
            inv=False
        elif t[0] in '34':
            c=int(t[1],0);p=np.array(t[2:2+3*int(t[0])],float).reshape(-1,3)
            if not ccw: p=p[::-1]
            tr=[p[[0,1,2]]]+([p[[0,2,3]]] if len(p)==4 else [])
            V.append(np.array(tr));C.append(np.full(len(tr),c))
    r=(np.concatenate(V) if V else np.zeros((0,3,3)),np.concatenate(C) if C else np.zeros(0,int))
    if depth>0 or 1: _f[n]=r
    return r
def part(n):
    if not n.endswith('.dat'): n+='.dat'
    p=f'{CACHE}/{"low-" if LOW else ""}{n}.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    r=flat(n);pickle.dump(r,open(p,'wb'));_f.clear();return r
LIGHT={'32607':90,'24866':84,'33291':64,'33320':300,'4728':110}
def light(n):
    """fewer triangles for the flowers and leaves, of which there are hundreds"""
    v,c=part(n)
    if not LOW or n not in LIGHT or len(v)<=LIGHT[n]: return v,c
    import fast_simplification as fs
    q,i=np.unique(np.round(v.reshape(-1,3),2),axis=0,return_inverse=True); f=i.ravel().reshape(-1,3); f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
    p,t=fs.simplify(q.astype(np.float32),f.astype(np.int32),target_count=LIGHT[n],agg=5); w=p[t].astype(float); return w,np.full(len(w),16)
def colours():
    d={}
    for ln in open(ROOT+'/LDConfig.ldr',encoding='latin1'):
        t=ln.split()
        if '!COLOUR' in t: d[int(t[t.index('CODE')+1])]=t[t.index('VALUE')+1]
    return d
