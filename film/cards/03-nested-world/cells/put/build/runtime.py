"""S144 Inhabited Script Objects, as a local proof: discs, hollows and the hand are script objects with
id, owner, state, event handlers and a permission rule, run by an event runtime at 24 ticks/s under law.py.
Permissions: only the holder moves a held object; a hollow accepts only a smaller radius.
(No persistent social world, no other inhabitants, no pinned LSL version: see proof.md.)"""
import copy, hashlib, json, math
import law
STATES=('idle','held','falling','rocking','resting','fixed')
class Rejected(Exception): pass
class World:
    def __init__(self, objects):
        self.tick=0; self.seq=0; self.log=[]; self.rejections=[]
        self.o={o['id']:o for o in copy.deepcopy(objects)}
        for o in self.o.values():
            o.setdefault('prev',list(o['pos'])); o.setdefault('holder',None); o.setdefault('still',0); o.setdefault('taut',True); o.setdefault('tickprev',list(o['pos']))
        self._start=copy.deepcopy(self.o)
        self.handlers={'grab':self.on_grab,'release':self.on_release,'falling':self.on_falling,'contact':self.on_contact,'rest':self.on_rest}
        self.queue=[]
    # ---- script side: events and handlers -------------------------------------------------
    def emit(self, ev, oid, **kw): self.queue.append((ev,oid,kw))
    def dispatch(self):
        while self.queue:
            ev,oid,kw=self.queue.pop(0); o=self.o[oid]; before=o['state']
            self.handlers[ev](o,**kw); self.seq+=1
            self.log.append({'seq':self.seq,'tick':self.tick,'event':ev,'object':oid,'from':before,'to':o['state'],
                             'owner':o['owner'],'pos':[round(float(o['pos'][0]),3),round(float(o['pos'][1]),3)],**{k:(round(v,3) if isinstance(v,float) else v) for k,v in kw.items()}})
    def on_grab(self,o,by): o['holder']=by; o['owner']=by; o['state']='held'
    def on_release(self,o,by,into): o['holder']=None; o['owner']=into; o['host']=into; o['prev']=list(o['pos']); self.emit('falling',o['id'])
    def on_falling(self,o): o['state']='falling'; o['taut']=False; o['still']=0
    def on_contact(self,o,speed): o['state']='rocking'
    def on_rest(self,o,err): o['state']='resting'
    # ---- inhabitant side: commands, all permission-checked --------------------------------
    def _reject(self, actor, cmd, oid, why):
        r={'tick':self.tick,'actor':actor,'command':cmd,'object':oid,'reason':why}; self.rejections.append(r); raise Rejected(json.dumps(r))
    def grab(self, actor, oid):
        o=self.o[oid]
        if o['state']=='held': self._reject(actor,'grab',oid,'already held by '+str(o['holder']))
        self.emit('grab',oid,by=actor); self.dispatch()
    def move(self, actor, oid, pos):
        o=self.o[oid]
        if o['state']=='fixed': self._reject(actor,'move',oid,'object is fixed to the stage')
        if o['state']!='held': self._reject(actor,'move',oid,'not held: only the law moves a free object')
        if o['holder']!=actor: self._reject(actor,'move',oid,'only the holder (%s) moves a held object'%o['holder'])
        o['prev']=list(o['pos']); o['pos']=[float(pos[0]),float(pos[1])]
    def accepts(self, hollow_id, oid, tol=1.0):
        h=self.o[hollow_id]; o=self.o[oid]
        if not o['r']<h['r']: return False,'radius %.1f is not smaller than the hollow radius %.1f'%(o['r'],h['r'])
        d=math.hypot(o['pos'][0]-h['pos'][0],o['pos'][1]-h['pos'][1])
        if d>h['r']-o['r']+tol: return False,'not inside the hollow (centre %.1f px from its centre, room for %.1f)'%(d,h['r']-o['r'])
        return True,''
    def release(self, actor, oid, into):
        o=self.o[oid]
        if o['state']!='held' or o['holder']!=actor: self._reject(actor,'release',oid,'only the holder releases a held object')
        ok,why=self.accepts(into,oid)
        if not ok: self._reject(actor,'release',oid,'hollow %s refuses: %s'%(into,why))
        self.emit('release',oid,by=actor,into=into); self.dispatch()
    # ---- the law ---------------------------------------------------------------------------
    def order(self):
        ids=[]; 
        def add(i):
            o=self.o[i]
            if o.get('host') and o['host'] not in ids: add(o['host'])
            if i not in ids: ids.append(i)
        for i in self.o: add(i)
        return ids
    def step(self):
        """advance one tick: every non-held, non-fixed circle with a host obeys law.step_node."""
        h=1.0/law.FPS/law.SUB; ids=self.order(); impacts={}
        start={i:list(self.o[i]['pos']) for i in ids}
        for s in range(law.SUB):
            for i in ids:
                o=self.o[i]
                if o['state'] in ('held','fixed') or not o.get('host'): continue
                host=self.o[o['host']]; L=host['r']-o['r']
                # a host moved by a hand within the tick is interpolated so its children feel a continuous pivot
                f=(s+1)/law.SUB; hp=host['pos'] if host['state'] not in ('held',) else [host['tickprev'][0]+(host['pos'][0]-host['tickprev'][0])*f, host['tickprev'][1]+(host['pos'][1]-host['tickprev'][1])*f]
                was=o['taut']
                p,pv,taut,imp=law.step_node(o['pos'],o['prev'],hp,L,h)
                o['pos']=list(p); o['prev']=list(pv); o['taut']=taut
                if taut and not was: impacts[i]=max(impacts.get(i,0),imp)
        self.tick+=1
        for i in ids:
            o=self.o[i]
            if i in impacts and o['state']=='falling': self.emit('contact',i,speed=impacts[i])
            elif i in impacts and o['kind']=='hollow' and impacts[i]>40.0: self.emit('contact',i,speed=impacts[i])   # the hanging middle knocks its own wall
            if o['state']=='rocking':
                host=self.o[o['host']]; rp=law.rest_point(host['pos'],host['r']-o['r'])
                err=math.hypot(o['pos'][0]-rp[0],o['pos'][1]-rp[1]); sp=math.hypot(o['pos'][0]-start[i][0],o['pos'][1]-start[i][1])*law.FPS
                o['still']=o['still']+1 if (err<0.5 and sp<1.5) else 0
                if o['still']>=6: self.emit('rest',i,err=err)
            if o['kind']=='hollow' and o.get('host'):   # hollows carry a derived state, no events of their own
                host=self.o[o['host']]; rp=law.rest_point(host['pos'],host['r']-o['r'])
                o['state']='resting' if math.hypot(o['pos'][0]-rp[0],o['pos'][1]-rp[1])<0.5 else 'rocking'
        for o in self.o.values(): o['tickprev']=list(o['pos'])
        self.dispatch()
    # ---- state, reset, hash ----------------------------------------------------------------
    def reset(self):
        self.o=copy.deepcopy(self._start); self.tick=0; self.seq=0; self.log=[]; self.rejections=[]; self.queue=[]
    def public(self):
        keys=('id','kind','r','colour','host','owner','holder','state')
        return [dict({k:self.o[i].get(k) for k in keys},pos=[round(float(self.o[i]['pos'][0]),3),round(float(self.o[i]['pos'][1]),3)]) for i in sorted(self.o)]
    def hash(self): return hashlib.sha256(json.dumps(self.public(),sort_keys=True).encode()).hexdigest()
