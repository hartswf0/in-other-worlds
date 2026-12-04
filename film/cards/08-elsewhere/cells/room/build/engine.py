"""S203 reconfiguration engine + B41 secondary dynamics + B114 timeline for the room (REPAIR r1).
World x is card px on the wall plane (stage.py). xs = px the cover has slid LEFT (shutter = xs / 190); xsh = px the shelf
has slid LEFT from slot L1. Typed records: Module, Slot, Request, Configuration.
Both masses are driven only by the boy's tracked leading hand through one-sided spring-dampers (a palm can push, not pull).
The shelf rides a rail with a detent at every slot (period 75 px): the hand must carry it over the half-way crest, then the
detent seats it in the next slot. Interlock: a cover request is checked against the slots its travel would sweep; physically
the cover's leading edge can never pass the shelf's side (contact with restitution)."""
import json, os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
FPS = 24; SUB = 20; DT = 1.0 / (FPS * SUB); NF = 312
K = 1.2                    # world px per source px: the boy (180 source px) stands 216 world px tall
X0 = -78.0                 # world x of source x = 0: his palm at source frame 164 lies on the cover's leading rim (x 98), and his knees stay left of the lower sliver of the opening
SHELF_OFF = 13.0           # for the shelf pushes he stands 12 px further right, so the palm arrives at the shelf's side instead of starting inside it
WALK_IN = 90.0; SLOT_W = 75.0; NSLOT = 5   # slot pitch = what one filmed push can deliver (his hand travels about 70 px with the shelf)
SLOTS = {'L%d' % i: (91.0 - SLOT_W * i, 91.0 - SLOT_W * (i - 1)) for i in range(1, NSLOT + 1)}   # (left, right) world x
SHELF_W = 70.0; SHELF_R0 = 91.0; COVER_L0 = 96.0; COVER_W = 170.0; PARK = 285.0; HUMP = 88.0
MODULES = [dict(id='M1', type='bookshelf', tall=True, width=SHELF_W, movable_by='hand push along the rail')]
TRACK = json.load(open(os.path.join(CELL, 'layers', 'boy', 'track.json')))['frames']
def _hand_src():
    fr = np.arange(164, 254); x = np.array([TRACK[str(f)]['hand'][0] for f in fr], float)
    y = np.array([TRACK[str(f)]['foot_contact_y'] - TRACK[str(f)]['hand'][1] for f in fr], float)      # hand height above his own foot contact
    x = np.minimum.accumulate(x)                                        # he re-grips at 212-228; the leading hand never travels right in this take
    ker = np.exp(-0.5 * (np.arange(-3, 4) / 1.2) ** 2); ker /= ker.sum()
    x = np.convolve(np.pad(x, 3, mode='edge'), ker, 'valid'); y = np.convolve(np.pad(y, 3, mode='edge'), ker, 'valid')
    return fr, x, y
HF, HX, HY = _hand_src()
def hand_world(src, off=0.0):
    return (X0 + off + K * float(np.interp(src, HF, HX)), 310.0 - K * float(np.interp(src, HF, HY)))

def timeline():
    """per film frame: shot, station, source frame, boy x offset, Niu Lai operator on the boy, what his palms are on."""
    T = []
    def seg(shot, st, n, src, op, off=0.0, grip=None): T.extend(dict(shot=shot, station=st, src=float(s), op=op, off=off, grip=grip) for s in (src if hasattr(src, '__len__') else [src] * n))
    live = lambda a, b: list(np.arange(a, b + 1e-6, 30.0 / FPS))
    step = lambda poses: [p for p in poses for _ in range(3)]            # one pose held three frames: 8 pose updates a second
    # shot 1, WIDE: the shut wall, the shelf in L1; he comes along the wall to the cover
    seg(1, 'WIDE', 0, live(164, 204), 'FILMED', WALK_IN); seg(1, 'WIDE', 35 - len(T), 204, 'HOLD', WALK_IN)
    # shot 2, MEDIUM: palms on the cover, push, knock, blocked; he eases off
    seg(2, 'MEDIUM', 3, 164, 'HOLD', 0, 'shutter'); seg(2, 'MEDIUM', 0, live(164, 178), 'FILMED', 0, 'shutter'); seg(2, 'MEDIUM', 4, 178, 'HOLD', 0, 'shutter')
    seg(2, 'MEDIUM', 0, step([175, 172, 169, 166, 164]), 'SNAP (reversed source, stepped)'); seg(2, 'MEDIUM', 3, 164, 'STARE')
    # shot 3, WIDE: four pushes on the shelf, one slot each; between pushes he SNAPs upright one slot further on
    for n in range(NSLOT - 1):
        seg(3, 'WIDE', 2, 171, 'SNAP (re-plant one slot on)' if n else 'STARE', SHELF_OFF - SLOT_W * n, 'shelf'); seg(3, 'WIDE', 0, live(171, 212), 'FILMED', SHELF_OFF - SLOT_W * n, 'shelf')
    seg(3, 'WIDE', 3, 164, 'SNAP', -141.0); seg(3, 'WIDE', 3, 164, 'SNAP', -70.0); seg(3, 'WIDE', 3, 164, 'SNAP', 0.0)   # back to the cover in three stepped re-plants
    # shot 4, CLOSE: the same source frames as shot 2 and the same push
    seg(4, 'CLOSE', 3, 164, 'HOLD', 0, 'shutter'); seg(4, 'CLOSE', 0, live(164, 212), 'FILMED', 0, 'shutter')
    # shot 5, WIDE: continuous with source frame 212; the cover leaves his hands and runs to the park; he eases off and attends
    seg(5, 'WIDE', 0, live(213, 244), 'FILMED', 0, 'shutter'); seg(5, 'WIDE', NF - len(T), 244, 'HOLD (final)')   # both feet down; the take's last frames (245-253, one foot kicked back) are not used
    assert len(T) == NF, len(T)
    return T

PRESETS = dict(film=dict(zeta_park=0.40), loose=dict(zeta_park=0.05), heavy=dict(zeta_park=1.6))
def overlap(a, b): return min(a[1], b[1]) - max(a[0], b[0])
def simulate(policy='move_shelf', preset='film'):
    """policy 'move_shelf': shelf requests are accepted, the shelf's brake is off and the hand can push it.
       policy 'leave_shelf' (control, run in isolation): shelf requests are refused, the brake stays on; nothing else differs."""
    P = PRESETS[preset]; T = timeline()
    m = 1.0; kh, ch = 140.0, 19.0; c_roll = 6.0; k_seat = 60.0; A = 1500.0; kp = 300.0; cp = 2 * P['zeta_park'] * math.sqrt(kp * m); e = 0.45
    msh = 1.0; khs, chs = 260.0, 14.0; Ad = 1200.0; csh = 12.0                 # shelf: hand spring-damper, detent amplitude (px/s^2), rail damping (1/s)
    xs = vs = 0.0; xsh = vsh = 0.0; shelf_slot = 'L1'
    log = []; rows = []; contacts = []; req_id = 0; grip_key = None; grip = None; g_h0 = g_x0 = 0.0; collisions = 0; accepted = False
    shelf_iv = lambda: (SHELF_R0 - xsh - SHELF_W, SHELF_R0 - xsh); cover_iv = lambda: (COVER_L0 - xs, COVER_L0 - xs + COVER_W)
    def config(): return dict(modules={'M1': shelf_slot}, shelf_right_edge=round(SHELF_R0 - xsh, 2), shutter=round(xs / 190.0, 4), occupied=[shelf_slot])
    for f, row in enumerate(T):
        hx, hy = hand_world(row['src'], row['off']); nxt = T[min(f + 1, NF - 1)]
        hx1 = hand_world(nxt['src'], nxt['off'])[0] if (nxt['off'], nxt['grip']) == (row['off'], row['grip']) else hx
        key = (row['off'], row['grip'])               # a cut inside one continuous push (shot 4 to 5) is not a new request
        if key != grip_key:                                              # an activity request begins or ends
            grip_key = key; grip = row['grip']
            if grip == 'shutter':
                req_id += 1; g_h0 = hx; g_x0 = xs; sweep = (COVER_L0 - PARK, COVER_L0 - xs)       # rail the cover's leading edge must cross to park
                blockers = [(mod['id'], shelf_slot) for mod in MODULES if overlap(shelf_iv(), sweep) > 0]
                rec = dict(request='R%d' % req_id, frame=f, by='I1 boy', activity='slide cover open', target='shutter', sweep_world_x=[round(v, 1) for v in sweep], configuration_before=config())
                if blockers: rec.update(result='CONFLICT', conflict_with='%s bookshelf' % blockers[0][0], conflict_module_id=blockers[0][0], conflict_slot=blockers[0][1],
                                        interlock='cover may travel %.1f px, then meets the module in the occupied slot' % (COVER_L0 - xs - shelf_iv()[1]))
                else: rec.update(result='ACCEPTED', interlock='swept slots empty: rail clear to park')
                log.append(rec)
            elif grip == 'shelf':
                req_id += 1; tgt = 'L%d' % (int(shelf_slot[1]) + 1); taken_by_cover = overlap(SLOTS[tgt], cover_iv()) > 0
                taken_by_module = any(False for mod in MODULES if mod['id'] != 'M1')     # one module exists: no other module can hold the target slot
                accepted = policy == 'move_shelf' and not taken_by_cover and not taken_by_module
                rec = dict(request='R%d' % req_id, frame=f, by='I1 boy', activity='push module one slot left', target='M1 bookshelf', from_slot=shelf_slot, to_slot=tgt,
                           target_slot_overlaps_cover=bool(taken_by_cover), configuration_before=config(),
                           result='ACCEPTED (brake off; the hand must do the moving)' if accepted else ('REFUSED (control policy: shelf not moved, brake on)' if policy != 'move_shelf' else 'REFUSED (target slot occupied)'))
                log.append(rec)
        touching = False
        for s in range(SUB):
            t = (f + s / SUB) / FPS; h = hx + (hx1 - hx) * s / SUB; dh = (hx1 - hx) * FPS
            # ---- cover ----
            F = -c_roll * vs
            if xs < 12.0: F += -k_seat * xs - 2 * math.sqrt(k_seat) * vs                              # the seat: holds the cover shut and takes it back
            if grip == 'shutter':
                u = g_x0 + (g_h0 - h) - 6.0                                                            # 6 px of give in the arms before the cover takes load
                if u > xs: F += max(0.0, kh * (u - xs) + ch * (-dh - vs))                              # palms can only push
            if HUMP < xs < PARK - 25: F += A                                                           # past the hump the rail runs downhill to the park
            if xs >= PARK - 25: F += -kp * (xs - PARK) - cp * vs                                       # park detent
            vs += F / m * DT; xs += vs * DT
            if xs < 0.0: xs = 0.0; vs = 0.0                                                            # the seat is a hard stop
            # ---- shelf ----
            Fs = -Ad * math.sin(2 * math.pi * xsh / SLOT_W) - csh * vsh                                # slot detents and rail damping
            if grip == 'shelf' and accepted:
                pen = (SHELF_R0 - xsh) - h - 2.0   # 2 px of give;                                                           # the palm has passed the shelf's side by this much
                if pen > -2.0: touching = True
                if pen > 0: Fs += max(0.0, khs * pen + chs * (-dh - vsh))
            if not (grip == 'shelf' and accepted) and policy != 'move_shelf': Fs = 0.0; vsh = 0.0      # brake on
            vsh += Fs / msh * DT; xsh += vsh * DT
            # ---- contact: the cover's leading edge against the shelf's side ----
            lim = COVER_L0 - SHELF_R0 + xsh
            if xs > lim and vs > vsh:
                rel = vs - vsh
                if rel > 30.0: contacts.append(dict(t=t, frame=f, speed=rel, against='M1 bookshelf', shutter_px=lim)); vs = vsh - e * rel
                else: vs = vsh                                                                          # below 30 px/s the cover rests against the shelf
                xs = lim
        new_slot = 'L%d' % (int(round(xsh / SLOT_W)) + 1)
        if new_slot != shelf_slot:                                        # the module has crossed the crest between two detents: it now occupies the next slot
            shelf_slot = new_slot
            log.append(dict(event='reconfigure', frame=f, t=round((f + 1) / FPS, 3), module='M1 bookshelf', to_slot=new_slot, collision=bool(overlap(shelf_iv(), cover_iv()) > 1e-6), configuration_after=config()))
        gap = cover_iv()[0] - shelf_iv()[1]                                                             # cover's leading edge minus shelf's right side
        if gap < -1e-6: collisions += 1
        rows.append(dict(f=f, hand=[hx, hy], xs=xs, vs=vs, xsh=xsh, vsh=vsh, gap=gap, ke=0.5 * m * vs * vs + 0.5 * msh * vsh * vsh, shelf_slot=shelf_slot, touching=touching,
                         hand_to_shelf=(hx - (SHELF_R0 - xsh)) if grip == 'shelf' else None))
    log.append(dict(event='end', configuration_after=config(), module_collisions=collisions, policy=policy))
    return dict(rows=rows, log=log, contacts=contacts, timeline=T, policy=policy, preset=preset)
if __name__ == '__main__':
    for pol, pre in (('move_shelf', 'film'), ('leave_shelf', 'film'), ('move_shelf', 'loose'), ('move_shelf', 'heavy')):
        r = simulate(pol, pre); R = r['rows']; T = r['timeline']; cuts = [next(f for f, x in enumerate(T) if x['shot'] == s) for s in (1, 2, 3, 4, 5)]
        print(pol, pre, 'cuts', cuts, 'end shutter', round(R[-1]['xs'] / 190, 4), 'max', round(max(x['xs'] for x in R) / 190, 4), 'shot2 max px', round(max(x['xs'] for x in R[cuts[1]:cuts[2]]), 2), 'min gap', round(min(x['gap'] for x in R), 3), 'contacts', [(c['frame'], round(c['speed'], 1)) for c in r['contacts'][:5]])
        print([(l.get('request') or l.get('event'), l.get('frame'), (l.get('result') or l.get('to_slot') or '')[:9]) for l in r['log']])
        print('xs/12', [round(R[i]['xs'], 1) for i in range(0, 312, 12)]); print('xsh/6', [round(R[i]['xsh'], 1) for i in range(cuts[2], cuts[3], 6)], 'final hold', sum(1 for x in T if x['op'] == 'HOLD (final)'))
        print('touch frames', sum(x['touching'] for x in R), 'hand-shelf while touching', [round(x['hand_to_shelf'], 1) for x in R if x['touching']][::8])
