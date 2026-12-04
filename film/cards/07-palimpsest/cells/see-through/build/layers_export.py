import json,os,shutil,glob
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=os.path.join(os.path.dirname(os.path.dirname(CELL)),'sources/see-through/work'); L=os.path.join(CELL,'layers'); ix={}
shutil.rmtree(L,ignore_errors=True); os.makedirs(L)
for sub,step in (('man','d3'),('case','d4')):
    os.makedirs(os.path.join(L,sub),exist_ok=True)
    for p in sorted(glob.glob(os.path.join(W,sub,'*.png')))[::(2 if sub=='man' else 4)]:
        shutil.copy(p,os.path.join(L,sub)); ix[f'layers/{sub}/{os.path.basename(p)}']={'step':step,'what':'RGBA cut-out at source size 320x240, straight alpha'}
for f,step,what in (('case_matte.png','d4','case/X-ray shared matte, source px'),('pool_sheet.png','d5','cover matte on sheet canvas, origin (900,1000), from cell cover layer'),('stock.png','d5','cover stock on the same canvas')):
    shutil.copy(os.path.join(W,f),L); ix['layers/'+f]={'step':step,'what':what}
json.dump(ix,open(os.path.join(L,'index.json'),'w'),indent=1)

import numpy as np,cv2
# reusable: the returned line (C8) as RGBA on the sheet canvas
q=np.load(os.path.join(W,'query_C3_ring1.npy')); pool=cv2.imread(os.path.join(W,'pool_sheet.png'),0); m=np.zeros(pool.shape,np.uint8)
pts=np.round((q[:,:2]-[900,1000])*16).astype(np.int32)
for a in range(len(pts)):
    b=(a+1)%len(pts)
    if q[a,2] or q[b,2]: cv2.line(m,tuple(pts[a]),tuple(pts[b]),255,9,cv2.LINE_AA,4)
m[pool==0]=0; rgba=np.zeros(pool.shape+(4,),np.uint8); rgba[:,:,:3]=(7,22,29); rgba[:,:,3]=m
cv2.imwrite(os.path.join(L,'ring1_through_cover.png'),rgba); ix['layers/ring1_through_cover.png']={'step':'d7','what':'C8: ring 1 clipped to the cover matte, black RGBA, sheet canvas origin (900,1000)'}
json.dump(ix,open(os.path.join(L,'index.json'),'w'),indent=1)
