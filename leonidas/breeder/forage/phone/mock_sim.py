# Minimal mock of the Pybricks API to exercise dispense_one.py logic (not physics).
import sys, types, random
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
N_CMDS=int(sys.argv[1]); FILL=[1,1,0,1]+[1]*0   # pocket contents; refilled from hopper with p
HOPPER=[int(sys.argv[3]) if len(sys.argv)>3 else 10]
clock=[0]; trace={'balls_out':0,'reports':[]}
pockets=[1,1,0,1]; beam=[0]   # ms of ball-in-beam remaining
class Motor:
    def __init__(s,p): s.a=0
    def run_until_stalled(s,*a,**k): return 0
    def reset_angle(s,a): s.a=a
    def run_target(s,sp,t,then=None,wait=True):
        steps=(t-s.a)//90
        for _ in range(max(0,steps)):
            i=(s.a//90)%4
            if pockets[i]:
                pockets[i]=0; trace['balls_out']+=1; beam[0]=60   # ball in beam 60 ms
            if HOPPER[0]>0 and random.random()<0.8:              # ASSUMED refill prob
                j=(i+2)%4
                if not pockets[j]: pockets[j]=1; HOPPER[0]-=1
            s.a+=90
        s.a=t
    def done(s): return True
    def stalled(s): return False
class ColorSensor:
    def __init__(s,p): pass
    def reflection(s): return 60 if beam[0]>0 else 10
def wait(ms):
    clock[0]+=ms; beam[0]=max(0,beam[0]-ms)
class StopWatch:
    def __init__(s): s.t0=clock[0]
    def time(s): return clock[0]-s.t0
class Stdin:
    n=0
    def read(s,k):
        Stdin.n+=1
        if Stdin.n>N_CMDS: raise SystemExit
        return "1"
class Poll:
    def register(s,x): pass
    def poll(s,t): return True
outs=[]
def fake_print(*a): outs.append(" ".join(map(str,a)))
m=types.ModuleType
pb=m('pybricks'); sys.modules['pybricks']=pb
for name,attrs in {'pybricks.hubs':{'TechnicHub':object},'pybricks.pupdevices':{'Motor':Motor,'ColorSensor':ColorSensor},
 'pybricks.parameters':{'Port':types.SimpleNamespace(A=0,B=1),'Stop':types.SimpleNamespace(HOLD=0,COAST=1)},
 'pybricks.tools':{'wait':wait,'StopWatch':StopWatch},'usys':{'stdin':Stdin(),'stdout':None},'uselect':{'poll':Poll}}.items():
    mod=m(name); mod.__dict__.update(attrs); sys.modules[name]=mod
src=open(sys.argv[0].replace('sim.py','')+'/../../../../../../home/user/in-other-worlds/leonidas/breeder/forage/phone/dispense_one.py').read() if False else open('/home/user/in-other-worlds/leonidas/breeder/forage/phone/dispense_one.py').read()
try: exec(compile(src,'dispense_one.py','exec'),{'print':fake_print,'__name__':'__main__'})
except SystemExit: pass
oks=[o for o in outs if o.startswith('OK')]; emp=[o for o in outs if o=='EMPTY']
print('commands',N_CMDS,'OK',len(oks),'EMPTY',len(emp),'balls_physically_out',trace['balls_out'],'hopper_left',HOPPER[0],'last',outs[-3:])
