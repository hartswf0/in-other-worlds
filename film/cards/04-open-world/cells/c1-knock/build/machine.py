"""machine.py -- B25: the wall as an explicit state machine; S245: it enforces a permission table read from a file.

STATES   SHUT, STRUCK, SETTLING, CUT_FREE, SLIDING, OPEN
INPUTS   knock(actor, speed)      trigger + number: a blow, hand speed in source px per frame
         tally(actor, n, need)    number: raised arms counted now, and the threshold
         hold(actor, frames)      number: how long the tally has stayed at or over threshold
         push(actor, dx, panel)   number: hand travel on a panel this frame, wall px
         close(actor)             trigger (always refused; present so that the refusal is a rule, not an omission)
         tick                     one film frame (1/24 s): the spring steps
PRIORITY within one frame, highest first (written down, and asserted in the tests):
         1 close  2 push  3 tally+hold  4 knock  5 tick
         i.e. a hand on a free panel outranks a show of hands, which outranks a blow; physics runs last.
TRANSITIONS
         SHUT/STRUCK/SETTLING --knock[request allowed]--> STRUCK      (spring kicked by FLEX_GAIN*speed)
         STRUCK   --tick[|x| past its peak]--> SETTLING
         SETTLING --tick[|x|<=1 px and next excursion <=1 px]--> SHUT
         SHUT/STRUCK/SETTLING --tally>=need & hold>=HOLD[cut allowed]--> CUT_FREE
         CUT_FREE/OPEN --push[slide allowed, panel free]--> SLIDING ; SLIDING --push--> SLIDING ; travel>=PANEL_W --> OPEN
         SLIDING --tick with no push for REST frames--> CUT_FREE (panel stands where it was left; it does not spring back)
         any --close--> refused (P7)
         knock with slide permission (counterfactual table only): the blow is a push; panel torn free: SHUT-->SLIDING-->OPEN
REFUSAL  is an event in the trace naming the rule that refused. It is never random: there is no random number in this file.
OPEN     with every panel open is the machine's designed rest (nobody may close); while a shut panel remains, OPEN exits by push.
"""
import json, hashlib, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from wall import Spring, FLEX_GAIN
STATES=['SHUT','STRUCK','SETTLING','CUT_FREE','SLIDING','OPEN']
PRIORITY=['close','push','tally','knock','tick']
HOLD=12; PANEL_W=280.0; REST=6; SLIDE_PER_SPEED=2.2; SETTLE_PX=1.0
class Table:
    def __init__(self,path):
        self.d=json.load(open(path)); self.id=self.d['id']
        self.sha=hashlib.sha256(open(path,'rb').read()).hexdigest()
    def may(self,actor,action):
        for r in self.d['rules']:
            if r['action']==action and r['actor'] in (actor,'*'): return r['allowed'],r['id'],r
        return False,'no-rule',{}
class Wall:
    def __init__(self,table,panels=2):
        self.t=table; self.state='SHUT'; self.spring=Spring(); self.frame=0; self.trace=[]
        self.free=[False]*panels; self.travel=[0.0]*panels; self.idle=0; self.prev_abs=0.0; self.rising=False
    def _log(self,inp,actor,val,before,rule,note=''):
        self.trace.append({'frame':self.frame,'input':inp,'actor':actor,'value':val,'from':before,'to':self.state,
                           'rule':rule,'note':note,'x':round(self.spring.x,4)})
    def feed(self,events):
        """events: list of dicts for this frame. Applied in PRIORITY order, then one tick."""
        ev=sorted(events,key=lambda e:PRIORITY.index(e['input']))
        pushed=False
        for e in ev:
            b=self.state; a=e.get('actor'); i=e['input']
            if i=='close':
                ok,rid,_=self.t.may(a,'close'); self._log('close',a,None,b,rid,'REFUSED' if not ok else 'closed')
            elif i=='push':
                ok,rid,_=self.t.may(a,'slide'); p=e.get('panel',0)
                if not ok: self._log('push',a,e['dx'],b,rid,'REFUSED'); continue
                if not self.free[p]: self._log('push',a,e['dx'],b,rid,'REFUSED: panel not cut free'); continue
                self.travel[p]=min(PANEL_W,self.travel[p]+abs(e['dx'])); pushed=True
                self.state='OPEN' if all(t>=PANEL_W for t,f in zip(self.travel,self.free) if f) and self.travel[p]>=PANEL_W else 'SLIDING'
                self._log('push',a,e['dx'],b,rid,f'panel {p} travel {self.travel[p]:.1f}')
            elif i=='tally':
                ok,rid,_=self.t.may(a,'cut'); p=e.get('panel',0)
                if e['n']>=e['need'] and e.get('hold',0)>=HOLD and not self.free[p]:
                    if ok and self.state in ('SHUT','STRUCK','SETTLING','OPEN'):
                        self.free[p]=True; self.state='CUT_FREE'; self._log('tally',a,[e['n'],e['need'],e.get('hold',0)],b,rid,f'panel {p} cut free')
                    else: self._log('tally',a,[e['n'],e['need'],e.get('hold',0)],b,rid,'REFUSED')
            elif i=='knock':
                okr,ridr,_=self.t.may(a,'request'); oks,rids,rs=self.t.may(a,'slide')
                if oks and rs.get('by')=='blow':
                    # only under a table that lets this actor slide by blows: the blow is travel
                    self.free[0]=True; self.travel[0]=min(PANEL_W,self.travel[0]+SLIDE_PER_SPEED*e['speed'])
                    self.state='OPEN' if self.travel[0]>=PANEL_W else 'SLIDING'; pushed=True
                    self._log('knock',a,e['speed'],b,rids,f'blow taken as slide; travel {self.travel[0]:.1f}')
                elif okr:
                    self.spring.kick(e['speed']); self.rising=True
                    if self.state in ('SHUT','STRUCK','SETTLING'): self.state='STRUCK'
                    self._log('knock',a,e['speed'],b,ridr,'answered: flex %.2f px; slide %s by %s'%(FLEX_GAIN*e['speed'],'REFUSED',rids))
                else: self._log('knock',a,e['speed'],b,ridr,'REFUSED')
        # tick
        b=self.state; x=self.spring.step(); ax=abs(x)
        if self.state=='STRUCK' and ax<self.prev_abs and not any(e['input']=='knock' for e in ev):
            self.state='SETTLING'; self._log('tick',None,None,b,'physics','past peak')
        elif self.state=='SETTLING':
            # settled when this excursion and the spring's remaining energy are both within SETTLE_PX
            env=(x*x+(self.spring.v/Spring.W)**2)**0.5
            if env<=SETTLE_PX: self.state='SHUT'; self._log('tick',None,None,b,'physics','settled')
        elif self.state=='SLIDING':
            self.idle=0 if pushed else self.idle+1
            if self.idle>=REST: self.state='CUT_FREE'; self.idle=0; self._log('tick',None,None,b,'physics','hand off; panel stands')
        self.prev_abs=ax; self.frame+=1
        return x
    def digest(self): return hashlib.sha256(json.dumps(self.trace,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def knock_events(blows,actor='outside'):
    ev={}
    for b in blows: ev.setdefault(b['contact_u'],[]).append({'input':'knock','actor':actor,'speed':b['hand_speed_px_per_frame']})
    return ev
def replay(blows,table_path,nframes=264):
    w=Wall(Table(table_path)); ev=knock_events(blows); xs=[]; st=[]
    for f in range(nframes):
        xs.append(w.feed(ev.get(f,[]))); st.append(w.state)
    return w,xs,st
