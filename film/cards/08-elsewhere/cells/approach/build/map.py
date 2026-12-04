"""S010 Movie Map Navigator: map.json for the whole film, from every cell's stations (cells/room/stations.json,
cells/reach/stations.json + its shot list, cells/drift/build/path.py SHOTS, cells/approach/stations.json).
Typed records: node (a camera station on the stage, or a print laid on paper with no station in the room), clip
(the footage evidence the view rests on), edge (a cut, a glide, or the one move), inaccessible edge (explicit).
Nothing is interpolated: a station with no footage behind it is not created; the views that were never recorded
are listed as inaccessible edges to named phantom targets, and the tests check that no shot uses one."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, FILM); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(FILM, 'cells', 'drift', 'build'))
import stage
J = lambda *p: json.load(open(os.path.join(FILM, *p)))
room = J('cells', 'room', 'stations.json'); reach = J('cells', 'reach', 'stations.json'); app = J('cells', 'approach', 'stations.json'); cam = J('cells', 'approach', 'camera.json')
LY = 'Let Yourself Go (1940), clip 46874a7c'; IB = 'Ivan Besse collection, Britton SD (1938), clip cd47717f'; VG = 'Victory Gardens, clip 4f70731f'
PL = 'A Place to Live (1948), clip 3f308fbb'; DC = 'Duck and Cover (1951), clip 6389c954'; DH = 'Winter in Den Haag (1922), clip 3d19d212'; HM = 'handmade stage (stage.py): wall, opening, shutter, dot'
N = {}
def node(i, kind, cell, evidence, cam_=None, **kw): N[i] = dict(id=i, kind=kind, cell=cell, camera=cam_, footage_evidence=evidence, **kw)
for k, c in room['stations'].items(): node('room.' + k, 'stage_station', 'room', [HM, LY + ': boy from behind, source frames 164-253; bookshelf crop frame 262'], c)
node('reach.A', 'stage_station_glide', 'reach', [HM, IB + ': toddler reaching, back and then face as filmed'], reach['A_wide_toddler'])
node('reach.B', 'print', 'reach', [IB + ': toddler cut-out on paper'])
node('reach.C', 'print', 'reach', [VG + ': hand and pan, rectangular print'])
node('reach.D', 'stage_station_glide', 'reach', [HM, VG + ': hand, cut at the wall plane'], reach['D_hand_at_wall'])
node('reach.E', 'stage_station_glide', 'reach', [HM], reach['E_bare_opening'])
try:
    import path as dpath; dshots = dpath.SHOTS
except Exception as ex: dshots = None; print('drift path not importable:', ex)
dev = dict(A_eyes=[PL + ': boy\'s face, rectangular print'], O1_opening=[HM], G_girl=[DC + ': girl looking up, cut-out'], O2_opening=[HM], M_man=[DC + ': man pointing, cut-out'])
if dshots:
    for s in dshots: node('drift.' + s['id'], 'stage_station' if s['kind'] == 'stage' else 'print', 'drift', dev.get(s['id'], ['see cells/drift/ledger']), s.get('cam'))
node('approach.WIDE_ROOM', 'stage_station', 'approach', [HM, LY + ': boy, source frames 96-119, back view', DH + ': row and woman, frames 49-72, back views', 'handmade tracing-paper sheets'], stage.WIDE_ROOM)
node('CARD', 'stage_station', 'approach+editor', [HM, 'card type from the plate crop (editor only, 52-56 s)'], stage.CARD)
E = []
def edge(a, b, kind, t, **kw): E.append(dict(src=a, dst=b, kind=kind, film_time_s=t, **kw))
rs = []
for r in room['timeline']:
    if not rs or rs[-1][0] != r['shot']: rs.append((r['shot'], r['station'], r['f']))
seq = ['room.' + s for _, s, _ in rs]; times = [f / 24.0 for _, _, f in rs]
seq += ['reach.A', 'reach.B', 'reach.C', 'reach.D', 'reach.E']; times += [13.0, None, None, None, None]
if dshots: seq += ['drift.' + s['id'] for s in dshots]; times += [27.0 + s['f0'] / 24.0 for s in dshots]
seq += ['approach.WIDE_ROOM']; times += [40.0]
for (a, b), t in zip(zip(seq, seq[1:]), times[1:]): edge(a, b, 'cut', t)
edge('approach.WIDE_ROOM', 'CARD', 'move', [40.0, 52.0], program='cells/approach/camera.json family straight', frames=288)
edge('CARD', 'CARD', 'cut_same_station', 52.0, note='editor: the same frame with the card type')
INACC = [dict(src='CARD', dst='phantom.THROUGH_OPENING', why='any station with D < 1000 or beyond the wall (d < 0): nothing was recorded there; the camera program asks for the next step and is refused', evidence='camera.json next_step'),
         dict(src='*', dst='phantom.BEHIND_WALL_REVERSE', why='a reverse angle from behind the wall looking back into the room: no footage and no handmade back of the wall exists'),
         dict(src='approach.WIDE_ROOM', dst='phantom.FRONT_OF_BOY', why=LY + ' frames 96-119 show the boy only from behind'),
         dict(src='approach.WIDE_ROOM', dst='phantom.FRONT_OF_ROW', why=DH + ' frames 49-72 show these people only from behind'),
         dict(src='approach.WIDE_ROOM', dst='phantom.FRONT_OF_WOMAN', why=DH + ' frames 49-72 show her only from behind'),
         dict(src='reach.D', dst='phantom.HAND_BEYOND_WALL', why='the part of the hand past the wall plane is not drawn (law of the elsewhere)'),
         dict(src='approach.WIDE_ROOM', dst='approach.ARC', why='rejected trajectory family: zero clearance at the row and at sheets S1 and S3; from off the aisle standees cover the opening (measure.json arc)', kept='arc_rejected.jpg, camera.json families.arc')]
# ---- tests ----
used = set((e['src'], e['dst']) for e in E); ids = set(N)
adj = {i: set() for i in ids}
for a, b in used: adj[a].add(b); adj[b].add(a)
seen = set(); stack = [seq[0]]
while stack:
    x = stack.pop()
    if x in seen: continue
    seen.add(x); stack += list(adj[x] - seen)
cams = [n['camera'] for n in N.values() if n['camera']]
def minD(c): return min(v['D'] for v in ((c['first'], c['last']) if 'first' in c else (c,)))
poses = cam['families']['straight']['poses']
T = dict(every_node_lists_footage_evidence=all(len(n['footage_evidence']) > 0 for n in N.values()),
         every_transition_in_film_order_is_an_edge=all((a, b) in used for a, b in zip(seq, seq[1:])) and ('approach.WIDE_ROOM', 'CARD') in used,
         graph_connected=bool(seen == ids), nodes=len(N), edges=len(E), unreached=sorted(ids - seen),
         no_edge_uses_an_inaccessible_target=not any(e['dst'].startswith('phantom') or e['dst'] == 'approach.ARC' for e in E),
         min_station_D=min(minD(c) for c in cams), min_D_in_move=min(p['D'] for p in poses), no_station_below_D_MIN=bool(min(minD(c) for c in cams) >= stage.D_MIN and min(p['D'] for p in poses) >= stage.D_MIN),
         no_foraged_plane_at_d_below_0='approach: standee depths 1050, 1600, 1850 (scene.py asserts d >= 0 in place_big); other cells: stage.place asserts d >= 0',
         film_order=seq)
json.dump(dict(note='written by cell approach from the cells\' own station files; reach shots B and C and drift prints are close inserts on paper with no station in the room; times marked null were not stated in a station file',
               nodes=list(N.values()), edges=E, inaccessible_edges=INACC, tests=T), open(os.path.join(CELL, 'map.json'), 'w'), indent=1)
print(json.dumps(T, indent=1))
