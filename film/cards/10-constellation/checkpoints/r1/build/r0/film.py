#!/usr/bin/env python3
"""film.py (card 10, The Constellation): the montage editor's assembly. Hard cuts only.
 A four-sheets | B drawn-trail | C held-ring | D four-views (rebuilt on cell C's final stage) | W a card-framing wide re-staged
 from cell C's package (stagecam.py) | K the handmade card. One sound track: the cells' tracks end to end (foraged clip sound +
 handmade band pitches), then the band's four arc pitches for W and K.
 Writes film.mp4, poster.jpg, ledger.json, credits.json, build/film_log.json. Frames go to sources/editor/frames-film (git-ignored).
 usage: film.py [crf]"""
import numpy as np, cv2, json, os, sys, subprocess, hashlib, wave, glob, math
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); CARD = os.path.dirname(HERE); sys.path.insert(0, HERE)
import stagecam as SC
SRC = os.path.join(CARD, 'sources'); OUT = os.path.join(SRC, 'editor', 'frames-film'); FPS = 24; SR = 48000; W = 960
PAPER = (251, 244, 232); INK = (30, 30, 24); S0 = 960 / 361.0
GEO = json.load(open(f'{CARD}/ref/geometry.json'))
CELLS = [('A', 'four-sheets', 'mix.wav'), ('B', 'drawn-trail', 'sound.wav'), ('C', 'held-ring', 'sound.wav'), ('D', 'four-views', 'sound.wav')]
# shot table: (cell, first frame in cell, end frame, id, scale, what)
SHOTS = {
 'A': [(0, 20, 'A-torrent-1', 'medium', 'cut-outs on sheets, 4 frames each'), (20, 44, 'A-hold-policeman', 'close', 'band stops on the raised palm'),
       (44, 58, 'A-sheet-empty', 'medium', 'policeman lifted off, band runs on'), (58, 130, 'A-torrent-2', 'medium', 'cut-outs on sheets'),
       (130, 160, 'A-hold-child', 'close', 'palm slides down the band'), (160, 217, 'A-torrent-3', 'medium', 'cut-outs on sheets'),
       (217, 235, 'A-by-film', 'wide', 'arrangement by film'), (235, 253, 'A-by-touch', 'wide', 'arrangement by touch'), (253, 271, 'A-by-size', 'wide', 'arrangement by size'),
       (271, 295, 'A-four-lines', 'wide', 'four pieces of line apart')],
 'B': [(0, 38, 'B-1', 'close', 'fist lays the line, child photograph'), (38, 66, 'B-2', 'medium', 'arc lengthens'), (66, 100, 'B-3', 'close', 'policeman photograph carried'),
       (100, 132, 'B-4', 'medium', 'line climbs to the men'), (132, 188, 'B-5', 'close', 'band runs out, pulled, slips'), (188, 221, 'B-6', 'medium', 'hand retakes the end'),
       (221, 252, 'B-7', 'close', 'second pull, slips'), (252, 288, 'B-8', 'wide', 'ring open, end hanging')],
 'C': [(0, 54, 'C-A', 'close', 'climber takes the line'), (54, 144, 'C-B', 'wide', 'marker hand joins the ring'), (144, 186, 'C-C', 'close', 'heave'),
       (186, 216, 'C-D', 'wide', 'ring egg-shaped'), (216, 270, 'C-E', 'close', 'child lets go'), (270, 318, 'C-F', 'wide', 'ring sprung'),
       (318, 354, 'C-G', 'close', 'child returns'), (354, 384, 'C-H', 'wide', 'round')],
 'D': [(0, 50, 'D-V1', 'close', 'policeman view'), (50, 100, 'D-V2', 'close', 'marker fist view'), (100, 150, 'D-V3', 'close', 'child view'),
       (150, 186, 'D-V4a', 'medium', 'unaltered archive frame; man steps out'), (186, 236, 'D-V4', 'close', 'men view'),
       (236, 258, 'D-X1', 'close', 'variant order: child lets go'), (258, 306, 'D-X2', 'close', 'variant order: men carried')]}
W_SIM = list(range(348, 384)); CAM_CARD = dict(scale=S0, centre=[180.5, 180.5]); K_FRAMES = 144

def sha_file(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sha_img(a): return hashlib.sha256(a.tobytes()).hexdigest()[:16]

def cell_frames(cell):
    d = os.path.join(SRC, cell, 'frames-out'); fs = sorted(glob.glob(d + '/*.png'))
    n = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', f'{CARD}/cells/{cell}/clip.mp4']).decode().strip().strip(','))
    if len(fs) != n:     # no lossless frames here: decode the committed clip
        os.makedirs(d, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CARD}/cells/{cell}/clip.mp4', '-start_number', '0', d + '/%04d.png'], check=True); fs = sorted(glob.glob(d + '/*.png'))
    return fs

def cell_sound(cell, wavname, nfr):
    p = os.path.join(SRC, cell, wavname)
    if not os.path.exists(p):
        p = os.path.join(SRC, 'editor', cell + '.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{CARD}/cells/{cell}/clip.mp4', '-vn', '-ac', '1', '-ar', str(SR), p], check=True)
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).mean(1) / 32768; assert w.getframerate() == SR
    n = nfr * SR // FPS; a = np.pad(a, (0, max(0, n - len(a))))[:n]; return a, os.path.relpath(p, CARD)

def end_card():
    """HANDMADE: paper, ring and four flat discs from ref/geometry.json, drawn 4x and reduced. TYPE: the card's own letters, lifted from
    ref/card.png (the plate crop) as ink coverage and laid in ink on the flat paper at the same positions; nothing is re-set or re-worded."""
    k = 4; big = np.full((W * k, W * k, 3), PAPER[::-1], np.uint8); r = GEO['ring']; s = S0 * k
    cv2.circle(big, (int(round(r['cx'] * s)), int(round(r['cy'] * s))), int(round(r['r'] * s)), INK[::-1], int(round(r['stroke_px'] * s)), cv2.LINE_AA)
    for d in GEO['discs']: cv2.circle(big, (int(round(d['cx'] * s)), int(round(d['cy'] * s))), int(round(d['r'] * s)), tuple(d['rgb'][::-1]), -1, cv2.LINE_AA)
    img = cv2.resize(big, (W, W), interpolation=cv2.INTER_AREA).astype(np.float32)
    ref = np.array(Image.open(f'{CARD}/ref/card.png').convert('RGB')).astype(np.float32); lum = ref.mean(2)
    cov = np.clip((225.0 - lum) / (225.0 - 60.0), 0, 1); mask = np.zeros_like(cov)
    bands = [(16, 36), (233, 275), (286, 317)]                      # rows of the card's three lines of type (measured from ref/card.png)
    for a, b in bands: mask[a:b] = 1
    cov = cv2.resize(cov * mask, (W, W), interpolation=cv2.INTER_LANCZOS4); cov = np.clip((cov - 0.08) / 0.84, 0, 1)[..., None]
    img = img * (1 - cov) + np.array(INK[::-1], np.float32) * cov
    return np.clip(img + 0.5, 0, 255).astype(np.uint8), bands

def tail_sound(recs):
    """HANDMADE: the band as a string, as in cell C: each stretch between neighbouring grips sounds a pitch inversely proportional to the straight
    distance between the two hands (W) or to the card's arc (K). Struck at each cut. A low paper tone keeps the track from digital silence."""
    s, B = SC.package(); node = s['node_of']; order = ['MARK', 'PRESS', 'HALT', 'HAUL']; x = B['x']
    C = 110.0 * np.linalg.norm(x[383][node['HAUL']] - x[383][0]); nW = len(recs) * SR // FPS; t = np.arange(nW) / SR; fi = t * FPS
    out = np.zeros(nW); hz = []
    for i in range(4):
        a, b = order[i], order[(i + 1) % 4]; fr = np.array([C / max(np.linalg.norm(x[f][node[a]] - x[f][node[b]]), 1.0) for f in W_SIM])
        f_s = np.interp(fi, np.arange(len(W_SIM)), fr); ph = 2 * np.pi * np.cumsum(f_s) / SR; hz.append([round(float(fr[0]), 1), round(float(fr[-1]), 1)])
        out += (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * 0.07 * (0.35 + np.exp(-t / 0.9))
    nK = K_FRAMES * SR // FPS; tk = np.arange(nK) / SR; k = np.zeros(nK); arcs = GEO['arcs_deg']; hzk = {}
    for name, deg in arcs.items():
        f0 = 110.0 * 121.0 / deg; hzk[name] = round(f0, 1)
        k += (np.sin(2 * np.pi * f0 * tk) + 0.4 * np.sin(4 * np.pi * f0 * tk) + 0.2 * np.sin(6 * np.pi * f0 * tk)) * 0.07 * (0.14 + 1.2 * np.exp(-tk / 1.6))
    rng = np.random.default_rng(10); n = int(0.12 * SR); k[:n] += rng.standard_normal(n) * np.exp(-np.arange(n) / (0.018 * SR)) * 0.12      # the cut: one paper strike
    tone = lambda m: 0.006 * np.convolve(rng.standard_normal(m), np.ones(48) / 48, 'same') * 6
    return out + tone(nW), k + tone(nK), dict(W_hz_first_last=hz, K_hz=hzk)

def main(crf=20):
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(OUT + '/*.png'): os.remove(f)
    seq = []; led_shots = []; n = 0; audio = []; log = dict(segments=[], shots=[])
    for key, cell, wavname in CELLS:
        fs = cell_frames(cell); h = hashlib.sha256()
        for i, p in enumerate(fs):
            dst = f'{OUT}/{n + i:05d}.png'
            if os.path.lexists(dst): os.remove(dst)
            os.symlink(p, dst); h.update(open(p, 'rb').read())
        a, wp = cell_sound(cell, wavname, len(fs)); audio.append(a)
        log['segments'].append(dict(id=key, cell=cell, film_frames=[n, n + len(fs)], seconds=[round(n / FPS, 3), round((n + len(fs)) / FPS, 3)], frames_sha256=h.hexdigest()[:16],
                                    clip=f'cells/{cell}/clip.mp4', clip_sha256=sha_file(f'{CARD}/cells/{cell}/clip.mp4')[:16], cell_ledger=f'cells/{cell}/ledger.json', sound=wp))
        for a0, a1, sid, scale, what in SHOTS[key]: log['shots'].append(dict(id=sid, film_frames=[n + a0, n + a1], scale=scale, what=what, cell=cell, cell_frames=[a0, a1]))
        assert SHOTS[key][-1][1] == len(fs), (key, len(fs))
        n += len(fs)
    # W: card-framing wide, re-staged from cell C's package: the ring finishing its return to round, where the card's ring is
    recs = []; w0 = n
    for f in W_SIM:
        rec = SC.record(f, CAM_CARD); img, cover, region = SC.composite(rec, True)
        d = np.abs(img[region].astype(np.int32) - np.array(PAPER[::-1])); rec['frame_sha256_16'] = sha_img(img); rec['film_frame'] = n
        rec['b3'] = dict(region_px=int(region.sum()), mean_abs_diff=float(d.mean()), cutout_px=int((cover[region] > 0).sum()))
        cv2.imwrite(f'{OUT}/{n:05d}.png', img); recs.append(rec); n += 1
    log['shots'].append(dict(id='W-card-framing', film_frames=[w0, n], scale='wide', what='ring returns to round at the card framing', cell='held-ring (package), re-staged by the editor', sim_frames=[W_SIM[0], W_SIM[-1] + 1]))
    card, bands = end_card(); k0 = n; cv2.imwrite(f'{CARD}/build/end_card.png', card)
    for i in range(K_FRAMES):
        cv2.imwrite(f'{OUT}/{n:05d}.png', card) if i == 0 else os.symlink(f'{OUT}/{k0:05d}.png', f'{OUT}/{n:05d}.png'); n += 1
    log['shots'].append(dict(id='K-card', film_frames=[k0, n], scale='card', what='handmade card, held', cell='editor'))
    aw, ak, hz = tail_sound(recs); audio += [aw, ak]
    for a in audio:                                                   # 4 ms ramps at each cut so the joins do not click
        e = int(0.004 * SR); a[:e] *= np.linspace(0, 1, e); a[-e:] *= np.linspace(1, 0, e)
    mix = np.concatenate(audio); mix = mix / np.abs(mix).max() * 0.70
    wp = f'{SRC}/editor/film.wav'; w = wave.open(wp, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', OUT + '/%05d.png', '-i', wp, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', str(crf), '-preset', 'slow', '-g', '24',
                    '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', '-shortest', f'{CARD}/film.mp4'], check=True)
    poster = cv2.imread(f'{OUT}/{log["segments"][2]["film_frames"][0] + 300:05d}.png'); cv2.imwrite(f'{CARD}/poster.jpg', poster, [cv2.IMWRITE_JPEG_QUALITY, 88])
    log.update(frames=n, seconds=round(n / FPS, 3), crf=crf, size_bytes=os.path.getsize(f'{CARD}/film.mp4'), tail_pitches=hz, type_rows_card_px=bands,
               end_card_sha256_16=sha_img(card), cuts='hard cuts only; no dissolve, fade or wipe is made anywhere in this script', poster='cell C frame 300 (ring sprung, wide)')
    json.dump(log, open(f'{HERE}/film_log.json', 'w'), indent=1)
    ledger(log, recs); print({k: v for k, v in log.items() if k not in ('shots', 'segments')})

def ledger(log, recs):
    """B54 / S183: one film-level graph. Sources -> cell layers (each cell's own ledger, hashed here) -> segments -> shots -> film."""
    src = {}; credits = []
    for key, cell, _ in CELLS:
        L = json.load(open(f'{CARD}/cells/{cell}/ledger.json'))
        for e in L.get('foraged', []):
            cid = (e.get('id') or e.get('clip') or e.get('source_id') or e.get('title'))[:8]; s = src.setdefault(cid, dict(id='SRC-' + cid, uses=[]))
            for k2 in ('title', 'year', 'license', 'source_url', 'local_path', 'what_it_shows'):
                if e.get(k2) is not None and (k2 not in s or (k2 == 'license' and 'Public domain' in str(e[k2]))): s[k2] = e[k2]
            s['uses'].append(dict(cell=cell, start=e.get('start'), end=e.get('end'), used_as=e.get('used_as')))
    nodes = []
    for cid, s in src.items():
        p = s.get('local_path'); s['sha256_16'] = sha_file(p)[:16] if p and os.path.exists(p) else None; s['type'] = 'source clip'; s['parents'] = []; nodes.append(s)
        st = [u['start'] for u in s['uses'] if isinstance(u['start'], (int, float))]; en = [u['end'] for u in s['uses'] if isinstance(u['end'], (int, float))]
        credits.append(dict(title=f"{s.get('title')} ({s.get('year')})", author='via movingimagearchive.com', license=s.get('license') or 'Rights as listed by movingimagearchive.com (largely public domain); not independently verified',
                            source_url=s.get('source_url'), start=min(st) if st else None, end=max(en) if en else None,
                            used_as='; '.join(f"{u['cell']}: {u['used_as']}" for u in s['uses'] if u['used_as'])))
    credits.append(dict(title='In Other Worlds sign plate V057, card 10 (crop ref/card.png)', author='supplied to the project; maker and method not recorded', license='project material', source_url='field-atlas/media/V057.webp',
                        start=None, end=None, used_as='the three lines of type in the last shot, lifted as ink coverage and laid at the same positions; ring and disc geometry and colours measured from it'))
    nodes.append(dict(id='SRC-plate', type='plate crop', file='ref/card.png', sha256_16=sha_file(f'{CARD}/ref/card.png')[:16], parents=[]))
    nodes.append(dict(id='BAND', type='handmade simulation log', file='cells/held-ring/package/band.npz', sha256_16=sha_file(f'{CARD}/cells/held-ring/package/band.npz')[:16],
                      operation='cells/held-ring/build/stage.py run by render.py package()', stage_sha256_16=sha_file(f'{CARD}/cells/held-ring/build/stage.py')[:16], parents=[]))
    for key, cell, _ in CELLS:
        lay = sorted(glob.glob(f'{CARD}/cells/{cell}/layers/**/*.png', recursive=True)); h = hashlib.sha256()
        for p in lay: h.update(open(p, 'rb').read())
        nodes.append(dict(id=f'LAYERS-{cell}', type='cut-out set', dir=f'cells/{cell}/layers', files=len(lay), set_sha256_16=h.hexdigest()[:16],
                          operation='cv2 threshold + cv2.grabCut + morphology, binary alpha (per-layer source frame, bbox and mask rule in the cell ledger); no SAM model; no alpha matting solve',
                          detail=f'cells/{cell}/ledger.json', detail_sha256_16=sha_file(f'{CARD}/cells/{cell}/ledger.json')[:16], parents=sorted('SRC-' + c for c, s in src.items() if any(u['cell'] == cell for u in s['uses']))))
    for sg in log['segments']:
        par = [f"LAYERS-{sg['cell']}"] + (['BAND'] if sg['cell'] in ('held-ring', 'four-views') else [])
        nodes.append({**sg, 'id': 'SEG-' + sg['id'], 'type': 'segment', 'operation': f"cells/{sg['cell']}/build (cell renderer), frames taken unaltered, placed by hard cut", 'parents': par})
    for sh in log['shots']:
        if sh['cell'] in dict((c, 1) for _, c, _ in CELLS): nodes.append({**sh, 'id': 'SHOT-' + sh['id'], 'type': 'shot', 'parents': ['SEG-' + [k for k, c, _ in CELLS if c == sh['cell']][0]]})
    nodes.append(dict(id='SHOT-W-card-framing', type='shot', operation='build/stagecam.py record() + composite(): cell C pegs, camera changed to the card framing', parents=['BAND', 'LAYERS-held-ring'],
                      film_frames=[recs[0]['film_frame'], recs[-1]['film_frame'] + 1], frames=recs, rebuild='python3 build/rebuild_shot.py (reads this ledger and the files it names, nothing else)'))
    nodes.append(dict(id='SHOT-K-card', type='shot', operation='build/film.py end_card(): ring and discs from ref/geometry.json; type coverage from ref/card.png rows ' + str(log['type_rows_card_px']),
                      parents=['SRC-plate'], frame_sha256_16=log['end_card_sha256_16'], frames=K_FRAMES))
    nodes.append(dict(id='SOUND', type='sound track', operation='cell tracks end to end + handmade arc pitches for W and K, 4 ms ramps at cuts, peak 0.70', parents=['SEG-' + k for k, _, _ in CELLS] + ['BAND'],
                      cell_sound_logs=['cells/four-sheets/atlas/timeline.json (audio_spans)', 'cells/drawn-trail/soundlog.json', 'cells/held-ring/build/soundlog.json', 'cells/four-views/soundlog.json'], tail=log['tail_pitches']))
    nodes.append(dict(id='FILM', type='film', file='film.mp4', sha256_16=sha_file(f'{CARD}/film.mp4')[:16], parents=[n_['id'] for n_ in nodes if n_['type'] == 'shot'] + ['SOUND']))
    ids = {n_['id'] for n_ in nodes}; orphans = [n_['id'] for n_ in nodes if any(p not in ids for p in n_['parents'])]
    used = {p for n_ in nodes for p in n_['parents']}; unused = [n_['id'] for n_ in nodes if n_['id'] not in used and n_['id'] != 'FILM']
    json.dump(dict(scion='B54 Provenance Graph / S183 Derivation Ledger (film level)', evidence='hashes structurally verified at build; rights as stated per source, not a clearance',
                   segmentation='B29 GrabCut (cv2.grabCut) in every cell; B30 SAM 2 not installed, not used; B31 alpha matting not run: every matte is binary',
                   broken_parent_links=orphans, nodes_nothing_depends_on=unused, nodes=nodes), open(f'{CARD}/ledger.json', 'w'), indent=1)
    json.dump(credits, open(f'{CARD}/credits.json', 'w'), indent=1)

if __name__ == '__main__': main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
