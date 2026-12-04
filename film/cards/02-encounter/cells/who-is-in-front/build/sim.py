#!/usr/bin/env python3
"""sim.py - S013: two-object feedback system (virtual; no physical mobiles, sensors or spectators).
Objects: M (man, ochre world) and B (boy, green world). Typed state per frame: object id, event, phase,
push flag, fatigue, latency timer, disc position, figure position/pose, coupling weight, overlap state.
The trace this writes is the ONLY input of render.py. Run: python3 build/sim.py  -> trace.json,
and sources/who-is-in-front/trace_baseline_ext.json, trace_replay.json (intervention: B fatigue rate 0)."""
import json, os, sys, copy
HERE=os.path.dirname(os.path.abspath(__file__)); CELL=os.path.dirname(HERE)
SRC=os.path.abspath(os.path.join(CELL,'..','..','sources','who-is-in-front')); os.makedirs(SRC,exist_ok=True)
P={ # control graph parameters (timings chosen to meet plan.json; declared, not discovered)
 'reg':{'M':352.9,'B':601.3}, 'cy':{'M':410.3,'B':406.3}, 'r':{'M':214.1,'B':214.9},
 'start':{'M':262.61,'B':691.59},            # tangent: centre distance 429.0 (contract value) with dy 4; symmetric about the registered midpoint
 'dir':{'M':+1,'B':-1},
 'attend':12, 'first_impact':24, 'shove_px':15.05, 'steps':[0,3], 'period':12,
 'lat_unengaged':24, 'tau0':12.0, 'tau_decay':0.7, 'lat_floor':4, 'windup':4,
 'coupling_gain':0.25,
 'fatigue_rate':{'M':1/170.0,'B':1/300.0}, 'recovery_rate':1/60.0, 'return_below':0.3,
 'yield_if_other_yielded_and_fatigue_over':0.5, 'yield_look_latency':36,
 'man_poses':25, 'boy_poses':36,
}
def other(i): return 'B' if i=='M' else 'M'
def run(N, P):
    S={i:dict(x=P['start'][i],push=False,fat=0.0,next_shove=None,timer=None,steps=[],pose=0,pose_t=0,off=0.0,off_t=0.0,phase='idle',yield_at=None,yielded=False,back=0) for i in 'MB'}
    S['M']['pose']=S['M']['pose_t']=10; S['B']['pose']=4
    S['M']['next_shove']=P['first_impact']; tau=P['tau0']; c=0.0; rows=[]; overlap_prev='NONE'
    at_limit=lambda i: abs(S[i]['x']-P['reg'][i])<0.01
    for f in range(N):
        ev={'M':[],'B':[]}
        # ---- scheduled yields / returns (fatigue)
        for i in 'MB':
            s=S[i]; j=other(i)
            if s['push'] and S[j]['push']: s['fat']=min(1.0,s['fat']+P['fatigue_rate'][i])
            elif not s['push']: s['fat']=max(0.0,s['fat']-P['recovery_rate'])
        for i in 'MB':
            s=S[i]; j=other(i)
            if s['push'] and S[j]['push'] and s['fat']>=1.0 and s['next_shove'] is None:
                s['push']=False; s['yielded']=True; s['phase']='yield'; ev[i].append('YIELD'); s['pose_t']=6 if i=='M' else s['pose']; s['off_t']=-18
            if s['push'] and S[j]['yielded'] and not S[j]['push'] and s['fat']>=P['yield_if_other_yielded_and_fatigue_over'] and s['yield_at'] is None and S[j]['next_shove'] is None:
                s['yield_at']=f+P['yield_look_latency']; ev[i].append('SEES_OTHER_YIELD')
            if s['yield_at']==f:
                s['yield_at']=None
                if s['push'] and not S[j]['push']:
                    s['push']=False; s['yielded']=True; s['phase']='yield'; ev[i].append('YIELD'); s['off_t']=-18
            if s['yielded'] and not s['push'] and S[j]['push'] and s['fat']<=P['return_below'] and s['next_shove'] is None:
                s['next_shove']=f+P['windup']; ev[i].append('RETURNS')
        # ---- attention / wind-up (anticipation is visible before every impact)
        for i in 'MB':
            s=S[i]
            if i=='M' and f==P['attend']: ev[i].append('ATTEND'); s['phase']='attend'; s['pose_t']=16
            if s['next_shove'] is not None and s['next_shove']-f==min(P['windup'],6) :
                ev[i].append('WINDUP'); s['phase']='windup'
                if i=='M': s['pose']=max(4,s['pose']-8); s['pose_t']=s['pose']; s['off']=-8; s['off_t']=-8
                else: s['off']=-8; s['off_t']=-8; s['back']=0
        # ---- shoves (impact frames)
        shovers=[i for i in 'MB' if S[i]['next_shove']==f]
        for i in shovers:
            s=S[i]; s['next_shove']=None; s['push']=True; s['yielded']=False; s['phase']='shove'; ev[i].append('SHOVE')
            s['off']=10; s['off_t']=3
            if i=='M': s['pose']=24; s['pose_t']=18
            else: s['pose']=(s['pose']+3)%P['boy_poses']
            if not at_limit(i):
                s['steps']=[f+d for d in P['steps']]
                room=abs(P['reg'][i]-s['x'])-P['shove_px']
                if room>0.01: s['next_shove']=f+P['period']
        both=len(shovers)==2
        if both:
            for i in 'MB': ev[i].append('SAME_FRAME'); S[i]['phase']='strain'
        for i in shovers:
            j=other(i)
            if j in shovers: continue
            sj=S[j]
            if sj['push']: sj['push']=False; ev[j].append('DISLODGED')
            else: ev[j].append('HIT')
            sj['phase']='recoil'; sj['off']=-14; sj['off_t']=-4; sj['back']=4
            if j=='M': sj['pose_t']=max(0,sj['pose']-6)
            engaged_before = at_limit(i) and at_limit(j)
            will_be_at_limit = abs(P['reg'][i]-S[i]['x'])<=P['shove_px']+0.01
            engaged = will_be_at_limit and at_limit(j)
            if engaged:
                lam=max(P['lat_floor'],int(round(tau))); tau*=P['tau_decay']
                if engaged_before: c=min(1.0,c+P['coupling_gain'])
            else: lam=P['lat_unengaged']
            sj['next_shove']=f+lam; sj['timer']=lam            # retriggerable latency: every hit restarts it
            if engaged and c>=1.0 and S[i]['next_shove'] is None:
                S[i]['next_shove']=f+lam; ev[i].append('ANTICIPATES')   # coupling saturated: the holder strikes on the frame it predicts
        # ---- world steps (8 poses/s: only on the listed frames after an impact)
        for i in 'MB':
            s=S[i]
            if f in s['steps']:
                d=min(P['shove_px']/len(P['steps']),abs(P['reg'][i]-s['x'])); s['x']+=P['dir'][i]*d; ev[i].append('PUSH_STEP')
                if at_limit(i): ev[i].append('AT_LIMIT')
        # ---- figure poses (12 poses/s: even frames only)
        if f%2==0:
            for i in 'MB':
                s=S[i]; e=ev[i]
                if 'SHOVE' in e or 'WINDUP' in e: pass
                elif i=='M':
                    if s['push'] and S['B']['push'] and s['next_shove'] is None:      # strain: three-pose cycle
                        k=(f//2)%3; s['pose']=[22,24,23][k]; s['off']=[2,5,3][k]; s['off_t']=s['off']; s['phase']='strain'
                    else:
                        if s['pose']<s['pose_t']: s['pose']=min(s['pose_t'],s['pose']+2)
                        elif s['pose']>s['pose_t']: s['pose']=max(s['pose_t'],s['pose']-2)
                        s['off']+= (s['off_t']-s['off'])*0.5
                else:
                    if s['push'] and S['M']['push'] and s['next_shove'] is None:
                        k=(f//2)%3; base=s.setdefault('strain_base',s['pose']); s['pose']=(base+[0,1,2][k])%P['boy_poses']; s['off']=[2,5,3][k]; s['off_t']=s['off']; s['phase']='strain'
                    else:
                        s.pop('strain_base',None)
                        if s['back']>0: s['pose']=(s['pose']-1)%P['boy_poses']; s['back']-=1          # stepping backwards, heels in
                        elif s['push'] and s['steps'] and f<=max(s['steps'])+2: s['pose']=(s['pose']+1)%P['boy_poses']
                        s['off']+= (s['off_t']-s['off'])*0.5
        # ---- overlap state: function of the two push flags only
        dist=((S['B']['x']-S['M']['x'])**2+(P['cy']['B']-P['cy']['M'])**2)**0.5
        lens_w=max(0.0,P['r']['M']+P['r']['B']-dist)
        if lens_w<=0.05: ov='NONE'
        elif S['M']['push'] and S['B']['push']: ov='BLACK'
        elif S['M']['push']: ov='OCHRE'
        elif S['B']['push']: ov='GREEN'
        else: ov='PAPER'
        order={'NONE':'none','OCHRE':'ochre_over_green','GREEN':'green_over_ochre','BLACK':'both_claim_front','PAPER':'neither'}[ov]
        # figure anchors: each figure's front is held by the OTHER disc's arc (mark 92)
        fig={'M':S['B']['x']-P['r']['B']+S['M']['off'], 'B':S['M']['x']+P['r']['M']-S['B']['off']}
        rows.append({'f':f,'overlap':ov,'order':order,'overlap_changed':ov!=overlap_prev,'lens_w':round(lens_w,2),'coupling':round(c,3),'tau':round(tau,3),
          'objects':[{'id':i,'events':ev[i],'phase':S[i]['phase'],'push':S[i]['push'],'fatigue':round(S[i]['fat'],4),
                      'next_shove_in':(None if S[i]['next_shove'] is None else S[i]['next_shove']-f),
                      'disc_x':round(S[i]['x'],2),'disc_y':P['cy'][i],'fig_front_x':round(fig[i],2),'pose':int(S[i]['pose']),'off':round(S[i]['off'],2)} for i in 'MB']})
        overlap_prev=ov
    return rows
if __name__=='__main__':
    base=run(600,P)
    json.dump({'params':P,'fps':24,'frames':base[:336],'note':'cell frames 0..335 = film 0:11-0:25. Rows 336..599 of the same run are in sources/who-is-in-front/trace_baseline_ext.json (structural only: cell 3 renders that part its own way).'},open(os.path.join(CELL,'trace.json'),'w'))
    json.dump({'params':P,'frames':base},open(os.path.join(SRC,'trace_baseline_ext.json'),'w'))
    P2=copy.deepcopy(P); P2['fatigue_rate']['B']=0.0
    rep=run(600,P2); json.dump({'params':P2,'intervention':'fatigue_rate.B = 0','frames':rep},open(os.path.join(SRC,'trace_replay.json'),'w'))
    def runs(rows):
        out=[];
        for r in rows:
            if not out or out[-1][0]!=r['overlap']: out.append([r['overlap'],r['f'],r['f']])
            else: out[-1][2]=r['f']
        return out
    print('baseline',runs(base)); print('replay',runs(rep))
    for r in base[:336]:
        e={o['id']:o['events'] for o in r['objects'] if o['events']}
        if e and 170<r['f']<240: print(r['f'],r['overlap'],e,[o['disc_x'] for o in r['objects']])
