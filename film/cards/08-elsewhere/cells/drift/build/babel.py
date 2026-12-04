"""S119 Combinatorial Library Navigator, run on a finite address book of the opening (Borges's text space is NOT built).
Address book: a square grid of pitch 2 * R (R = the card dot's radius, 13.9 apparent card px), anchored so that the
card's dot centre is a grid point. BOUNDARY RULE: a grid point is an address if and only if every point of the disc
of radius R about it lies strictly inside the opening's ellipse (tested on 720 points of the disc's edge; no extra
margin). Addresses are numbered in reading order (top row first, left to right).
Mapping address -> position is checked to be a bijection. Three traversals are run on the same bounded sample
(the dot's 252 frames) and compared. Listing the addresses says nothing about where the seed is."""
import os, sys, json, math, random, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path as P
stage = P.stage; R = P.R_FULL; PITCH = 2 * R; OP = stage.OP; VISIT = 12.0
def disc_inside(c):
    th = np.linspace(0, 2 * np.pi, 720, endpoint=False); x = c[0] + R * np.cos(th); y = c[1] + R * np.sin(th)
    return bool((((x - OP['c'][0]) / OP['rx']) ** 2 + ((y - OP['c'][1]) / OP['ry']) ** 2).max() < 1.0)
cells = [(i, j) for j in range(-8, 9) for i in range(-8, 9) if disc_inside((P.TARGET[0] + i * PITCH, P.TARGET[1] + j * PITCH))]
cells.sort(key=lambda ij: (ij[1], ij[0]))
def decode(a): i, j = cells[a]; return (P.TARGET[0] + i * PITCH, P.TARGET[1] + j * PITCH)          # address -> position
_index = {ij: a for a, ij in enumerate(cells)}
def encode(p):                                                                                       # position -> address (or None)
    ij = (int(round((p[0] - P.TARGET[0]) / PITCH)), int(round((p[1] - P.TARGET[1]) / PITCH))); return _index.get(ij)
N = len(cells); POS = np.array([decode(a) for a in range(N)]); CARD_ADDR = encode(P.TARGET)
LOWER_Y = OP['c'][1] - OP['ry'] + 2 * (2 * OP['ry']) / 3            # top of the lower third of the opening
def bijection():
    r = dict(addresses=N)
    r['round_trip_ok'] = all(encode(decode(a)) == a for a in range(N))
    r['distinct_positions'] = len({(round(x, 6), round(y, 6)) for x, y in POS}) == N
    dm = np.hypot(POS[:, None, 0] - POS[None, :, 0], POS[:, None, 1] - POS[None, :, 1]) + np.eye(N) * 1e9
    r['min_distance_between_addresses'] = float(dm.min()); r['discs_do_not_overlap'] = bool(dm.min() >= PITCH - 1e-9)
    g = np.array([(x, y) for x in np.arange(90, 272, 0.5) for y in np.arange(55, 232, 0.5)])       # every half-pixel of the square
    hits = {}
    for p in g:
        a = encode(p)
        if a is not None and np.hypot(*(p - POS[a])) <= R: hits.setdefault(a, 0); hits[a] += 1
    r['every_address_reached_from_positions'] = len(hits) == N
    r['collisions'] = 0 if r['round_trip_ok'] and r['distinct_positions'] else 'FOUND'
    r['one_to_one'] = bool(r['round_trip_ok'] and r['distinct_positions'] and r['discs_do_not_overlap'] and r['every_address_reached_from_positions'])
    return r
def measure(tr):
    tr = np.asarray(tr); d = np.hypot(tr[:, None, 0] - POS[None, :, 0], tr[:, None, 1] - POS[None, :, 1]); near = d <= VISIT
    visited = [int(a) for a in range(N) if near[:, a].any()]; entries = (near[1:] & ~near[:-1]).sum(0) + near[0]
    tc = np.nonzero(near[:, CARD_ADDR])[0]; arr = np.nonzero(d[:, CARD_ADDR] <= 0.5)[0]
    return dict(frames=len(tr), addresses_visited=len(visited), visited=visited, revisits=int(np.clip(entries - 1, 0, None).sum()),
                path_length_px=round(float(np.hypot(*np.diff(tr, axis=0).T).sum()), 1),
                first_frame_within_12px_of_card_address=int(tc[0]) if len(tc) else None, first_frame_at_card_address_within_half_px=int(arr[0]) if len(arr) else None,
                closest_approach_px={int(a): round(float(d[:, a].min()), 2) for a in visited})
def walk(order, speed, n):
    """start where the dot starts, go to each address in `order` in a straight line at constant speed, for n frames."""
    p = np.array(P.START, float); out = [p.copy()]; q = list(order)
    while len(out) < n:
        if not q: out.append(p.copy()); continue
        t = POS[q[0]]; v = t - p; L = np.hypot(*v)
        if L <= speed: p = t.copy(); q.pop(0)
        else: p = p + v / L * speed
        out.append(p.copy())
    return np.array(out)
if __name__ == '__main__':
    n = P.NF - P.ONSET; harm = np.array([P.state(f)['apparent'] for f in range(P.ONSET, P.NF)])
    speed = float(np.hypot(*np.diff(harm, axis=0).T).mean())
    rnd = random.Random(8); order = list(range(N)); rnd.shuffle(order)
    runs = dict(raster=measure(walk(range(N), speed, n)), seeded_random=measure(walk(order, speed, n)), harmonic=measure(harm))
    h = runs['harmonic']; others = [a for a in h['visited'] if a != CARD_ADDR]; lower = [a for a in others if POS[a][1] > LOWER_Y]
    out = dict(scion='S119', evidence='measured (computed from the same state function that renders the film)',
               boundary_rule='address iff the whole disc of radius 13.9 about the grid point is strictly inside the ellipse; grid pitch 27.8 anchored on the card dot',
               addresses=[dict(address=a, cell=list(cells[a]), position=[round(v, 2) for v in decode(a)], lower_third=bool(POS[a][1] > LOWER_Y)) for a in range(N)],
               card_address=CARD_ADDR, bijection=bijection(), bounded_sample=dict(frames=n, speed_px_per_frame_for_raster_and_random=round(speed, 4), random_seed=8, random_order=order, visit_radius_px=VISIT),
               traversals=runs, harmonic_other_addresses_within_12px=others, of_which_lower_third=lower,
               proof_pass=bool(len(others) >= 2 and len(lower) >= 1),
               note='The book lists every place a dot of the card\'s size could be. It is complete and it is silent: no traversal of it, and no entry in it, says where the seed is or whether the dot is the seed.')
    json.dump(out, open(os.path.join(P.CELL, 's119_babel.json'), 'w'), indent=1)
    print('N', N, 'card addr', CARD_ADDR, out['bijection']); 
    for k, v in runs.items(): print(k, {a: b for a, b in v.items() if a not in ('closest_approach_px',)})
    print('others', others, 'lower', lower, h['closest_approach_px'])
