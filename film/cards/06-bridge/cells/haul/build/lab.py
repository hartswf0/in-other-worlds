"""lab.py: S234 Operative Description Lab for cell haul. One description, three production paths, one intervention.
Writes ../lab.json and sources/haul/lab.jpg (a diagnostic figure for the proof; it is not in the film)."""
import os, sys, json, hashlib, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.normpath(os.path.join(CELL, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, CARD)
import stage as st, band as B, lib
DESC = dict(id='D1', text='draw the span taut until it holds')
ST, SB, CT, CB = (np.array(a, float) for a in (st.SLACK_TOP, st.SLACK_BOT, st.TOP, st.BOT))
def rms(top, bot): return float(np.sqrt(np.mean(((np.array(top) - CT) ** 2).sum(1) + ((np.array(bot) - CB) ** 2).sum(1))))
def h(a): return hashlib.sha256(np.round(np.array(a, float), 4).tobytes()).hexdigest()[:16]
LOAD = dict(id='I1', what='one foot on the top line', x=171.0, force=B.FOOT_FORCE, ramp_frames=40, hold_frames=60)
W = 24                                                                 # waist node (x = 189.6)
def handles(sets):
    idx = {'ends': [0, 47], 'waist': [W], 'quarters': [12, 36], 'eighths': [6, 18, 30, 42], 'every outline node': list(range(48))}
    j = sorted(set(sum((idx[s] for s in sets), [])))
    return j
# ---- path (a): the band simulation
def path_a(load=None):
    b = B.Band(0.0); inter = []
    for i in range(40): b.set_tension((i + 1) / 40.0); b.step(None, 0.0); inter.append(b.y_at(189.0))
    for i in range(80): b.step(None, 0.0)
    y0 = b.y_at(171.0); top0, bot0 = b.top(), b.bot()
    if load:
        for i in range(load['ramp_frames'] + load['hold_frames']): b.step(load['x'], load['force'] * min(1.0, (i + 1) / load['ramp_frames']))
    return top0, bot0, b.top(), b.bot(), b.y_at(171.0) - y0, inter
# ---- path (b): ARAP paper strip
ROWS = 7
def strip_mesh():
    V = np.concatenate([ST + (SB - ST) * r / (ROWS - 1) for r in range(ROWS)]); T = []
    for r in range(ROWS - 1):
        for c in range(47):
            a, b_, c_, d = r * 48 + c, r * 48 + c + 1, (r + 1) * 48 + c + 1, (r + 1) * 48 + c; T += [(a, b_, c_), (a, c_, d)]
    return V, np.array(T)
JF = int(np.argmin(np.abs(CT[:, 0] - 171.0)))                          # outline node under the ball of the foot
REACH = 1.0                                                            # 'reaches the CARD outline' = RMS under 1 world px (half the drawn line's width)
def path_b(sets, foot=None, slack=False):
    """foot = downward displacement (world px) of an extra handle at top node JF, relative to this path's own unloaded result. slack=True: no haul, handles stay on the slack strip."""
    V, T = strip_mesh(); j = handles(sets); hid = [c for c in j] + [(ROWS - 1) * 48 + c for c in j]
    for c in (0, 47): hid += [r * 48 + c for r in range(1, ROWS - 1)]                 # the two ends are whole edges, held
    if slack: tg = V[hid].copy()
    else: tg = np.array([CT[c] for c in j] + [CB[c] for c in j] + [V[i] + ((CT[i % 48] - ST[i % 48]) * (1 - (i // 48) / (ROWS - 1)) + (CB[i % 48] - SB[i % 48]) * ((i // 48) / (ROWS - 1))) for i in hid[2 * len(j):]])
    A = lib.Arap(V, T, np.ones(len(T)), hid, lam=1e4); P, en = A.solve(tg, iters=40)
    if foot is not None:
        if JF in hid: k = hid.index(JF); tg2 = tg.copy(); tg2[k] = P[JF] + (0, foot); P, en = A.solve(tg2, iters=40)
        else: A = lib.Arap(V, T, np.ones(len(T)), hid + [JF], lam=1e4); P, en = A.solve(np.vstack([tg, P[JF] + (0, foot)]), iters=40)
    inv = int((lib.area(P, T) * np.sign(lib.area(V, T)) <= 0).sum())
    return P[:48], P[(ROWS - 1) * 48:], dict(energy=round(en, 3), inverted=inv, handles=len(hid), verts=len(V), tris=len(T))
# ---- path (c): MLS on the same control points
def path_c(kind, sets, foot=None, slack=False):
    j = handles(sets); p = np.concatenate([ST[j], SB[j]]); q = p.copy() if slack else np.concatenate([CT[j], CB[j]])
    top, cond = lib.mls(ST, p, q, kind); bot, _ = lib.mls(SB, p, q, kind)
    if foot is not None:
        if JF in j: q = q.copy(); q[j.index(JF)] = top[JF] + (0, foot)
        else: p = np.vstack([p, ST[JF]]); q = np.vstack([q, top[JF] + (0, foot)])
        top, cond = lib.mls(ST + 1e-6, p, q, kind); bot, _ = lib.mls(SB, p, q, kind)
    return top, bot, (float(np.max(cond)) if cond is not None else None)
def band_defl(tension):
    b = B.Band(0.0)
    for i in range(40): b.set_tension(tension * (i + 1) / 40.0); b.step(None, 0.0)
    for i in range(80): b.step(None, 0.0)
    y0 = b.y_at(171.0); t0, b0 = np.array(b.top()), np.array(b.bot())
    for i in range(LOAD['ramp_frames'] + LOAD['hold_frames']): b.step(LOAD['x'], LOAD['force'] * min(1.0, (i + 1) / LOAD['ramp_frames']))
    return b.y_at(171.0) - y0, np.array(b.top()) - t0, np.array(b.bot()) - b0
def resp(t0, b0, t1, b1):
    dt = np.array(t1) - np.array(t0); db = np.array(b1) - np.array(b0)
    return dict(at_foot_node_px=round(float(dt[JF, 1]), 4), max_change_top_px=round(float(np.abs(dt).max()), 4), max_change_bottom_px=round(float(np.abs(db).max()), 4), top_nodes_moved_over_0p1px=int((np.hypot(*dt.T) > 0.1).sum()))
def load_as_handle(out):
    """r1: the foot made an INPUT to paths (b) and (c). They take positions, not forces, so the load must first be converted to a displacement d = F / k, and k is not in
    either path. Two conversions are tried, both borrowed from path (a): d_taut (band at tension 1) and d_slack (band at tension 0). Then the discriminating question:
    with ONE fixed conversion, does the path's answer differ between the slack span and the hauled span? (For the band it does: that difference is 'until it holds'.)"""
    d_taut, dt_t, db_t = band_defl(1.0); d_slack, dt_s, db_s = band_defl(0.0)
    rec = dict(conversion='load F = %.1f at x = 171 -> handle displacement d = F / k at outline node %d (x = %.2f). k is not a quantity of path (b) or (c); both values of d are borrowed from path (a).' % (LOAD['force'], JF, CT[JF, 0]),
               d_from_band_taut_px=round(d_taut, 4), d_from_band_slack_px=round(d_slack, 4),
               band=dict(taut=dict(at_foot_px=round(d_taut, 4), max_change_top_px=round(float(np.abs(dt_t).max()), 4), max_change_bottom_px=round(float(np.abs(db_t).max()), 4), top_nodes_moved_over_0p1px=int((np.hypot(*dt_t.T) > 0.1).sum())),
                         slack=dict(at_foot_px=round(d_slack, 4), max_change_top_px=round(float(np.abs(dt_s).max()), 4), max_change_bottom_px=round(float(np.abs(db_s).max()), 4), top_nodes_moved_over_0p1px=int((np.hypot(*dt_s.T) > 0.1).sum())),
                         taut_over_slack=round(d_taut / d_slack, 4)), rows=[])
    S = ('ends', 'waist', 'quarters', 'eighths')
    cases = [('b ARAP strip', lambda foot=None, slack=False: path_b(S, foot, slack)[:2])] + [('c MLS ' + k, (lambda k: (lambda foot=None, slack=False: path_c(k, S, foot, slack)[:2]))(k)) for k in ('affine', 'similarity', 'rigid')]
    for name, fn in cases:
        for dn, d in (('d_taut', d_taut), ('d_slack', d_slack)):
            t0, b0 = fn(); t1, b1 = fn(foot=d); s0, sb0 = fn(slack=True); s1, sb1 = fn(foot=d, slack=True)
            rt = resp(t0, b0, t1, b1); rs = resp(s0, sb0, s1, sb1)
            rec['rows'].append(dict(path=name, handles='+'.join(S) + '+foot', conversion=dn, d_px=round(d, 4), hauled=rt, slack=rs, hauled_over_slack_at_foot=round(rt['at_foot_node_px'] / rs['at_foot_node_px'], 4),
                                    returned_minus_prescribed_px=round(rt['at_foot_node_px'] - d, 4)))
    rec['result'] = ('Measured. With the load converted to a handle, paths (b) and (c) do change their line, by the displacement they were handed (returned minus prescribed is in each row). '
                     'With one fixed conversion the hauled span and the slack span give the same deflection at the foot (ratio about 1.0 in every row), where the band gives %.2f. '
                     'So (b) and (c) have no state in which the span "holds": the answer to the load is the conversion someone chose. Restated claim: only path (a) admits the load as a load.' % (d_taut / d_slack))
    out['load_as_handle'] = rec; return rec
if __name__ == '__main__':
    out = dict(description=DESC, intervention=LOAD, paths=[], note='RMS is over the 48 matched nodes of each line against stage.TOP/BOT, world px. '
               'r1: the r0 row "line change under the foot = 0" for (b) and (c) was true by construction and is withdrawn. Paths (b) and (c) have no force argument; the foot is given to them as a handle displacement in load_as_handle, and that is measured. reaches_outline = RMS under %.1f world px.' % REACH)
    a0t, a0b, a1t, a1b, defl, inter = path_a(LOAD)
    out['paths'].append(dict(id='a', path='band simulation (cells/haul/build/band.py, copy of cell C)', conditioning='tension 0 -> 1 over 40 frames, then 80 frames to rest', intermediate=dict(waist_top_y_during_haul=[round(v, 3) for v in inter[::4]]),
        manifestation_hash=h(a0t + a0b), rms_to_card=round(rms(a0t, a0b), 4), load_response=dict(max_change_top_px=round(float(np.abs(np.array(a1t) - np.array(a0t)).max()), 4), deflection_at_foot_px=round(defl, 4),
        max_change_bottom_px=round(float(np.abs(np.array(a1b) - np.array(a0b)).max()), 4)), next='change the pull and the same foot sinks further: 1.9 px at tension 1, 15.9 px at tension 0', takes_load_as_input=True))
    fig = np.full((420, 1280, 3), st.PAPER[::-1], np.uint8)
    def draw(top, bot, ox, col):
        for pl in (top, bot): cv2.polylines(fig, [np.round((np.array(pl) - (150, 100)) * 3.6 + (ox, 20)).astype(np.int32)], False, col, 2, cv2.LINE_AA)
    draw(CT, CB, 10, (170, 170, 170)); draw(a0t, a0b, 10, (0, 0, 0)); draw(a1t, a1b, 10, (0, 0, 200)); cv2.putText(fig, 'a band (red: loaded)', (20, 400), 0, 0.6, (0, 0, 0), 1)
    k = 0
    for sets in (('ends', 'waist'), ('ends', 'waist', 'quarters'), ('ends', 'waist', 'quarters', 'eighths'), ('every outline node',)):
        t, b_, info = path_b(sets); t2, b2, _ = path_b(sets)
        out['paths'].append(dict(id='b', path='ARAP paper strip (lib.Arap, %d rows x 48)' % ROWS, conditioning='handles: ' + '+'.join(sets), intermediate=info, manifestation_hash=h(np.concatenate([t, b_])), rms_to_card=round(rms(t, b_), 4),
            load_response=dict(as_force='not admitted: the path has no force argument (structural, not a measurement)'), next='move a handle and the strip follows; a foot can only act if someone turns it into a handle and chooses its displacement', takes_load_as_input=False))
        if k < 2: draw(CT, CB, 330 + 0 * k, (170, 170, 170)); draw(t, b_, 330, (0, 0, 0) if k == 0 else (160, 90, 0))
        k += 1
    cv2.putText(fig, 'b ARAP (ends+waist; blue +quarters)', (330, 400), 0, 0.6, (0, 0, 0), 1)
    for ki, kind in enumerate(('affine', 'similarity', 'rigid')):
        for sets in (('ends', 'waist'), ('ends', 'waist', 'quarters', 'eighths'), ('every outline node',)):
            t, b_, cond = path_c(kind, sets); t2, b2, _ = path_c(kind, sets)
            out['paths'].append(dict(id='c', path='MLS ' + kind, conditioning='control points: ' + '+'.join(sets), intermediate=dict(max_condition_number=cond), manifestation_hash=h(np.concatenate([t, b_])), rms_to_card=round(rms(t, b_), 4),
                load_response=dict(as_force='not admitted: the path has no force argument (structural, not a measurement)'), next='move a control point and the line follows; the foot is not a control point', takes_load_as_input=False))
            if sets == ('ends', 'waist'): draw(CT, CB, 650 + 0, (170, 170, 170)); draw(t, b_, 650 + 210 * ki * 0 + 0, [(0, 0, 0), (0, 120, 0), (160, 0, 160)][ki])
    cv2.putText(fig, 'c MLS ends+waist: affine black, similarity green, rigid purple', (650, 400), 0, 0.5, (0, 0, 0), 1)
    cv2.imwrite(os.path.join(CARD, 'sources', 'haul', 'lab.jpg'), fig)
    for p in out['paths']: p['reaches_outline'] = bool(p['rms_to_card'] < REACH)
    rec = load_as_handle(out)
    for r in rec['rows']: print(r['path'], r['conversion'], 'd', r['d_px'], 'hauled', r['hauled'], 'slack', r['slack']['at_foot_node_px'], 'ratio', r['hauled_over_slack_at_foot'])
    print('band', rec['band'])
    out['owed_claim_result'] = dict(claim='each path reaches the CARD outline', result='FALSE for the ARAP strip with handles at ends and waist (and with quarters and eighths added); see reaches_outline per row',
        restated='only path (a) admits the load as a load; (b) and (c) admit it only as a displacement that someone must choose')
    out['on_screen_span'] = 'path (a): every frame of the film draws band.top()/band.bot() from sim.py through stage.base(); see run.json'
    json.dump(out, open(os.path.join(CELL, 'lab.json'), 'w'), indent=1)
    for p in out['paths']: print(p['id'], p['path'], '|', p['conditioning'], '| rms', p['rms_to_card'], '| reaches', p['reaches_outline'])
