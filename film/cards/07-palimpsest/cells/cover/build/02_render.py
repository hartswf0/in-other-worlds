"""Print stage + staging. Renders the 264 frames of the cell from polygons.json, contract.json, the LoC stock and the cut-outs."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
B=os.path.join(CELL,'build'); L=os.path.join(CELL,'layers'); OUT=os.path.join(SRC,'frames-cover'); os.makedirs(OUT,exist_ok=True)
assert sha_file(os.path.join(B,'contract.json'))==open(os.path.join(B,'contract.sha256')).read().strip(),'contract changed after freeze'
C=json.load(open(os.path.join(B,'contract.json'))); P=json.load(open(os.path.join(B,'polygons.json')))
A=np.array(C['affine_source_to_sheet']); s=C['s']; FIRST,LAST=C['pool_source_frames']
strata=json.load(open(os.path.join(CARD,'cells','lift','state','strata.json'))); ctx={c['id']:c for c in strata['contexts']}
ring=np.array(ctx['C3_ring1']['contour_sheet']); wheel=np.array(ctx['C1_wheel_contour']['contour_sheet'])
imp=np.array(C['impact_point_source']); impS=A@np.array([imp[0],imp[1],1.0])
cup2=np.array(C['cup2_centre_sheet'])
# stock: ONE cut, enlarged, inked
stock=cv2.imread(STOCK); x0,y0,x1,y1=C['stock']['crop_xyxy']; SC=C['stock']['scale_scan_to_sheet']
crop=stock[y0:y1,x0:x1]
cw,ch=int(round(crop.shape[1]*SC)),int(round(crop.shape[0]*SC))
big=cv2.resize(crop,(cw,ch),interpolation=cv2.INTER_LANCZOS4)
lum=cv2.cvtColor(big,cv2.COLOR_BGR2GRAY).astype(np.float32); rel=lum/lum.mean()
ink=np.clip(rel[...,None]*np.array(OCHRE[::-1],np.float32),0,255).astype(np.uint8)        # BGR
cv2.imwrite(os.path.join(L,'stock_inked_crop.png'),ink)
stock_org=cup2-np.array([cw/2,ch/2])                                             # sheet position of the cut's corner
log('ink_stock',[{'id':'loc_stock_scan','sha256':sha_file(STOCK)}],[{'id':'stock_inked_crop','sha256':sha_arr(ink)}],crop_xyxy=C['stock']['crop_xyxy'],scale=SC,ink_rgb=list(OCHRE),mean_lum=float(lum.mean()),rel_std=float(rel.std()))
# ---- timeline: cell frame -> shot, window, source frame. Source time only ever runs forward. ----
W=C['shot_windows']; TL=[]
def add(f,shot,win,src,pool_src,mech,slide=0): TL.append(dict(f=f,shot=shot,win=win,src=src,pool=pool_src,slide=slide,mech=mech))
for f in range(264):
    if f<66:
        k=f-6
        if f<6: add(f,'A medium',W['A'],None,None,'bare sheet')
        else: add(f,'A medium',W['A'],k,k,'ones' if f>=12 else 'staged slide-in (not in footage)',slide=max(0,12-f)*18.0)
    elif f<106: k=60+(f-66); add(f,'C close, far end + stream',W['C'],k,k,'ones')
    elif f<140: k=100+(f-106); add(f,'B close, near end + stream',W['B'],k,k,'ones')
    elif f<198:
        i=f-140; k=134+i if i<8 else 142+(i-8)//2; add(f,'A2 medium',W['A'],k,k,'ones' if i<8 else 'twos')
    elif f<246: k=181+(f-198); add(f,'D whole ring',W['D'],k,LAST,'ones; cut-outs skip source frames 167-180 across the cut; the cover is held at its final contract frame %d while the beaker returns and withdraws (in the footage the lacquer goes on spreading out of frame)'%LAST)
    else: add(f,'D whole ring',W['D'],None,LAST,'hold, nothing but sheet, line and cover')
json.dump(TL,open(os.path.join(B,'timeline.json'),'w'))
SS=2; OFF=[]
def render(t):
    x0,y0,w=t['win']; z=960*SS/w
    def S(pts): return ((np.asarray(pts,np.float64)-[x0,y0])*z)
    im=np.full((960*SS,960*SS,3),PAPER[::-1],np.uint8)
    lw=max(1,int(round(C['line_px_sheet']*z)))
    for cnt in (wheel,ring):
        cv2.polylines(im,[np.round(S(cnt)*16).astype(np.int32)],True,BLACK[::-1],lw,cv2.LINE_AA,shift=4)
    k=t['src']; pool=np.zeros(im.shape[:2],np.uint8); kk=None
    if t['pool'] is not None and t['pool']>=FIRST:
        kk=min(t['pool'],LAST); poly=np.array(P['polygons'][str(kk)],np.float64)
        ps=np.c_[poly,np.ones(len(poly))]@A.T
        cv2.fillPoly(pool,[np.round(S(ps)*16).astype(np.int32)],255,cv2.LINE_8,shift=4)
        M=np.array([[z,0,(stock_org[0]-x0)*z],[0,z,(stock_org[1]-y0)*z]])
        tex=cv2.warpAffine(ink,M,(960*SS,960*SS),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
        cov=cv2.warpAffine(np.full(ink.shape[:2],255,np.uint8),M,(960*SS,960*SS),flags=cv2.INTER_NEAREST,borderValue=0)
        OFF.append(int(((pool>0)&(cov==0)).sum()))
        im[pool>0]=tex[pool>0]                     # opaque: the cut paper hides the line under it
    cut=np.zeros(im.shape[:2],np.uint8)
    if k is not None and k>=0:
        p=os.path.join(L,f'pour_{k:04d}.png')
        if os.path.exists(p):
            r=cv2.imread(p,-1); g=s*z
            M=np.array([[g,0,(impS[0]-s*imp[0]-x0)*z],[0,g,(impS[1]-s*imp[1]-(t['slide'] or 0)-y0)*z]])
            w_=cv2.warpAffine(r,M,(960*SS,960*SS),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
            a=(w_[...,3:]>127).astype(np.uint8)     # hard cut edge: a cut-out, not a blend
            im=im*(1-a)+w_[...,:3]*a; cut=a[...,0]*255
    small=cv2.resize(im.astype(np.uint8),(960,960),interpolation=cv2.INTER_AREA)
    return small,cv2.resize(pool,(960,960),interpolation=cv2.INTER_AREA),cv2.resize(cut,(960,960),interpolation=cv2.INTER_AREA),kk
rows=[]
for t in TL:
    im,pool,cut,kk=render(t); fp=os.path.join(OUT,f'{t["f"]:04d}.png'); cv2.imwrite(fp,im)
    h=sha_file(fp); used=[{'id':'contract','sha256':open(os.path.join(B,'contract.sha256')).read().strip()}]
    if kk is not None: used+= [{'id':f'polygon_{kk:04d}','sha256':P['stats'][str(kk)]['polygon_sha256']},{'id':'stock_inked_crop','sha256':sha_arr(ink)}]
    if t['src'] is not None and 0<=t['src'] and os.path.exists(os.path.join(L,f'pour_{t["src"]:04d}.png')): used.append({'id':f'cutout_{t["src"]:04d}','sha256':sha_file(os.path.join(L,f'pour_{t["src"]:04d}.png'))})
    used.append({'id':'strata_lift','sha256':sha_file(os.path.join(CARD,'cells','lift','state','strata.json'))})
    log('print_frame',used,[{'id':f'printed_frame_{576+t["f"]:04d}','sha256':h}],shot=t['shot'],window=t['win'],mech=t['mech'])
    rows.append(dict(f=t['f'],film_frame=576+t['f'],src=t['src'],pool_src=kk,sha256=h,pool_px=int((pool>127).sum()),cut_px=int((cut>127).sum())))
    if t['f']==263:
        cv2.imwrite(os.path.join(SRC,'last_pool_mask.png'),pool); cv2.imwrite(os.path.join(SRC,'last_cut_mask.png'),cut)
json.dump(rows,open(os.path.join(B,'render_log.json'),'w'))
# reusable layers: final pool cut in sheet coords, ring/pool as RGBA
fin=np.array(P['polygons'][str(LAST)],np.float64); ps=np.c_[fin,np.ones(len(fin))]@A.T
json.dump(dict(coords='sheet px',final_pool_polygon=ps.tolist(),source_frame=LAST),open(os.path.join(L,'pool_final_sheet.json'),'w'))
bx0,by0=np.floor(ps.min(0)).astype(int)-4; bx1,by1=np.ceil(ps.max(0)).astype(int)+4
m=np.zeros((by1-by0,bx1-bx0),np.uint8); cv2.fillPoly(m,[np.round((ps-[bx0,by0])*16).astype(np.int32)],255,cv2.LINE_AA,shift=4)
M=np.array([[1.,0,stock_org[0]-bx0],[0,1.,stock_org[1]-by0]]); tex=cv2.warpAffine(ink,M,(int(bx1-bx0),int(by1-by0)),borderMode=cv2.BORDER_REFLECT)
cv2.imwrite(os.path.join(L,'pool_final_ochre_rgba.png'),np.dstack([tex,m]))
json.dump(dict(origin_sheet=[int(bx0),int(by0)]),open(os.path.join(L,'pool_final_ochre_rgba.json'),'w'))
json.dump(dict(max_pool_px_outside_single_cut_2x=max(OFF) if OFF else 0),open(os.path.join(B,'stock_fit.json'),'w'))
print('rendered',len(rows),'pool px outside the cut (max, 2x):',max(OFF))
