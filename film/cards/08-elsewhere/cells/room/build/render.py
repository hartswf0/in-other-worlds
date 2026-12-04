"""Render cell A (room): frames, handmade sound, clip.mp4, proofs, strips, ledger inputs. Rerunnable: python3 -B render.py"""
import os, sys, json, math, subprocess, wave, numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
sys.path.insert(0, CARD); sys.path.insert(0, HERE)
import stage, engine, score
SRC = os.path.join(CARD, 'sources', 'room'); FR = os.path.join(CELL, 'frames-run'); os.makedirs(FR, exist_ok=True)
W = H = 960; SS = 2
STATIONS = dict(WIDE=stage.cam(30.0, 195.0, 1750.0), MEDIUM=stage.cam(120.0, 200.0, 1000.0), CLOSE=stage.cam(165.0, 170.0, 1000.0))
D_SHELF, D_BOY = 8.0, 14.0
TR = engine.TRACK
# ---------- handmade primitives (Niu Lai scene graph) ----------
SCENE = dict(root='room', nodes=[
 dict(id='wall', type='SLAB', parent='room', geom='stage.SQ on d=0', material='green'),
 dict(id='opening', type='VOID', parent='wall', geom='stage.OP', material='none (reserved absence)'),
 dict(id='rail', type='LINE', parent='wall', geom='y=230, x=-309..268, ticks at the six bounds of slots L1-L5 (75 px pitch)', material='ink'),
 dict(id='shutter', type='DISC', parent='rail', geom='ellipse rx 85 ry 82.5, slides -x', material='green + ink seam', state='xs'),
 dict(id='M1', type='CUTOUT_MODULE', parent='rail', geom='70 x 185 at slot', material='foraged bookshelf tile x2', state='xsh'),
 dict(id='I1', type='CUTOUT_FIGURE', parent='room', geom='216 world px tall (180 source px x 1.2), foot contact on y=310 in every frame', material='foraged boy, per-frame matte')])
def boy_rgba(src):
    i = int(round(src)); im = Image.open(os.path.join(CELL, 'layers', 'boy', '%04d.png' % i)); b, g, r, a = im.split()
    return Image.merge('RGBA', (r, g, b, a)), TR[str(i)]
def shelf_rgba():
    p = os.path.join(CELL, 'layers', 'shelf.png')
    if not os.path.exists(p):
        f = Image.open(os.path.join(SRC, 'f46874', '0262.png')).convert('RGB').crop((222, 0, 300, 120)).resize((78 * 4, 120 * 4), Image.LANCZOS)
        w = f.width; h = int(round(w * 185 / 70.0)); t = Image.new('RGB', (w, h)); t.paste(f, (0, 0)); t.paste(f, (0, f.height))   # TILE: one crop, plainly repeated
        t.putalpha(255); t.save(p)
    return Image.open(p)
SHELF = None
def draw_frame(row, st, xs, xsh, with_boy=True, with_shelf=True):
    c = STATIONS[st]; S = xs / 190.0
    im = stage.wall(c, min(S, 1.0) if S < 1.0 else 1.0)
    big = im.resize((W * SS, H * SS), Image.LANCZOS) if False else None
    ov = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    def P(x, y): a, b = stage.project((x, y), c); return a * SS, b * SS
    s = stage.scale(c) * SS; cx = stage.OP['c'][0] - xs; cy = stage.OP['c'][1]; rx = stage.OP['rx'] + 1.5; ry = stage.OP['ry'] + 1.5
    X, Y = P(cx, cy)
    if S >= 1.0: d.ellipse([X - rx * s, Y - ry * s, X + rx * s, Y + ry * s], fill=stage.GREEN + (255,))       # the cover off the wall: same disc, drawn here
    # seam: an ink line round the cover where it lies on the green slab
    sm = Image.new('L', ov.size, 0); ds = ImageDraw.Draw(sm); lw = max(2, int(round(1.0 * s)))
    ds.ellipse([X - rx * s, Y - ry * s, X + rx * s, Y + ry * s], outline=255, width=lw)
    clip = Image.new('L', ov.size, 0); x0, y0 = P(stage.SQ['x0'], stage.SQ['y0']); x1, y1 = P(stage.SQ['x1'], stage.SQ['y1']); ImageDraw.Draw(clip).rectangle([x0, y0, x1, y1], fill=255)
    sm = Image.fromarray(np.minimum(np.asarray(sm), np.asarray(clip)))
    ov.paste(Image.new('RGBA', ov.size, stage.INK + (255,)), (0, 0), sm)
    # rail and slot ticks
    a, b = P(-309, 230); e, f2 = P(268, 230); d.line([a, b, e, f2], fill=stage.INK + (255,), width=max(2, int(round(1.2 * s))))
    for tx in sorted({v for iv in engine.SLOTS.values() for v in iv}):
        a, b = P(tx, 230); d.line([a, b, a, b + 7 * s], fill=stage.INK + (255,), width=max(2, int(round(1.2 * s))))
    ov = ov.resize((W, H), Image.LANCZOS); im.paste(ov, (0, 0), ov)
    if with_shelf: stage.place(im, SHELF, (91.0 - xsh, 310.0), 185.0, c, D_SHELF, anchor=(1.0, 1.0))
    if with_boy:
        rgba, t = boy_rgba(row['src']); x0, y0, x1, y1 = t['bbox']; k = engine.K
        stage.place(im, rgba, (engine.X0 + row['off'] + k * x0 / 2.0, 310.0 - (t['foot_contact_y'] - y1 / 2.0) * k), (y1 - y0) / 2.0 * k, c, D_BOY, anchor=(0.0, 1.0))   # his foot contact sits on the floor line
    return im
def displayed(R, T):
    """Niu Lai timing: while a palm is on it a mass is shown every frame (it goes with the filmed hand); the shelf running free
    into its detent is shown at 8 poses a second (held 3 frames). The cover is shown every frame."""
    out = []
    for f, r in enumerate(R):
        q = f if r['touching'] else f - (f % 3); out.append(dict(xs=r['xs'], xsh=R[q]['xsh']))
    return out
# ---------- sound (all handmade; ledgered) ----------
def sound(R, contacts, log, path):
    sr = 48000; n = int(sr * len(R) / 24); rng = np.random.default_rng(8); t = np.arange(n) / sr
    def band(x, lo, hi):
        X = np.fft.rfft(x); fq = np.fft.rfftfreq(len(x), 1 / sr); X[(fq < lo) | (fq > hi)] = 0; return np.fft.irfft(X, len(x))
    room = band(rng.standard_normal(n), 60, 900) * 0.012 + band(rng.standard_normal(n), 900, 5000) * 0.003       # paper-room tone, never repeats
    ft = np.arange(len(R)) / 24.0
    v = np.interp(t, ft, [abs(r['vs']) for r in R]); vsh = np.interp(t, ft, [abs(r['vsh']) for r in R])
    rum = band(rng.standard_normal(n), 35, 170); rum /= np.abs(rum).max(); grit = band(rng.standard_normal(n), 400, 2200); grit /= np.abs(grit).max()
    out = room + rum * np.clip(v / 250.0, 0, 1) ** 0.6 * 0.5 + grit * np.clip(v / 250.0, 0, 1) * 0.05
    scr = band(rng.standard_normal(n), 250, 1800); scr /= np.abs(scr).max()
    out += scr * np.clip(vsh / 300.0, 0, 1) * 0.22 + rum * np.clip(vsh / 300.0, 0, 1) * 0.25
    def hit(t0, amp, f0, dec, noise=0.3):
        i = int(t0 * sr); m = min(n - i, int(sr * 0.6)); tt = np.arange(m) / sr
        out[i:i + m] += amp * (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt / dec) + noise * rng.standard_normal(m) * np.exp(-tt / 0.012))
    for cnt in contacts: hit(cnt['t'], min(0.8, 0.25 + cnt['speed'] / 80.0), 92.0, 0.07)                      # knock at each rebound contact, scaled by impact speed
    for l in log:
        if l.get('event') == 'reconfigure': hit(l['t'] + 0.12, 0.25, 140.0, 0.035, 0.6)                          # the shelf snapping into each slot
    pk = [r['f'] for r in R if r['xs'] > engine.PARK]; 
    if pk: hit(pk[0] / 24.0, 0.45, 70.0, 0.12, 0.15)                                                             # soft stop at the park
    out = np.clip(out, -0.98, 0.98); fade = np.minimum(1, np.arange(n) / (0.02 * sr)); out *= fade
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype('<i2').tobytes()); w.close()
    return out, sr
def strip(frames, path, cols, tw=240):
    rows = (len(frames) + cols - 1) // cols; sh = Image.new('RGB', (cols * tw, rows * tw), stage.PAPER)
    for i, f in enumerate(frames): sh.paste(f.resize((tw, tw), Image.LANCZOS), ((i % cols) * tw, (i // cols) * tw))
    sh.save(path, quality=88)
def main():
    global SHELF
    SHELF = shelf_rgba(); sc = score.run()
    sim = engine.simulate('move_shelf'); R, T = sim['rows'], sim['timeline']; Dp = displayed(R, T)
    proofs = dict(); absent = []; frames = {}
    tmp = os.path.join(SRC, 'render'); os.makedirs(tmp, exist_ok=True)
    for f, row in enumerate(T):
        im = draw_frame(row, row['station'], Dp[f]['xs'], Dp[f]['xsh'])
        S = Dp[f]['xs'] / 190.0
        if S > 0: 
            rep = stage.absence_report(im, STATIONS[row['station']], min(S, 1.0)); absent.append(dict(f=f, shutter=round(S, 4), **rep))
        im.save(os.path.join(tmp, '%04d.png' % f))
        if f % 4 == 0: im.resize((480, 480), Image.LANCZOS).save(os.path.join(FR, 'run_%04d.jpg' % f), quality=85)
        if f % 8 == 0: frames[f] = im.copy()
    strip([frames[k] for k in sorted(frames)], os.path.join(CELL, 'sheet.jpg'), 8, 240)
    strip([frames[k] for k in sorted(frames)], os.path.join(CELL, 'frames-run', 'thumb240.jpg'), 8, 240)
    wav = os.path.join(SRC, 'room.wav'); snd, sr = sound(R, sim['contacts'], sim['log'], wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', os.path.join(tmp, '%04d.png'), '-i', wav, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', os.path.join(CELL, 'clip.mp4')], check=True)
    # ---------- control: shelf not moved (isolated run) ----------
    ctl = engine.simulate('leave_shelf'); RC = ctl['rows']; DC = displayed(RC, T)
    cuts = [next(f for f, r in enumerate(T) if r['shot'] == k) for k in (1, 2, 3, 4, 5)]
    ci = list(range(cuts[3], 312, 10))
    cs = [draw_frame(T[f], T[f]['station'], DC[f]['xs'], DC[f]['xsh']) for f in ci]
    fs = [draw_frame(T[f], T[f]['station'], Dp[f]['xs'], Dp[f]['xsh']) for f in ci]
    strip(fs + cs, os.path.join(CELL, 'control_strip.jpg'), len(cs), 200)
    # ---------- damping split: three presets of the park detent, whole disc in view, same frames ----------
    sims = dict(film=sim, loose=engine.simulate('move_shelf', 'loose'), heavy=engine.simulate('move_shelf', 'heavy'))
    pk = next(r['f'] for r in R if r['xs'] > engine.PARK - 25); idx = [f for f in range(pk - 3, pk + 36, 3) if f < 312]; tiles = []
    cs_ = stage.cam(-110.0, 150.0, 1300.0)                                    # a proof-only station on the parked disc (not used in the film)
    for name in ('heavy', 'film', 'loose'):
        RR = sims[name]['rows']
        for f in idx:
            STATIONS['_SPLIT'] = cs_; t = draw_frame(T[f], '_SPLIT', RR[f]['xs'], RR[f]['xsh'], with_boy=False)
            x, _ = stage.project((stage.OP['c'][0] - engine.PARK - stage.OP['rx'] - 1.5, 0), cs_); ImageDraw.Draw(t).line([x, 0, x, 960], fill=stage.OCHRE, width=5)   # proof mark: where the disc's left edge rests when parked
            tiles.append(t)
    del STATIONS['_SPLIT']; strip(tiles, os.path.join(CELL, 'damping_split.jpg'), len(idx), 200)
    def overs(RR):
        x = np.array([r['xs'] for r in RR]) - engine.PARK; sg = np.sign(x[np.abs(x) > 0.15]); return int((np.diff(sg) != 0).sum()), float(x.max())
    # ---------- measurements ----------
    hand = np.array([r['hand'][0] for r in R]); xs = np.array([r['xs'] for r in R]); ke = np.array([r['ke'] for r in R])
    def lag(a, b):
        h0 = hand[a]; hf = next(f for f in range(a, b) if h0 - hand[f] > 0.5); sf = next(f for f in range(a, b) if xs[f] - xs[a] > 0.5); return dict(hand_first_moves=hf, shutter_first_moves=sf, lag_frames=sf - hf)
    stop = max(f for f in range(1, len(T)) if abs(hand[f] - hand[f - 1]) > 1e-6 and T[f]['grip'] and T[f]['grip'] == T[f - 1]['grip'] and T[f]['off'] == T[f - 1]['off'])
    xsh = np.array([r['xsh'] for r in R]); touch = np.array([r['touching'] for r in R])
    def shelf_lag(a, b):
        hf = next(f for f in range(a, b) if R[f]['touching']); sf = next(f for f in range(a, b) if xsh[f] - xsh[a] > 0.5); return dict(palm_reaches_shelf=hf, shelf_first_moves=sf, lag_frames=sf - hf)
    proofs['B41'] = dict(lag_push1=lag(cuts[1], cuts[2]), lag_opening_push=lag(cuts[3], 300), shelf_pushes=[shelf_lag(a, a + 35) for a in range(cuts[2], cuts[2] + 140, 35)],
                         shelf_px_moved_with_palm_on_it=float(sum(abs(xsh[f] - xsh[f - 1]) for f in range(1, len(R)) if touch[f])), shelf_px_moved_total=float(xsh[-1]),
                         shelf_px_moved_free_into_detents=float(sum(abs(xsh[f] - xsh[f - 1]) for f in range(1, len(R)) if not touch[f])),
                         max_palm_past_shelf_edge_px=float(max(-r['hand_to_shelf'] for r in R if r['touching'])),
                         park_presets={k: dict(zero_crossings_about_park=overs(v['rows'])[0], peak_past_park_px=overs(v['rows'])[1]) for k, v in sims.items()},
                         hands_stop_frame=int(stop), ke_peak=float(ke.max()),
                         ke_2s_after_stop=float(ke[min(len(ke) - 1, stop + 48):].max()), ke_ratio=float(ke[min(len(ke) - 1, stop + 48):].max() / ke.max()),
                         min_gap_px=float(min(r['gap'] for r in R)), push1_max_px=float(xs[cuts[1]:cuts[2]].max()), push1_end_px=float(xs[cuts[2] - 1]),
                         park_peak=float(xs.max() / 190), end_shutter=float(xs[-1] / 190), overshoots=int(sum(1 for i in range(1, len(xs) - 1) if xs[i] > 285.2 and xs[i] >= xs[i - 1] and xs[i] > xs[i + 1])),
                         contacts=[dict(frame=c['frame'], speed=round(c['speed'], 1)) for c in sim['contacts']])
    proofs['S203'] = dict(module_collisions=sim['log'][-1]['module_collisions'], blocked_request=[l for l in sim['log'] if l.get('result') == 'CONFLICT'],
                          control_end_shutter=float(RC[-1]['xs'] / 190), control_max_shutter=float(max(r['xs'] for r in RC) / 190), film_end_shutter=float(xs[-1] / 190))
    fin = all(np.isfinite([r['xs'], r['xsh'], r['vs'], r['vsh'], r['hand'][0], r['hand'][1]]).all() for r in R)
    ids = {n['id'] for n in SCENE['nodes']} | {'room'}; parents_ok = all(n['parent'] in ids for n in SCENE['nodes'])
    cams = {}
    for f, row in enumerate(T): cams.setdefault(row['shot'], set()).add(row['station'])
    locked = all(len(v) == 1 for v in cams.values())
    # planted feet, measured on screen: the boy alone is placed by the same call the film uses; the lowest opaque row of his cut-out is compared
    # with the floor line y=310 projected at his depth; reported in body lengths (his cut-out's own height on screen), for every film frame.
    feet = []
    for f, row in enumerate(T):
        c = STATIONS[row['station']]; rgba, t = boy_rgba(row['src']); x0, y0, x1, y1 = t['bbox']; k = engine.K
        L = Image.new('RGBA', (W, H + 400), (0, 0, 0, 0)); cc = dict(c); cc['cy'] = c['cy'] + 0.0
        stage.place(L, rgba, (engine.X0 + row['off'] + k * x0 / 2.0, 310.0 - (t['foot_contact_y'] - y1 / 2.0) * k), (y1 - y0) / 2.0 * k, c, D_BOY, anchor=(0.0, 1.0))
        al = np.asarray(L)[..., 3] > 128; ysr = np.where(al.any(1))[0]; floor = stage.project((0, 310.0), c, D_BOY)[1]
        feet.append(dict(f=f, src=row['src'], foot_bottom_screen_y=int(ysr.max()) + 1, floor_screen_y=round(floor, 2), body_px=int(ysr.max() - ysr.min() + 1), dist_body_lengths=round(abs(ysr.max() + 1 - floor) / (ysr.max() - ysr.min() + 1), 5)))
    json.dump(feet, open(os.path.join(CELL, 'feet.json'), 'w'))
    hold0 = next(f for f in range(len(T)) if all(T[g]['src'] == T[-1]['src'] and T[g]['off'] == T[-1]['off'] for g in range(f, len(T))))
    last = [np.asarray(Image.open(os.path.join(tmp, '%04d.png' % f)).convert('L')).astype(int) for f in range(hold0, 312)]
    chg = [int(np.abs(a - last[-1]).max()) for a in last]; still_from = hold0 + next(i for i in range(len(chg)) if max(chg[i:]) == 0)
    bh = [fe['body_px'] for fe, r in zip(feet, T) if r['station'] == 'MEDIUM']
    proofs['B114'] = dict(all_transforms_finite=bool(fin), every_part_keeps_parent=bool(parents_ok), camera_locked_per_shot=bool(locked), stations={k: v for k, v in STATIONS.items()},
                          feet_max_dist_body_lengths=max(fe['dist_body_lengths'] for fe in feet), feet_mean_dist_body_lengths=float(np.mean([fe['dist_body_lengths'] for fe in feet])), feet_per_frame='feet.json',
                          boy_px_tall_medium=[int(min(bh)), int(max(bh))], boy_pose_hold_starts=hold0, boy_pose_hold_frames=312 - hold0, whole_frame_still_from=still_from, whole_frame_still_frames=312 - still_from,
                          cover_last_moves_frame=int(max(f for f in range(1, 312) if abs(xs[f] - xs[f - 1]) > 0.05)), shot_cuts=cuts,
                          pose_ops=sorted({r['op'] for r in T}))
    proofs['S061'] = dict(enumerated=sc['enumerated'], admissible=sc['admissible'], built=sc['built'], quatrain=sc['quatrain'], seed=sc['seed'], rank_of_built=sc['built_score']['rank'], finding=sc['finding'])
    proofs['stage'] = dict(frames_with_any_opening_uncovered=sum(1 for a in absent if a['opening_px'] > 0), max_not_paper_px=max(a['not_paper_px'] for a in absent), frames_failing=[a['f'] for a in absent if a['not_paper_px'] > 0][:20])
    # sound: measured only
    seg = snd.reshape(-1)[: len(snd) // 4800 * 4800].reshape(-1, 4800); rms = np.sqrt((seg ** 2).mean(1))
    proofs['sound'] = dict(duration_s=len(snd) / sr, min_100ms_rms=float(rms.min()), silent_100ms_windows=int((rms < 1e-4).sum()), peak=float(np.abs(snd).max()),
                           note='all handmade (numpy noise bands and damped sines driven by the simulation); the clip sound of 46874a7c was not used: index speech_band 0.314, speech not ruled out; unknown')
    json.dump(proofs, open(os.path.join(CELL, 'proofs.json'), 'w'), indent=1)
    json.dump(dict(policy_film=sim['log'], policy_control=ctl['log'], slots=engine.SLOTS, modules=engine.MODULES), open(os.path.join(CELL, 'engine_log.json'), 'w'), indent=1)
    json.dump(dict(stations={k: v for k, v in STATIONS.items()}, depths=dict(shelf=D_SHELF, boy=D_BOY), note='WIDE medium-wide on the whole rail; MEDIUM on the boy; CLOSE is the nearest station the stage allows (D_MIN = 1000)',
                   scene_graph=SCENE, cuts=cuts, timeline=[dict(f=f, **{k: (v if not isinstance(v, float) else round(v, 2)) for k, v in r.items()}, shutter=round(Dp[f]['xs'] / 190, 4), shelf_px=round(Dp[f]['xsh'], 1)) for f, r in enumerate(T)],
                   handoff=dict(shutter=round(float(xs[-1] / 190), 4), opening='empty', shelf_slot='L5 (world x -279..-209)', boy='source frame 244 held, feet on y=310 at d=14, world x about %.0f..%.0f (right edge left of the opening, which starts at x=97.5), 216 world px tall scale (K=1.2)' % (engine.X0 + engine.K * TR['244']['bbox'][0] / 2, engine.X0 + engine.K * TR['244']['bbox'][2] / 2), rail='ink line y=230 from x=-309 to 268 with slot ticks: drawn by cells/room/build/render.py draw_frame')),
              open(os.path.join(CELL, 'stations.json'), 'w'), indent=1)
    print(json.dumps(proofs, indent=1))
if __name__ == '__main__': main()
