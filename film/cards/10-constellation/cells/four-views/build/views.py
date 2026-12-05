#!/usr/bin/env python3
"""views.py (cell four-views, card 10). State, not pictures.
Reads the band simulation that cell held-ring owns (cells/held-ring/build/stage.py, imported, never edited) and writes:
  graph.json       S012: the four worlds as an installation graph; arrangements are GENERATED from it, ablations run from it
  views.json       S248: the selected four-view sequence and one alternate selection, every screen frame mapped to a logged frame
  variant.json     S233: the six circular orders simulated; the selected and the variant compared by measured quantities
Everything on screen in this cell is drawn from these logs. Run: python3 views.py"""
import os, sys, json, math, hashlib, importlib.util, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.abspath(os.path.join(CELL, '..', '..'))
STAGE = os.path.join(CARD, 'cells', 'held-ring', 'build', 'stage.py')


def load_stage():
    # repair r1: always cell C's LIVE stage.py (the frozen snapshot of r0 is deleted). Its sha256 is written into every log.
    # build.sh copies the live file once at the start of each build (FOURVIEWS_PIN) so that all steps of ONE build read the same revision
    # even if cell C saves a new one meanwhile; the copy is made afresh every build and is not kept in the cell
    path = os.environ.get('FOURVIEWS_PIN') or STAGE
    spec = importlib.util.spec_from_file_location('stage_c', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    # adapter only (names, nothing computed): cell C's r1 stage calls the node count N, the out-of-round measure 'shape' and the
    # heave schedule 'heave'/'ease'; this cell's code reads NSEG, 'round' and SCHED['out'].
    if not hasattr(m, 'NSEG'): m.NSEG = m.N
    if 'out' not in m.SCHED: m.SCHED = dict(m.SCHED, out=tuple(m.SCHED['heave']) + tuple(m.SCHED['ease']))
    if not getattr(m, '_wrapped', False):
        raw = m.run
        def run(*a, **k):
            L = raw(*a, **k)
            if 'round' not in L: L['round'] = L['shape']
            return L
        m.run = run; m._wrapped = True
    return m, path, hashlib.sha256(open(path, 'rb').read()).hexdigest()


OPS = ('HAUL', 'MARK', 'PRESS', 'HALT')
WORLD_OF = {'HAUL': 'fire', 'MARK': 'mark', 'PRESS': 'child', 'HALT': 'halt'}

# ---------------------------------------------------------------- S012: installation graph
def build_graph(S):
    works = [
        dict(work_id='W-fire', operator='HAUL', clip='a1ae303e', film='Fire and Police Service (1947)', disc='W1', disc_r=23.5,
             needs_from_band='a point of the band in the hand, and something on the far side that does not give (it hauls against the others)',
             supplies_to_band='displacement: carries its point outward (the heave); a heavy compliant hold'),
        dict(work_id='W-mark', operator='MARK', clip='6022db06', film='Surviving Forced Landings (2008)', disc='W2', disc_r=9.5,
             needs_from_band='both ends of the line within reach of one hand',
             supplies_to_band='the join: carries the end to the start and holds them together; pays out line while taut'),
        dict(work_id='W-child', operator='PRESS', clip='cd47717f', film='Ivan Besse collection, Britton, South Dakota (1938)', disc='W3', disc_r=6.6,
             needs_from_band='a point to lay a palm on',
             supplies_to_band='a light hold on one point, which it can take away'),
        dict(work_id='W-halt', operator='HALT', clip='814e3e9c', film='Duck and Cover (1951)', disc='W4', disc_r=13.8,
             needs_from_band='a point to stop',
             supplies_to_band='an absolute pin: takes the reaction and does not yield'),
    ]
    g = dict(
        kind='installation graph (S012), run on this film only; no claim about the 1968 exhibition',
        slots=[dict(slot=s, angle_deg=170 + S.DPHI * S.SLOTS[s], node=S.SLOTS[s]) for s in ('W1', 'W2', 'W3', 'W4')],
        works=works,
        relation=dict(id='band', what='one closed chain of %d segments; the only edge type in the graph' % S.NSEG,
                      edges='each work is joined to its two neighbours along the band and to nothing else'),
        absent=[dict(id='centre', status='absent', evidence='no work, slot, node or edge in this graph has the ring centre as an endpoint; '
                     'the renderer measures the enclosed region per frame (checks.json)')],
        constraint='MARK stays in slot W2 because the band begins and ends there (stage.py joins node 0 to node %d); with one work fixed, '
                   'the 3! = 6 placements of the other three are exactly the 6 circular orders of four works' % S.NSEG,
        selected={'W1': 'HAUL', 'W2': 'MARK', 'W3': 'PRESS', 'W4': 'HALT'},
    )
    return g


def arrangements(g):
    """generate every arrangement the graph allows: slot -> operator"""
    free_slots = ['W1', 'W3', 'W4']; free_ops = ['HAUL', 'PRESS', 'HALT']; out = []
    for p in itertools.permutations(free_ops):
        o = {'W2': 'MARK'}; o.update(dict(zip(free_slots, p))); out.append({s: o[s] for s in ('W1', 'W2', 'W3', 'W4')})
    return out


def order_name(o): return '-'.join(WORLD_OF[o[s]] for s in ('W1', 'W2', 'W3', 'W4'))


def metrics(S, L):
    """measured quantities of one run, all read from the log"""
    sc = S.SCHED; o0, o1 = sc['out'][0], sc['out'][1]; rel, reg = sc['release'], sc['regrip']
    x = L['x']; nd = L['node']
    F = {op: np.array([np.linalg.norm(L['react'][f][op]) for f in range(len(L['round']))]) for op in OPS}
    D = {op: np.array([np.linalg.norm(x[f, nd[op]] - S.node_home(nd[op])) for f in range(len(L['round']))]) for op in OPS if op in nd}
    thr = 0.5 * F['PRESS'][o0:rel].max() if F['PRESS'][o0:rel].max() > 0 else 0
    m = dict(
        press_force_peak_during_heave=float(F['PRESS'][o0:rel].max()),
        halt_force_peak_during_heave=float(F['HALT'][o0:rel].max()),
        mark_force_peak_during_heave=float(F['MARK'][o0:rel].max()),
        haul_force_before_release=float(F['HAUL'][rel - 1]),
        haul_force_12_after_release=float(F['HAUL'][min(rel + 12, len(F['HAUL']) - 1)]),
        haul_force_drop_at_release=float(F['HAUL'][rel - 1] - F['HAUL'][min(rel + 12, len(F['HAUL']) - 1)]),
        press_node_travel_after_release=float(D['PRESS'][rel:reg].max()) if 'PRESS' in D else None,
        haul_node_shift_after_release=float(np.linalg.norm(x[min(reg - 1, len(x) - 1), nd['HAUL']] - x[rel - 1, nd['HAUL']])) if 'HAUL' in nd else None,
        arrival_threshold=float(0.05 * F['HAUL'][o0:rel].max()),
        first_frame_press_over_threshold=int(np.argmax(F['PRESS'][o0:rel] > 0.05 * F['HAUL'][o0:rel].max()) + o0) if (F['PRESS'][o0:rel] > 0.05 * F['HAUL'][o0:rel].max()).any() else None,
        first_frame_halt_over_threshold=int(np.argmax(F['HALT'][o0:rel] > 0.05 * F['HAUL'][o0:rel].max()) + o0) if (F['HALT'][o0:rel] > 0.05 * F['HAUL'][o0:rel].max()).any() else None,
        halt_force_before_release=float(F['HALT'][rel - 1]), halt_force_24_after_release=float(F['HALT'][rel + 24]),
        mark_node_travel_heave=float(D['MARK'][rel - 1]), mark_node_travel_after_release=float(D['MARK'][rel:reg].max()),
        roundness_before_release=float(L['round'][rel - 1]), roundness_released_mean=float(np.mean(L['round'][rel + 24:reg])),
        round_before_heave=float(L['round'][o0 - 2]), round_peak=float(max(L['round'][o0:])), outcome=S.outcome(L), joined=bool(L['joined'][-1]))
    return m


def ablations(S, g):
    out = []
    full = S.run(order=g['selected'])
    base = float(np.mean(full['round'][S.SCHED['out'][0] - 12:S.SCHED['out'][0]]))
    for w in g['works']:
        pres = tuple(o for o in OPS if o != w['operator'])
        try:
            L = S.run(order=g['selected'], present=pres)
            r = float(np.mean(L['round'][S.SCHED['out'][0] - 12:S.SCHED['out'][0]]))
            out.append(dict(absent=w['work_id'], operator=w['operator'], joined=bool(L['joined'][-1]), outcome=S.outcome(L),
                            roundness_before_heave=r, roundness_with_all_four=base, round_peak_from_heave_on=float(max(L['round'][S.SCHED['out'][0]:])),
                            what_fails=fail_text(w['operator'], L, S)))
        except Exception as e:
            out.append(dict(absent=w['work_id'], operator=w['operator'], error=repr(e), what_fails='the simulation cannot be run without this work'))
    return out


def fail_text(op, L, S):
    j = bool(L['joined'][-1]); o0 = S.SCHED['out'][0]; pk = max(L['round'][o0:]) if j else max(L['round'])   # deviation from the heave on (before the join the figure is the open gap)
    if op == 'MARK': return 'no one brings the end to the start: the line is %s (joined=%s)' % ('never a ring' if not j else 'still joined', j)
    if op == 'HAUL': return 'nothing is hauled: no heave travels, peak deviation %.1f%% of r' % (100 * pk)
    if op == 'HALT': return 'nothing stops the heave: peak deviation %.1f%% of r, outcome %s' % (100 * pk, S.outcome(L))
    return 'nobody can let go: the ring is never released; peak deviation %.1f%% of r, outcome %s' % (100 * pk, S.outcome(L))


# ---------------------------------------------------------------- S248: views of one interval
def interval(S):
    """one logged interval: from 2 frames before the heave begins to 30 frames after the release"""
    sc = S.SCHED
    return sc['out'][0] - 2, sc['release'] + 30


def selection(S, L):
    """the logged frames every selected view shows: every 6th frame from the start of the heave up to the release (the band is still
    creeping under the pull all that time in cell C's r1 stage, so nothing is left out), then every frame from 4 before the release"""
    f0, f1 = interval(S); rel = S.SCHED['release']
    before = list(range(f0, rel - 4, 6)); after = list(range(rel - 4, f1))
    return before + after, dict(before_release=[before[0], before[-1], 6], from_release=[after[0], after[-1], 1])


def event_relation(S, L, op, f0, f1):
    """what the log contains at this viewpoint over [f0,f1): written from numbers, not from the brief"""
    nd = L['node'][op]; x = L['x']
    F = np.array([np.linalg.norm(L['react'][f][op]) for f in range(f0, f1)])
    D = np.array([np.linalg.norm(x[f, nd] - S.node_home(nd)) for f in range(f0, f1)])
    g = [L['grip'][f][op] for f in range(f0, f1)]
    return dict(node=int(nd), reaction_min=float(F.min()), reaction_max=float(F.max()), node_travel_max_cardpx=float(D.max()),
                grip_changes=[int(f0 + i) for i in range(1, len(g)) if g[i] != g[i - 1]], grips_whole_span=bool(all(g)))


def build_views(S, L, LV, variant_order):
    f0, f1 = interval(S); rel = S.SCHED['release']; span, how = selection(S, L)
    sel = [
        dict(shot='V1', viewpoint='HALT', run='selected', sim_frames=span, receives_from='HAUL, then PRESS', role='acts: holds its point; the bulge stops at it'),
        dict(shot='V2', viewpoint='MARK', run='selected', sim_frames=span, receives_from='HAUL, then PRESS', role='receives: carried with the join it holds'),
        dict(shot='V3', viewpoint='PRESS', run='selected', sim_frames=span, receives_from='HAUL', role='receives the heave, then acts: takes its palm away at the logged release'),
        dict(shot='V4a', viewpoint='HAUL', run='selected', sim_frames=[f0] * 36, receives_from=None, role='archive frame as found; the cut-out leaves it (simulation clock held at the first frame of the interval)'),
        dict(shot='V4', viewpoint='HAUL', run='selected', sim_frames=span, receives_from='PRESS', role='acts: the heave; then receives what the release returns to it'),
        dict(shot='X1', viewpoint='PRESS', run='variant', sim_frames=list(range(rel - 4, rel + 18)), receives_from='HAUL', role='variant order: the same release'),
        dict(shot='X2', viewpoint='HAUL', run='variant', sim_frames=list(range(rel - 6, rel + 42)), receives_from='PRESS', role='variant order: what the same release returns to the hauler'),
    ]
    # alternate selection from the SAME interval, by a different rule: the whole interval at a uniform stride, hold included
    uni = list(range(f0, f1, 3))
    alt = [dict(shot='A-' + op, viewpoint=op, run='selected', sim_frames=uni, rule='every 3rd logged frame of the whole interval, the unchanging hold included') for op in ('HALT', 'MARK', 'PRESS', 'HAUL')]
    for v in sel + alt:
        Lr = LV if v['run'] == 'variant' else L
        fr = v['sim_frames']; v['sim_clock_s'] = [round(fr[0] / 24.0, 3), round(fr[-1] / 24.0, 3)]
        v['event_relation'] = event_relation(S, Lr, v['viewpoint'], min(fr), max(fr) + 1)
        v['world'] = WORLD_OF[v['viewpoint']]
    hold = [f for f in uni if S.SCHED['out'][1] < f < rel]; relf = [f for f in uni if rel <= f < rel + 24]
    return dict(interval=dict(first_logged_frame=f0, last_logged_frame=f1 - 1, clock='simulation frames of cells/held-ring/build/stage.py run(), 24 per second',
                              contains=dict(heave_ramp=list(S.SCHED['out'][:2]), release=rel), selected_rule=how),
                selected=sel, alternate=alt, variant_order=variant_order,
                comparison=dict(selected_screen_frames_per_view=len(span), alternate_screen_frames_per_view=len(uni),
                                selected_frames_showing_the_24_logged_frames_after_release=len([f for f in span if rel <= f < rel + 24]),
                                alternate_frames_showing_the_24_logged_frames_after_release=len(relf), alternate_frames_spent_on_unchanging_hold=len(hold),
                                why_alternate_rejected='it spends %d of %d frames per view on the hold, where the band only creeps, and gives the 24 logged frames after the release %d screen frames, under the bar\'s 12' % (len(hold), len(uni), len(relf))))


def main(write=True):
    S, path, sha = load_stage()
    # build cache: the ten simulation runs (six orders, four ablations) are kept under the stage file's sha256, so render, sound and
    # checks read the same logs; a changed stage.py has a new sha and is simulated afresh
    import pickle
    cpath = os.path.join(CARD, 'sources', 'four-views', 'simcache-%s.pkl' % sha[:16])
    if os.path.exists(cpath):
        cache = pickle.load(open(cpath, 'rb')); raw = S.run
        S.run = lambda order=None, present=OPS, **k: cache[(order_name(order), tuple(present))] if not k and (order_name(order), tuple(present)) in cache else raw(order=order, present=present, **k)
    else:
        cache = {}; raw = S.run
        def rec(order=None, present=OPS, **k):
            L = raw(order=order, present=present, **k)
            if not k: cache[(order_name(order), tuple(present))] = L
            return L
        S.run = rec
    g = build_graph(S); arr = arrangements(g)
    runs = {}
    for o in arr:
        L = S.run(order=o); runs[order_name(o)] = (o, L, metrics(S, L))
    sel_name = order_name(g['selected']); L = runs[sel_name][1]; m0 = runs[sel_name][2]
    # the variant: among the other five orders, the one in which the same release moves the hauler most differently from the selected order (rule, not taste)
    cand = [(n, abs(r[2]['haul_node_shift_after_release'] - m0['haul_node_shift_after_release'])) for n, r in runs.items() if n != sel_name]
    var_name = max(cand, key=lambda t: t[1])[0]; vo, LV, mv = runs[var_name]
    g['generated'] = dict(arrangements=[dict(name=order_name(o), order=o) for o in arr], selected=sel_name, variant=var_name,
                          variant_rule='of the five other circular orders, the one whose logged shift of the hauler\'s node (frame before the palm comes off to frame before it returns) differs most from the selected order\'s')
    g['ablations'] = ablations(S, g)
    g['stage'] = dict(path=os.path.relpath(STAGE, CARD), sha256=sha, read_at_build_start=True)
    views = build_views(S, L, LV, vo)
    comp = dict(kind='comparison of two arrangements of the same four works (S233). No lineage is claimed: neither order is derived from, earlier than, or a version of the other.',
                stage_sha256=sha, six_orders={n: r[2] for n, r in runs.items()}, selected=dict(name=sel_name, **m0), variant=dict(name=var_name, order=vo, **mv),
                differences=dict(
                    haul_node_shift_after_release_selected=m0['haul_node_shift_after_release'], haul_node_shift_after_release_variant=mv['haul_node_shift_after_release'],
                    roundness_released_mean_selected=m0['roundness_released_mean'], roundness_released_mean_variant=mv['roundness_released_mean'],
                    press_node_travel_after_release_selected=m0['press_node_travel_after_release'], press_node_travel_after_release_variant=mv['press_node_travel_after_release'],
                    press_force_peak_selected=m0['press_force_peak_during_heave'], press_force_peak_variant=mv['press_force_peak_during_heave'],
                    halt_force_peak_selected=m0['halt_force_peak_during_heave'], halt_force_peak_variant=mv['halt_force_peak_during_heave'],
                    heave_reaches_child_before_halt_selected=[m0['first_frame_press_over_threshold'], m0['first_frame_halt_over_threshold']],
                    heave_reaches_child_before_halt_variant=[mv['first_frame_press_over_threshold'], mv['first_frame_halt_over_threshold']],
                    brief_claim_checked='the brief expected "the heave reaches the child before the policeman can halt it" to mark the variant. The frames at which the reaction at the child and at the policeman first pass 5 percent of the hauler\'s peak are listed above for both orders [child, policeman]; read them, the claim is not asserted. What distinguishes the orders most: in the selected order the release moves the hauler\'s node %.1f card px and the ring is %.1f percent out of round after it; in the variant the same release moves it %.1f card px and the ring is %.1f percent out.' % (m0['haul_node_shift_after_release'], 100 * m0['roundness_released_mean'], mv['haul_node_shift_after_release'], 100 * mv['roundness_released_mean'])))
    if not os.path.exists(cpath): pickle.dump(cache, open(cpath, 'wb'))
    if write:
        json.dump(g, open(os.path.join(CELL, 'graph.json'), 'w'), indent=1)
        json.dump(views, open(os.path.join(CELL, 'views.json'), 'w'), indent=1)
        json.dump(comp, open(os.path.join(CELL, 'variant.json'), 'w'), indent=1)
    return S, g, views, comp, L, LV, vo


if __name__ == '__main__':
    S, g, views, comp, L, LV, vo = main()
    print('stage', g['stage']); print('selected', g['generated']['selected'], 'variant', g['generated']['variant'])
    for n, m in comp['six_orders'].items(): print(n, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in m.items()})
    print(json.dumps(comp['differences'], indent=1))
    for a in g['ablations']: print(a['absent'], a.get('what_fails'))
    for v in views['selected'] + views['alternate']: print(v['shot'], v['viewpoint'], v['sim_frames'][0], v['sim_frames'][-1], len(v['sim_frames']), v['event_relation'])
