#!/usr/bin/env python3
"""Cell CALL, card 01: WHO CROSSES.  The runtime.  No pictures are read here: this file decides who goes and who stays,
and 03_render.py draws exactly what the trace says.

B48  three machines with states, guards, priorities, action windows and persistent world data. No random numbers.
B25  typed inputs (trigger whistle, boolean lens_open, number distance_to_edge per agent), nested clips,
     deterministic event trace; an alternative input schedule is replayed through the same code.
S153 practice 'cross_together': roles, a proposed joint action, per-agent utilities; the joint action needs both consents.
S097 one word (the whistle, identified by the sha256 of its samples), two interpreters (disc side / ring side).

Run:  python3 build/02_runtime.py            writes trace.json, trace_alt.json, trace_profile2.json
"""
import json, hashlib, math, os, sys, copy

HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
TICKS = 168                      # 14 s at 12 poses a second
DISC = (407.6, 404.1, 228.9); RING = (621.3, 397.1, 216.7)

def arc_x(y):                    # left edge of the lens (the ring's line inside the disc) at height y
    return RING[0] - math.sqrt(max(RING[2] ** 2 - (y - RING[1]) ** 2, 0.0))
def disc_x(y):                   # right edge of the lens (the disc's lost edge) at height y
    return DISC[0] + math.sqrt(max(DISC[2] ** 2 - (y - DISC[1]) ** 2, 0.0))

# ------------------------------------------------------------------ declared constants (all in stage px / ticks)
FOOT_Y = 385.0
# per-agent distances from a woman's leading side to the lens edge: where she slows, where she stands (in the agent records)
HALF_W = 29.0                    # half width of a woman at the hips
STEP_WALK, STEP_SLOW = 8.0, 4.0  # px per pose
CHILD = dict(f_watch=1, f_reach0=44, f_touch=56, f_look_end=150, step=2, look_step=2.5)
LOOK_MAX = 96                    # the child holds the look this long before turning back
RECOIL, RECOIL_PX = 6, 7.0         # the declining woman's step back: poses, px per pose (her own walk frames, played backwards)
# BRANCH B: the woman who declines does not stand 90 px short. She waits just behind her partner; when the partner has gone
# FOLLOW_AT px into the lens she follows, as far as the filled disc goes (her leading side FOLLOW_STOP px short of the line),
# and halts there on the tick the partner is wholly gone; HALT_HOLD ticks later she steps back.
WOMAN_H, HEAD_HALF = 184.0, 12.0   # a woman's height on stage and half the width of her head (for 'wholly inside the lens')
FOLLOW_AT, FOLLOW_SLOW, FOLLOW_STOP, HALT_HOLD = 462.0, 12.0, 6.0, 3
FOLLOW_HALF_W = 12.0               # when she follows, distance is taken from her matte's own leading side at the feet (about 12 px from her axis), not from the hip allowance
ONWARD_TICKS = 60                # how long 'go on' carries a walker before she stands again
VANISH = (735.0, 318.0)          # where a walker on the ring side is heading when she goes on (into depth)

PROFILES = {   # S153: per-agent utility weights. Profile 2 changes the dark-dressed woman's weights and nothing else.
    'profile1': {'light': dict(curiosity=0.9, company=0.5, attachment=0.2), 'dark': dict(curiosity=0.3, company=0.4, attachment=0.9)},
    'profile2': {'light': dict(curiosity=0.9, company=0.5, attachment=0.2), 'dark': dict(curiosity=0.8, company=0.6, attachment=0.3)},
}
OPTIONS = {    # what each option offers: (novelty, together, staying in the filled disc)
    'cross_together': (1.0, 1.0, 0.0), 'cross_alone': (1.0, 0.0, 0.0), 'stay': (0.0, 0.0, 1.0)}
def utility(w, option):
    n, t, s = OPTIONS[option]
    return round(w['curiosity'] * n + w['company'] * t + w['attachment'] * s, 4)

SCHEDULES = {  # B25 typed input schedules: [tick, input name, value]
    'filmed': [[0, 'lens_open', True], [12, 'whistle', 'W1'], [100, 'whistle', 'W2']],
    'alt':    [[0, 'lens_open', False], [18, 'whistle', 'W1'], [60, 'lens_open', True], [72, 'whistle', 'W2'], [140, 'whistle', 'W3']],
}

# ------------------------------------------------------------------ B48 state charts (declared, then executed)
# (from, to, priority, guard name).  Lower priority number wins.  Guards are functions of declared state only.
CHILD_T = [
    ('approach', 'watch', 0, 'lens_closed'), ('touch', 'watch', 0, 'lens_closed'),
    ('watch', 'refuse', 1, 'command_rejected'), ('touch', 'refuse', 1, 'command_rejected'),
    ('watch', 'approach', 2, 'goal_edge_and_lens_open'),
    ('approach', 'touch', 3, 'hand_at_edge'),
    ('refuse', 'look_back', 4, 'refusal_held'),
    ('look_back', 'touch', 5, 'look_spent_and_touching'), ('look_back', 'watch', 5, 'look_spent_not_touching'),
]
WOMAN_T = [
    ('walk', 'stop', 0, 'lens_closed_on_disc'), ('slow', 'stop', 0, 'lens_closed_on_disc'),
    ('stop', 'turn', 1, 'goal_onward'),
    ('stop', 'cross', 2, 'goal_cross_and_lens_open'),
    ('stop', 'walk', 3, 'goal_edge_far_and_latency_over'),
    ('walk', 'slow', 4, 'near_edge'),
    ('slow', 'stop', 5, 'reached_own_stop_distance'),
    ('cross', 'stop', 6, 'through_and_clear'),
    ('turn', 'walk', 7, 'turn_done'),
    ('walk', 'stop', 8, 'onward_spent'),
]
CHARTS = {'child': dict(states=['watch', 'approach', 'touch', 'look_back', 'refuse'], initial='watch', transitions=CHILD_T),
          'light': dict(states=['walk', 'slow', 'stop', 'cross', 'turn'], initial='stop', transitions=WOMAN_T),
          'dark':  dict(states=['walk', 'slow', 'stop', 'cross', 'turn'], initial='stop', transitions=WOMAN_T)}

# ------------------------------------------------------------------ S097 the two interpreters of the one word
INTERPRETERS = {
    'disc': dict(means='come_to_the_edge', contract='requires: hearer on the disc side, the lens open (there is an edge), hearer not already at it. effect: goal := edge'),
    'ring': dict(means='go_on', contract='requires: hearer on the ring side and standing. effect: goal := onward'),
}

def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':'))
def sha(o): return hashlib.sha256(canon(o).encode()).hexdigest()

class Runtime:
    def __init__(s, schedule, profile, word_hash):
        s.schedule = [list(x) for x in schedule]; s.profile_name = profile; s.prof = PROFILES[profile]; s.word_hash = word_hash
        s.t = 0; s.events = []; s.ticks = []
        s.w = dict(   # persistent world data: everything a guard may read
            lens_open=False,
            child=dict(state='watch', frame=float(CHILD['f_watch']), touching=False, goal=None, side='disc', held=0, rejected=False,
                       refusals=0, distance_to_edge=float(CHILD['f_touch'] - CHILD['f_watch'])),
            light=dict(state='stop', slow_d=44.0, stop_d=12.0, x=262.0, arrived=False, recoil=0, y=FOOT_Y, scale=1.0, goal=None, side='disc', held=0, phase=0.0, latency=3, wait=0,
                       distance_to_edge=0.0, onward=0, rejected=False, crossed=False, heading='edge'),
            dark=dict(state='stop', slow_d=102.0, stop_d=70.0, x=190.0, arrived=False, recoil=0, y=FOOT_Y, scale=1.0, goal=None, side='disc', held=0, phase=7.0, latency=5, wait=0,
                      distance_to_edge=0.0, onward=0, rejected=False, crossed=False, heading='edge'),
            practice=dict(id='cross_together', status='idle', proposer=None, consents=[], declined_by=[], conflict=None, hesitation=0, follow=None, halt_hold=0),
        )
        s._measure()

    # ---------------- typed number input: distance_to_edge, recomputed from the world every tick
    def _measure(s):
        w = s.w
        w['child']['distance_to_edge'] = max(0.0, float(CHILD['f_touch']) - w['child']['frame']) if not w['child']['touching'] else 0.0
        for n in ('light', 'dark'):
            a = w[n]; lead = a['x'] + a.get('half_w', HALF_W) * a['scale']
            if lead < arc_x(a['y']) + 0.001 and a['x'] < arc_x(a['y']): a['side'] = 'disc'
            elif a['x'] - HALF_W * a['scale'] > disc_x(a['y']): a['side'] = 'ring'
            else: a['side'] = 'lens'
            a['distance_to_edge'] = round(max(0.0, arc_x(a['y']) - lead), 3) if a['side'] == 'disc' else 0.0

    def log(s, kind, **kw):
        e = dict(tick=s.t, kind=kind); e.update(kw); s.events.append(e)

    # ---------------- S097: one utterance, heard through the interpreter of the side the hearer stands on
    def utter(s, uid):
        w = s.w
        s.log('utterance', id=uid, word='whistle', audio_sha256=s.word_hash, sent_to=sorted(INTERPRETERS))
        for n in ('child', 'light', 'dark'):
            a = w[n]; side = a['side']
            if side not in INTERPRETERS:
                s.log('not_heard', hearer=n, side=side, utterance=uid, reason='a body in the lens is not shown and not heard, and hears nothing'); continue
            before = sha(w); delta = {}; reason = None
            if side == 'disc':
                at_edge = a['distance_to_edge'] <= 0.0 if n == 'child' else (a['arrived'] or a['distance_to_edge'] <= a['stop_d'])
                if not w['lens_open']: reason = 'unavailable: there is no edge to come to (the lens is not open)'
                elif at_edge: reason = 'unavailable: already at the edge (hand on it)' if n == 'child' else 'unavailable: she has already come as near the edge as she will (her own stop distance); nothing further can be come to on this side'
                else: delta = {'goal': [a['goal'], 'edge']}; a['goal'] = 'edge'
            else:
                if a['state'] != 'stop': reason = 'unavailable: already going on'
                else: delta = {'goal': [a['goal'], 'onward']}; a['goal'] = 'onward'
            if reason:
                assert sha(w) == before                               # S097 circuit breaker: a rejected command mutates nothing
                s.log('command_rejected', hearer=n, interpreter=side, meaning=INTERPRETERS[side]['means'], utterance=uid, reason=reason,
                      world_hash_before=before, world_hash_after=sha(w), state_delta={})
                s._pending_reject.append(n)                           # the hearer's own machine will read this as an event next
            else:
                s.log('command_accepted', hearer=n, interpreter=side, meaning=INTERPRETERS[side]['means'], utterance=uid,
                      world_hash_before=before, world_hash_after=sha(w), state_delta=delta)

    # ---------------- S153: the practice
    def practice(s):
        w = s.w; p = w['practice']; L, D = w['light'], w['dark']
        ready = (w['lens_open'] and all(a['side'] == 'disc' and a['state'] == 'stop' and a['distance_to_edge'] <= a['stop_d'] and a['goal'] == 'edge' for a in (L, D)))
        if p['status'] == 'idle' and ready:
            p['status'] = 'proposed'; p['proposer'] = 'light'
            us = {n: {o: utility(s.prof[n], o) for o in OPTIONS} for n in ('light', 'dark')}
            s.log('practice_proposed', practice=p['id'], roles={'proposer': 'light', 'partner': 'dark'}, joint_action='cross_together(light,dark)',
                  preconditions=['lens_open', 'both at the edge on the disc side', 'both standing'], utilities=us, profile=s.profile_name)
            for n in ('light', 'dark'):
                best = max(sorted(OPTIONS), key=lambda o: us[n][o])
                if best == 'cross_together': p['consents'].append(n); s.log('consent', practice=p['id'], agent=n, choice=best, utility=us[n][best])
                else: p['declined_by'].append(n); s.log('decline', practice=p['id'], agent=n, prefers=best, utility=us[n][best], utility_of_joint=us[n]['cross_together'])
            if sorted(p['consents']) == ['dark', 'light']:
                s.joint_action('cross_together', ['light', 'dark'], p['consents'])
                p['status'] = 'done_together'
            else:
                p['status'] = 'declined'
                p['conflict'] = dict(wanted_joint=list(p['consents']), declined=list(p['declined_by']), note='kept, not resolved: no agreement is scripted')
                s.log('conflict_retained', practice=p['id'], conflict=p['conflict'])
                for n in p['declined_by']: w[n]['goal'] = None         # she stays where she stopped
                for n in p['consents']:                               # individual selection among what is left to her alone
                    alone = {o: utility(s.prof[n], o) for o in ('cross_alone', 'stay')}
                    best = max(sorted(alone), key=lambda o: alone[o])
                    p['hesitation'] = int(round(10 * s.prof[n]['company']))      # action window: she waits this long for the other
                    s.log('individual_choice', agent=n, options=alone, choice=best, waits_ticks=p['hesitation'])
                    w[n]['goal'] = 'cross_pending' if best == 'cross_alone' else None
        elif p['status'] == 'declined' and p['hesitation'] > 0:
            p['hesitation'] -= 1
            if p['hesitation'] == 0:
                for n in p['consents']:
                    if w[n]['goal'] == 'cross_pending':
                        w[n]['goal'] = 'cross'; s.log('goes_alone', agent=n)
                        p['follow'] = 'pending'
        elif p['status'] == 'declined' and p['follow'] == 'pending' and L['x'] >= FOLLOW_AT:
            for d in p['declined_by']:                                # she follows her partner as far as the filled disc goes
                a = w[d]; a['goal'] = 'edge'; a['slow_d'] = FOLLOW_SLOW; a['stop_d'] = FOLLOW_STOP; a['wait'] = a['latency']; a['half_w'] = FOLLOW_HALF_W
                s.log('follows_to_edge', agent=d, partner_x=L['x'], stop_px_short_of_line=FOLLOW_STOP, cause='declined cross_together; partner is going out of sight')
            p['follow'] = 'walking'
        elif p['status'] == 'declined' and p['follow'] == 'walking':
            gone = L['side'] != 'disc' and L['x'] - HEAD_HALF > arc_x(L['y'] - WOMAN_H)      # the partner's head is past the line: nothing of her is shown
            if gone and all(w[d]['state'] == 'stop' and w[d]['arrived'] for d in p['declined_by']):
                for d in p['declined_by']: w[d]['goal'] = None
                p['follow'] = 'halted'; p['halt_hold'] = HALT_HOLD
                s.log('halt_at_edge', agents=list(p['declined_by']), partner_wholly_in_lens=True, distance_to_edge={d: w[d]['distance_to_edge'] for d in p['declined_by']})
        elif p['status'] == 'declined' and p['follow'] == 'halted':
            p['halt_hold'] -= 1
            if p['halt_hold'] <= 0:
                for d in p['declined_by']:                            # the refusal in the body: at the edge, the other gone, she steps back
                    w[d]['recoil'] = RECOIL
                    s.log('body_consequence', agent=d, clip='woman.step_back', poses=RECOIL, px_per_pose=-RECOIL_PX, cause='at the edge; partner has vanished into the lens; she does not enter')
                p['follow'] = 'stepped_back'
        if p['status'] != 'idle' and not w['lens_open'] and all(a['side'] == 'disc' for a in (L, D)) and p['status'] != 'done_together':
            p.update(status='idle', proposer=None, consents=[], declined_by=[], hesitation=0, follow=None, halt_hold=0); s.log('practice_reset', reason='lens closed')

    def joint_action(s, name, participants, consents):
        """The only place a joint action can be logged. Refuses unless every required participant has consented."""
        if sorted(consents) != sorted(participants):
            s.log('joint_action_refused', action=name, participants=participants, consents=list(consents), reason='missing consent'); return False
        s.log('joint_action', action=name, participants=participants, consents=sorted(consents))
        for n in participants: s.w[n]['goal'] = 'cross'
        return True

    # ---------------- B48 guards (functions of declared state only)
    def guard(s, n, g):
        w = s.w; a = w[n]
        if n == 'child':
            return {'lens_closed': not w['lens_open'],
                    'command_rejected': a['rejected'],
                    'goal_edge_and_lens_open': a['goal'] == 'edge' and w['lens_open'],
                    'hand_at_edge': a['frame'] >= CHILD['f_touch'],
                    'refusal_held': a['held'] >= 4,
                    'look_spent_and_touching': a['held'] >= LOOK_MAX and a['touching'],
                    'look_spent_not_touching': a['held'] >= LOOK_MAX and not a['touching']}[g]
        return {'lens_closed_on_disc': (not w['lens_open']) and a['side'] == 'disc' and a['heading'] == 'edge',
                'goal_onward': a['goal'] == 'onward',
                'goal_cross_and_lens_open': a['goal'] == 'cross' and w['lens_open'],
                'goal_edge_far_and_latency_over': a['goal'] == 'edge' and a['distance_to_edge'] > a['stop_d'] and a['wait'] >= a['latency'] and w['lens_open'],
                'near_edge': a['heading'] == 'edge' and a['side'] == 'disc' and a['distance_to_edge'] <= a['slow_d'],
                'reached_own_stop_distance': a['distance_to_edge'] <= a['stop_d'],   # per agent: light 12 px, dark 90 px short of the line
                'through_and_clear': a['side'] == 'ring' and a['x'] - HALF_W * a['scale'] > disc_x(a['y']) + 10,
                'turn_done': a['held'] >= 4,
                'onward_spent': a['heading'] == 'onward' and a['onward'] >= ONWARD_TICKS}[g]

    def transit(s, n):
        a = s.w[n]; cands = sorted([t for t in CHARTS[n]['transitions'] if t[0] == a['state']], key=lambda t: t[2])
        for fr, to, pr, g in cands:
            if s.guard(n, g):
                s.log('transition', agent=n, **{'from': fr, 'to': to, 'guard': g, 'priority': pr,
                      'reads': {k: a[k] for k in ('goal', 'side', 'distance_to_edge', 'held', 'stop_d') if k in a}, 'lens_open': s.w['lens_open']})
                a['state'] = to; a['held'] = 0
                s.enter(n, fr, to); return True
        return False

    def enter(s, n, fr, to):
        a = s.w[n]
        if n == 'child':
            if to == 'touch' and fr == 'approach': a['touching'] = True; a['goal'] = None
            if to == 'watch': a['touching'] = False; a['goal'] = None if not s.w['lens_open'] else a['goal']
            if to == 'refuse': a['refusals'] += 1
        else:
            if to == 'stop' and fr == 'slow': a['arrived'] = True
            if to == 'walk' and fr == 'stop': a['arrived'] = False
            if to == 'stop' and fr in ('walk', 'slow') and a['heading'] == 'onward': a['goal'] = None
            if to == 'stop' and fr == 'cross': a['goal'] = None; a['crossed'] = True
            if to == 'turn': a['heading'] = 'onward'; a['onward'] = 0
            if to == 'walk' and fr == 'stop': a['heading'] = 'edge'
            if to == 'stop' and fr in ('walk', 'slow') and not s.w['lens_open']: a['goal'] = None

    # ---------------- nested clips: what each state plays, one pose per tick
    def animate(s, n):
        a = s.w[n]; a['held'] += 1
        if n == 'child':
            c = CHILD; st = a['state']
            if st == 'watch': a['frame'] = max(float(c['f_watch']), a['frame'] - c['step'] * 2); clip = 'child.watch'
            elif st == 'approach': a['frame'] = min(float(c['f_touch']), a['frame'] + c['step']); clip = 'child.approach' if a['frame'] < c['f_reach0'] else 'child.reach'
            elif st == 'touch':
                a['frame'] = float(c['f_touch']) if a['frame'] <= c['f_touch'] else max(float(c['f_touch']), a['frame'] - c['look_step'] * 2); clip = 'child.hold_touch'
            elif st == 'refuse': clip = 'child.refuse_hold'
            else:
                if a['touching']: a['frame'] = min(float(c['f_look_end']), max(a['frame'], float(c['f_touch'])) + c['look_step'])
                clip = 'child.turn_head' if a['frame'] < c['f_look_end'] else 'child.look_hold'
            return clip
        st = a['state']
        if st in ('walk', 'slow', 'cross'):
            step = STEP_SLOW if st == 'slow' else STEP_WALK
            if a['heading'] == 'onward':
                a['onward'] += 1; a['scale'] = round(max(0.55, a['scale'] * 0.991), 5)
                dx, dy = VANISH[0] - a['x'], VANISH[1] - a['y']; d = math.hypot(dx, dy)
                if d > 1: mv = min(d, 2.2 * a['scale']); a['x'] = round(a['x'] + dx / d * mv, 3); a['y'] = round(a['y'] + dy / d * mv, 3)
            else:
                a['x'] = round(a['x'] + step, 3)
            a['phase'] = round(a['phase'] + (0.5 if st == 'slow' else 1.0), 3)
            return 'woman.walk_cycle' if st != 'slow' else 'woman.walk_cycle@half'
        if st == 'stop':
            a['wait'] = a['wait'] + 1 if a['goal'] == 'edge' else 0
            if a['recoil'] > 0:
                a['recoil'] -= 1; a['x'] = round(a['x'] - RECOIL_PX, 3); a['phase'] = round(a['phase'] - 1.0, 3); return 'woman.step_back'
            return 'woman.stand'
        return 'woman.turn'

    def step(s):
        w = s.w; s._pending_reject = []
        for n in ('child', 'light', 'dark'): w[n]['rejected'] = False
        for (tk, name, val) in s.schedule:                             # 1. typed inputs for this tick
            if tk == s.t:
                if name == 'lens_open':
                    w['lens_open'] = bool(val); s.log('input', name='lens_open', type='boolean', value=bool(val))
                    if not val:
                        for n in ('light', 'dark'): w[n]['arrived'] = False
                elif name == 'whistle':
                    s.log('input', name='whistle', type='trigger', value=val); s._measure(); s.utter(val)
        for n in s._pending_reject: w[n]['rejected'] = True
        s._measure()
        s.practice()                                                   # 2. the practice (needs both)
        clips = {}
        for n in ('child', 'light', 'dark'):                           # 3. machines, fixed order, one transition each per tick
            s.transit(n); clips[n] = s.animate(n)
        s._measure()
        row = dict(tick=s.t, lens_open=w['lens_open'], world_hash=sha(w))
        row['child'] = dict(state=w['child']['state'], clip=clips['child'], frame=w['child']['frame'], touching=w['child']['touching'], side='disc')
        for n in ('light', 'dark'):
            a = w[n]; row[n] = dict(state=a['state'], clip=clips[n], phase=a['phase'], x=a['x'], y=a['y'], scale=a['scale'], side=a['side'],
                                    distance_to_edge=a['distance_to_edge'], heading=a['heading'])
        s.ticks.append(row); s.t += 1

    def run(s, ticks=TICKS):
        for _ in range(ticks): s.step()
        return s.dump()

    def dump(s):
        return dict(cell='call', time_base='12 ticks per second; 2 film frames per tick', ticks_total=len(s.ticks), profile=s.profile_name,
                    inputs=[dict(tick=a, name=b, value=c, type={'lens_open': 'boolean', 'whistle': 'trigger'}[b]) for a, b, c in s.schedule],
                    number_input='distance_to_edge (per agent, measured from the world each tick; in the tick rows)',
                    word=dict(name='whistle', audio_sha256=s.word_hash), interpreters=INTERPRETERS,
                    charts={k: dict(states=v['states'], initial=v['initial'], transitions=[dict(zip(('from', 'to', 'priority', 'guard'), t)) for t in v['transitions']]) for k, v in CHARTS.items()},
                    practice=dict(id='cross_together', roles=['proposer', 'partner'], joint_action='cross_together(light,dark)', options=OPTIONS, utilities_profile=s.prof),
                    events=s.events, ticks=s.ticks)

def word_hash():
    p = os.path.join(CELL, 'build', 'whistle_word.pcm')
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.exists(p) else 'MISSING'

def serialise(tr): return (json.dumps(tr, indent=1, sort_keys=True) + '\n').encode()

def make(schedule='filmed', profile='profile1', ticks=TICKS):
    return Runtime(SCHEDULES[schedule], profile, word_hash()).run(ticks)

if __name__ == '__main__':
    for name, sch, prof in (('trace.json', 'filmed', 'profile1'), ('trace_alt.json', 'alt', 'profile1'), ('trace_profile2.json', 'filmed', 'profile2')):
        tr = make(sch, prof); open(os.path.join(CELL, name), 'wb').write(serialise(tr))
        ev = [e for e in tr['events'] if e['kind'] in ('transition', 'joint_action', 'decline', 'goes_alone', 'command_rejected', 'command_accepted', 'not_heard')]
        print(name, len(tr['events']), 'events')
        if '-v' in sys.argv:
            for e in ev: print('  ', e['tick'], e['kind'], e.get('agent') or e.get('hearer') or '', e.get('from', ''), e.get('to', ''), e.get('guard', '') or e.get('meaning', ''))
