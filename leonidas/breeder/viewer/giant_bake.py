"""giant_bake.py bonsai.py <key> play-<key> : a build from one box (a file with a function that gives title and stages) -> data/play-<key>.bin (one mesh for each stage, soft shadow in the colour) + .json"""
import sys,json,gzip,time,os
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))   # needs numpy, embreex, fast-simplification
import numpy as np,ldmesh
COL=ldmesh.colours()
FIX={28:'#9f8a5f',19:'#dcc391',70:'#6e3318',308:'#36221a',15:'#f2f0ea',0:'#141618',2:'#237841',10:'#4b9f4a',326:'#dfe08a',43:'#4fa9c8',72:'#5b6062',71:'#969ba0'}
def rgb(c):
    if c==10000: return (1,1,1)
    h=FIX.get(c,COL.get(c,'#888888')).lstrip('#');v=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]);return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def canon(p,cache={}):
    """triangles, colours and smooth corner normals of a part"""
    if p in cache: return cache[p]
    v,c=ldmesh.light(p);n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);a=np.linalg.norm(n,axis=1);ok=a>1e-3;v,c,n,a=v[ok],c[ok],n[ok],a[ok]
    f=-n/a[:,None] if False else n/a[:,None]
    q=np.round(v.reshape(-1,3)/.02).astype(np.int64);_,iv=np.unique(q,axis=0,return_inverse=True);iv=iv.ravel()
    order=np.argsort(iv,kind='stable');st=np.searchsorted(iv[order],np.arange(iv.max()+2));out=np.zeros((len(iv),3));fi=np.arange(len(iv))//3
    ang=np.empty(len(iv));e=v
    for k in range(3):
        A=e[:,(k+1)%3]-e[:,k];B=e[:,(k+2)%3]-e[:,k];ang[k::3]=np.arccos(np.clip((A*B).sum(1)/(np.linalg.norm(A,axis=1)*np.linalg.norm(B,axis=1)+1e-9),-1,1))
    for i in range(iv.max()+1):
        g=order[st[i]:st[i+1]];F=f[fi[g]];D=F@F.T>np.cos(np.radians(38));out[g]=(D[:,:,None]*F[None]*ang[g][None,:,None]).sum(1)
    out/=np.linalg.norm(out,axis=1)[:,None]+1e-12
    cache[p]=(v,c,f,out.reshape(-1,3,3));return cache[p]
def world(ps):
    V,N,F,C,P=[],[],[],[],[]
    for j,(p,c,T,R) in enumerate(ps):
        v,cc,f,n=canon(p);R=np.asarray(R,float);w=v@(R.T*.998)+T;IT=np.linalg.inv(R).T;nn=n@IT.T;ff=f@IT.T;nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-12;ff/=np.linalg.norm(ff,axis=1,keepdims=True)+1e-12
        if np.linalg.det(R)<0: w=w[:,::-1];nn=nn[:,::-1]
        V.append(w);N.append(nn);F.append(ff);C.append(np.where(cc==16,c,cc));P.append(np.full(len(w),j))
    return map(np.concatenate,(V,N,F,C,P))
def dirs(n,seed):
    r=np.random.default_rng(seed);z=1-(np.arange(n)+.5)/n*2;a=np.arange(n)*2.399963+r.uniform(0,6);s=np.sqrt(1-z*z);return np.stack([s*np.cos(a),s*np.sin(a),z],1)
def scene(V):
    from embreex import rtcore_scene as rs;from embreex.mesh_construction import TriangleMesh
    s=rs.EmbreeScene();TriangleMesh(s,V.astype(np.float32));return s
W=None
def job(a):
    i,key,lo,hi=a;V,N,F,C,P,S0=W;t0,t1=S0[i];sl=slice(lo,hi);cen=V[sl].mean(1)+F[sl]*.12;m=hi-lo
    full,part=scene(V),scene(V[t0:t1])    # a stage must look whole when the model opens: only its own parts hide its faces
    vis=np.zeros(m,bool);D=dirs(40,1);ao=np.zeros(m);wt=np.zeros(m)
    for d in D:
        c=F[sl]@d;ix=np.nonzero(c>.05)[0];low=d[1]>.8
        if not len(ix): continue
        o=cen[ix].astype(np.float32);dd=np.repeat(d[None].astype(np.float32),len(ix),0)
        h=part.run(o,dd,query='DISTANCE');vis[ix]|=(h>1e5)&(not low)
        h=full.run(o,dd,query='DISTANCE');k=np.clip(h/260,0,1)**.7*(1 if d[1]<.3 else .75);ao[ix]+=k*c[ix];wt[ix]+=c[ix]
    # a narrow gap also shows what is behind it: more rays, from any point of the triangles that no ray left yet
    rg=np.random.default_rng(lo);VV=V[sl]
    for d in dirs(150,9):
        if d[1]>.8: continue
        ix=np.nonzero(~vis&((F[sl]@d)>.05))[0]
        if not len(ix): continue
        b=rg.dirichlet((.8,.8,.8),len(ix));o=((VV[ix]*b[:,:,None]).sum(1)+F[sl][ix]*.12).astype(np.float32);h=part.run(o,np.repeat(d[None].astype(np.float32),len(ix),0),query='DISTANCE');vis[ix]|=h>1e5
    return i,lo,vis,ao/np.maximum(wt,1e-6)
def make(path,fn):       # a build is a python file with a function that gives (title, steps). It must pass the check
    import importlib.util
    from onebox import check
    sys.path.insert(0,os.path.dirname(os.path.abspath(path)));sp=importlib.util.spec_from_file_location('dish',path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    title,build=getattr(m,fn)();build=[s for s in build if s[2]];ps,bad,need,_=check(build)
    if bad: raise SystemExit('\n'.join(bad))
    def q(l): t=l.split();return t[14][:-4],int(t[1]),np.array(t[2:5],float),np.array(t[5:14],float).reshape(3,3)
    # the picture changes step by step: a step waits for what holds it, and for the step two before it
    N={build[i][0]:[build[j][0] for j in sorted(set(n)|({i-2} if i>2 else set()))] for i,n in enumerate(need)}
    return title,[(k,say,[q(l) for l in ls]) for k,say,ls in build],N
def main(path,fn,id):
    global W
    t=time.time();title,msteps,NEED=make(path,fn);parts=[];S0=[];V=[];start=[]
    for key,say,ps in msteps: parts+=ps
    A=[];off=0
    for key,say,ps in msteps: x=list(world(ps));A.append(x);S0.append((off,off+len(x[0])));off+=len(x[0])
    W=[np.concatenate([a[k] for a in A]) for k in range(5)]+[S0];print('tris',off,round(time.time()-t,1))
    jobs=[(i,'',lo,min(b,lo+60000)) for i,(a,b) in enumerate(S0) for lo in range(a,b,60000)]
    vis=np.zeros(off,bool);ao=np.zeros(off)
    with Pool(int(os.environ.get('CORES',4))) as p:
        for i,lo,v,o in p.imap_unordered(job,jobs): vis[lo:lo+len(v)]=v;ao[lo:lo+len(v)]=o
    print('seen',vis.sum(),round(time.time()-t,1));V,N,F,C=W[:4];y0=V[...,1].max()
    blob=[];steps=[];pos=0
    for i,(key,say,ps) in enumerate(msteps):
        a,b=S0[i];k=np.nonzero(vis[a:b])[0]+a;v=V[k]*[1,-1,-1]/20;v[...,1]+=y0/20;n=N[k]*[1,-1,-1]
        lo,hi=v.reshape(-1,3).min(0),v.reshape(-1,3).max(0);c=(lo+hi)/2;h=(hi-lo)/2+1e-6
        pal=np.array([rgb(x) for x in C[k]]);shade=.26+.74*np.clip(ao[k]*1.25,0,1)
        # soft shadow: the mean of the faces that meet at a corner, for each colour and side
        q=np.concatenate([np.round(v.reshape(-1,3)*50).astype(np.int64),np.round(n.reshape(-1,3)*3).astype(np.int64)],1);_,iv=np.unique(q,axis=0,return_inverse=True);iv=iv.ravel();s3=np.repeat(shade,3);sm=np.bincount(iv,s3)/np.bincount(iv);s3=sm[iv]
        col=np.repeat(pal,3,0)*s3[:,None]
        rec=np.zeros(len(s3),dtype=[('p','<i2',3),('g','<u2'),('n','i1',3),('z','i1'),('c','<u2',3),('w','<u2')])
        rec['p']=np.round((v.reshape(-1,3)-c)/h*32767);rec['n']=np.round(n.reshape(-1,3)*127);rec['c']=np.round(np.clip(col,0,1)*65535/64)*64-(np.round(np.clip(col,0,1)*65535/64)*64>65535)
        u,ix=np.unique(rec,return_inverse=True);o2=np.argsort(np.unique(ix,return_index=True)[1]);rank=np.empty_like(o2);rank[o2]=np.arange(len(o2));u=u[o2];ix=rank[ix.ravel()].astype('<u4')
        steps.append({'key':key,'say':say,'need':NEED[key],'parts':len(ps),'c':[round(float(x),4) for x in c],'h':[round(float(x),4) for x in h],'v':len(u),'i':len(ix)})
        blob+=[u.tobytes(),ix.tobytes()]
    raw=b''.join(blob);out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data',id);z=gzip.compress(raw,9,mtime=0);open(out+'.bin','wb').write(z)
    json.dump({'id':id,'title':title,'parts':len(parts),'kinds':len({p[0] for p in parts}),'steps':steps},open(out+'.json','w'),separators=(',',':'))
    print('tris',vis.sum(),'raw',len(raw)//1024,'KB gz',len(z)//1024,'KB',round(time.time()-t,1),'s');print({s['key']:s['i']//3 for s in steps})
if __name__=='__main__': main(*sys.argv[1:4])
