"""sim.py: the run of cell haul (card 06), 35-49 s. Closed loop: a hand controller sets the band's tension, a walker controller
puts foot loads on the band and reads the line back. Writes ../run.json (per-frame state for render.py) and ../run_log.json
(S240: typed event records produced by detectors on simulation state, not prose). Control branches are run on the same band:
slack step (adaptive and rigid policy), and the crossing with a rigid walker and no second haul.
Everything here is HANDMADE and INVENTED for the film; nothing is recovered from footage."""
import os, sys, json, math, hashlib, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.join(CELL, '..', '..')
sys.path.insert(0, HERE); sys.path.insert(0, CARD)
import stage as st, band as B
FF = B.FOOT_FORCE; SL = st.SHOE_LEN; BALL = 4.5; VLOW = 0.42; X_HOME = 154.5; LOFF = -13.5; LDY = 5.0
LIMIT = 6.0            # walker's rule: withdraw if the line sinks more than this under a foot that is still taking weight
DIP = 1.5              # walker's rule: a line that goes down this far under a foot that had held is a dip
EASE_TO = 0.02         # the hand's pull when it eases (see amendments.md: at 0.5 this band lifts the walker, it does not dip him)
SHOTS = dict(A=dict(cx=229.0, cy=160.0, zoom=6.0), B=dict(cx=206.5, cy=140.0, zoom=3.4), C=dict(cx=165.0, cy=124.0, zoom=6.8),
             D1=dict(cx=190.0, cy=128.0, zoom=4.2), D2=dict(cx=190.0, cy=134.0, zoom=6.0), E=dict(cx=207.0, cy=128.0, zoom=4.2))
SHOTS['D3'] = SHOTS['A']; SHOTS['D4'] = SHOTS['D2']
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)

class Run:
    def __init__(s, name, N=336, tension0=0.0, haul=True, disturb=True, adaptive=True, rehaul=True, step_at=0, stop_after_step1=False):
        s.name, s.N, s.haul, s.disturb, s.adaptive, s.rehaul, s.step_at, s.stop1 = name, N, haul, disturb, adaptive, rehaul, step_at, stop_after_step1
        s.b = B.Band(tension0); s.n = 0; s.h = tension0; s.g = 0.0; s.hphase = 'approach' if haul else 'absent'; s.rel = 0
        s.foot = dict(R=dict(toe=X_HOME, lift=0.0, pitch=0.0, air=False, dy=0.0), L=dict(toe=X_HOME + LOFF, lift=0.0, pitch=0.0, air=False, dy=LDY))
        s.w = dict(R=0.5, L=0.5); s.wstage = 'wait'; s.stage_n = 0; s.flag_slip = s.flag_dip = s.arrived = False
        s.events = []; s.frames = []; s.contacts = []; s.speed = 0.0; s.prevP = np.array(s.b.top()); s.srcR0 = None
        s.W = s.walker(); s.Hn = s.hand()
    # ---- world queries
    def ground(s, x):
        if x <= st.CHORD_X: return st.FLOOR_Y
        if x >= st.B_TOP[0]: return st.B_TOP[1]
        return s.b.y_at(x)
    def ball(s, k): return s.foot[k]['toe'] - BALL
    def on_span(s, k): return st.CHORD_X < s.ball(k) < st.B_TOP[0]
    def loads(s): return [(s.ball(k), s.w[k] * FF) for k in 'RL' if not s.foot[k]['air'] and s.on_span(k) and s.w[k] > 0]
    def waist_gap(s): return s.b.y_at(189.0, 1) - s.b.y_at(189.0, 0)
    def ev(s, event, plan_step, in_plan, action, observation=None, exception=None, depends_on=None, outcome=None):
        e = dict(id='A%02d' % (len(s.events) + 1), n=s.n, t_s=round(35 + s.n / 24.0, 3), event=event, plan_step=plan_step, in_plan=in_plan,
                 situation=dict(tension=round(s.b.tension, 4), hand_pull=round(s.h, 4), weight=dict(s.w), toes=dict(R=round(s.foot['R']['toe'], 2), L=round(s.foot['L']['toe'], 2)),
                                waist_gap=round(s.waist_gap(), 3), line_speed=round(s.speed, 4)),
                 observation=observation or {}, action=action, exception=exception, depends_on_circumstance_absent_from_plan=depends_on, outcome=outcome)
        s.events.append(e); return e
    def set_stage(s, w): s.wstage = w; s.stage_n = s.n
    # ---- the hand
    def hand(s):
        if not s.haul:
            while True: yield
        for i in range(14): s.g = ease(i / 11.0); s.hphase = 'approach'; yield
        e = s.ev('haul', 'P1', False, 'the hand closes on the span end and pulls; tension follows the pull', observation=dict(span='slack'),
                 exception='the span as laid does not bear (cell C: the first step sank)', depends_on='the failed first step')
        s.hphase = 'haul1'
        for i in range(40): s.h = ease((i + 1) / 40.0); yield
        e['outcome'] = dict(tension=1.0, frames=40); s.hphase = 'hold'
        while not s.flag_slip: yield
        e = s.ev('ease', 'P3', False, 'the hand\'s pull eases', exception='the plan assumed a constant pull', depends_on='the hand tiring while the walker is on one foot at the waist')
        s.hphase = 'ease'
        for i in range(10): s.h = 1.0 - (1.0 - EASE_TO) * (i + 1) / 10.0; yield
        e['outcome'] = dict(tension=EASE_TO); s.hphase = 'eased'
        while not (s.flag_dip and s.rehaul): yield
        for i in range(12): yield
        e = s.ev('haul', 'P3', False, 'the hand hauls again', observation=dict(top_line_under_foot=round(s.b.y_at(s.ball('L')), 3), waist_gap=round(s.waist_gap(), 3)),
                 exception='the line went down under the walker', depends_on='the dip')
        s.hphase = 'haul2'
        for i in range(22): s.h = EASE_TO + (1 - EASE_TO) * ease((i + 1) / 22.0); yield
        e['outcome'] = dict(tension=1.0, frames=22); s.hphase = 'hold'
        while not s.arrived: yield
        for i in range(3): yield
        s.ev('let go', 'P3', True, 'the hand lifts off the span end; the tension it set stays in the span', outcome='see final_rms_to_card')
        s.hphase = 'release'
        while True: s.rel += 1; yield
    # ---- the walker
    def swing(s, k, x1, dur, abort=None):
        f = s.foot[k]; x0 = f['toe']; dy0 = f['dy']; f['air'] = True; s.w[k] = 0.0; s.w['L' if k == 'R' else 'R'] = 1.0
        for i in range(dur):
            u = (i + 1) / dur; f['toe'] = x0 + (x1 - x0) * ease(u); f['lift'] = 0.6 + 3.4 * math.sin(math.pi * min(1, u) * 0.80); f['pitch'] = -10 * math.sin(math.pi * u)
            f['dy'] = dy0 * (1 - ease(u))
            if k == 'R' and s.disturb and s.wstage == 'step3' and u >= 0.3: s.flag_slip = True
            if abort and abort(): return False
            yield
        while f['lift'] > 0:
            f['lift'] = max(0.0, f['lift'] - VLOW)
            if f['lift'] > 0: yield
        f['air'] = False; f['pitch'] = 0.0; s.contacts.append(dict(n=s.n, foot=k, toe=round(f['toe'], 2), on=('span' if s.on_span(k) else 'bank')))
        return True
    def transfer(s, k, ramp, w1=1.0, watch=True):
        o = 'L' if k == 'R' else 'R'; w0 = s.w[k]; y0 = s.b.y_at(s.ball(k)) if s.on_span(k) else None; yp = y0; still = 0; i = 0
        while True:
            i += 1; s.w[k] = w0 + (w1 - w0) * min(1.0, i / ramp); s.w[o] = 1 - s.w[k]
            yield
            if y0 is None:
                if i >= ramp: return True, 0.0
                continue
            y = s.b.y_at(s.ball(k)); d = y - y0
            if watch and s.adaptive and d > LIMIT: return False, d
            still = still + 1 if abs(y - yp) < 0.1 else 0; yp = y
            if i >= ramp and (still >= 2 or not watch or i > ramp + 60): return True, d
    def walker(s):
        while not (s.n >= s.step_at and (not s.haul or (s.b.tension >= 0.999 and s.speed < 0.12))): yield
        if s.haul: s.ev('neck', 'P1', False, 'none: the walker waits until the lines stop moving', observation=dict(waist_gap=round(s.waist_gap(), 3), card_waist_gap=round(st.WAIST[2] - st.WAIST[1], 3),
                        rms_to_card=round(s.rms_card(), 4)), depends_on='the haul', outcome='the two lines have drawn in to the card\'s curve and are at rest')
        # --- P2 step
        s.set_stage('step1'); s.srcR0 = s.n; x0 = s.foot['R']['toe']
        yield from s.swing('R', X_HOME + 21.0, 16)
        e = s.ev('step', 'P2', True, 'the leading shoe is set on the top line and weight is moved onto it over 40 frames', observation=dict(line_y_at_ball=round(s.b.y_at(s.ball('R')), 3)))
        ok, d = yield from s.transfer('R', 40)
        if not ok:
            e['outcome'] = dict(result='line still sinking', deflection_px=round(d, 3), weight_on_line=round(s.w['R'], 3))
            e2 = s.ev('sink', 'P2', False, 'stop moving weight forward', observation=dict(deflection_px=round(d, 3), limit_px=LIMIT), exception='the line does not stay where it is drawn',
                      depends_on='the span being slack')
            wk = s.w['R']
            for i in range(10): s.w['R'] = wk * (1 - (i + 1) / 10.0); s.w['L'] = 1 - s.w['R']; yield
            yield from s.swing('R', x0, 14)
            for i in range(30): yield
            e2['outcome'] = 'weight taken back'; s.ev('recoil', 'P2', False, 'the foot is pulled back onto the bank', observation=dict(line_y_at_171=round(s.b.y_at(171.0), 3)), exception='step abandoned', depends_on='the span being slack',
                 outcome=dict(result='walker on the bank; line back to slack', residual_px=round(abs(s.b.y_at(171.0) - B.Band(s.b.tension).y_at(171.0)), 3)))
            s.set_stage('done'); return
        e['outcome'] = dict(result='held', deflection_px=round(d, 3), weight_on_line=1.0); s.step1_defl = d
        s.ev('hold', 'P2', True, 'weight stays on the line', observation=dict(deflection_px=round(d, 3), line_speed=round(s.speed, 4)), outcome='the line carries the full weight on one foot')
        if s.stop1:
            for i in range(20): yield
            s.set_stage('done'); return
        # --- P3 cross
        s.set_stage('step2'); yield from s.swing('L', 195.0, 22)
        e = s.ev('step', 'P3', True, 'the trailing foot leaves the bank and is set down ahead, at the waist')
        ok, d = yield from s.transfer('L', 10, watch=False); e['outcome'] = dict(result='held', deflection_px=round(d, 3)); yref = s.b.y_at(s.ball('L'))
        s.set_stage('step3')
        def dipped():
            return s.adaptive and s.b.y_at(s.ball('L')) - yref > DIP
        done = yield from s.swing('R', 214.5, 20, abort=dipped)
        if not done:
            s.flag_dip = True; ymax = s.b.y_at(s.ball('L'))
            e = s.ev('dip', 'P3', False, 'the forward step is abandoned; the free foot goes back to the line behind and takes half the weight',
                     observation=dict(sunk_px=round(s.b.y_at(s.ball('L')) - yref, 3), tension=round(s.b.tension, 3)), exception='the line under the standing foot is going down', depends_on='the pull easing')
            s.set_stage('dip'); f = s.foot['R']; back = max(6, int(round((f['toe'] - 175.5) / 3.0)))
            yield from s.swing('R', 175.5, back)
            for i in range(8): s.w['R'] = 0.5 * (i + 1) / 8.0; s.w['L'] = 1 - s.w['R']; yield
            while not (s.b.tension >= 0.98 and s.b.y_at(s.ball('L')) - yref < 1.0):
                ymax = max(ymax, s.b.y_at(s.ball('L'))); yield
            e['outcome'] = dict(deepest_px_below_hold=round(ymax - yref, 3), recovered_to_px=round(s.b.y_at(s.ball('L')) - yref, 3), min_waist_gap=None)
            s.set_stage('step3b')
            for i in range(6): s.w['L'] = 0.5 + 0.5 * (i + 1) / 6.0; s.w['R'] = 1 - s.w['L']; yield
            yield from s.swing('R', 214.5, 20)
        e = s.ev('step', 'P3', True, 'the next foot is set down past the waist'); ok, d = yield from s.transfer('R', 6, watch=False); e['outcome'] = dict(result='held', deflection_px=round(d, 3))
        s.set_stage('step4'); yield from s.swing('L', 234.0, 16)
        e = s.ev('step', 'P3', True, 'a foot is set down on the ochre bank'); ok, d = yield from s.transfer('L', 8, watch=False); e['outcome'] = dict(result='on the bank')
        s.set_stage('step5'); yield from s.swing('R', 251.0, 14); s.w['R'] = 0.5; s.w['L'] = 0.5; s.arrived = True
        s.ev('arrive', 'P3', True, 'both feet are on the ochre bank', observation=dict(load_on_span=0.0), outcome=dict(rms_to_card=round(s.rms_card(), 4)))
        s.set_stage('done')
        while True: yield
    def rms_card(s):
        return float(np.sqrt(np.mean((np.array(s.b.top()) - np.array(st.TOP)) ** 2 + (np.array(s.b.bot()) - np.array(st.BOT)) ** 2)))
    # ---- poses read back from the line
    def pose(s, k):
        f = s.foot[k]; toe = f['toe']; heel = toe - SL; ty = s.ground(toe); hy = s.ground(heel)
        xs = np.linspace(heel, toe, 13); ch = hy + (ty - hy) * (xs - heel) / SL; g = np.array([s.ground(x) for x in xs]); up = float(max(0.0, (ch - g).max()))
        return dict(toe=round(toe, 3), toe_y=round(ty - up - f['lift'] + f['dy'], 3), heel_y=round(hy - up - f['lift'] + f['dy'], 3), pitch=round(f['pitch'], 2), air=f['air'], w=round(s.w[k], 4), raise_px=round(up, 3))
    def shot(s):
        w = s.wstage; age = s.n - s.stage_n
        if w == 'wait': return 'A' if (s.haul and s.h < 0.62) else 'B'
        if w == 'step1' or (w == 'step2' and age < 8): return 'C'
        if w == 'step2': return 'D1'
        if s.hphase == 'haul2' and s.h < 0.6: return 'D3'
        if w in ('step3', 'dip'): return 'D2'
        if w == 'step3b': return 'D4'
        return 'E'
    def run(s):
        for n in range(s.N):
            s.n = n; next(s.Hn)
            if s.haul and s.hphase != 'release': s.b.set_tension(max(s.b.tension, s.h) if s.hphase in ('haul1',) else s.h)
            try: next(s.W)
            except StopIteration: pass
            L = s.loads(); s.b.step(L if L else None, 0.0)
            P = np.array(s.b.top()); Q = np.array(s.b.bot()); s.speed = float(np.abs(P - s.prevP).max()); s.prevP = P
            src0 = s.srcR0 if s.srcR0 is not None else None
            s.frames.append(dict(n=n, tension=round(s.b.tension, 5), h=round(s.h, 5), g=round(s.g, 4), hphase=s.hphase, rel=s.rel, wstage=s.wstage, shot=s.shot(),
                                 top=[[round(float(x), 3), round(float(y), 3)] for x, y in P], bot=[[round(float(x), 3), round(float(y), 3)] for x, y in Q],
                                 R=s.pose('R'), L=s.pose('L'), loads=[[round(x, 2), round(f, 2)] for x, f in L], min_gap=round(s.b.min_gap(), 4), waist_gap=round(s.waist_gap(), 4),
                                 speed=round(s.speed, 5), pull=round(s.b.pull(), 2), y171=round(s.b.y_at(171.0), 4), yballL=round(s.b.y_at(s.ball('L')), 4) if s.on_span('L') else None, srcR0=s.srcR0))
        return s
    def summary(s):
        fr = s.frames; return dict(name=s.name, events=[(e['n'], e['event']) for e in s.events], min_waist_gap=min(f['waist_gap'] for f in fr), min_gap=min(f['min_gap'] for f in fr),
            final_tension=fr[-1]['tension'], final_rms_to_card=round(s.rms_card(), 4), max_top_y=max(max(p[1] for p in f['top']) for f in fr), stage_at_end=s.wstage,
            max_line_speed=max(f['speed'] for f in fr), max_tension_step=max(abs(a['tension'] - b['tension']) for a, b in zip(fr, fr[1:])))

if __name__ == '__main__':
    main = Run('film: adaptive walker, hand hauls twice', step_at=70).run()
    print(json.dumps(main.summary()))
    out = dict(shots=SHOTS, frames=main.frames, contacts=main.contacts, constants=dict(FOOT_FORCE=FF, LIMIT=LIMIT, DIP=DIP, EASE_TO=EASE_TO, BALL=BALL))
    json.dump(out, open(os.path.join(CELL, 'run.json'), 'w'))
    if '--main-only' in sys.argv: sys.exit()
    ctl = [Run('control: the same step on the slack span, adaptive walker (cell C situation)', N=200, tension0=0.0, haul=False).run(),
           Run('control: the same step on the slack span, rigid policy (plan executed as written)', N=200, tension0=0.0, haul=False, adaptive=False, stop_after_step1=True).run(),
           Run('control: crossing with a rigid walker and no second haul', step_at=70, disturb=True, adaptive=False, rehaul=False).run()]
    for c in ctl: print(json.dumps(c.summary()))
    def defl(r): return [e for e in r.events if e['event'] == 'step'][0]['outcome']
    log = dict(record='S240 action log. Every record below was written by a detector or controller branch in build/sim.py while the simulation ran; none is prose after the fact. plan steps are a separate record: plan_steps.json.',
               sim_sha256=hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), band_sha256=hashlib.sha256(open(os.path.join(HERE, 'band.py'), 'rb').read()).hexdigest(),
               film_run=dict(summary=main.summary(), events=main.events, contacts=main.contacts),
               control_runs=[dict(summary=c.summary(), events=c.events, trace_y171=[f['y171'] for f in c.frames][::4]) for c in ctl],
               sequence_as_logged=[e['event'] for e in ctl[0].events] + [e['event'] for e in main.events])
    json.dump(log, open(os.path.join(CELL, 'run_log.json'), 'w'), indent=1)
