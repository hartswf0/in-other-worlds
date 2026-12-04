#!/usr/bin/env python3
"""cut.py - cuts this cell's own layers into layers/ (RGBA png, grey + alpha, source resolution):
  crane_NN.png  the upper flying crane of Bosque del Apache NWR (2005) clip ad58742c, source frames c127-c180 (24 fps),
                printed in luminance only. Seeded by difference from the sky median, refined with cv2.grabCut. 320x240 source.
  sheet_NN.png  the white cloth the woman shakes out and the hung sheet behind it, Health: Your Posture (1953) clip 0f8a091e,
                clip 27.0-29.0 s at 12 fps. Bright-pixel seed inside a hand-placed scissor window (straight cuts at the
                blouse and through the hung sheet: declared), refined with cv2.grabCut.
  type_wordmark.png / type_sentence.png  ink masks cut from ref/card.png (not set in a font), scaled 960/361 at render.
extract.sh must have been run. No SAM model is installed (B30 not enacted): grabCut + thresholds + hand windows."""
import cv2, numpy as np, json, os, glob
from rig import SRC, LAY, CARD
os.makedirs(LAY,exist_ok=True); rec={}
def biggest(m,k=1):
    n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8)
    if n<2: return m*0
    order=np.argsort(-st[1:,4])[:k]+1; return np.isin(lab,order)
def soft(mask):   # 1-px feathered alpha from a hard matte (B31 in part: no matting solver installed)
    return cv2.GaussianBlur((mask*255).astype(np.uint8),(3,3),0.6)
# ---- crane: ONE frame. The shot (c127-c180) is a freeze frame in the source: there is no real wing cycle in this clip
# (found by looking at enlarged frames; recorded in amendments.md). The bird is cut once and hinged at the shoulders
# as a three-piece paper puppet (body, left wing, right wing); the wing beat is HANDMADE frame by frame in scene.py.
im=cv2.imread(os.path.join(SRC,'crane','c136.png')); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
X0,Y0,X1,Y1=150,15,290,85; roi=g[Y0:Y1,X0:X1]; sky=np.median(roi)
bgm=cv2.medianBlur(roi,31).astype(int)   # sky has a slow gradient: difference from the local sky, all blobs kept (the bird is alone in this window)
seed=np.abs(roi.astype(int)-bgm)>9; seed=cv2.morphologyEx(seed.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))>0; seed=biggest(seed,1)
gc=np.full(roi.shape,cv2.GC_BGD,np.uint8); gc[cv2.dilate(seed.astype(np.uint8),np.ones((7,7),np.uint8))>0]=cv2.GC_PR_BGD
gc[seed]=cv2.GC_PR_FGD; gc[cv2.erode(seed.astype(np.uint8),np.ones((3,3),np.uint8))>0]=cv2.GC_FGD
cv2.grabCut(im[Y0:Y1,X0:X1],gc,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK); m=biggest(seed|(((gc==1)|(gc==3))&(cv2.dilate(seed.astype(np.uint8),np.ones((3,3),np.uint8))>0)))
# grabCut alone lost the white wing and body (white is within 15/255 of this sky): hand scissor polygons (roi px) bound the three pieces,
# and inside them the matte is every pixel that differs from the local sky by more than 7/255, closed.
POLY={'wl':[(13,26),(30,23),(50,24),(62,30),(65,38),(56,37),(46,32),(30,31),(14,32)],
      'wr':[(74,30),(86,26),(100,29),(120,39),(118,44),(100,40),(88,37),(78,39)],
      'body':[(47,42),(56,35),(64,30),(76,30),(80,38),(85,46),(85,56),(77,51),(73,59),(63,59),(63,49),(56,48),(48,47)]}
diff=cv2.morphologyEx((np.abs(roi.astype(int)-bgm)>7).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))>0
def pm(p):
    z=np.zeros(roi.shape,np.uint8); cv2.fillPoly(z,[np.array(p,np.int32)],1); return z>0
wl=pm(POLY['wl'])&(diff|m); wr=pm(POLY['wr'])&(diff|m)&~wl; body=pm(POLY['body'])&(diff|m)&~wl&~wr
m=wl|wr|body; ys,xs=np.where(m); cx=70; HL=(62,34); HR=(77,34)
for n,mm in (('body',body),('wl',wl),('wr',wr)):
    cv2.imwrite(os.path.join(LAY,f'crane_{n}.png'),np.dstack([roi,roi,roi,soft(mm)]))
feet=int(ys[np.abs(xs-cx)<8].max())
rec['crane']={'src_frame':136,'clip_t':round(135/24,3),'roi_in_320x240':[X0,Y0,X1,Y1],'pieces':['crane_body.png','crane_wl.png','crane_wr.png'],
              'polygons_roi_px':POLY,'hinge_left':list(map(int,HL)),'hinge_right':list(map(int,HR)),'feet':[cx,feet],'area':int(m.sum()),'seed_px':int(seed.sum()),
              'mean_lum':float(roi[m].mean()),'sky':float(sky),'note':'freeze frame in source; wings hinged and animated by hand'}
cr=[{'file':'crane_body.png'},{'file':'crane_wl.png'},{'file':'crane_wr.png'}]
# ---- sheet: 24 frames, s037..s060 (12 fps from clip 24 s -> clip t = 24+(i-1)/12)
sh=[]
for k,i in enumerate(range(37,61)):
    im=cv2.imread(os.path.join(SRC,'sheet',f's{i:03d}.png')); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    win=np.zeros(g.shape,bool); win[70:440,200:430]=True; win[70:275,200:262]=False      # scissor window (blouse corner removed)
    seed=biggest((g>150)&win)
    gc=np.full(g.shape,cv2.GC_BGD,np.uint8); gc[win]=cv2.GC_PR_BGD; gc[seed]=cv2.GC_PR_FGD
    gc[cv2.erode(seed.astype(np.uint8),np.ones((5,5),np.uint8))>0]=cv2.GC_FGD
    try: cv2.grabCut(im,gc,None,np.zeros((1,65)),np.zeros((1,65)),2,cv2.GC_INIT_WITH_MASK); m=((gc==1)|(gc==3))&win
    except cv2.error: m=seed
    m=biggest(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0)
    ys,xs=np.where(m); bx0,by0,bx1,by1=xs.min(),ys.min(),xs.max()+1,ys.max()+1
    gg=g[by0:by1,bx0:bx1]; al=soft(m[by0:by1,bx0:bx1])
    cv2.imwrite(os.path.join(LAY,f'sheet_{k:02d}.png'),np.dstack([gg,gg,gg,al]))
    sh.append({'file':f'sheet_{k:02d}.png','src_frame':i,'clip_t':round(24+(i-1)/12,3),'x0':int(bx0),'y0':int(by0),'w':int(bx1-bx0),'h':int(by1-by0),
               'area':int(m.sum()),'seed_px':int(seed.sum()),'mean_lum':float(g[m].mean())})
rec['sheet']=sh
# ---- type: ink masks from the plate crop
card=cv2.imread(os.path.join(CARD,'ref','card.png')); geo=json.load(open(os.path.join(CARD,'ref','geometry.json')))
g=cv2.cvtColor(card,cv2.COLOR_BGR2GRAY).astype(np.float32); paper=np.median(g)
for name in ('wordmark','sentence'):
    x0,y0,x1,y1=geo['type_card_px'][name]; x0-=3; y0-=3; x1+=3; y1+=3
    a=np.clip((paper-g[y0:y1,x0:x1])/(paper-40),0,1); a[a<0.12]=0
    cv2.imwrite(os.path.join(LAY,f'type_{name}.png'),np.dstack([np.zeros_like(a,np.uint8)+20]*3+[(a*255).astype(np.uint8)]))
    rec['type_'+name]={'file':f'type_{name}.png','card_px_box':[x0,y0,x1,y1],'stage_px_origin':[round(x0*960/361,1),round(y0*960/361,1)],'scale':960/361,
                       'ink_px_card':int((a>0.5).sum())}
json.dump(rec,open(os.path.join(LAY,'index.json'),'w'),indent=1)
# look sheets
def sheet(items,name,bg):
    tiles=[]
    for r in items:
        p=cv2.imread(os.path.join(LAY,r['file']),cv2.IMREAD_UNCHANGED); t=np.zeros((130,130,3),np.float32)+bg
        s=min(126/p.shape[1],126/p.shape[0]); q=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=q[:,:,3:4]/255.
        t[:q.shape[0],:q.shape[1]]=t[:q.shape[0],:q.shape[1]]*(1-a)+q[:,:,:3]*a; tiles.append(t.astype(np.uint8))
    while len(tiles)%12: tiles.append(np.zeros((130,130,3),np.uint8)+np.uint8(bg))
    cv2.imwrite(os.path.join(SRC,name),np.vstack([np.hstack(tiles[i:i+12]) for i in range(0,len(tiles),12)]))
sheet(cr,'cut_crane.jpg',np.array([51,146,196],np.float32)); sheet(sh,'cut_sheet.jpg',np.array([64,75,30],np.float32))
print('crane mean lum',rec['crane']['mean_lum'],rec['crane'],'ochre lum 150.1; sheet mean lum',np.mean([s['mean_lum'] for s in sh]),'green lum 60.3')
