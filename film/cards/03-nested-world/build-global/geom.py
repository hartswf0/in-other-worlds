#!/usr/bin/env python3
"""Card 03: reserved-zone geometry per cell frame, read from the cells' event logs (not from pixels).
zones(cell, idx) -> None or (shot label, hollow (c, r), ochre (c, r), middle (c, r), crescent_exists). Screen px. Used by film.py and audit.py."""
import os, json
CARD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); C = lambda *p: os.path.join(CARD, *p)   # branch-global: inputs from the card root
GEO = json.load(open(C('ref', 'geometry.json'))); RB, RH, RO, RM = GEO['stage_px']['radii']
def view(k, c): return (k, 480 - k * c[0], 480 - k * c[1])
def ap(V, p): return (V[0] * p[0] + V[1], V[0] * p[1] + V[2])
_pt = json.load(open(C('cells', 'put', 'logs', 'ticks.json')))['ticks']; _pw = {o['id']: o for o in json.load(open(C('cells', 'put', 'world.json')))['objects']}
_src = open(C('cells', 'put', 'build', 'stage.py')).read(); PK = float(_src.split('CLOSE_K=')[1].split(';')[0]); PC = eval(_src.split('CLOSE_C=')[1].split('#')[0].strip())
FM = json.load(open(C('cells', 'refuse', 'edit', 'framemap.json'))); _fm = {r['frame']: r for r in FM}; _ST = json.load(open(C('cells', 'refuse', 'edit', 'edl.json')))['stations']
RUNS = {r: json.load(open(C('cells', 'refuse', 'world', 'run%s.trace.json' % r))) for r in ('A', 'B')}
TSC = json.load(open(C('build', 'turn_scene_r1.json'))); _tt = json.load(open(C('cells', 'turn', 'world', 'run_hard.trace.json')))['ticks']; TEDIT = 'film_r1'
def turn_station(t): return [e['station'] for e in TSC['edits'][TEDIT] if e['ticks'][0] <= t < e['ticks'][1]][0]
def end_geom():
    o = {x['id']: x for x in json.load(open(C('cells', 'put', 'world.json')))['objects']}
    return {k: dict(pos=o[k]['pos'], r=o[k]['r']) for k in ('black', 'hollow', 'ochre', 'middle')}
def zones(cell, idx):
    if cell == 'put' and idx >= 60:
        r = _pt[idx - 60]; V = view(PK, PC) if r['station'] == 'CLOSE' else (1.0, 0.0, 0.0); k = V[0]
        return ('P.' + r['station'], (ap(V, _pw['hollow']['pos']), RH * k), (ap(V, r['ochre']), RO * k), (ap(V, r['middle']), RM * k), True)
    if cell == 'refuse' and _fm[idx]['run'] in RUNS:
        rec = _fm[idx]; ob = RUNS[rec['run']]['ticks'][rec['tick']]['objects']; V = view(_ST[rec['station']]['k'], _ST[rec['station']]['c']); k = V[0]
        return ('R.' + rec['shot'], (ap(V, ob['black.hollow']), RH * k), (ap(V, ob['ochre']), RO * k), (ap(V, ob['ochre.hollow']), RM * k), ob['ochre'][2] in ('falling', 'rocking', 'resting'))
    if cell == 'turn_paper':
        st = turn_station(idx); cam = TSC['camera'][st]['timeSamples'][idx]; V = (cam[2], 480 - cam[2] * cam[0], 480 - cam[2] * cam[1]); k = V[0]; r = _tt[idx]
        return ('T.' + st, (ap(V, r['hollow']), RH * k), (ap(V, r['ochre']), RO * k), (ap(V, r['middle']), RM * k), True)
    if cell == 'end':
        g = end_geom(); return ('END', (g['hollow']['pos'], g['hollow']['r']), (g['ochre']['pos'], g['ochre']['r']), (g['middle']['pos'], g['middle']['r']), True)
    return None
