"""Cut the Wallops hand (clip e617813e, frame 598 of the cached 640x480 clip) into four FK parts.
Seeds are hand-drawn polygons (manual, logged here); cv2.grabCut refines the outer silhouette
inside a band around the polygon; no SAM model is installed. Output: ../layers/hand_*.png (RGBA,
straight alpha, source greys untouched) and ../layers/hand_rig.json (pivots, bones in source px)."""
import cv2, numpy as np, json, os, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.join(CELL,'..','..','sources','put','wal','0598.png')
FRAME_INDEX=598  # 1-based png index from ffmpeg; t = 597/29.97 s into the clip
POLY={
 'fingers':[(150,128),(200,113),(250,106),(300,106),(345,112),(372,128),(376,160),(372,188),(362,197),(348,196),(338,175),(328,155),(315,146),(300,150),(280,147),(240,149),(212,160),(190,165),(160,160)],
 'thumb':[(135,190),(170,200),(200,218),(240,238),(275,260),(292,278),(293,292),(280,301),(255,302),(225,296),(190,286),(150,278),(125,250)],
 'palm':[(95,135),(150,128),(160,160),(212,160),(228,200),(222,226),(200,218),(170,200),(135,190),(125,250),(150,278),(95,272)],
 'forearm':[(0,118),(60,128),(100,136),(100,272),(40,262),(0,255)],
}
JOINTS={'root':(-40,195),'wrist':(100,200),'thumb_base':(145,235),'thumb_tip':(286,288),'knuckle':(165,145),'finger_tip':(366,190)}
CAP={'fingers':('knuckle',26),'thumb':('thumb_base',34),'palm':('wrist',62),'forearm':('wrist',62)}
def main():
    im=cv2.imread(SRC); h,w=im.shape[:2]
    union=np.zeros((h,w),np.uint8)
    for p in POLY.values(): cv2.fillPoly(union,[np.array(p,np.int32)],255)
    k=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
    sure_fg=cv2.erode(union,k(13)); sure_bg=255-cv2.dilate(union,k(13))
    mask=np.full((h,w),cv2.GC_PR_FGD,np.uint8)
    mask[union==0]=cv2.GC_PR_BGD; mask[sure_fg>0]=cv2.GC_FGD; mask[sure_bg>0]=cv2.GC_BGD
    bgd=np.zeros((1,65),np.float64); fgd=np.zeros((1,65),np.float64)
    cv2.grabCut(im,mask,None,bgd,fgd,5,cv2.GC_INIT_WITH_MASK)
    gc=np.where((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD),255,0).astype(np.uint8)
    gc=cv2.morphologyEx(gc,cv2.MORPH_OPEN,k(5))
    # keep largest component; edge alpha: 1.2 px gaussian feather of the binary matte (an edge antialias, not a look)
    n,lab,st,_=cv2.connectedComponentsWithStats(gc)
    gc=np.where(lab==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    alpha=cv2.GaussianBlur(gc,(0,0),1.0)
    agree=float(((gc>0)&(union>0)).sum())/float(((gc>0)|(union>0)).sum())
    os.makedirs(os.path.join(CELL,'layers'),exist_ok=True)
    out={'source_frame_png_index':FRAME_INDEX,'source_time_s':round((FRAME_INDEX-1)/29.97,3),
         'source_sha256':hashlib.sha256(open(SRC,'rb').read()).hexdigest(),
         'method':'manual polygons (seeds) + cv2.grabCut GC_INIT_WITH_MASK, 5 iters, 13 px band; MORPH_OPEN 5; largest component; 1 px gaussian edge; SAM not installed, not used',
         'polygon_vs_grabcut_iou':round(agree,4),'joints_src_px':JOINTS,'polygons_src_px':POLY,'caps':CAP,'parts':{}}
    for name,p in POLY.items():
        m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255)
        j,r=CAP[name]; cv2.circle(m,tuple(int(v) for v in JOINTS[j]),r,255,-1)
        m=cv2.dilate(m,k(5))  # part regions overlap slightly; the union alpha decides the outer edge
        a=(alpha.astype(np.float32)*(cv2.GaussianBlur(m,(0,0),0.8).astype(np.float32)/255)).astype(np.uint8)
        rgba=np.dstack([im,a]); fn=os.path.join(CELL,'layers','hand_%s.png'%name)
        cv2.imwrite(fn,rgba); out['parts'][name]={'file':'layers/hand_%s.png'%name,'alpha_px':int((a>127).sum())}
    cv2.imwrite(os.path.join(CELL,'layers','hand_union_matte.png'),alpha)
    json.dump(out,open(os.path.join(CELL,'layers','hand_rig.json'),'w'),indent=1)
    # check image on paper
    pap=np.full((h,w,3),(234,243,251),np.float32); a=alpha[...,None].astype(np.float32)/255
    chk=(im*a+pap*(1-a)).astype(np.uint8)
    for n_,(x,y) in JOINTS.items(): cv2.circle(chk,(int(x),int(y)),4,(0,0,255),-1)
    cv2.imwrite(os.path.join(CELL,'..','..','sources','put','hand_check.jpg'),cv2.resize(chk[60:340,0:420],None,fx=2,fy=2))
    print('iou',agree)
main()
