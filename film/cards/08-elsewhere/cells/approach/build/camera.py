"""S124 Nonhuman Camera Engine: THE CAMERA PROGRAM. Nothing here draws a pixel.
Typed records: pose (id, f, t, family, cx, cy, D, requested_D, refused), path (family), lens (stage.F, fixed),
time (frame at 24 fps), sound cue (pitch of the rising sine at that pose). Two trajectory families are generated,
checked for continuity and for collision/clearance against every standee and sheet of scene.py, and written to
camera.json. Only an accepted family may be rendered into the film; the rejected one is kept with its reasons.
Run: python3 build/camera.py"""
import os, sys, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); FILM = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, FILM); sys.path.insert(0, HERE)
import stage, scene

NF = 288                                   # 12 s at 24 fps (S125: the prescribed duration)
D0, D1 = stage.WIDE_ROOM['D'], stage.CARD['D']
F_LO, F_HI = 110.0, 220.0                  # the rising sine: one octave over the whole move, ending on 220 Hz

def straight(f):
    """straight down the aisle at constant speed: the wall-plane aim never leaves the card centre."""
    u = f / (NF - 1.0); return stage.CARD_C[0], stage.CARD_C[1], D0 + (D1 - D0) * u
def arc(f, A=150.0):
    """the alternative family: the same advance, swung out to the right in an arc and back to the card centre."""
    u = f / (NF - 1.0); return stage.CARD_C[0] + A * math.sin(math.pi * u), stage.CARD_C[1], D0 + (D1 - D0) * u
FAMILIES = dict(straight=straight, arc=arc)

def program(name):
    fn = FAMILIES[name]; out = []
    for f in range(NF):
        cx, cy, D = fn(f); req = D; refused = False
        if D < stage.D_MIN: D = stage.D_MIN; refused = True          # the law: no camera nearer the wall than D_MIN
        out.append(dict(id='%s-%04d' % (name[0].upper(), f), f=f, t=round(f / 24.0, 4), family=name, cx=round(cx, 4), cy=round(cy, 4), D=round(D, 4),
                        requested_D=round(req, 4), refused=refused, lens_F=round(stage.F, 3), sine_hz=round(F_LO * (F_HI / F_LO) ** (f / (NF - 1.0)), 3)))
    # what the program would ask for next: one more step forward. It is refused; the path ends here.
    step = (D1 - D0) / (NF - 1.0)
    nxt = dict(id='%s-next' % name[0].upper(), f=NF, requested_D=round(D1 + step, 4), granted_D=stage.D_MIN, refused=True,
               reason='D < D_MIN = %.0f: past the wall nothing was recorded; there is no station to stand on' % stage.D_MIN)
    return out, nxt

def dist_point_rect(px, py, r):
    dx = max(r[0] - px, 0.0, px - r[2]); dy = max(r[1] - py, 0.0, py - r[3]); return math.hypot(dx, dy)

def check(poses):
    """continuity + clearance. Clearance to a standee = 3D distance from the camera point to the standee's matte
    rectangle on its plane; to a sheet = at the frame pair that straddles its plane, the distance from the
    crossing point to the nearest paper of the sheet (0 if the crossing point lies on paper)."""
    cont = max(max(abs(a['cx'] - b['cx']), abs(a['cy'] - b['cy']), abs(a['D'] - b['D'])) for a, b in zip(poses, poses[1:]))
    rel = max(abs(b['D'] / a['D'] - 1.0) for a, b in zip(poses, poses[1:]))
    res = dict(max_step_world_px=round(cont, 4), max_relative_D_step=round(rel, 5), continuous=bool(cont < 12.0), min_D=min(p['D'] for p in poses), standees={}, sheets={})
    ok = res['continuous'] and res['min_D'] >= stage.D_MIN
    for nm, st in scene.STANDEES.items():
        r = scene.standee_rect(nm); best = (1e9, None)
        for p in poses:
            dd = math.hypot(dist_point_rect(p['cx'], p['cy'], r), p['D'] - st['d'])
            if dd < best[0]: best = (dd, p['f'])
        # exact crossing of the plane
        cross = next(((a, b) for a, b in zip(poses, poses[1:]) if a['D'] >= st['d'] > b['D']), None)
        lat = None
        if cross:
            a, b = cross; k = (a['D'] - st['d']) / (a['D'] - b['D']); x = a['cx'] + (b['cx'] - a['cx']) * k; y = a['cy'] + (b['cy'] - a['cy']) * k
            lat = dist_point_rect(x, y, r)
        res['standees'][nm] = dict(d=st['d'], rect_world=[round(v, 2) for v in r], min_3d_distance=round(best[0], 3), at_frame=best[1],
                                   lateral_clearance_at_plane=None if lat is None else round(lat, 3), crossing_frames=None if not cross else [cross[0]['f'], cross[1]['f']])
        if lat is not None and lat <= 0.0: ok = False
    for nm, sh in scene.SHEETS.items():
        cross = next(((a, b) for a, b in zip(poses, poses[1:]) if a['D'] >= sh['d'] > b['D']), None)
        a, b = cross; k = (a['D'] - sh['d']) / (a['D'] - b['D']); x = a['cx'] + (b['cx'] - a['cx']) * k; y = a['cy'] + (b['cy'] - a['cy']) * k
        c = scene.sheet_clearance(nm, x, y)
        res['sheets'][nm] = dict(d=sh['d'], crossing_point=[round(x, 3), round(y, 3)], crossing_frames=[a['f'], b['f']], clearance_world_px=round(c, 3))
        if c <= 0.0: ok = False
    res['accepted'] = bool(ok); return res

def build():
    out = dict(note='camera program only: poses, path families, checks. Raw frames are in sources/approach/raw (git-ignored; rerun build/render.py); the montage is clip.mp4.',
               lens=dict(F=stage.F, note='fixed; the move is a move of position, not a zoom'), fps=24, frames=NF, families={})
    for nm in FAMILIES:
        poses, nxt = program(nm); chk = check(poses)
        out['families'][nm] = dict(check=chk, next_step=nxt, poses=poses, sha256_of_poses=hashlib.sha256(json.dumps(poses, sort_keys=True).encode()).hexdigest())
    out['chosen'] = 'straight'; out['rejected'] = {k: 'collision or zero clearance (see check)' for k, v in out['families'].items() if not v['check']['accepted']}
    assert out['families']['straight']['check']['accepted'], out['families']['straight']['check']
    json.dump(out, open(os.path.join(CELL, 'camera.json'), 'w'), indent=1); return out

if __name__ == '__main__':
    o = build()
    for k, v in o['families'].items(): print(k, json.dumps({a: b for a, b in v['check'].items()}, indent=None)[:1500])
