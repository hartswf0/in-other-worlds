"""S120 Reconfigurable Image Atlas: the same 30 prints arranged twice under two different relational criteria.
Both panels are kept as versions with image ids, crops and adjacencies; one is chosen for the film, the other is kept and named."""
import json, os
from common import *
P = json.load(open(os.path.join(CELL, 'state/prints.json'))); by = {p['pid']: p for p in P}
def panel(vid, criterion, order, relfn, notes):
    adj = [dict(a=order[i], b=order[i + 1], relation=relfn(by[order[i]], by[order[i + 1]])) for i in range(len(order) - 1)]
    return dict(version=vid, criterion=criterion, sequence=order, images=[dict(pid=p, id=by[p]['id'], name=by[p]['name'], title=by[p]['title'], year=by[p]['year'],
        crop_circle_px=by[p]['crop_circle_px'], mean_grey=by[p]['mean_grey'], std_grey=by[p]['std_grey']) for p in order], adjacencies=adj, notes=notes)
dated = sorted([p for p in P if p['year']], key=lambda p: (p['year'], p['pid'])); und = [p for p in P if not p['year']]
v1 = panel('v1-by-source-date', 'year of the source film as given by the cache index, ascending; undated films set apart at the end, not guessed',
    [p['pid'] for p in dated + und], lambda a, b: dict(kind='date', years=[a['year'], b['year']], gap=(b['year'] - a['year']) if a['year'] and b['year'] else None),
    f'{len(und)} of {len(P)} prints have no year in the index, so the criterion orders only {len(dated)}')
left = sorted(P, key=lambda p: p['mean_grey']); cur = left.pop(0); chain = [cur]
dist = lambda a, b: float(np.hypot(a['mean_grey'] - b['mean_grey'], a['std_grey'] - b['std_grey']))
while left:
    nxt = min(left, key=lambda p: dist(cur, p)); left.remove(nxt); chain.append(nxt); cur = nxt
v2 = panel('v2-by-tonal-rhyme', 'nearest neighbour in (mean grey, grey spread) of the cut disc, greedy chain from the darkest print',
    [p['pid'] for p in chain], lambda a, b: dict(kind='tone', distance=round(dist(a, b), 1)), 'every print takes part; neighbours differ in subject and agree in tone')
DROP = {'P03': 'white glare: not nameable', 'P19': 'landscape in a round opening: not a round thing', 'P22': 'pale field with a crack: not nameable', 'P26': 'white disc of light: not nameable'}
v3seq = [p for p in v2['sequence'] if p not in DROP]
v3 = panel('v3-tonal-rhyme-26', 'v2 with four prints taken out because a stranger could not name them (maker judgement, and the r0 critic); order otherwise as v2', v3seq, lambda a, b: dict(kind='tone', distance=round(dist(a, b), 1)), 'dropped: ' + json.dumps(DROP))
atlas = dict(schema='atlas/1', panels=[v1, v2, v3], chosen='v3-tonal-rhyme-26', abandoned='v1-by-source-date', superseded='v2-by-tonal-rhyme (kept)',
    why='In v2 tone changes least from print to print, so across a cut the picture changes and the ring does not; and the date order can only place %d of %d. v1 is kept on disk and as a contact panel, not deleted.' % (len(dated), len(P)),
    evidence='structurally verified (orders and adjacencies); the choice is a judgement')
os.makedirs(os.path.join(CELL, 'panels'), exist_ok=True)
json.dump(atlas, open(os.path.join(CELL, 'state/atlas.json'), 'w'), indent=1)
for v in (v1, v2, v3):
    json.dump(v, open(os.path.join(CELL, 'panels', v['version'] + '.json'), 'w'), indent=1)
    t = [cv2.resize(cv2.imread(os.path.join(CELL, by[p]['layer'])), (120, 120)) for p in v['sequence']]
    while len(t) % 10: t.append(np.full_like(t[0], 240))
    cv2.imwrite(os.path.join(CELL, 'panels', v['version'] + '.jpg'), np.vstack([np.hstack(t[i:i + 10]) for i in range(0, len(t), 10)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(v2['sequence'])
