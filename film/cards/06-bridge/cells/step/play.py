"""S001 scripted player + B33 two-bone IK for the step (card 06). Repair r1: the shoe on the line is band.Sole, a rigid body the cord cannot pass.
One input trace (the commanded foot target and the weight schedule) is replayed on any world that has band.Band's interface.
play(world) -> per-frame records: contact state, shoe poses, leg joints, band load, line under the foot."""
import math, numpy as np, band
from band import st
NFR = 312
FLOOR = st.FLOOR_Y; LW = 2.0; SURF = LW / 2 + 0.6         # the sole rests on the upper edge of the ink
R_HOME = 154.5; R_LAND = 180.0; LOAD_X = 171.0       # toe x at home, toe x on the line, centre of the foot load
L_START = (141.0, FLOOR + 5.0); L_EDGE = (152.0, FLOOR + 5.0)
T_L0, T_L1, T_R0, T_R1 = 14, 36, 60, 96              # L steps up 14..36; R is carried 60..96, then lowered
V_LOWER = 0.30; LIMIT = 14.0; TOUCH_N = 8; RAMP_N = 60; SINK_ABORT = 12.5; REACT_N = 3; REL_N = 14; BACK_N = 26
T_WIDE = 262; T_LB0, T_LB1 = 268, 290                # in the wide shot the trailing foot steps back from the edge
L_BACK = (137.0, FLOOR + 5.0)
import json, os
HULL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layers', 'sole_profile.json')))['hull_world']
# two attempts: the step (full weight is offered), then a toe test (a tenth of the weight)
ATT = [dict(t0=60, t1=96, land=180.0, pitch=8.0, clear=4.0, peak=1.0, ramp=60, rel=14, back=26, tap=False),
       dict(t0=206, t1=222, land=174.0, pitch=20.0, clear=1.5, peak=0.10, ramp=10, rel=6, back=18, tap=True)]
THIGH, SHIN = 30.0, 28.0; REACH = 0.985 * (THIGH + SHIN)
HIP_X0, HIP_Y0, HIP_DROP_MAX = 141.0, 63.0, 16.0
ANK = (-11.0, -7.7)                                  # ankle in the shoe's frame, from the toe pivot (world px)
LEAN_MAX = 22.0                                      # ankle joint limit: forward lean of the shin relative to the foot, degrees
def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)
def rot(v, deg): c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)
def ankle(toe, r): a = rot(ANK, r); return (toe[0] + a[0], toe[1] + a[1])
def two_bone(hip, ank):
    """analytic two-bone IK. The pole is +x: the knee is on the walking side of the hip-ankle line. Returns knee, residual, knee flexion (deg)."""
    dx, dy = ank[0] - hip[0], ank[1] - hip[1]; d = math.hypot(dx, dy); dd = min(d, THIGH + SHIN - 1e-6); res = d - dd
    ca = (THIGH ** 2 + dd ** 2 - SHIN ** 2) / (2 * THIGH * dd); a = math.acos(max(-1, min(1, ca)))
    base = math.atan2(dy, dx); th = base - a                      # rotate toward +x (y is down, so minus)
    knee = (hip[0] + THIGH * math.cos(th), hip[1] + THIGH * math.sin(th))
    ck = (THIGH ** 2 + SHIN ** 2 - dd ** 2) / (2 * THIGH * SHIN); flex = 180 - math.degrees(math.acos(max(-1, min(1, ck))))
    return knee, res, flex
def lean_rel(knee, ank, r):
    """forward lean of the shin relative to the foot's own up direction, degrees."""
    a = math.degrees(math.atan2(knee[0] - ank[0], -(knee[1] - ank[1]))); return a - r
REST_TOP = np.array(st.SLACK_TOP)
def rest_y(x): return float(np.interp(x, REST_TOP[:, 0], REST_TOP[:, 1]))
def command(n):
    """THE INPUT TRACE: commanded right-toe target (x, y, pitch, attempt) for frame n, the same for every world.
    From t1 of an attempt the target goes straight down at V_LOWER; what stops it is the world."""
    k = 1 if n >= ATT[1]['t0'] else 0; A = ATT[k]   # ATT[1]['t0'], ['t1'] are set by the player when the foot is home again (not before frame 206)
    if n < A['t0']: return (R_HOME, FLOOR, 0.0, k)
    y1 = rest_y(A['land']) - SURF - A['clear']
    if n < A['t1']:
        u = ease((n - A['t0'] + 1) / float(A['t1'] - A['t0']))
        return (R_HOME + (A['land'] - R_HOME) * u, FLOOR + (y1 - FLOOR) * u - 5.0 * math.sin(math.pi * u), 14.0 * math.sin(math.pi * min(1, u * 1.6)) * (1 - u) - 9.0 * math.sin(math.pi * u) * u + A['pitch'] * u, k)
    return (A['land'], min(y1 + V_LOWER * (n - A['t1'] + 1), rest_y(A['land']) + LIMIT), A['pitch'], k)
TAP_MIN, TAP_REACH = 206, 12
def play(world, nfr=NFR):
    ATT[1]['t0'] = 10 ** 6; ATT[1]['t1'] = 10 ** 6 + TAP_REACH
    recs = []; st_R = 'stand'; toe = (R_HOME, FLOOR); rR = 0.0; t_state = 0; a0 = None; Frel = 0.0; pose0 = None; abort_at = None; hang = 0; cause = None; att = 0; done = [False, False]
    Ltoe = L_START; sink = 0.0
    for n in range(nfr):
        load = 0.0; A = ATT[att]
        if st_R == 'home' and not done[1] and att == 0 and n >= TAP_MIN: att = 1; A = ATT[1]; A['t0'] = n; A['t1'] = n + TAP_REACH; st_R = 'reach'; abort_at = None
        # ---- right (leading) foot: contact state machine
        if st_R in ('stand', 'reach'):
            c = command(n); st_R = 'stand' if n < A['t0'] else 'reach'; toe = (c[0], c[1]); rR = c[2]
            if n >= A['t1']:
                if world.collides and world.touches(HULL, toe[0], toe[1], rR):
                    st_R = 'touch'; t_state = 0; toe = (toe[0], toe[1] - V_LOWER); world.place_sole(HULL, toe[0], toe[1], rR, vy=V_LOWER, r_cmd_deg=A['pitch']); a0 = ankle(toe, rR)[1]
                elif toe[1] >= rest_y(A['land']) + LIMIT - 1e-6: st_R = 'hang'; t_state = 0; hang = 0
        if st_R == 'touch':
            load = 0.05 * band.FOOT_FORCE * ease((t_state + 1) / float(TOUCH_N)); t_state += 1
            if t_state >= TOUCH_N: st_R = 'bear'; t_state = 0
        elif st_R in ('bear', 'sink', 'hold'):
            load = band.FOOT_FORCE * (0.05 + (A['peak'] - 0.05) * ease((t_state + 1) / float(A['ramp']))); t_state += 1
            if sink > 4.0 and st_R == 'bear': st_R = 'sink'
            if t_state >= A['ramp'] and st_R in ('bear', 'sink'):
                if A['tap']: abort_at = n; cause = 'toe test: the line gave %.2f px under a tenth of the weight' % sink
                else: st_R = 'hold'
            if sink > SINK_ABORT and abort_at is None and st_R != 'hold': abort_at = n + REACT_N; cause = 'sink %.2f px > %.1f before full weight' % (sink, SINK_ABORT)
            if abort_at is not None and n >= abort_at: st_R = 'release'; t_state = 0; Frel = load; abort_at = None
        elif st_R == 'release':
            load = Frel * (1 - (t_state + 1) / float(A['rel'])); t_state += 1
            if t_state >= A['rel']: st_R = 'recoil'; t_state = -1
        elif st_R == 'hang':
            hang += 1; toe = (A['land'], rest_y(A['land']) + LIMIT); rR = A['pitch'] + 2.5 * math.sin(hang * 0.55)
            if hang >= 14: st_R = 'recoil'; t_state = 0; pose0 = (toe, rR); cause = 'no contact down to the reach limit'
        elif st_R == 'recoil':
            if t_state < 0: t_state = 0
            u = ease((t_state + 1) / float(A['back'])); (x0, y0), q0 = pose0
            toe = (x0 + (R_HOME - x0) * u, y0 + (FLOOR - 2.5 - y0) * ease((t_state + 1) / (A['back'] * 0.6)) - 1.5 * math.sin(math.pi * u)); rR = q0 * (1 - u) - 6.0 * u; t_state += 1
            if t_state >= A['back']: st_R = 'set'
        elif st_R == 'set':
            toe = (R_HOME, min(FLOOR, toe[1] + 0.42)); rR = -6.0
            if toe[1] >= FLOOR: st_R = 'home'; t_state = 0; done[att] = True
        elif st_R == 'home':
            rR = -6.0 * (1 - ease((t_state + 1) / 6.0)); toe = (R_HOME, FLOOR); t_state += 1
        on_line = st_R in ('touch', 'bear', 'sink', 'hold', 'release') or (st_R == 'recoil' and t_state < 0)
        # ---- left (trailing) foot: steps up to the edge, then is LOCKED at the toe; steps back in the wide shot
        locked = True; lift = 0.0
        if T_L0 <= n < T_L1:
            u = ease((n - T_L0 + 1) / float(T_L1 - T_L0)); Ltoe = (L_START[0] + (L_EDGE[0] - L_START[0]) * u, L_START[1] - 2.5 * math.sin(math.pi * u)); lift = 12.0 * math.sin(math.pi * u); locked = False
        elif T_L1 <= n < T_LB0: Ltoe = L_EDGE
        elif T_LB0 <= n < T_LB1:
            u = ease((n - T_LB0 + 1) / float(T_LB1 - T_LB0)); Ltoe = (L_EDGE[0] + (L_BACK[0] - L_EDGE[0]) * u, L_EDGE[1] - 3.5 * math.sin(math.pi * u)); lift = 14.0 * math.sin(math.pi * u); locked = False
        elif n >= T_LB1: Ltoe = L_BACK
        # ---- the world advances one frame; while the shoe is on the line its pose is the world's, not the player's
        if on_line:
            ax = ankle(world.sole_pose()[:2], world.sole_pose()[2])[0]; top, bot = world.step(ax, load)
            x, y, r = world.sole_pose(); toe = (x, y); rR = r; sink = ankle(toe, rR)[1] - a0
            if st_R == 'recoil': pose0 = (toe, rR); world.lift_sole(); t_state = 0
        else: top, bot = world.step(None, 0.0); sink = 0.0
        # ---- body: hip rule, then IK for both legs
        s_reach = min(1.0, max(0.0, (toe[0] - R_HOME) / (R_LAND - R_HOME)))
        hx = HIP_X0 + (Ltoe[0] - L_EDGE[0]) * 0.5 + 8.0 * s_reach + 6.0 * load / band.FOOT_FORCE
        aR = ankle(toe, rR); hy = HIP_Y0
        need = aR[1] - math.sqrt(max(0.0, REACH ** 2 - (aR[0] - hx) ** 2)); hy = min(HIP_Y0 + HIP_DROP_MAX, max(hy, need))
        for k in range(0, 201):                                   # planted-foot rule: the toe is locked; the heel lifts only as far as the ankle limit demands
            rL = lift + k * 0.25; aL = ankle(Ltoe, rL); kL, resL, flexL = two_bone((hx, hy), aL)
            if lean_rel(kL, aL, rL) <= LEAN_MAX: break
        kR, resR, flexR = two_bone((hx, hy), aR)
        if st_R in ('bear', 'sink') and resR > 2.0 / (st.S0 * 8.0) and abort_at is None: abort_at = n; cause = 'reach residual %.2f px' % resR
        recs.append(dict(n=n, state=st_R, attempt=att, load=round(load, 4), R_toe=[round(toe[0], 4), round(toe[1], 4)], R_rot=round(rR, 3), L_toe=[round(Ltoe[0], 4), round(Ltoe[1], 4)], L_rot=round(rL, 3), L_locked=bool(locked),
                         hip=[round(hx, 3), round(hy, 3)], R_ankle=[round(v, 3) for v in aR], R_knee=[round(v, 3) for v in kR], L_ankle=[round(v, 3) for v in aL], L_knee=[round(v, 3) for v in kL],
                         R_res=round(resR, 4), L_res=round(resL, 4), R_flex=round(flexR, 2), L_flex=round(flexL, 2), sink=round(sink, 4), on_line=bool(on_line and world.sole is not None) if world.collides else False,
                         contacts=int(world.sole.ncontact) if getattr(world, 'sole', None) is not None else 0,
                         line_y=round(world.y_at(LOAD_X), 4), pull=round(world.pull(), 3), min_gap=round(world.min_gap(), 3), cause=cause,
                         top=[[round(x, 3), round(y, 3)] for x, y in top], bot=[[round(x, 3), round(y, 3)] for x, y in bot]))
    return recs
if __name__ == '__main__':
    import hypotheses, collections
    for k, w in hypotheses.worlds().items():
        r = play(w); y0 = r[0]['line_y']; seq = []
        for q in r:
            if not seq or seq[-1][0] != q['state']: seq.append([q['state'], q['n']])
        print(k, seq, 'max line disp %.2f' % max(q['line_y'] - y0 for q in r), 'max step %.2f' % max(abs(r[i]['line_y'] - r[i - 1]['line_y']) for i in range(1, len(r))), 'final %.3f' % (r[-1]['line_y'] - y0), 'max sink %.2f' % max(q['sink'] for q in r), 'pitch at release %.1f' % ([q['R_rot'] for q in r if q['state'] == 'release'] or [0])[0],
              'maxres %.3f' % max(q['R_res'] for q in r), 'Lrot max %.1f' % max(q['L_rot'] for q in r), 'hip max %.1f' % max(q['hip'][1] for q in r), r[-1]['cause'])
    w = hypotheses.H3Band(1.0); r = play(w); y0 = r[0]['line_y']; print('tension 1:', sorted(set(q['state'] for q in r)), 'max disp %.2f' % max(q['line_y'] - y0 for q in r), 'min gap %.2f' % min(q['min_gap'] for q in r))
