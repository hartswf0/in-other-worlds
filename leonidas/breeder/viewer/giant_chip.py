"""The big Uncle Chip: a bust in a bonsai pot. The beard is the roots, the smoke is the leaves.
A design on the computer. Locks, leaves, collar, glasses and the angle of the hat are placed by eye. Nobody checked that they hold."""
import sys,math,random
from sculpt import *
TAN,DTAN,BR,DBR,WH,BK=19,28,70,308,15,0
R=random.Random(4)
def se(x,z,a,b,p=2.6): return abs(x/a)**p+abs(z/b)**p<1
def lerp(a,b,t): return a+(b-a)*max(0,min(1,t))
def stand(m):
    m.step('stand'); y0=-23
    def slab(x0,x1,z0,z1,n0,n1):
        s=Solid({(i,k,n):BR for i in range(x0,x1) for k in range(z0,z1) for n in range(n0,n1)}); s.build(m,base=y0,skin=None)
    for sx in (-1,1):
        for sz in (-1,1): slab(*sorted((sx*19,sx*15)),*sorted((sz*12,sz*8)),0,3)
    for sz in (-1,1): slab(-19,19,*sorted((sz*12,sz*10)),3,6)
    for sx in (-1,1): slab(*sorted((sx*19,sx*17)),-10,10,3,6)
    slab(-17,17,-10,10,5,6)
    for i in range(-17,17,2):
        x=20*i+20
        for z,p in ((-160,'3009'),(-40,'3009'),(80,'3009'),(180,'3010')): m.put(p,BR,(x,-8*(y0+9),z),ry(90))
        for z,p in ((-160,'6636'),(-40,'6636'),(80,'6636'),(180,'2431')): m.put(p,BR,(x,-8*(y0+10),z),ry(90))
    for sz in (-1,1):
        for i in range(-18,18,6): m.put('6636',BR,(20*i+60,-8*(y0+7),sz*230),I3)
    for sx in (-1,1):
        for k in (-7,-1,5): m.put('6636',BR,(sx*370,-8*(y0+7),20*k+20),ry(90))
def pot(m):
    m.step('pot'); W,D=16,11
    for sx in (-1,1):
        for sz in (-1,1):
            x,z=sx*230,sz*130
            m.put('60474',BK,(x,-8*-12,z)); m.put('3941',BK,(x,-8*-10+0,z)) if 0 else None; m.put('4032a',BK,(x,-8*-11,z))
    s=Solid()
    for i in range(-W,W):
        for k in range(-D,D):
            x,z=abs(i+.5),abs(k+.5)
            if x<13 and z<8:
                for n in (-11,-10): s.c[(i,k,n)]=BK
            if (x>13 or z>8) and x<15 and z<10:
                for n in range(-6,0): s.c[(i,k,n)]=BK
            if x<15 and z<10 and (x>13 or z>8): s.c[(i,k,0)]=BK
    s.build(m,skin=None)
    CR={(1,-1):0,(1,1):-90,(-1,1):180,(-1,-1):90}
    # the low side leans out: slopes, upside down
    for sx in (-1,1):
        for k in range(-8,8,2): m.put('3660b',BK,(sx*270,-8*-6,20*k+20),ry(-90*sx))
    for sz in (-1,1):
        for i in range(-13,13,2): m.put('3660b',BK,(20*i+20,-8*-6,sz*170),ry(0 if sz<0 else 180))
    for sx in (-1,1):
        for sz in (-1,1): m.put('3676',BK,(sx*270,-8*-6,sz*170),ry(CR[(sx,sz)]))
    rim={(i,k):BK for i in range(-W,W) for k in range(-D,D) if abs(i+.5)>13 or abs(k+.5)>8}
    for p,c,x,z,r in rects(rim,PLATE): m.put(p,c,(x,-16,z),r)
    for p,c,x,z,r in rects(rim,TILE,True): m.put(p,c,(x,-24,z),r)
    m.step('soil')
    bed={(i,k):DBR for i in range(-13,13) for k in range(-8,8)}
    for p,c,x,z,r in rects(bed,PLATE): m.put(p,c,(x,0,z),r)
def soil(m,busy):
    m.step('earth')
    for i in range(-13,13):
        for k in range(-8,8):
            if (i,k) in busy: continue
            c=R.choice([BR,BR,DBR,DBR,BR,484 if 0 else 70]); h=R.choice([1,1,1,2])
            for j in range(h): m.put('6141',c,(20*i+10+R.uniform(-1,1)*0,-8*(j+1),20*k+10))
def strand(m,p,d,down,k=1.,col=BR,long=0,twist=0):
    """A lock of the beard: it leaves p along d and bends to `down`. long: middle pieces first."""
    p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);up=-np.array(down,float)
    M=aim(d,down)          # -y of the part is the side it bends to
    m.put('40379',col,p,M)
U=7
def bust(m):
    m.push(I3,(0,-8*U,0))
    # ---- the shirt
    m.step('shirt')
    def shirt(x,z,n):
        if n<-U or n>27: return None
        q=math.floor((n+U)/3)*3-U
        a=min(12.05,6.6+(q+U)*.29); b=min(6.05,4.4+(q+U)*.09)
        t=abs(x); top=27-max(0,t-5)*1.15-max(0,t-10.4)*3-max(0,abs(z-.4)-3)**1.5*.8
        return WH if n<top and se(x,z-.4,a,b,4.4) else None
    s=Solid().fill(shirt,(-13,13),(-8,8),(-U,28))
    s.hollow(2)
    s.build(m,skin='curve',sides=lambda i,k,n:k<-3 and 2<abs(i+.5)<9 and -U+3<=n<15,clad=True)
    busy={(i,k) for i,k,n in s.c if n<2-U}
    # collar: two wide flaps on the chest, one behind each
    m.step('collar')
    for sx in (-1,1):
        M=ry(sx*14)@rx(56)@ry(sx*30); p=np.array((sx*7.3*20,-8*22.6,-6.0*20))            # the flap on the chest: 4 x 6, with smooth tiles
        m.put('3032',WH,p,M@ry(90))
        for d in (-20,20): m.put('69729',WH,p+M@np.array((d,-8,0)),M@ry(90))
        M=rz(sx*30)@rx(12)@ry(sx*8); p=np.array((sx*8.6*20,-8*27.6,-.4*20))                # the part that stands at the neck
        m.put('3032',WH,p,M@ry(90))
        for d in (-20,20): m.put('69729',WH,p+M@np.array((d,-8,0)),M@ry(90))
    # ---- the head
    m.step('head')
    def head(x,z,n):
        if n<24 or n>=55: return None
        a=lerp(4.9,6.05,(n-27)/9)-max(0,n-50)*.05; b=a
        if not se(x,z,a+.02,b+.02,3.1): return None
        hair=z>2 or (n<37 and z>-1.6) or (abs(x)>4.5 and -2<z and n>47)
        beard=n<30 or (n<34 and abs(x)>4) 
        return BR if hair or beard else TAN
    h=Solid().fill(head,(-7,7),(-7,7),(24,55))
    # sockets
    h.cut(lambda i,k,n: k==-6 and 1<=(i if i>=0 else -1-i)<4 and 41<=n<48)
    h.cut(lambda i,k,n: k<=-6 and abs(i+.5)<2 and 29<=n<32)
    h.hollow(2); h.build(m,skin=None,rnd=R)
    # ears
    m.step('ears')
    for sx in (-1,1):
        x=sx*130
        m.put('3023',TAN,(x,-8*39,20),ry(90)); m.put('3004',TAN,(x,-8*42,20),ry(90)); m.put('3004',TAN,(x,-8*45,20),ry(90))
        m.put('93273' if 0 else '54200',TAN,(x,-8*45,10),ry(0)); m.put('54200',TAN,(x,-8*45,30),ry(180)); m.put('3024',TAN,(x,-8*38,30))
    m.step('chin')
    def wide(n): t=(n-4)/28; return lerp(1.4,6.4,max(0,t)**.7)
    def chin(x,z,n):
        if n<5 or n>=32: return None
        a=wide(n); f=lerp(-6.2,-7.6,(n-5)/9)
        if abs(x)<a and f+(abs(x)/a)**2.4*2.6<z<-3: return BR
    c=Solid().fill(chin,(-8,8),(-9,-3),(3,32)); c.cut(lambda i,k,n:(i,k,n) in h.c or (i,k,n) in s.c or (k<=-6 and abs(i+.5)<2 and 29<=n<32)); c.build(m,skin='curve',rnd=R)
    m.step('beard 1')
    def lock(p,out,curl,lean=34,part='40379'):
        out=np.array(out,float);curl=np.array(curl,float);curl[1]=0;curl/=np.linalg.norm(curl)+1e-9
        d=np.array((0,1,0))*math.cos(math.radians(lean))-curl*math.sin(math.radians(lean))+out*.18
        strand(m,p,d,curl)
    for row,(n,sh) in enumerate([(12,0),(16,.5),(20.5,0),(25,.5),(29,0)]):
        if row in (2,4): m.step(('','','beard 2','','beard 3')[row])
        a=wide(n)+.5; N=max(3,int(a*2/1.12)); 
        for j in range(N+1):
            x=lerp(-a,a,j/N)+(sh*.5 if j<N else 0); 
            if n>28 and abs(x)<2.6: continue
            q=min(1,abs(x)/a); z=lerp(-6.4,-7.9,(n-5)/9)+q**2.4*3.0-.5
            sg=-1 if x>0 else 1
            curl=(sg*(.9 if R.random()<.72 else -.8),0,R.uniform(-.5,.7))
            lock((x*20,-8*(n+R.uniform(-.8,.8)),z*20),(x*.12,0,-.3),curl,R.uniform(28,44))
    for sx in (-1,1):
        for z,n in ((-3.6,34),(-2.3,35),(-1.0,34),(.3,33),(-4.8,30)):
            lock((sx*(6.5+(.3 if n<30 else 0))*20,-8*n,z*20),(sx,0,0),(-sx*.5,0,R.choice((-1,1))*.8),R.uniform(20,36))
    m.step('beard 3')
    def long(p,out,curl,lean):
        out=np.array(out,float);curl=np.array(curl,float);curl/=np.linalg.norm(curl)+1e-9
        d=np.array((0,1,0))*math.cos(math.radians(lean))-curl*math.sin(math.radians(lean))+out; p=np.array(p,float); M=aim(d,curl)
        m.put('40378',BR,p,M); e=p+M@np.array((0,-31,126.)); dd=M@np.array((0,-.42,.9)); strand(m,e,dd,-curl*.8+np.array((0,.3,0)) if R.random()<.55 else curl+np.array((0,.6,0)))
    for x,n,z,le in ((-5.6,31,-6.3,10),(-4.4,29.5,-7.5,12),(-3.3,27.5,-8.4,10),(-2.0,26,-8.9,8),(-.7,25.4,-9.2,9),(.7,25.8,-9.2,7),(2.0,26.4,-8.9,10),(3.3,27.8,-8.4,8),(4.4,29.8,-7.5,12),(5.6,31.2,-6.3,10)):
        sg=-1 if x>0 else 1; long((x*20,-8*(n+1.9),(z+.5)*20),(-x*.02,0,-.10),(sg*(1 if abs(x)>1.5 else .6),0,.35),le)
    for sx in (-1,1):
        for z,n in ((-5.6,34),(-4.7,35)): long((sx*6.7*20,-8*n,z*20),(sx*.05,0,-.34),(-sx*.7,0,.3),8)
    m.step('roots')
    y=-8*(4.2-U)
    for x,a in ((-7.0,-84),(-4.4,-76),(-2.0,-66),(2.0,66),(4.4,76),(7.0,84)):      # the ends come out of the earth in front
        d=np.array((math.sin(math.radians(a)),-.36,-math.cos(math.radians(a))*.5)); strand(m,(x*20*.86,y+2,-6.6*20+R.uniform(-6,4)),d,(d[0]*.2,1,d[2]*.2))
    # ---- moustache: two big curves, then a curl
    m.step('moustache')
    m.put('3004',BR,(0,-8*34.5,-140)); 
    for sx in (-1,1):
        M=rz(sx*17)@rx(90)@ry(-90*sx)    # its low end looks out
        M2=rz(sx*30)@rx(90)@ry(-90*sx)
        e=rz(sx*17)
        m.put('93606',BR,np.array((sx*2,-8*33.6,-170))+e@np.array((sx*40,0,0)),M)
        m.put('50950',BR,np.array((sx*6,-8*31.6,-162))+rz(sx*30)@np.array((sx*36,6,0)),M2)
        strand(m,(sx*62,-8*32.6,-150),(sx*.86,.5,-.1),(-sx*.4,1,-.1)); strand(m,(sx*52,-8*31.2,-150),(sx*.6,.8,-.15),(-sx*.8,.5,-.1)); strand(m,(sx*66,-8*34,-146),(sx*1,.25,-.0),(0,1,0))
    # ---- nose
    m.step('nose')
    for sx in (-1,1): m.put('4460b',TAN,(sx*10,-8*49,-130))
    m.put('3003',TAN,(0,-8*40,-140)); m.put('3022',TAN,(0,-8*37,-140))
    for sx in (-1,1):
        m.put('49307',TAN,(sx*10,-8*40,-170)); m.put('3024',TAN,(sx*10,-8*38,-170)); m.put('54200',TAN,(sx*10,-8*37,-170),rx(180)@ry(180))
        m.put('3024',TAN,(sx*30,-8*38,-140)); m.put('54200',TAN,(sx*30,-8*38,-140),ry(-90*sx))
    # ---- eyes: an eye tile, and two half round tiles for the lids
    m.step('eyes')
    for sx in (-1,1):
        x=sx*50; y=-8*44.2
        m.put('3022',TAN,(x,y,-103),rx(90)); m.put('14769p0p',WH,(x,y,-111),rx(90))
        m.put('1748',TAN,(x,y-19,-119),rx(90)@ry(180)); m.put('1748',TAN,(x,y+27,-119),rx(90))
        for q in (-1,0,1): m.put('54200',TAN,(x+20*q,-8*41,-120))
        m.put('15068',TAN,(x-10*sx,-8*48,-126)); m.put('11477',TAN,(x+20*sx,-8*48,-126))
    # ---- glasses: soft white hose, bent to a ring
    m.step('glasses')
    for sx in (-1,1):
        ring(m,(sx*56,-8*43.8,-146),48,WH); 
    bar(m,(-14,-8*45.4,-150),(14,-8*45.4,-150),WH)
    for sx in (-1,1): bar(m,(sx*104,-8*44.6,-144),(sx*132,-8*43.4,20),WH)
    # ---- eyebrows
    m.step('eyebrows')
    for sx in (-1,1):
        for j,(x,y,a) in enumerate(((30,50.6,-16),(66,51.2,6),(98,50.2,30))): m.put('11477' if j else '93273',BR,(sx*x,-8*y,-136),rz(sx*a)@rx(90)@ry(-90*sx)) if j else m.put('11477',BR,(sx*x,-8*y,-136),rz(sx*a)@rx(90)@ry(90*sx))
    # ---- pipe and smoke
    m.step('smoke 1')
    p=np.array((50,-8*31,-150.));d=np.array((.80,.22,-.56));d/=np.linalg.norm(d)
    bar(m,p,p+d*90,WH);  q=p+d*92
    m.put('3062b',WH,q,aim(d,(0,-1,0))@rx(90))
    smoke(m,q+np.array((14,-10,-6)))
    m.pop(); return busy
def ring(m,c,r,col,part='4-4cyli'):
    N=20
    for i in range(N):
        a=2*math.pi*i/N; L=2*math.pi*r/N
        # one short length of hose
        m.put('4-4cyli',col,np.array(c)+np.array((r*math.cos(a)+L/2*math.sin(a),r*math.sin(a)-L/2*math.cos(a),0)),rz(math.degrees(a))@np.diag([6.2,L*1.25,6.2])@T0)
T0=np.eye(3)
def bar(m,a,b,col,r=5):
    a,b=np.array(a,float),np.array(b,float);d=b-a;n=np.linalg.norm(d);m.put('4-4cyli',col,a,aim(d,(0,-1,.01) if abs(d[1])<.8*n else (1,0,0))@rx(90)@np.diag([r,n,r]))
def root(m,p,d):
    """A long lock that goes over the earth: a middle part, then an end."""
    d=d/np.linalg.norm(d); side=R.choice((-1,1)); M=aim(d,(d[2]*side*.6,.8,-d[0]*side*.6)); m.put('40378',BR,p,M)
    e=p+M@np.array((0,-31,126.)); dd=M@np.array((0,-.42,.9)); strand(m,e,dd,(dd[2]*side,.35,-dd[0]*side))
def smoke(m,p):
    F=np.array([[-1.,0,0],[0,0,1],[0,1,0]]); p=np.array(p,float); used=[]
    def layer(o,rad):
        for l in (0,1,-1,2,-2,3,-3,4,-4,5,-5,6,-6):
            if all(k!=l or math.hypot(o[0]-u,o[1]-v)>rad+q for u,v,q,k in used): break
        used.append((o[0],o[1],rad,l)); return l
    def leaf(part,o,a,c=WH):
        l=layer(o,{'2417':50,'2423':34}.get(part,12)); m.put(part,c,p+np.array((o[0],o[1],l*8.5)),rz(a)@F)
    def tip(q,an):         # a leaf with a blossom on its last stud
        leaf('2423',q,an); t=math.radians(an); m.put('32607',WH,p+np.array((q[0]+math.sin(t)*58,q[1]-math.cos(t)*58,used[-1][3]*8.5-8)),rz(an+R.uniform(-40,40))@F)
    path=[(0,4,80),(58,0,82),(118,-8,78),(180,-28,62),(234,-68,38),(266,-126,14),(276,-190,-2),(258,-254,-24),(220,-306,-44),(168,-342,-62)]
    for i,(x,y,a) in enumerate(path):
        if i in (2,6): m.step({2:'smoke 2',6:'smoke 3'}[i])
        big=2<=i<=7; leaf('2417' if big else '2423',(x,y),a); b=math.radians(a); u=np.array((math.cos(b),math.sin(b))); v=np.array((math.sin(b),-math.cos(b)))
        if big:
            for sd in (-1,1):
                w=(52,58,66,60,46,60,66)[i-2]
                q=np.array((x,y))+u*sd*w+v*R.uniform(-8,16); tip(q,a+sd*(58+R.uniform(-12,12)))
                if i in (4,5,7): q=q+v*30+u*sd*20; tip(q,a+sd*(30+R.uniform(-10,10)))
        if i in (1,3,5,6,8,9): m.put('24866',WH,p+np.array((x+8,y-10,-18)),rz(R.uniform(0,90))@F)
    m.put('32607',WH,p+np.array((122,-366,-8)),rz(-90)@F)
def hat(m):
    m.step('hat')
    m.push(rz(-6)@rx(-9),(0,-8*(53.4+U),4))
    A,B=15.6,14.4
    def up(x,z): return -5.2*max(0,(abs(x)-6.5)/9)**1.6+1.2*max(0,(abs(z)-7)/7.4)**1.4
    s=Solid(); ins={(i,k) for i in range(-16,16) for k in range(-16,16) if se(i+.5,k+.5,A,B,2.1)}
    for i,k in ins:
        x,z=i+.5,k+.5
        if se(x,z,4.6,4.6,3): continue
        l=round(up(x,z))
        for n in (l,l+1): s.c[(i,k,n)]=DTAN
        for a,b in OUT:          # no gap where the height changes
            if (i+a,k+b) in ins:
                o=round(up(x+a,z+b))
                for n in range(o+1,l): s.c[(i,k,n)]=DTAN
    s.build(m,skin='round',rnd=R)
    m.step('crown')
    def crown(x,z,n):
        if n<3: return DTAN if se(x,z,7.05,7.05,2.4) else None
        if n<9: return DTAN if se(x,z,6.55,6.55,2.4) else None
        if n<15: return DTAN if se(x,z,6.1,6.1,2.4) else None
        top=19.5-1.6*max(0,1-abs(x)/2.4)-max(0,math.hypot(x,z)-3.6)**1.4*.9
        return DTAN if n<top and se(x,z,6.55,6.55,2.4) else None
    c=Solid().fill(crown,(-8,8),(-8,8),(0,20)); c.hollow(2)
    c.build(m,base=2,skin='curve',sides=lambda i,k,n:3<=n<15,clad=True,single=False)
    # life on the hat: a frog, and a twig with leaves
    m.step('sprout')
    m.put('33320',BR,(-186,-8*3,-90),ry(150))
    y=-8*5
    for i,(x,z,t,c,p) in enumerate(((136,-134,20,2,'2423'),(166,-102,-40,2,'2423'),(112,-156,70,10,'32607'),(146,-150,-20,2,'32607'),(180,-126,100,10,'32607'),(166,-66,-80,2,'32607'),(86,-166,60,2,'32607'))): m.put(p,c,(x,y-(i%3)*8-4,z),ry(t))
    for x,z,j in ((134,-130,3),(162,-110,3.6),(150,-144,4.4),(104,-160,2)): m.put('24866',29,(x,y-8*j,z))
    m.pop()
ORDER=[('stand',''),('pot',''),('soil',''),('shirt','White shirt.'),('collar','Collar.'),('head','Head.'),('ears','Ears.'),('nose','Nose.'),('eyes','Eyes.'),('chin','Chin.'),('glasses','Glasses.'),('eyebrows','Eyebrows.'),('beard 1','Beard.'),('beard 2','More beard.'),('beard 3','More beard.'),('moustache','Moustache.'),('earth','Earth.'),('roots','The beard is the roots.'),('hat','Hat.'),('crown','The top of the hat.'),('sprout','A frog and a flower.'),('smoke 1','Smoke.'),('smoke 2','The smoke is the leaves.'),('smoke 3','More smoke.')]
NEED={'pot':'stand','soil':'pot','shirt':'soil','collar':'shirt','head':'shirt','ears':'head','nose':'head','eyes':'head','chin':'head','glasses':'nose','eyebrows':'head','beard 1':'chin','beard 2':'beard 1','beard 3':'beard 2','moustache':'beard 3','earth':'shirt','roots':'earth,beard 3','hat':'head','crown':'hat','sprout':'crown','smoke 1':'moustache','smoke 2':'smoke 1','smoke 3':'smoke 2'}
def make():
    m=Model(); stand(m); pot(m); b=bust(m); soil(m,b); hat(m)
    k={}
    for key,say,ps in m.steps: k.setdefault(key,[]).extend(ps)
    assert set(k)=={o for o,_ in ORDER},set(k)^{o for o,_ in ORDER}
    m.steps=[[o,w,k[o]] for o,w in ORDER]; return m
def main(out):
    m=make(); open(out,'w').write(write(m)); print(sum(len(s[2]) for s in m.steps),'parts',[(s[0],len(s[2])) for s in m.steps])
def write(m): return m.text()
if __name__=='__main__': main(sys.argv[1])
