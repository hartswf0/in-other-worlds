"""Generic operation interpreter for cell see-through. Holds NO scene constants:
every number, path and frame index comes from the step params in ledger.json."""
import cv2,numpy as np,json,os,hashlib,subprocess
from segtest import man_matte
def sha(path):
    h=hashlib.sha256(); h.update(open(path,'rb').read()); return h.hexdigest()
def P(W,rel): 
    p=os.path.join(W,rel); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def op_extract(p,W):
    assert sha(p['clip'])==p['sha256'],'source hash mismatch'
    d=P(W,p['out']+'/x'); d=os.path.dirname(d)
    subprocess.run(['ffmpeg','-v','error','-y','-i',p['clip'],'-vsync','0',d+'/%04d.png'],check=True)
def op_man_cut(p,W):
    for k in p['frames']:
        im=cv2.imread(P(W,f"{p['src']}/{k:04d}.png")); a=man_matte(im,p['matte'])
        cv2.imwrite(P(W,f"{p['out']}/{k:04d}.png"),np.dstack([im,a]))
def op_panel_cut(p,W):
    med=np.median([cv2.imread(P(W,f"{p['src']}/{k:04d}.png"),0) for k in p['matte_frames']],0).astype(np.uint8)
    b=cv2.GaussianBlur(med,(5,5),0); x0,y0,x1,y1=p['search_box']
    m=np.zeros_like(b); m[y0:y1,x0:x1]=(b[y0:y1,x0:x1]>p['level'])*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((p['close'],p['close']),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m); m=((lab==1+st[1:,4].argmax())*255).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0
    cv2.drawContours(m,[cv2.convexHull(np.vstack(cs))] if p.get('hull') else cs,-1,255,-1)
    cv2.imwrite(P(W,p['matte_out']),m)
    for k in p['frames']:
        im=cv2.imread(P(W,f"{p['src']}/{k:04d}.png")); cv2.imwrite(P(W,f"{p['out']}/{k:04d}.png"),np.dstack([im,m]))
def op_pool_matte(p,W):
    g=cv2.GaussianBlur(cv2.imread(P(W,f"{p['src']}/{p['frame']:04d}.png"),0),(5,5),0)
    t,m=cv2.threshold(g,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
    n,lab,st,cen=cv2.connectedComponentsWithStats(m); i=1+st[1:,4].argmax()
    m=((lab==i)*255).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,cs,-1,255,-1)
    cv2.imwrite(P(W,p['out_src']),m)
    x,y,w,h=cv2.boundingRect(m); cx,cy=x+w/2,y+h/2
    sx=2*p['half_width_sheet']/w; sy=sx*p['squash_y']
    A=np.float32([[sx,0,p['centre_sheet'][0]-sx*cx-p['canvas_origin'][0]],[0,sy,p['centre_sheet'][1]-sy*cy-p['canvas_origin'][1]]])
    big=cv2.warpAffine(m,A,tuple(p['canvas_size']),flags=cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(big,(0,0),p['edge_blur']); big=((big>127)*255).astype(np.uint8)
    cv2.imwrite(P(W,p['out_sheet']),big)
    json.dump({'otsu':t,'bbox_src':[x,y,w,h],'aspect_src':h/w,'affine_src_to_canvas':A.tolist(),'area_src':int(st[i,4])},open(P(W,p['out_meta']),'w'),indent=1)
def dense(pts,step=1.0):
    pts=np.asarray(pts,np.float64); q=np.vstack([pts,pts[:1]]); out=[]
    for a,b in zip(q[:-1],q[1:]):
        n=max(1,int(np.ceil(np.hypot(*(b-a))/step)))
        for t in range(n): out.append(a+(b-a)*t/n)
    return np.array(out)
def op_strata_append(p,W):
    assert sha(p['base'])==p['base_sha256']
    s=json.load(open(p['base'])); ids={c['id'] for c in s['contexts']}
    before=json.dumps(s['contexts'],sort_keys=True)
    for c in p['add_contexts']:
        assert c['id'] not in ids; s['contexts'].append(c)
    assert json.dumps(s['contexts'][:len(ids)],sort_keys=True)==before  # nothing earlier moved or deleted
    s['relations']+=p['add_relations']; s['parents'].update(p['add_parents'])
    s.setdefault('appended_by',[]).append('cell see-through')
    json.dump(s,open(P(W,p['out']),'w'),indent=1)
def op_query_beneath(p,W):
    """S184 query: line contexts stated (observed) to lie under the cover; clip each to the cover matte."""
    s=json.load(open(P(W,p['strata']))); pool=cv2.imread(P(W,p['cover_matte']),0); ox,oy=p['canvas_origin']
    ctx={c['id']:c for c in s['contexts']}
    under=[r['earlier'] for r in s['relations'] if r['later']==p['cover'] and r['relation']=='over' and ctx[r['earlier']]['type']=='interface/line']
    res={'cover':p['cover'],'beneath':[]}
    for cid in under:
        d=dense(ctx[cid]['contour_sheet']); xi=np.round(d[:,0]-ox).astype(int); yi=np.round(d[:,1]-oy).astype(int)
        ok=(xi>=0)&(yi>=0)&(xi<pool.shape[1])&(yi<pool.shape[0]); ins=np.zeros(len(d),bool); ins[ok]=pool[yi[ok],xi[ok]]>0
        # covered runs on the closed contour, each with arc distance from its nearer uncovered end
        n=len(d); depth=np.zeros(n); runs=[]
        if ins.any() and not ins.all():
            st=int(np.argmin(ins)); idx=[(st+i)%n for i in range(n)]; i=0
            while i<n:
                if ins[idx[i]]:
                    j=i
                    while j<n and ins[idx[j]]: j+=1
                    L=j-i; runs.append({'start':idx[i],'len':L})
                    for k in range(i,j): depth[idx[k]]=min(k-i+1,j-k)/ (L/2.0)
                    i=j
                else: i+=1
        elif ins.all(): depth[:]=1; runs.append({'start':0,'len':n,'note':'wholly covered'})
        np.save(P(W,f"{p['out']}_{cid}.npy"),np.column_stack([d,ins,depth]))
        res['beneath'].append({'context':cid,'points':n,'covered_points':int(ins.sum()),'covered_runs':runs})
    json.dump(res,open(P(W,p['out']+'.json'),'w'),indent=1)
def stock(p,shape,ox,oy):
    """handmade ochre stock: flat colour with a seeded low-amplitude mottle fixed in sheet coordinates"""
    rng=np.random.RandomState(p['seed']); n=rng.randn(*shape).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),p['mottle_sigma']); n=n/ (np.abs(n).max()+1e-6)*p['mottle_amp']
    return np.clip(np.float32(p['rgb'][::-1])[None,None,:]+n[:,:,None],0,255).astype(np.uint8)
def place(canvas,rgba,scale,x,y):
    h,w=rgba.shape[:2]; W2,H2=int(round(w*scale)),int(round(h*scale))
    col=cv2.resize(rgba[:,:,:3],(W2,H2),interpolation=cv2.INTER_LANCZOS4)
    a=cv2.resize(rgba[:,:,3],(W2,H2),interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(a,(0,0),scale/2.0)>127
    x0,y0=max(0,x),max(0,y); x1,y1=min(canvas.shape[1],x+W2),min(canvas.shape[0],y+H2)
    sub=canvas[y0:y1,x0:x1]; aa=a[y0-y:y1-y,x0-x:x1-x]; sub[aa]=col[y0-y:y1-y,x0-x:x1-x][aa]
def op_render(p,W):
    N=p['size']; paper=tuple(p['paper_rgb'][::-1]); black=tuple(p['black_rgb'][::-1])
    s=json.load(open(P(W,p['strata']))); ctx={c['id']:c for c in s['contexts']}
    pool=cv2.imread(P(W,p['cover_matte']),0); ox,oy=p['canvas_origin']
    ochre=stock(p['stock'],pool.shape,ox,oy)
    q={b['context']:np.load(P(W,f"{p['query']}_{b['context']}.npy")) for b in json.load(open(P(W,p['query']+'.json')))['beneath']}
    log=[]
    for sh in p['shots']:
        for i in range(sh['frames']):
            f=sh['first']+i; fr=np.full((N,N,3),paper,np.uint8)
            if sh['kind']=='cutout':
                k=sh['src_frames'][min(len(sh['src_frames'])-1,int(i*len(sh['src_frames'])/sh['frames']))] if sh['timing']=='stretch' else sh['src_frames'][min(len(sh['src_frames'])-1,i//sh['hold'])]
                rgba=cv2.imread(P(W,f"{sh['layer']}/{k:04d}.png"),cv2.IMREAD_UNCHANGED)
                if 'crop' in sh: x0,y0,x1,y1=sh['crop']; rgba=rgba[y0:y1,x0:x1]
                place(fr,rgba,sh['scale'],sh['x'],sh['y']); log.append({'frame':f,'shot':sh['id'],'src':k})
            else:
                wx,wy,ws=sh['window']; sc=N/ws
                A=np.float32([[sc,0,(ox-wx)*sc],[0,sc,(oy-wy)*sc]])
                pm=cv2.warpAffine(pool,A,(N,N),flags=cv2.INTER_LINEAR)>127
                oc=cv2.warpAffine(ochre,A,(N,N),flags=cv2.INTER_LINEAR); fr[pm]=oc[pm]
                prog=float(np.clip((i-sh['reveal_start'])/float(sh['reveal_frames']),0,1)) if i>=sh['reveal_start'] else -1
                th=max(1,int(round(p['line_sheet_px']*sc)))
                for cid in sh['lines']:   # all lines in ONE pass, one colour: no over/under exists in the picture
                    if cid in q: d=q[cid]; vis=(d[:,2]==0)|(d[:,3]<=prog)
                    else: d=np.column_stack([dense(ctx[cid]['contour_sheet'])]); vis=np.ones(len(d),bool)
                    pts=np.round(((d[:,:2]-[wx,wy])*sc)*16).astype(np.int32); n=len(pts)
                    for a in range(n):
                        b=(a+1)%n
                        if vis[a] and vis[b]: cv2.line(fr,tuple(pts[a]),tuple(pts[b]),black,th,cv2.LINE_AA,4)
                log.append({'frame':f,'shot':sh['id'],'progress':prog})
            cv2.imwrite(P(W,f"{p['out']}/{f:04d}.png"),fr)
    json.dump(log,open(P(W,p['log']),'w'))
OPS={'extract':op_extract,'man_cut':op_man_cut,'panel_cut':op_panel_cut,'pool_matte':op_pool_matte,'strata_append':op_strata_append,'query_beneath':op_query_beneath,'render':op_render}
def run(ledger,W,only=None):
    for st in ledger['derivation']:
        if only and st['id'] not in only: continue
        OPS[st['op']](st['params'],W)
