"""span.py (editor, repair r1): the simulated runs for 32.9 s onward, all on build/oneband.OneBand (= cells/step/band.py r1).
 M  the haul, one unbroken shot: the hand draws the span's end wall on the ochre rim, hooks it and pulls it right; the band's
    tension is the pull, frame by frame; both lines rise and draw in to the card's curve.
 S2 the second step: cells/step/play.play (the SAME scripted player, same command trace) on the band at tension 1.
 X  the crossing: cell haul's walker and hand controllers (cells/haul/build/sim.py), re-timed: the hand's pull slips back,
    the line goes down under the walker, the hand hauls again, he comes up, crosses, the hand lets go.
Writes build/span_run.json. Everything here is HANDMADE and INVENTED for the film; nothing is recovered from footage."""
import os, sys, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from oneband import OneBand, band
import stage as st, play
FF = band.FOOT_FORCE; SL = st.SHOE_LEN; BALL = 4.5; VLOW = 0.42; LDY = 5.0; DIP = 1.5; EASE_TO = 0.02
P0 = np.array([229.5, 143.75]); DPULL = 18.0            # the nib's hold on the end wall, and how far (world px) a full pull takes it
BT, BB = np.array(st.B_TOP, float), np.array(st.B_BOT, float)
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def rnd(P): return [[round(float(x), 3), round(float(y), 3)] for x, y in P]
def tip_of(h): return P0 + np.array([DPULL * h, 0.0])
def tails(tip, g=1.0):
    """the end wall as ink: from each anchor on the ochre rim toward the nib; g < 1 = the ink drawn back into the corners."""
    if g <= 0: return []
    return [rnd([BT, BT + g * (tip - BT)]), rnd([BB, BB + g * (tip - BB)])]
def stand(toeR=154.5, toeL=152.0):
    return dict(R=dict(toe=toeR, toe_y=st.FLOOR_Y, heel_y=st.FLOOR_Y, pitch=0.0), L=dict(toe=toeL, toe_y=st.FLOOR_Y + LDY, heel_y=st.FLOOR_Y + LDY, pitch=0.0))
def rec(b, n, shot, hsrc, tip, lean, g, tl, feet, **kw):
    d = dict(n=n, shot=shot, top=rnd(b.top()), bot=rnd(b.bot()), tension=round(b.tension, 5), pull=round(b.pull(), 2), min_gap=round(b.min_gap(), 4),
             waist_gap=round(b.y_at(189.0, 1) - b.y_at(189.0, 0), 4), hsrc=int(hsrc), tip=[round(float(tip[0]), 3), round(float(tip[1]), 3)], lean=round(float(lean), 4), g=round(float(g), 4), tails=tl, R=feet['R'], L=feet['L'])
    d.update(kw); return d
# ------------------------------------------------------------------ M: the haul
def run_M():
    sn = json.load(open(os.path.join(CARD, 'cells', 'step', 'traces', 'snapshot.json')))       # the same saved world state cell step's takes start from
    b = OneBand(0.0); b.restore(dict(tension=sn['tension'], t=0, P=[np.array(p) for p in sn['P']], V=[np.array(v) for v in sn['V']], sole=None))
    fr = []; NA, ND, NR, NP, NS = 14, 16, 8, 54, 12; ev = {}
    for n in range(NA + ND + NR + NP + NS):
        h = 0.0; lean = 0.0
        if n < NA:                                   # the hand comes in to the top corner (the clip's own approach frames)
            u = ease((n + 1) / NA); tip = BT + (1.5, 0) + (1 - u) * np.array([9.0, -13.0]); hs = 138 - n; tl = []; g = 0.0
        elif n < NA + ND:                            # the nib draws the end wall down the ochre rim, corner to corner
            u = ease((n - NA + 1) / ND); tip = BT + (1.5, 0) + u * (BB - BT); hs = 122 - (n - NA) % 6; tl = [rnd([BT, tip])]; g = 0.3
        elif n < NA + ND + NR:                       # the nib comes back up to the middle of the wall and hooks it
            u = ease((n - NA - ND + 1) / NR); tip = BB + (1.5, 0) + u * (P0 - BB - (1.5, 0)); hs = 118; tl = [rnd([BT, BB])] if u < 1 else tails(P0); g = 0.3 + 0.7 * u
        elif n < NA + ND + NR + NP:                  # THE PULL: the nib travels right; the band's tension is the pull
            i = n - NA - ND - NR; h = ease((i + 1) / NP); tip = tip_of(h); hs = 118 - (i // 2) % 22; tl = tails(tip); g = 1.0; lean = h; ev.setdefault('pull_first', n); ev['pull_last'] = n
        else: h = 1.0; lean = 1.0; tip = tip_of(1.0); hs = 110; tl = tails(tip); g = 1.0
        b.set_tension(h); b.step(None, 0.0)
        fr.append(rec(b, n, 'T', hs, tip, lean, g, tl, stand(), h=round(h, 5), seg='M'))
    rms = float(np.sqrt(np.mean((np.array(b.top()) - np.array(st.TOP)) ** 2 + (np.array(b.bot()) - np.array(st.BOT)) ** 2)))
    return fr, dict(ev, rms_to_card_at_end=round(rms, 4), frames=len(fr)), b
# ------------------------------------------------------------------ X: the crossing
class Cross:
    def __init__(s, b, rehaul=True, slip=True):
        s.b = b; s.n = 0; s.h = 1.0; s.g = 1.0; s.hphase = 'hold'; s.rel = 0; s.rehaul = rehaul; s.slip = slip
        s.foot = dict(R=dict(toe=180.0, lift=0.0, pitch=0.0, air=False, dy=0.0), L=dict(toe=152.0, lift=0.0, pitch=0.0, air=False, dy=LDY))
        s.w = dict(R=1.0, L=0.0); s.wstage = 'step2'; s.flag_slip = s.flag_dip = s.arrived = False; s.events = []; s.contacts = []; s.frames = []; s.hs = 110; s.hi = 0
        for _ in range(90): s.b.step(s.loads(), 0.0)      # the state S2 ends in: full weight on the leading foot, line at rest
        s.W = s.walker(); s.Hn = s.hand()
    def ground(s, x):
        if x <= st.CHORD_X: return st.FLOOR_Y
        if x >= st.B_TOP[0]: return st.B_TOP[1]
        return s.b.y_at(x)
    def ball(s, k): return s.foot[k]['toe'] - BALL
    def on_span(s, k): return st.CHORD_X < s.ball(k) < st.B_TOP[0]
    def loads(s): return [(s.ball(k), s.w[k] * FF) for k in 'RL' if not s.foot[k]['air'] and s.on_span(k) and s.w[k] > 0]
    def ev(s, what, **kw): s.events.append(dict(n=s.n, event=what, tension=round(s.b.tension, 4), **kw))
    def hand(s):
        while not s.flag_slip: yield
        s.ev('ease', note='the hand\'s pull slips back'); s.hphase = 'ease'
        for i in range(18): s.h = 1.0 - (1.0 - EASE_TO) * ease((i + 1) / 18.0); yield
        s.hphase = 'eased'
        while not (s.flag_dip and s.rehaul): yield
        for i in range(22): yield
        s.ev('haul', note='the hand hauls again', line_under_foot=round(s.b.y_at(s.ball('L')), 3)); s.hphase = 'haul2'
        for i in range(32): s.h = EASE_TO + (1 - EASE_TO) * ease((i + 1) / 32.0); yield
        s.hphase = 'hold'
        while not s.arrived: yield
        for i in range(4): yield
        s.ev('let go', note='the nib lifts; the end wall\'s ink draws back into the two corners; the tension stays in the span'); s.hphase = 'release'
        while True: s.rel += 1; s.g = 1 - ease(s.rel / 10.0); yield
    def swing(s, k, x1, dur, abort=None):
        f = s.foot[k]; x0 = f['toe']; dy0 = f['dy']; f['air'] = True; s.w[k] = 0.0; s.w['L' if k == 'R' else 'R'] = 1.0
        for i in range(dur):
            u = (i + 1) / dur; f['toe'] = x0 + (x1 - x0) * ease(u); f['lift'] = 0.6 + 3.4 * math.sin(math.pi * u * 0.80); f['pitch'] = -10 * math.sin(math.pi * u); f['dy'] = dy0 * (1 - ease(u))
            if k == 'R' and s.slip and s.wstage == 'step3' and u >= 0.2: s.flag_slip = True
            if abort and abort(): break
            yield
        aborted = bool(abort and abort())
        while f['lift'] > 0:
            f['lift'] = max(0.0, f['lift'] - VLOW); f['pitch'] *= 0.7
            if f['lift'] > 0: yield
        f['air'] = False; f['pitch'] = 0.0; s.contacts.append(dict(n=s.n, foot=k, toe=round(f['toe'], 2), on=('span' if s.on_span(k) else 'bank')))
        return not aborted
    def transfer(s, k, ramp, w1=1.0):
        o = 'L' if k == 'R' else 'R'; w0 = s.w[k]
        for i in range(ramp): s.w[k] = w0 + (w1 - w0) * (i + 1) / ramp; s.w[o] = 1 - s.w[k]; yield
    def walker(s):
        for i in range(6): yield
        yield from s.swing('L', 195.0, 22); s.ev('step', note='the trailing foot leaves the bank and is set down ahead, at the waist')
        yield from s.transfer('L', 10)
        for i in range(4): yield
        yref = s.b.y_at(s.ball('L')); s.yref = yref; s.wstage = 'step3'
        done = yield from s.swing('R', 214.5, 30, abort=lambda: s.b.y_at(s.ball('L')) - yref > DIP)
        if not done:
            s.flag_dip = True; s.wstage = 'dip'; ymax = s.b.y_at(s.ball('L'))
            s.ev('dip', note='the forward step is abandoned; the free foot is set down where it is and takes half the weight', sunk_px=round(ymax - yref, 3))
            for i in range(8): s.w['R'] = 0.5 * (i + 1) / 8.0; s.w['L'] = 1 - s.w['R']; yield
            while not (s.b.tension >= 0.98 and s.b.y_at(s.ball('L')) - yref < 1.0):
                ymax = max(ymax, s.b.y_at(s.ball('L'))); yield
            s.ev('up', note='the line is back under him', deepest_px_below_hold=round(ymax - yref, 3)); s.deepest = ymax - yref; s.wstage = 'step3b'
            for i in range(6): s.w['L'] = 0.5 + 0.5 * (i + 1) / 6.0; s.w['R'] = 1 - s.w['L']; yield
            yield from s.swing('R', 214.5, 18)
        s.ev('step', note='the next foot is set down past the waist'); yield from s.transfer('R', 6)
        s.wstage = 'step4'; yield from s.swing('L', 234.0, 16); s.ev('step', note='a foot is set down on the ochre bank'); yield from s.transfer('L', 8)
        s.wstage = 'step5'; yield from s.swing('R', 251.0, 14); s.w['R'] = s.w['L'] = 0.5; s.arrived = True; s.ev('arrive', note='both feet are on the ochre bank'); s.wstage = 'done'
        while True: yield
    def pose(s, k):
        f = s.foot[k]; toe = f['toe']; heel = toe - SL; ty = s.ground(toe); hy = s.ground(heel)
        xs = np.linspace(heel, toe, 13); ch = hy + (ty - hy) * (xs - heel) / SL; g = np.array([s.ground(x) for x in xs]); up = float(max(0.0, (ch - g).max()))
        return dict(toe=round(toe, 3), toe_y=round(ty - up - f['lift'] + f['dy'], 3), heel_y=round(hy - up - f['lift'] + f['dy'], 3), pitch=round(f['pitch'], 2), air=f['air'], w=round(s.w[k], 4))
    def shot(s):
        if s.wstage in ('step2', 'step3'): return 'T'
        if s.wstage == 'dip' and s.hphase in ('ease', 'eased'): return 'D'      # close on the shoes in the V; cut back to the two-shot BEFORE the hand hauls
        if s.wstage in ('dip', 'step3b'): return 'T'
        return 'E'
    def run(s, N):
        for n in range(N):
            s.n = n; next(s.Hn); s.b.set_tension(s.h); next(s.W)
            L = s.loads(); s.b.step(L if L else None, 0.0)
            tip = tip_of(s.h); lean = s.h
            if s.hphase == 'release': s.hs = min(118 + s.rel, 165); tip = tip + np.array([0.9, -1.3]) * min(s.rel, 30) * ease(s.rel / 8.0)
            elif s.hphase in ('ease', 'haul2'): s.hi += 1; s.hs = 110 + ((s.hi // 2) % 8 if s.hphase == 'haul2' else -((s.hi // 2) % 8))
            tl = tails(tip_of(s.h), s.g)
            s.frames.append(rec(s.b, n, s.shot(), s.hs, tip, lean, s.g, tl, dict(R=s.pose('R'), L=s.pose('L')), h=round(s.h, 5), seg='X', wstage=s.wstage, hphase=s.hphase,
                                loads=[[round(x, 2), round(f, 2)] for x, f in L], yballL=round(s.b.y_at(s.ball('L')), 4) if s.on_span('L') else None))
            if s.hphase == 'release' and s.rel >= 12: break
        return s
if __name__ == '__main__':
    M, Minfo, bM = run_M()
    # S2: the same scripted player on the same program at tension 1 (world state = the state M ended in, re-seated at rest)
    w = OneBand(1.0); rest_rms = float(np.sqrt(np.mean((np.array(w.top()) - np.array(bM.top())) ** 2 + (np.array(w.bot()) - np.array(bM.bot())) ** 2)))
    S2 = play.play(w); slack = json.load(open(os.path.join(CARD, 'cells', 'step', 'traces', 'take_H3.json')))['frames']
    w0 = OneBand(0.0); sn = json.load(open(os.path.join(CARD, 'cells', 'step', 'traces', 'snapshot.json'))); w0.restore(dict(tension=0.0, t=0, P=[np.array(p) for p in sn['P']], V=[np.array(v) for v in sn['V']], sole=None))
    S1 = play.play(w0)                                   # the slack take re-run on OneBand: must reproduce cell step's saved take
    repro = max(max(abs(a['sink'] - b_['sink']), abs(a['line_y'] - b_['line_y'])) for a, b_ in zip(S1, slack))
    cmd = [play.command(n)[:3] for n in range(206)]
    X = Cross(OneBand(1.0)).run(400); C = Cross(OneBand(1.0), rehaul=False).run(260)
    final_rms = float(np.sqrt(np.mean((np.array(X.b.top()) - np.array(st.TOP)) ** 2 + (np.array(X.b.bot()) - np.array(st.BOT)) ** 2)))
    def seq(fr):
        o = []
        for q in fr:
            if not o or o[-1][0] != q['state']: o.append([q['state'], q['n']])
        return o
    y0s = slack[0]['line_y']; y0t = S2[0]['line_y']
    info = dict(M=Minfo, M_end_vs_fresh_tension1_rms=round(rest_rms, 4),
                step=dict(program='build/oneband.OneBand = cells/step/band.py r1', player='cells/step/play.play, command trace identical for frames 0-205 (same function, same constants)',
                          slack=dict(states=seq(slack), max_sink=max(q['sink'] for q in slack), max_line_disp=round(max(q['line_y'] - y0s for q in slack), 3), reproduced_on_oneband_max_abs_diff=round(repro, 6)),
                          taut=dict(states=seq(S2), max_sink=max(q['sink'] for q in S2), max_line_disp=round(max(q['line_y'] - y0t for q in S2), 3), final_state=S2[-1]['state']),
                          ratio_sink=round(max(q['sink'] for q in S2) / max(q['sink'] for q in slack), 4)),
                X=dict(frames=len(X.frames), events=X.events, contacts=X.contacts, min_gap=min(f['min_gap'] for f in X.frames), deepest=round(X.deepest, 3), final_rms_to_card=round(final_rms, 4),
                       max_tension_step=max(abs(a['tension'] - b_['tension']) for a, b_ in zip(X.frames, X.frames[1:]))),
                control_no_second_haul=dict(events=C.events, stage_at_end=C.wstage, note='same crossing, the hand never hauls again: the walker stays down in the V'))
    json.dump(dict(info=info, M=M, S2=S2, X=X.frames, command=cmd), open(os.path.join(HERE, 'span_run.json'), 'w'))
    print(json.dumps(info, indent=0)[:3000])
