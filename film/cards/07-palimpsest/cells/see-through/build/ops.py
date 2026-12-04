"""Generic operation interpreter for cell see-through. Holds NO scene constants:
every number, path and frame index comes from the step params in ledger.json."""
import cv2,numpy as np,json,os,hashlib,subprocess
from segtest import man_mattes
def sha(path):
    h=hashlib.sha256(); h.update(open(path,'rb').read()); return h.hexdigest()
def P(W,rel): 
    p=os.path.join(W,rel); os.makedirs(os.path.dirname(p),exist_ok=True); return p
def op_extract(p,W):
    assert sha(p['clip'])==p['sha256'],'source hash mismatch'
    d=P(W,p['out']+'/x'); d=os.path.dirname(d)
    subprocess.run(['ffmpeg','-v','error','-y','-i',p['clip'],'-vsync','0',d+'/%04d.png'],check=True)
def op_man_cut(p,W):
    ims=[cv2.imread(P(W,f"{p['src']}/{k:04d}.png")) for k in p['frames']]
    for k,im,a in zip(p['frames'],ims,man_mattes(ims,p['matte'])):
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
def op_cover_import(p,W):
    """place another cell's delivered cover layer (RGBA, sheet px) on this cell's sheet canvas: matte + stock"""
    assert sha(p['src'])==p['sha256'],'cover layer hash mismatch'
    rgba=cv2.imread(p['src'],cv2.IMREAD_UNCHANGED); h,w=rgba.shape[:2]
    x=p['origin_sheet'][0]-p['canvas_origin'][0]; y=p['origin_sheet'][1]-p['canvas_origin'][1]
    m=np.zeros(tuple(p['canvas_size'][::-1]),np.uint8); st=np.zeros(m.shape+(3,),np.uint8)
    m[y:y+h,x:x+w]=(rgba[:,:,3]>127)*255; st[y:y+h,x:x+w]=rgba[:,:,:3]
    cv2.imwrite(P(W,p['out_matte']),m); cv2.imwrite(P(W,p['out_stock']),st)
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
    ochre=cv2.imread(P(W,p['stock']))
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
                oc=cv2.warpAffine(ochre,A,(N,N),flags=cv2.INTER_LANCZOS4); fr[pm]=oc[pm]
                prog=float(np.clip((i-sh['reveal_start'])/float(sh['reveal_frames']),0,1)) if i>=sh['reveal_start'] else -1
                th=max(1,int(round(p['line_sheet_px']*sc)))
                # two masks, ONE colour, one pass: (a) the line where the register says nothing lies over it,
                # cut off exactly at the cover matte; (b) the queried covered run, only inside the matte.
                mo=np.zeros((N,N),np.uint8); mi=np.zeros((N,N),np.uint8)
                for cid in sh['lines']:
                    if cid in q: d=q[cid]; unc=d[:,2]==0; rev=unc|(d[:,3]<=prog)
                    else: d=dense(ctx[cid]['contour_sheet']); unc=np.ones(len(d),bool); rev=unc
                    pts=np.round(((d[:,:2]-[wx,wy])*sc)*16).astype(np.int32); n=len(pts)
                    for a in range(n):
                        b=(a+1)%n
                        if unc[a] or unc[b]: cv2.line(mo,tuple(pts[a]),tuple(pts[b]),255,th,cv2.LINE_AA,4)
                        if rev[a] and rev[b] and not (unc[a] and unc[b]): cv2.line(mi,tuple(pts[a]),tuple(pts[b]),255,th,cv2.LINE_AA,4)
                mo[pm]=0; mi[~pm]=0; al=(np.maximum(mo,mi).astype(np.float32)/255)[:,:,None]
                fr=np.round(fr*(1-al)+np.float32(black)[None,None,:]*al).astype(np.uint8)
                log.append({'frame':f,'shot':sh['id'],'progress':prog})
            cv2.imwrite(P(W,f"{p['out']}/{f:04d}.png"),fr)
    json.dump(log,open(P(W,p['log']),'w'))
OPS={'extract':op_extract,'man_cut':op_man_cut,'panel_cut':op_panel_cut,'cover_import':op_cover_import,'strata_append':op_strata_append,'query_beneath':op_query_beneath,'render':op_render}
def run(ledger,W,only=None):
    for st in ledger['derivation']:
        if only and st['id'] not in only: continue
        OPS[st['op']](st['params'],W)
