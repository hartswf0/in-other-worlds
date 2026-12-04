import json,os,shutil,glob
CELL=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W=os.path.join(os.path.dirname(os.path.dirname(CELL)),'sources/see-through/work'); L=os.path.join(CELL,'layers'); ix={}
for sub,step in (('man','d3'),('case','d4')):
    os.makedirs(os.path.join(L,sub),exist_ok=True)
    for p in sorted(glob.glob(os.path.join(W,sub,'*.png')))[::(2 if sub=='man' else 4)]:
        shutil.copy(p,os.path.join(L,sub)); ix[f'layers/{sub}/{os.path.basename(p)}']={'step':step,'what':'RGBA cut-out at source size 320x240, straight alpha'}
for f,step,what in (('case_matte.png','d4','case/X-ray shared matte, source px'),('pool_src.png','d5','pool matte, source px, clip frame 170'),('pool_sheet.png','d5','pool matte on sheet canvas, origin (900,1000)')):
    shutil.copy(os.path.join(W,f),L); ix['layers/'+f]={'step':step,'what':what}
json.dump(ix,open(os.path.join(L,'index.json'),'w'),indent=1)
