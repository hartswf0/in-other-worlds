"""S061 Potential House Score. Four lists recovered by LOOKING at frames of the foraged clips (each entry carries
the frame it was seen in), a seeded shuffle of the full product, a stated filter, and one built score.
Nothing here says an unbuilt score exists as a room: they are rows in score_trace.json and nothing else."""
import json, random, itertools, hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE)
C = '46874a7c (Let Yourself Go, 1940)'
LISTS = dict(
 use=[dict(id='U1', text='READING', seen=C + ' f262: books on wall shelves'), dict(id='U2', text='SITTING', seen=C + ' f200: sofa'),
      dict(id='U3', text='TELEPHONING', seen=C + ' f176: telephone on a side table'), dict(id='U4', text='RESTING', seen=C + ' f300: cushions being laid on the sofa')],
 module=[dict(id='M1', text='A BOOKSHELF', seen=C + ' f262', tall=True, evidences='U1', cut=True),
         dict(id='M2', text='A SOFA', seen=C + ' f200', tall=False, evidences='U2', cut=False),
         dict(id='M3', text='A TELEPHONE TABLE', seen=C + ' f176', tall=False, evidences='U3', cut=False),
         dict(id='M4', text='A CUSHION', seen=C + ' f262', tall=False, evidences='U4', cut=False)],   # r1: the wicker chair (M5) is removed: it was listed from plan.md, not from a frame this cell looked at
 inhabitant=[dict(id='I1', text='A BOY IN A STRIPED JERSEY', seen=C + ' f164-253', pushes=True),
             dict(id='I2', text='A WOMAN ARRANGING CUSHIONS', seen=C + ' f254-326', pushes=False)],
 slot=[dict(id='L%d' % i, text='IN SLOT L%d AGAINST THE WALL' % i, in_shutter_path=i <= 3) for i in (1, 2, 3, 4)])
SEED = 8   # the card number
def admissible(u, m, i, s):
    why = []
    if not m['tall']: why.append('module is lower than the rail: it would not block the cover')
    if m['evidences'] != u['id']: why.append('use is not evidenced by this module')
    if not i['pushes']: why.append('no footage of this inhabitant pushing')
    if s['id'] != 'L1': why.append('slot is not next to the cover: nothing would be blocked at the first push')
    if not m['cut']: why.append('no cut-out of this module was made')
    return why
def run():
    allscores = list(itertools.product(LISTS['use'], LISTS['module'], LISTS['inhabitant'], LISTS['slot']))
    order = list(range(len(allscores))); random.Random(SEED).shuffle(order)
    trace = []; built = None
    for rank, k in enumerate(order):
        u, m, i, s = allscores[k]; why = admissible(u, m, i, s)
        row = dict(rank=rank, index=k, ids=[u['id'], m['id'], i['id'], s['id']], status='enumerated, never built', rejected_because=why)
        if not why and built is None: row['status'] = 'BUILT'; built = row
        elif not why: row['status'] = 'enumerated, admissible, never built'
        trace.append(row)
    u, m, i, s = allscores[built['index']]
    quatrain = ['A ROOM FOR ' + u['text'], 'WITH ' + m['text'], s['text'], 'INHABITED BY ' + i['text']]
    out = dict(lists=LISTS, seed=SEED, sampling='random.Random(8).shuffle over range(len(product)) indexing itertools.product(use, module, inhabitant, slot); walk the shuffled order; build the first score that passes the filter',
               enumerated=len(allscores), admissible=sum(1 for r in trace if not r['rejected_because']), built=1, built_score=built, quatrain=quatrain,
               filter='tall module AND use evidenced by module AND inhabitant with pushing footage AND slot L1 AND cut-out made',
               finding='measured: the filter admits %d of %d; chance chose only the rank at which it was met (rank %d). The lists and the filter, not the seed, decided the room.' % (sum(1 for r in trace if not r['rejected_because']), len(allscores), built['rank']),
               trace=trace)
    out['sha256_lists'] = hashlib.sha256(json.dumps(LISTS, sort_keys=True).encode()).hexdigest()
    json.dump(out, open(os.path.join(CELL, 'score_trace.json'), 'w'), indent=1)
    return out
if __name__ == '__main__':
    o = run(); print(o['enumerated'], o['admissible'], o['built_score'], o['quatrain'])
