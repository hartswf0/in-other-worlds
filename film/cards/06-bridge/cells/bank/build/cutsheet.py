import cv2,numpy as np,sys
S='/home/user/in-other-worlds/film/cards/06-bridge/sources/bank/'
fr=[int(x) for x in sys.argv[2:]] or list(range(1,300,20))
row=[]
for f in fr:
    t=np.full((240,320,3),(52,61,25),np.uint8)
    for k in 'LR':
        c=cv2.imread(S+'cut/%04d%s.png'%(f,k),-1); m=cv2.imread(S+'matte/%04d%s.png'%(f,k),0)
        if c is None: continue
        ys,xs=np.nonzero(m); x0,y0=xs.min(),ys.min(); h,w=c.shape[:2]; a=c[:,:,3:]/255.
        t[y0:y0+h,x0:x0+w]=(c[:,:,:3]*a+t[y0:y0+h,x0:x0+w]*(1-a)).astype(np.uint8)
    cv2.putText(t,str(f),(4,14),0,0.45,(255,255,255),1); row.append(t)
n=5; rows=[np.hstack(row[i:i+n]) for i in range(0,len(row)-len(row)%n,n)]
cv2.imwrite(sys.argv[1],np.vstack(rows))
