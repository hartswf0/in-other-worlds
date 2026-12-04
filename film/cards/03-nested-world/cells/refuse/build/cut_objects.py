"""B29-style cut-outs of the four held-out round things (GrabCut via cv2; no SAM model is installed, none used).
Each: one archive frame -> crop -> seed mask (declared geometric seeds) -> cv2.grabCut -> largest component ->
matte + RGBA cut-out in layers/, and radii MEASURED from the matte (min enclosing circle; hollow from the hole).
Writes layers/objects.json with hashes of every step (consumed by graph.py)."""
import cv2, numpy as np, json, os, hashlib
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CARD=os.path.dirname(os.path.dirname(CELL))
SRC=os.path.join(CARD,'sources','refuse'); LAY=os.path.join(CELL,'layers')
CLIPS={c['id'][:8]:c for c in json.load(open(os.path.join(CARD,'sources','clips.json')))}
sha=lambda b: hashlib.sha256(b).hexdigest()
fsha=lambda p: sha(open(p,'rb').read())
RIGHTS="Rights as listed by movingimagearchive.com (largely public domain); not independently verified"
# seeds: sure-foreground ellipse(s) and a probable band; everything outside 'rect' is sure background
SPEC={
 'cup':   dict(clip='163bcd54',frame=120,rect=(66,112,146,172),fg=[('ell',(107,143),(20,14))],hole=None,mouth=('ell',(107,134),(25,9))),
 'mirror':dict(clip='983d6d92',frame=60, rect=(214,186,490,462),fg=[('ell',(253,307),(106,104))],hole=None,limit=('ell',(253,307),(129,125))),
 'record':dict(clip='11bb2e14',frame=560,rect=(0,50,310,160),fg=[('ell',(140,108),(110,30))],hole=None,limit=('ell',(152,104),(153,49))),
 'ring':  dict(clip='ce9c888a',frame=60, rect=(0,0,320,240),fg=None,hole='fit'),
}
def run():
    out={}
    for name,s in SPEC.items():
        c=CLIPS[s['clip']]; fp=os.path.join(SRC,'fr_'+s['clip'],'%04d.png'%s['frame'])
        im=cv2.imread(fp); H,W=im.shape[:2]; x0,y0,x1,y1=s['rect']
        mask=np.full((H,W),cv2.GC_BGD,np.uint8); log={}
        if name=='ring':
            # the port: fit the opening circle from the dark interior, then keep what the film frame allows
            g=cv2.cvtColor(cv2.imread(os.path.join(SRC,'fr_'+s['clip'],'0250.png')),cv2.COLOR_BGR2GRAY)
            g0=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); dark=(g0<28).astype(np.uint8)
            dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
            n,lab,st,cen=cv2.connectedComponentsWithStats(dark); k=1+np.argmax(st[1:,4]); comp=(lab==k).astype(np.uint8)
            xs=np.where(comp.any(0))[0]; cx=(xs[0]+xs[-1])/2; r_open=(xs[-1]-xs[0]+1)/2; cy=H/2-0.5
            log.update(opening_fit={'cx':float(cx),'cy':float(cy),'r_from_width':float(r_open),'method':'dark interior (<28) largest component, horizontal extent'})
            r_out=min(cx,W-1-cx)-1; r_in=min(r_open,H/2-7)      # hole limited so a rim of film remains inside the frame
            yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-cx,yy-cy)
            mask[(d<r_out)]=cv2.GC_PR_FGD; mask[(d<r_out-6)&(d>r_in+4)]=cv2.GC_FGD; mask[d<r_in]=cv2.GC_BGD
            log['hole']={'r_in':float(r_in),'note':'hole radius = fitted opening limited to the frame height minus 7 px; outer = circle limited by the frame width, flat where the film frame crops it'}
        else:
            mask[y0:y1,x0:x1]=cv2.GC_PR_BGD
            lim=s.get('limit')
            if lim: mask[:]=cv2.GC_BGD; cv2.ellipse(mask,lim[1],lim[2],0,0,360,cv2.GC_PR_FGD,-1)
            else: mask[y0+3:y1-3,x0+3:x1-3]=cv2.GC_PR_FGD if name!='cup' else cv2.GC_PR_BGD
            if name=='cup': cv2.ellipse(mask,(107,143),(30,24),0,0,360,cv2.GC_PR_FGD,-1)
            for kind,cc,ax in s['fg']: cv2.ellipse(mask,cc,ax,0,0,360,cv2.GC_FGD,-1)
        seed=mask.copy(); bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
        cv2.setRNGSeed(7); cv2.grabCut(im,mask,None,bg,fg,5,cv2.GC_INIT_WITH_MASK)
        m=((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD)).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        n,lab,st,cen=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
        if name!='ring':   # fill pinholes; the ring keeps its hole
            ff=m.copy(); cnt,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(ff,cnt,-1,1,-1); m=ff
        (ex,ey),er=cv2.minEnclosingCircle(cv2.findNonZero(m))
        xs=np.where(m.any(0))[0]; ys=np.where(m.any(1))[0]
        meas={'centre_src':[float(ex),float(ey)],'r_src':float(er),'bbox':[int(xs[0]),int(ys[0]),int(xs[-1])+1,int(ys[-1])+1],'area_px':int(m.sum())}
        if name=='ring':
            holes=(1-m).astype(np.uint8); n,lab,st,cen=cv2.connectedComponentsWithStats(holes)
            inner=[i for i in range(1,n) if not (st[i,0]==0 or st[i,1]==0 or st[i,0]+st[i,2]==W or st[i,1]+st[i,3]==H)]
            i=max(inner,key=lambda i:st[i,4]); hm=(lab==i).astype(np.uint8)
            (hx,hy),hr=cv2.minEnclosingCircle(cv2.findNonZero(hm)); ins=float(cv2.distanceTransform(hm,cv2.DIST_L2,5).max())
            meas['hollow']={'centre_src':[float(hx),float(hy)],'r_src':ins,'r_enclosing':float(hr),'method':'largest inscribed circle of the matte hole (distance transform)'}
            # the outer contact radius of a frame-cropped ring: half its height (it lies on its flat cut)
        if name=='cup':
            _,cc,ax=s['mouth']; meas['hollow']={'centre_src':[float(cc[0]),float(cc[1])],'r_src':float(ax[0]),'method':'semi-major axis of the mouth ellipse, read from the frame (declared seed; not a hole in the matte)'}
        a=cv2.GaussianBlur(m.astype(np.float32),(0,0),0.6); a=np.clip(a*1.0,0,1)*(cv2.dilate(m,np.ones((3,3),np.uint8))>0)
        bx0,by0,bx1,by1=meas['bbox']; pad=2; bx0=max(0,bx0-pad); by0=max(0,by0-pad); bx1=min(W,bx1+pad); by1=min(H,by1+pad)
        rgba=np.dstack([im[by0:by1,bx0:bx1],(a[by0:by1,bx0:bx1]*255+0.5).astype(np.uint8)])
        cv2.imwrite(os.path.join(LAY,name+'.png'),rgba); cv2.imwrite(os.path.join(LAY,name+'_matte.png'),(m*255))
        k=480.0/H        # one rule for every held-out thing: it keeps the fraction of its own film frame it occupied (frame height -> 480 stage px)
        out[name]={'id':name,'clip':c['id'],'title':c['title'],'year':c.get('year'),'page':c['page'],'clip_start':c['start'],'clip_end':c['end'],
            'clip_file':c['media']['clip'],'clip_sha256':fsha(c['media']['clip']),'frame_index':s['frame'],'frame_time_s':round((s['frame']-1)/ (H==480 and 29.97 or (59.94 if name=='cup' else 29.97)),3),
            'frame_sha256':sha(im.tobytes()),'frame_size':[W,H],'crop':[bx0,by0,bx1,by1],'seed_sha256':sha(seed.tobytes()),'seeds':{k_:(v if not isinstance(v,tuple) else list(v)) for k_,v in s.items() if k_ not in('clip','frame')},
            'op':'cv2.grabCut(GC_INIT_WITH_MASK,5 iters,RNG seed 7) -> MORPH_OPEN 3 -> largest component -> fill (not ring) -> gaussian 0.6 px edge','log':log,
            'matte':'layers/%s_matte.png'%name,'matte_sha256':sha((m*255).tobytes()),'cutout':'layers/%s.png'%name,'cutout_sha256':sha(rgba.tobytes()),
            'measured':meas,'stage_scale':k,'r_stage':round(er*k,2),'hollow_r_stage':(round(meas['hollow']['r_src']*k,2) if 'hollow' in meas else None),
            'centre_in_cutout':[ex-bx0,ey-by0],'hollow_centre_in_cutout':([meas['hollow']['centre_src'][0]-bx0,meas['hollow']['centre_src'][1]-by0] if 'hollow' in meas else None),
            'rights':RIGHTS,'sam':'not installed, not used'}
        print(name,json.dumps(out[name]['measured']),out[name]['r_stage'],out[name]['hollow_r_stage'])
    json.dump(out,open(os.path.join(LAY,'objects.json'),'w'),indent=1)
    return out
if __name__=='__main__':
    o=run()
    tiles=[]
    for n in o:
        im=cv2.imread(os.path.join(LAY,n+'.png'),cv2.IMREAD_UNCHANGED); a=im[...,3:]/255.0
        t=(im[...,:3]*a+np.array([234,243,251])*(1-a)).astype(np.uint8); s=300/max(t.shape[:2]); t=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
        c=np.full((300,300,3),(234,243,251),np.uint8); c[:t.shape[0],:t.shape[1]]=t; tiles.append(c)
    cv2.imwrite(os.path.join(SRC,'cut_check.jpg'),np.hstack(tiles))
