"""Silent, textless frame run of one execution (cause test before assembly): python3 build/strip.py host guest t0 t1 step k cx cy out.jpg"""
import os,sys,json,cv2,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); CELL=os.path.dirname(HERE); CARD=os.path.dirname(os.path.dirname(CELL)); PUT=os.path.join(CARD,'cells','put')
import nest,draw,things as TG
h,g,t0,t1,step,k,cx,cy,out=sys.argv[1:10]; t0,t1,step=int(t0),int(t1),int(step); k,cx,cy=float(k),float(cx),float(cy)
tr=nest.nest(TG.THINGS[h],TG.THINGS[g],ticks=t1)
print(tr['outcome'],[(e['tick'],e['event']) for e in tr['events'] if e['object']==g],'maxwrist',max(abs(s['pose']['wrist']) for s in tr['ticks'])*57.3)
V=draw.view(k,[cx,cy]); tiles=[cv2.resize(draw.render(nest.display_list(tr,TG.THINGS,t),V,TG.IMAGES),(240,240),interpolation=cv2.INTER_AREA) for t in range(t0,t1,step)]
for i,t in enumerate(tiles): t[:, -1]=0
while len(tiles)%8: tiles.append(np.full((240,240,3),255,np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(tiles[i:i+8]) for i in range(0,len(tiles),8)]),[cv2.IMWRITE_JPEG_QUALITY,85])
