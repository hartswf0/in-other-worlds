import cv2,numpy as np,sys
S='/home/user/in-other-worlds/film/cards/07-palimpsest/sources/see-through/'
def man_matte(im,p):
    g0=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    g=cv2.GaussianBlur(g0,(5,5),0).astype(np.float32)
    h,w=g.shape; X,Y=np.meshgrid(np.arange(w),np.arange(h))
    gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); grad=np.hypot(gx,gy)
    wallish=((g>p['wall_lo'])&(g<p['wall_hi'])&(grad<p['grad_max'])).astype(np.uint8)
    n,lab=cv2.connectedComponents(wallish,connectivity=4)
    seeds=set(np.unique(lab[0:p['seed_rows'],p['left_guard']:])); seeds.discard(0)
    wall=np.isin(lab,list(seeds))
    wall=cv2.dilate(wall.astype(np.uint8),np.ones((p['grow'],p['grow']),np.uint8))>0
    # dark chair block: dark pixels connected to the left guard column, left of machine
    dark=((g<p['dark_max'])&(X<p['machine_x'])).astype(np.uint8)
    n,lab=cv2.connectedComponents(dark,connectivity=4)
    s2=set(np.unique(lab[p['chair_y']:,p['left_guard']:p['left_guard']+p['chair_w']])); s2.discard(0)
    chair=np.isin(lab,list(s2))&(Y>p['chair_y'])
    bg=wall|chair|(X<p['left_guard'])
    a=(~bg).astype(np.uint8)
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(a)
    a=(lab==1+st[1:,4].argmax()).astype(np.uint8)
    inv=1-a; n,lab,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n):
        if st[i,4]<p['hole_max']: a[lab==i]=1
    return a*255
P=dict(wall_lo=95,wall_hi=215,grad_max=38,seed_rows=4,left_guard=45,grow=3,dark_max=70,machine_x=170,chair_y=45,chair_w=30,hole_max=1500)
if __name__=='__main__':
    out=[]
    for k in (302,310,318,326,334):
        im=cv2.imread(S+f'photo/{k:04d}.png'); a=man_matte(im,P)
        c=np.full(im.shape,(230,241,249),np.uint8); c[a>0]=im[a>0]; out.append(cv2.resize(c,(480,360)))
    cv2.imwrite(S+'segtest.jpg',np.hstack(out))
