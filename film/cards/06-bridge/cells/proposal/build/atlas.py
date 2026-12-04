"""S022 Form Transformation Atlas: every rival family from the traced house to the slack span, as one inspectable sheet,
plus S062's three span candidates drawn on the stage. Labels are allowed here: this is a working document, not the film.
No family here is, or claims to be, the Computer Technique Group's 1968 algorithm."""
import numpy as np, json, os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); sys.path.insert(0, HERE)
import geom, morph; from geom import stage
T = np.linspace(0, 1, 11); CW, CH, Z = 330, 230, 2.5; X0, Y0 = 150, 104
im = Image.new('RGB', (CW * len(T), (CH + 22) * len(morph.RULES)), stage.PAPER); d = ImageDraw.Draw(im); rep = {}
LM = [geom.IDX[n] for n in ('base_left', 'eave_left', 'peak_left', 'chim_a', 'eave_right', 'base_right', 'door_r_head', 'door_l_head')]
for r, (name, fn) in enumerate(morph.RULES):
    rep[name] = morph.report(fn); oy = r * (CH + 22)
    d.text((6, oy + 4), '%s   crossings in %d of %d samples, min clearance %.2f px' % (name, rep[name]['self_intersecting_samples'], rep[name]['samples'], rep[name]['min_clearance_world_px']), fill=stage.INK)
    for c, t in enumerate(T):
        P = fn(t); ox = c * CW; q = [(ox + (x - X0) * Z, oy + 22 + (y - Y0) * Z) for x, y in P]
        bad = geom.seg_intersections(P) > 0
        d.line(q + [q[0]], fill=(190, 40, 30) if bad else stage.INK, width=2)
        Q = P if 'arc-length' not in name else P
        for i in ([0, 30, 60, 90, 120, 150, 180, 210] if 'arc-length' in name else LM): x, y = q[i]; d.ellipse([x - 3, y - 3, x + 3, y + 3], outline=stage.GREEN, width=1)   # the tracked correspondence points
        d.text((ox + 6, oy + 26), 't=%.1f' % t, fill=stage.INK)
im.save(os.path.join(CELL, 'atlas-s022.jpg'), quality=86)
json.dump(rep, open(os.path.join(CELL, 'atlas-s022.json'), 'w'), indent=1)
# S062 candidates on the stage
sc = json.load(open(os.path.join(CELL, 'score-s062.json'))); sh = Image.new('RGB', (3 * 480, 480), stage.PAPER)
for k, cid in enumerate(('plank', 'cord', 'band')):
    b = stage.base(lines=False).resize((480, 480), Image.LANCZOS); dd = ImageDraw.Draw(b); f = 480 / 363.0
    def Pp(p): return (p[0] * f, p[1] * f)
    if cid == 'plank': dd.polygon([Pp(stage.A_TOP), Pp(stage.B_TOP), Pp((226, 126.5)), Pp((155.5, 129))], fill=stage.INK)
    if cid == 'cord': dd.line([Pp(p) for p in stage._sag((155.5, 145.5), (226, 143.75), 9.0)], fill=stage.INK, width=3)
    if cid == 'band':
        dd.line([Pp(p) for p in stage.SLACK_TOP], fill=stage.INK, width=3); dd.line([Pp(p) for p in stage.SLACK_BOT], fill=stage.INK, width=3)
    sh.paste(b, (k * 480, 0))
sh.save(os.path.join(CELL, 'candidates-s062.jpg'), quality=86)
for n, r in rep.items(): print(n, r)
