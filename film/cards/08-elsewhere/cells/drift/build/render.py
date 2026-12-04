"""Render cell drift (film 27.0 to 40.0 s, 312 frames) to sources/drift/frames-out, with per-frame checks.
Shots (cuts only): A_eyes (rectangular print on paper), O1_opening (stage), G_girl (cut-out on paper), O2_opening (stage), M_man (cut-out on paper).
Every stage frame is stage.wall(cam, shutter 1.0, the one dot) and nothing else. No foraged pixel is drawn in a stage frame at all.
Also renders the dot-only proof strip (all 252 dot frames at the CARD station) to sources/drift/frames-proof for tracking."""
import os, sys, json, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import path as P, cut
stage = P.stage; SRC = cut.SRC; OUT = os.path.join(SRC, 'frames-out'); PROOF = os.path.join(SRC, 'frames-proof')
EYES_SRC0 = 50; EYES_SCALE = 2.7                                   # print: 320 x 240 source px at 2.7 = 864 x 648, centred on paper
def eyes_src(i): return int(round(EYES_SRC0 + i * 29.97 / 24))    # source runs at 29.97 fps; nearest source frame for each film frame
def on_paper(rgba, size=None):
    im = Image.fromarray(rgba, 'RGBA')
    if size: im = im.resize(size, Image.LANCZOS)
    fr = Image.new('RGB', (stage.W, stage.H), stage.PAPER); fr.paste(im, ((stage.W - im.width) // 2, (stage.H - im.height) // 2), im); return fr
def frame(f, log):
    s = P.shot_of(f); rec = dict(f=f, shot=s['id'])
    if s['id'] == 'A_eyes':
        k = eyes_src(f - s['f0']); a = cv2.cvtColor(cv2.imread(os.path.join(SRC, 'eyes', f'{k + 1:04d}.png')), cv2.COLOR_BGR2RGBA)
        fr = on_paper(a, (int(320 * EYES_SCALE), int(240 * EYES_SCALE))); rec.update(src=k)
    elif s['kind'] == 'cutout':
        k = s['src0'] + f - s['f0']; fr = on_paper(cut.rgba(s['name'], k, MATTES[s['name']]), (stage.W, stage.H)); rec.update(src=k)
    else:
        st = P.state(f); c = s['cam']
        fr = stage.wall(c, 1.0, st['world'], st['r_world']) if st else stage.wall(c, 1.0)
        raw = stage.absence_report(fr, c, 1.0, st['world'] if st else None, st['r_world'] if st else None)['not_paper_px']
        if st:      # stage.wall's Lanczos reduction rings 1 to 3 pixels just outside a small dot's edge; those pixels are reset to exact paper
            x, y = stage.project(st['world'], c, stage.D_DOT); r = st['r_world'] * stage.scale(c, stage.D_DOT) + 2
            yy, xx = np.mgrid[0:stage.H, 0:stage.W]; ring = (((xx - x) ** 2 + (yy - y) ** 2) > r * r) & (((xx - x) ** 2 + (yy - y) ** 2) < (r + 6) ** 2)
            a = np.asarray(fr).copy(); a[ring] = stage.PAPER; fr = Image.fromarray(a)
        rec.update(not_paper_px_before_ring_reset=raw)
        rep = stage.absence_report(fr, c, 1.0, st['world'] if st else None, st['r_world'] if st else None)
        a = np.asarray(fr).astype(int); och = (np.abs(a - np.array(stage.OCHRE)).sum(2) < 60).astype(np.uint8)
        n, lab, stt, cen = cv2.connectedComponentsWithStats(och)
        rec.update(cam=c, not_paper_px=rep['not_paper_px'], opening_px=rep['opening_px'], dots=n - 1, ochre_px=int(och.sum()))
        if st:
            rec.update(t=st['t'], apparent=st['apparent'], world=st['world'], r_world=st['r_world'], screen=stage.project(st['world'], c, stage.D_DOT),
                       tracked=[float(cen[1][0]), float(cen[1][1])] if n == 2 else None, clearance=P.clearance(st, c))
    log.append(rec); return fr
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); os.makedirs(PROOF, exist_ok=True)
    MATTES = {n: np.load(os.path.join(P.CELL, 'layers', f'{n}_mattes.npz')) for n in ('girl', 'man')}
    log = []
    for f in range(P.NF): frame(f, log).save(os.path.join(OUT, f'{f:04d}.png'))
    json.dump(log, open(os.path.join(P.CELL, 'framelog.json'), 'w'))
    plog = []
    for f in range(P.ONSET, P.NF):
        st = P.state(f); fr = stage.wall(stage.CARD, 1.0, st['world'], st['r_world']); fr.save(os.path.join(PROOF, f'{f:04d}.png'))
        a = np.asarray(fr).astype(int); och = (np.abs(a - np.array(stage.OCHRE)).sum(2) < 60).astype(np.uint8); n, lab, stt, cen = cv2.connectedComponentsWithStats(och)
        plog.append(dict(f=f, tracked=[float(cen[1][0]), float(cen[1][1])], area=int(stt[1, cv2.CC_STAT_AREA]), dots=n - 1, expected=stage.project(st['world'], stage.CARD, stage.D_DOT)))
    json.dump(plog, open(os.path.join(P.CELL, 'prooftrack.json'), 'w'))
    st = [r for r in log if 'not_paper_px' in r]
    print('stage frames', len(st), 'max not_paper', max(r['not_paper_px'] for r in st), 'dots', sorted({r['dots'] for r in st}))
