#!/usr/bin/env python3
"""render.py - B45 occlusion compositing driven by a trace (S013). Usage:
  python3 build/render.py                -> silent picture sources/who-is-in-front/picture.mp4 + stats.json (cell frames)
  python3 build/render.py --strip T OUT  -> contact strip of trace file T (e.g. the intervention replay)
Layers per frame (RGBA, 960x960): paper | ochre_crescent | green_crescent | man | mower | boy | overlap.
The naive stack (ochre disc over green disc, or the reverse) is cyclic across the film and inside BLACK;
it is resolved as SCION 45 prescribes: the overlap is split off as its own sublayer, with a holdout mask
against both discs and every figure layer. Discs are an exact partition by antialiased coverage:
  frame = paper(1-aO)(1-aG) + ochre aO(1-aG) + green aG(1-aO) + fill aO aG ; figures are held out of the hard lens."""
import cv2, numpy as np, json, os, sys, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','who-is-in-front')); LAY=os.path.join(CELL,'layers')
W=960
COL={'paper':(251,243,234),'ochre':(196,146,51),'green':(30,75,64),'black':(32,29,23)}
FILL={'OCHRE':COL['ochre'],'GREEN':COL['green'],'BLACK':COL['black'],'PAPER':COL['paper'],'NONE':COL['paper']}
LAYER_DAG=[('paper','ochre_crescent'),('paper','green_crescent'),('ochre_crescent','man'),('green_crescent','mower'),('mower','boy'),
           ('man','overlap'),('boy','overlap'),('mower','overlap'),('ochre_crescent','overlap'),('green_crescent','overlap')]
G={ # placement (stage px), chosen from test frames
 'man_scale':1.55,'man_ref_x':236,'man_feet_src_y':291,'man_feet_dy':168,'man_pen':38,'man_own_max':150,
 'boy_scale':1.5,'boy_gap':28,'boy_own_max':170,'boy_feet_dy':186,'mower_rot_deg':42.0,'mower_sunlit_mattes':6,
}
ix=json.load(open(os.path.join(LAY,'index.json')))
def load(name):
    out=[]
    for r in ix[name]:
        p=cv2.imread(os.path.join(LAY,r['file']),cv2.IMREAD_UNCHANGED); out.append((r,p[:,:,0].copy(),p[:,:,3].copy()))
    return out
MAN=load('man'); BOY=load('boy'); MOW=load('mower')
def disc_alpha(cx,cy,r):
    S=4; m=np.zeros((W*S,W*S),np.uint8); cv2.circle(m,(int(round((cx+0.5)*S)),int(round((cy+0.5)*S))),int(round(r*S)),255,-1)   # +0.5: pixel centres sit at integer coordinates, as in disc_hard
    return cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
def disc_hard(cx,cy,r):
    yy,xx=np.mgrid[0:W,0:W]; return ((xx-cx)**2+(yy-cy)**2)<=r*r
def place(grey,alpha,M):
    g=cv2.warpAffine(grey,M,(W,W),flags=cv2.INTER_LANCZOS4,borderValue=0)
    a=cv2.warpAffine(alpha,M,(W,W),flags=cv2.INTER_LINEAR,borderValue=0)
    return g,a.astype(np.float32)/255.
def man_layer(o,ox):
    r,g,a=MAN[min(len(MAN)-1,max(0,o['pose']))]; s=G['man_scale']
    tx=min(o['fig_front_x']+G['man_pen'],ox+G['man_own_max']+o['off'])-s*(G['man_ref_x']-r['x0']); ty=o['disc_y']+G['man_feet_dy']-s*(G['man_feet_src_y']-r['y0'])
    return place(g,a,np.float32([[s,0,round(tx)],[0,s,round(ty)]]))
def boy_layers(o,gx):
    k=o['pose']%len(BOY); r,g,a=BOY[k]; rm,gm,am=MOW[k]; s=G['boy_scale']
    # mirrored: source x -> (r.x0+r.w) - x ; boy bbox left edge sits at front+gap, feet on feet line
    left=max(o['fig_front_x']+G['boy_gap'],gx-G['boy_own_max']-o['off']); top=o['disc_y']+G['boy_feet_dy']-s*r['h']
    Mb=np.float32([[-s,0,round(left)+s*r['w']],[0,s,round(top)]])
    gb,ab=place(g,a,Mb)
    # mower: hinge = upper-left end of the handle in source; rotate about it (steeper handle), then same mirror+scale
    def hinge(rec,al):
        ys,xs=np.where(al[:al.shape[0]*2//3]>100); hx=xs.min(); hy=ys[xs<=hx+3].mean(); return hx,hy
    hx0,hy0=hinge(rm,am)                                   # where this boy frame holds the handle (his own frame's mower)
    k2=k%G['mower_sunlit_mattes']; rm2,gm,am=MOW[k2]       # the mower picture comes from the sunlit frames (it reads on green); hinged at his hands
    hx,hy=hinge(rm2,am)
    th=np.deg2rad(G['mower_rot_deg']); c,sn=np.cos(th),np.sin(th)
    R=np.array([[c,-sn,hx-c*hx+sn*hy],[sn,c,hy-sn*hx-c*hy],[0,0,1]])       # rotate about hinge (steeper handle)
    T=np.array([[1,0,rm['x0']-r['x0']+hx0-hx],[0,1,rm['y0']-r['y0']+hy0-hy],[0,0,1]])     # mower crop -> boy crop coords, hinge on his hands
    Mm=(np.vstack([Mb,[0,0,1]])@T@R)[:2].astype(np.float32)
    gmw,amw=place(gm,am,Mm)
    return (gb,ab),(gmw,amw)
k3=np.ones((3,3),np.uint8)
def compose(row,want_layers=False,fill_override=None,figures=True):
    M,B=row['objects']
    aO=disc_alpha(M['disc_x'],M['disc_y'],214.1); aG=disc_alpha(B['disc_x'],B['disc_y'],214.9)
    hO=disc_hard(M['disc_x'],M['disc_y'],214.1); hG=disc_hard(B['disc_x'],B['disc_y'],214.9)
    lens=hO&hG; lens_d=cv2.dilate(lens.astype(np.uint8),k3)>0
    fill=np.array(fill_override if fill_override is not None else FILL[row['overlap']],np.float32)
    P=np.array(COL['paper'],np.float32); O=np.array(COL['ochre'],np.float32); Gc=np.array(COL['green'],np.float32)
    aO3=aO[...,None]; aG3=aG[...,None]
    img=P*(1-aO3)*(1-aG3)+O*aO3*(1-aG3)+Gc*aG3*(1-aO3)+fill*aO3*aG3
    st={'f':row['f'],'lens_px':int(lens.sum())}
    if figures:
        gm,am=man_layer(M,M['disc_x']); (gb,ab),(gw,aw)=boy_layers(B,B['disc_x'])
        pre={'man':am.copy(),'boy':ab.copy(),'mower':aw.copy()}
        am=am*(aO>=0.999)*(~lens_d); ab=ab*(aG>=0.999)*(~lens_d); aw=aw*(aG>=0.999)*(~lens_d)     # holdout: own disc minus overlap
        for g,a in ((gm,am),(gw,aw),(gb,ab)):
            img=img*(1-a[...,None])+g.astype(np.float32)[...,None]*a[...,None]
        st['fig_px_in_lens']=int(((am>0)|(ab>0)|(aw>0))[lens].sum())
        st['held_out_px']={n:int(((pre[n]>0.5)&lens_d).sum()) for n in pre}
        st['out_of_disc_px']={'man':int(((pre['man']>0.5)&(aO<0.999)).sum()),'boy':int(((pre['boy']>0.5)&(aG<0.999)).sum()),'mower':int(((pre['mower']>0.5)&(aG<0.999)).sum())}
        st['pre_px']={n:int((pre[n]>0.5).sum()) for n in pre}
        for n,a in (('man',am),('boy',ab),('mower',aw)):
            ys=np.where((a>0.5).any(axis=1))[0]; st[n+'_h']=int(ys.max()-ys.min()+1) if len(ys) else 0
        st['alpha_valid']=bool(all((a.min()>=0 and a.max()<=1 and np.isfinite(a).all()) for a in (am,ab,aw,aO,aG)))
        st['lum']={'man':float((gm*am).sum()/max(am.sum(),1)),'boy':float((gb*ab).sum()/max(ab.sum(),1)),'mower':float((gw*aw).sum()/max(aw.sum(),1))}
    out=np.clip(img+0.5,0,255).astype(np.uint8)
    lens_in=cv2.erode(lens.astype(np.uint8),np.ones((5,5),np.uint8))>0   # interior: 2 px inside the antialiased arcs
    st['lens_interior_px']=int(lens_in.sum())
    if lens_in.sum()>0:
        px=out[lens_in]; u=np.unique(px,axis=0); st['lens_unique_colours']=int(len(u)); st['lens_rgb']=[int(v) for v in np.median(px,axis=0)]
    else: st['lens_unique_colours']=0; st['lens_rgb']=None
    if want_layers: return out,st,{'lens':lens,'aO':aO,'aG':aG}
    return out,st
def enc(path):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x960','-r','24','-i','-','-an','-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-r','24',path],stdin=subprocess.PIPE)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--strip':
        rows=json.load(open(sys.argv[2]))['frames']; fs=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else list(range(0,len(rows),24))
        tiles=[cv2.resize(compose(rows[f])[0],(240,240),interpolation=cv2.INTER_AREA) for f in fs]
        cols=8; rws=[np.hstack(tiles[i:i+cols]+[np.full((240,240,3),255,np.uint8)]*(cols-len(tiles[i:i+cols]))) for i in range(0,len(tiles),cols)]
        cv2.imwrite(sys.argv[3],cv2.cvtColor(np.vstack(rws),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85]); sys.exit()
    rows=json.load(open(os.path.join(CELL,'trace.json')))['frames']
    only=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[1]=='--test' else None
    if only:
        tiles=[compose(rows[f])[0] for f in only]
        cv2.imwrite(os.path.join(SRC,'test.jpg'),cv2.cvtColor(np.hstack([cv2.resize(t,(640,640),interpolation=cv2.INTER_AREA) for t in tiles]),cv2.COLOR_RGB2BGR)); sys.exit()
    p=enc(os.path.join(SRC,'picture.mp4')); stats=[]
    os.makedirs(os.path.join(SRC,'frames-pre'),exist_ok=True)
    for row in rows:
        img,st=compose(row); stats.append(st); p.stdin.write(img.tobytes())
        if row['f']%12==0 or row['overlap_changed']: cv2.imwrite(os.path.join(SRC,'frames-pre',f"f{row['f']:03d}.png"),cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
    p.stdin.close(); p.wait()
    json.dump(stats,open(os.path.join(SRC,'stats.json'),'w'))
    print('rendered',len(stats))
