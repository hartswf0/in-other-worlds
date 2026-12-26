"""The garden figure: a quiet face, hair of flowers that goes into the earth, and water that goes from the hand.
A design on the computer. The face, the hair and the hand are placed by eye. Nobody checked that they hold."""
import sys,math,random
from sculpt import *
R=random.Random(7)
SK,GR,BG,LI,DG,ST,DS,WA=378,2,10,27,288,71,72,43
def lerp(a,b,t): return a+(b-a)*max(0,min(1,t))
def bump(x,y,rx_,ry_,h,p=2): q=(abs(x)/rx_)**p+(abs(y)/ry_)**p; return h*max(0,1-q)**.5 if q<1 else 0
FX,FZ,FN=-3.0,-3.0,27           # where the chin is: x and z in studs, height in plates
TURN=rz(7)@ry(-9)@rx(-7)
def face(m):
    F=rx(90); W,HH=9.2,24.0
    def depth(x,k):
        q=(abs(x)/W)**2.3+(abs(k-12.4)/12.4)**2.5
        if q>=1: return None
        jaw=lerp(.80,1,k/8.5)
        if abs(x)>W*jaw: return None
        d=15*(1-(abs(x)/(W*jaw))**2.3*.96-(abs(k-12.4)/12.4)**2.5*.7*(1 if k<12.4 else .9))**.5 if (abs(x)/(W*jaw))**2.3*.96+(abs(k-12.4)/12.4)**2.5*.7<1 else 0
        for s in (-1,1):
            d-=bump(x-s*4.1,k-13.7,3.1,2.1,3.2); d+=bump(x-s*4.1,k-13.5,2.7,1.75,4.2)      # the socket and the closed lid
            d+=bump(x-s*4.0,k-16.9,3.3,1.0,1.6)                                             # brow
            d+=bump(x-s*4.6,k-9.0,2.6,2.6,1.6)                                              # cheek
        if 8.4<k<16.5: d+=bump(x,0,lerp(2.1,1.6,(k-9)/5),1,lerp(7.2,1.6,(k-8.6)/7.6))      # nose
        if 8.3<k<10.4: d+=bump(x,k-9.2,2.6,1.3,2.6)
        d+=bump(x,k-6.6,3.0,1.0,2.8)+bump(x,k-4.4,2.7,1.0,3.2)                               # lips
        d+=bump(x,k-2.2,2.6,1.7,2.2)
        return max(1,d)
    m.push(TURN,(FX*20,-8*FN,FZ*20)); m.push(F,(0,0,0))
    s=Solid(); dark=set()
    for i in range(-10,10):
        for k in range(0,25):
            d=depth(i+.5,k+.5)
            if d is None: continue
            t=round(d); x=i+.5
            c=SK
            e=abs(x)-4.1
            if (k==12 and 1.2<abs(e)<3.2) or (k==11 and abs(e)<1.9): c=DG      # the line of the lashes hangs down in the middle
            if (k==5 and abs(x)<3.1) or (k==6 and 3<abs(x)<4): c=DG
            for n in range(max(0,t-7),t): s.c[(i,k,n)]=c if n>=t-2 else SK
    s.plain=(DG,); s.build(m,skin='curve')
    cells=set()
    for i,k,n in s.c:
        q=TURN@(F@np.array((20*i+10,-8*n-4,20*k+10.)))+np.array((FX*20,-8*FN,FZ*20)); a,b,e=math.floor(q[0]/20),math.floor(q[2]/20),math.floor(-q[1]/8)
        cells|={(a,b,e+d) for d in (-2,-1,0,1,2)}
    m.pop(); m.pop(); return cells
def tubes(paths,cellz):
    """paths: [(points, radius, colour)] -> cells with the colour of the nearest strip"""
    out={}
    for pts,r,col in paths:
        P=[np.array((x,z,n/2.5)) for x,n,z in pts]
        L=[]
        for a,b in zip(P,P[1:]):
            N=max(2,int(np.linalg.norm(b-a)*2))
            for j in range(N): L.append(a+(b-a)*j/N)
        L.append(P[-1]); T=len(L)
        for j,q in enumerate(L):
            rr=r(j/T) if callable(r) else r
            for i in range(math.floor(q[0]-rr),math.ceil(q[0]+rr)):
                for k in range(math.floor(q[1]-rr),math.ceil(q[1]+rr)):
                    for n in range(math.floor((q[2]-rr)*2.5),math.ceil((q[2]+rr)*2.5)):
                        if n<0: continue
                        d=math.dist((i+.5,k+.5,(n+.5)/2.5),q)/rr
                        if d<1 and d<out.get((i,k,n),(9,0))[0]: out[(i,k,n)]=(d,col)
    return out
def smooth(pts,n=6):
    P=[np.array(p,float) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        for j in range(n):
            t=j/n; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return out+[P[-2]]
FL={320:('24866','33291'),26:('24866','33291'),85:('32607','6141'),27:('32607','6141'),10:('32607','33291'),14:('33291','24866'),353:('24866','6141'),30:('24866','33291'),2:('32607','6141'),308:('32607','6141')}
def put_flower(m,v,T,M):
    p=FL.get(v,('6141',))[0 if R.random()<.5 else -1]; m.put(p,v,T,M@ry(R.choice((0,90,180,270))))
def bloom(m,s,every=1.0,skip=lambda q:False):
    """flowers and leaves on all that is open to the sky, and on the front of the hair"""
    c=s.c
    for (i,k,n),v in list(c.items()):
        if (i,k,n+1) in c or skip((i,k,n)): continue
        if R.random()>every: continue
        p=FL.get(v,('6141',))[0 if R.random()<.45 else -1]; m.put(p,v,(20*i+10,-8*(n+2),20*k+10),ry(R.choice((0,90,180,270))))
def leafy(m,s,other,front=True,mix=((GR,'6141'),(BG,'6141'),(BG,'32607'),(GR,'32607'),(SK,'6141'))):
    c=s.c
    for (i,k,n) in list(c):
        if (i,k,n+1) not in c and (i,k,n+1) not in other and R.random()<.8:
            v,p=R.choice(mix); m.put(p,v,(20*i+10,-8*(n+2),20*k+10),ry(R.choice((0,90,180,270))))
        elif n%3==1 and front and (i,k-1,n) not in c and (i,k-1,n) not in other and R.random()<.8:
            v,p=R.choice(mix); m.put(p,v,(20*i+10,-8*n-2,20*k-8),rx(90)@ry(R.choice((0,90,180,270))))
def garden():
    m=Model()
    # ---- the ground: stone, water, grass
    m.step('ground')
    X0,X1,Z0,Z1=-22,24,-17,9
    base={(i,k):(DS) for i in range(X0,X1) for k in range(Z0,Z1)}
    for p,c,x,z,r in rects(base,PLATE): m.put(p,c,(x,-0,z),r)
    pool=lambda i,k: -20<=i<13 and -15<=k<-7
    def edge(i,k): return (-22<=i<15 and -17<=k<-7) and not pool(i,k)
    e=Solid({(i,k,n):ST if (i*7+k*3+n)%11 else DS for i in range(X0,X1) for k in range(Z0,Z1) for n in range(0,3) if edge(i,k)})
    for q in e.c: e.c[q]=ST
    e.build(m,skin=None,rnd=R)
    top={(i,k):ST for i in range(X0,X1) for k in range(Z0,Z1) if edge(i,k)}
    for p,c,x,z,r in rects(top,TILE,False,R,6): m.put(p,c if R.random()<.8 else DS,(x,-8*4,z),r)
    g=Solid()
    for i in range(X0,X1):
        for k in range(Z0,Z1):
            if edge(i,k) or pool(i,k): continue
            h=2+2.2*max(0,(k+8)/14)+1.2*math.sin(i*.4)*.6+(1.5 if i>15 else 0)
            for n in range(0,max(1,round(h))): g.c[(i,k,n)]=GR if (i+k)%5 else BG
    g.build(m,skin=None,rnd=R)
    m.step('water')
    w={(i,k):WA for i in range(-20,13) for k in range(-15,-7)}
    for p,c,x,z,r in rects(w,TILE,False,R,6): m.put(p,c,(x,-8*2,z),r)
    for i,k in ((-15,-12),(-14,-12),(-9,-14),(4,-13),(-17,-9)): m.put('33291',R.choice((30,15)),(20*i+10,-8*3,20*k+10)); 
    for x,z in ((-15.5,-11),(5,-12.5),(-9,-13)): m.put('4150',BG,(x*20,-8*3+0,z*20))
    # ---- shoulders
    m.step('shoulders')
    body=Solid(); by=lambda x,z,n: ((abs(x+1)/13.6)**2.4+(abs(z-1.2)/6.2)**2.2+(max(0,n-3)/27)**2.3)
    for i in range(-16,16):
        for k in range(-7,9):
            for n in range(0,32):
                if by(i+.5,k+.5,n)<1 and not (i,k,n) in g.c: body.c[(i,k,n)]=GR
    neck=Solid()
    for i in range(-8,4):
        for k in range(-5,5):
            for n in range(24,40):
                if math.hypot((i+.5-FX+.6)/3.9,(k+.5-.2)/3.6)<1 and (i,k,n) not in body.c: neck.c[(i,k,n)]=SK
    whole=dict(body.c); body.hollow(2); body.build(m,skin=None,sides=lambda i,k,n:k<2,rnd=R); body.c=whole; leafy(m,body,g.c)
    m.step('neck'); neck.build(m,skin=None)
    m.step('face'); fc=face(m)
    # ---- hair: strips of flowers
    m.step('hair back')
    def strip(pts,r,c): return (smooth(pts),r,c)
    A=[];B=[]
    def P(x,k,z): return (FX+x+(.12*k),FN+k*2.5,FZ+z)      # x: from the middle of the face, k: studs above the chin, z: to the back
    for j,c in enumerate((85,27,320,26,10,2)):
        o=j*1.55; z=-4.6+j*1.5+max(0,j-3)*.3
        A.append(strip([P(1.5,22.6+j*.95,z),P(-5,21.9+j*.95,z+.1),P(-10.6-o*.4,15.5,z+.5),P(-12.2-o*.36,7,z+1),P(-12-o*.36,-1,z+1),P(-10.8-o*.36,-7.5+j*.3,z+.6)],lambda t:lerp(1.9,1.45,t),c))
    for j,c in enumerate((27,85,26,320,10,14)):
        o=j*1.55; z=-4.4+j*1.5+max(0,j-3)*.3
        B.append(strip([P(-.5,22.8+j*.95,z),P(5.6,21.6+j*.95,z+.1),P(11.2+o*.4,14,z+.5),P(13.4+o*.5,4,z+1),P(16+o*.55,-6,z+.4),P(20+o*.45,-15,z-1),P(25.4+o*.2,-20.8,z-1.8)],lambda t:lerp(1.9,1.6,t),c))
    back=strip([P(-5,15,4.5),P(-6,4,5),P(-6,-5,5)],4.2,308),strip([P(5,15,4.5),P(6,4,5),P(9,-7,5)],4.4,308),strip([P(0,17,3.2),P(0,5,4.6),P(0,-4,4.6)],4.6,308)
    skipset=set(body.c)|set(neck.c)|set(g.c)|fc
    def hair(name,ps,taken,every):
        cells={q:c for q,(d,c) in tubes(ps,0).items() if q not in taken}
        s=Solid(cells); whole=dict(cells); s.hollow(2)
        m.step(name); s.build(m,skin=None,sides=lambda i,k,n:k<4,rnd=R); s.c=whole
        for (i,k,n),v in whole.items():
            if (i,k,n+1) not in whole and (i,k,n+1) not in taken and (i,k,n+2) not in taken:
                if R.random()<every: put_flower(m,v,(20*i+10,-8*(n+2),20*k+10),ry(0))
            elif n%3==1:
                for (a,b),t_ in OUT.items():
                    if b==1 or (i+a,k+b,n) in whole or (i+a,k+b,n) in taken: continue
                    if R.random()<every: put_flower(m,v,(20*i+10+18*a,-8*n-2,20*k+10+18*b),ry(t_)@rx(90)); break
        return taken|set(whole)
    m.steps.pop()
    t=skipset
    t=hair('hair 1',list(back),t,.35); t=hair('hair 2',A,t,.8); t=hair('hair 3',B[:3],t,.8); t=hair('hair 4',B[3:],t,.7)
    # ---- arm and hand
    m.step('arm')
    a=Solid({q:SK for q in tubes([(smooth([(12.5,2,-5.0),(11.5,7,-8.6),(8.6,12.5,-11.0),(5.6,15,-11.8)]),lambda t:lerp(2.7,2.0,t),SK)],0)}); a.cut(lambda *q:q in body.c or q in g.c); a.build(m,skin='curve',rnd=R)
    m.step('hand')
    hd=[(smooth([(5.4,15.5,-11.8),(3,17.5,-12),(1.2,18,-12)]),lambda t:lerp(2.0,2.5,t),SK)]
    for q,z in enumerate((-14.6,-12.8,-11.0,-9.2)): hd.append((smooth([(1.4,18.5,-12+(z+12)*.75),(-1.6,19.8,z),(-4.0+(q in (0,3))*.8,18.2,z*1.0)]),lambda t:lerp(1.05,.8,t),SK))
    hd.append((smooth([(3.2,18.5,-10.4),(2.0,23,-9.2),(.8,26,-9.0)]),lambda t:lerp(1.1,.85,t),SK))
    ks=set(a.c); H=Solid({q:c for q,(d,c) in tubes(hd,0).items() if q not in ks and q not in body.c and q not in g.c}); H.build(m,skin='curve',rnd=R)
    m.step('stream')
    for x,z,q_ in ((-5.2,-12.8,5),(-5.2,-11.0,5),(-4.6,-14.6,5),(-4.6,-9.2,5),(-6.2,-11.9,4)):
        for q in range(q_): m.put('3062b',WA,(x*20,-8*2-24*(q+1),z*20))
    for x,z in ((-3.5,-12.5),(-1.5,-11.5),(-1.5,-13.5),(.5,-12.5)): m.put('6141',WA,(x*20,-8*24,z*20))
    for i in range(16):
        a=i/16*6.283; r=R.uniform(26,46); m.put('6141',15 if i%3 else WA,(-5.1*20+1.3*r*math.cos(a),-8*3,-12*20+r*math.sin(a)*1.2))
    for i in range(7): m.put('33291',15,(-5.1*20+R.uniform(-40,30),-8*4,-12*20+R.uniform(-40,40)))
    m.step('blossom')      # one white blossom in the hair, and a frog at the water
    m.push(TURN,(FX*20,-8*FN,FZ*20)); 
    for x,y,z in ((-10.4,-17.6,-6.9),(-11.6,-15.4,-6.7),(-9.9,-15.2,-6.9)): m.put('35473' if 0 else '4728',15,(x*20,y*20,z*20),rx(70)@ry(R.uniform(0,90))); m.put('6141',14,(x*20,y*20-0,z*20-10),rx(70))
    m.pop(); m.put('33320',GR,(-13*20,-8*4,-16*20),ry(-150))
    return m
LOW=True      # many small flowers: use the simple shapes
NEED={'water':'ground','shoulders':'ground','neck':'shoulders','face':'neck','hair 1':'face','hair 2':'hair 1','hair 3':'hair 1','hair 4':'hair 3','arm':'shoulders','hand':'arm','stream':'hand,water','blossom':'hair 2'}
SAY={'ground':'','water':'Water.','shoulders':'Shoulders.','neck':'Neck.','face':'A quiet face.','hair 1':'Hair.','hair 2':'The hair is the garden.','hair 3':'More flowers.','hair 4':'The hair goes into the earth.','arm':'Arm.','hand':'An open hand.','stream':'Water goes from the hand.','blossom':'A white flower.'}
def make():
    m=garden(); m.steps=[[k,SAY[k],p] for k,_,p in m.steps]; return m
if __name__=='__main__':
    m=make(); open(sys.argv[1],'w').write(m.text()); print(sum(len(s[2]) for s in m.steps),[(s[0],len(s[2])) for s in m.steps])
