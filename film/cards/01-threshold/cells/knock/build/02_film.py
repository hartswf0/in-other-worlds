#!/usr/bin/env python3
"""Cell KNOCK, 0:00-0:12. Executes the world (contract methods + collider), builds the exposure sheet
(12 poses/s on 24 fps) from what was executed, renders the frames from that sheet, synthesises the sound
from the same trace, and writes scene.mp4 + trace.json. Rerunnable: python3 build/02_film.py
"""
import json, math, os, subprocess, wave
import cv2, numpy as np
import world as w

CELL = w.CELL
SRC = os.path.normpath(os.path.join(CELL, '..', '..', 'sources', 'knock'))
OUT = os.path.join(SRC, 'frames-out'); os.makedirs(OUT, exist_ok=True)
NE = 144; FPS = 24
ease = lambda u: u * u * (3 - 2 * u)
lp = lambda a, b, u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def keyed(keys, e, eased=True):
    for (e0, v0), (e1, v1) in zip(keys, keys[1:]):
        if e0 <= e <= e1:
            u = 0 if e1 == e0 else (e - e0) / (e1 - e0)
            return v0 + (v1 - v0) * (ease(u) if eased else u)
    return keys[-1][1]


def main():
    W = w.World()
    rest = {'torso': -2.0, 'neck': -9.0, 'elev': -4.0, 'flex': -10.0, 'profile': 'fist'}
    W.move(rest)
    h0 = W.hash(); disc_sha0 = W.disc_sha()
    base = {'torso': 0.5, 'neck': 5.0, 'elev': 0.0, 'flex': 0.0, 'profile': 'fist'}

    # ---- execute the mechanics (S224) on the live world; the film is drawn from these results ----
    K = [W.knock('man', 'disc', 118.0, 'fist', base, windup=110),
         W.knock('man', 'disc', 97.0, 'fist', base, windup=95),
         W.knock('man', 'disc', 64.0, 'flat', base, windup=160)]
    for k in K: assert k['result'] == 'stopped_at_edge', k['result']
    n3 = (math.cos(math.radians(64.0)), math.sin(math.radians(64.0)))

    def planted(torso, neck):
        """Hand stays on the contact; if the turned hand would enter the disc it is backed off 1 px at a time."""
        for back in range(0, 40):
            tp = (K[2]['contact_tip'][0] + back * n3[0], K[2]['contact_tip'][1] + back * n3[1])
            q = w.ik({'torso': torso, 'neck': neck, 'elev': 0, 'flex': 0, 'profile': 'flat'}, tp)
            if sum(W.overlap(q, parts=('upper', 'forearm'))[0].values()) == 0: return q
        return q

    # ---- the lean: head brought to the edge until the collider stops it (4th enforced encounter) ----
    lean_n = 5.0; blocked_neck = None
    while lean_n < 15.0:
        q = planted(0.5, lean_n + 0.25)
        tot, where = W.overlap(q)
        if sum(tot.values()) > 0:
            blocked_neck = {'attempted': {'torso': 0.5, 'neck': lean_n + 0.25}, 'would_overlap_px': tot, 'overlap_centroid': where}; break
        lean_n += 0.25
    lean_t = 0.5; blocked_lean = None
    while lean_t < 7.0:
        q = planted(lean_t + 0.1, lean_n)
        tot, where = W.overlap(q)
        if sum(tot.values()) > 0:
            blocked_lean = {'attempted': {'torso': lean_t + 0.1, 'neck': lean_n}, 'would_overlap_px': tot, 'overlap_centroid': where}; break
        lean_t = round(lean_t + 0.1, 3)
    q_lean = planted(lean_t, lean_n)
    Ms, _, _ = w.transforms(q_lean)
    hm = w.raster('head', Ms['head'], 'wide')[..., 3] > 0
    ys, xs = np.nonzero(hm); d = np.hypot(xs - w.DISC_C[0], ys - w.DISC_C[1]); i = int(np.argmin(d))
    lean_rec = {'action': 'lean head to the edge (torso then neck advanced in 0.1/0.25 degree steps)', 'clamped': {'torso': lean_t, 'neck': lean_n},
                'failed_traversal_torso': blocked_lean, 'failed_traversal_neck': blocked_neck,
                'collision_point': [int(xs[i]), int(ys[i])], 'gap_to_boundary_px': float(d[i] - w.DISC_R)}
    # ---- the refusal the film rests on: enter(man, disc) ----
    h_before_enter = W.hash()
    ENTER = W.enter('man', 'disc')
    assert ENTER['result'] == 'refused' and W.hash() == h_before_enter

    # ---- exposure sheet ----
    torso_k = [(0, -2), (8, -2), (16, 0.5), (87, 0.5), (97, lean_t), (112, lean_t), (118, -1), (131, -1), (135, -2), (143, -2)]
    neck_k = [(0, -9), (8, -9), (16, 5), (87, 5), (97, lean_n), (112, lean_n), (118, 0), (131, 0), (136, -11), (143, -11)]
    tip_of = lambda p: w.transforms(p)[1]['tip']
    out = lambda k, d: (k['contact_tip'][0] + d * math.cos(math.radians(k['argument']['point_deg'])),
                        k['contact_tip'][1] + d * math.sin(math.radians(k['argument']['point_deg'])))
    A = [k['windup_point'] for k in K]
    Aback = [(A[i][0] + 10 * math.cos(math.radians(K[i]['argument']['point_deg'])), A[i][1] + 10 * math.sin(math.radians(K[i]['argument']['point_deg']))) for i in range(3)]
    sheet = []; prev = dict(rest); notes = {}
    for e in range(NE):
        to = keyed(torso_k, e); ne = keyed(neck_k, e)
        b = {'torso': to, 'neck': ne, 'elev': 0, 'flex': 0, 'profile': 'fist'}
        cam = 'close' if 47 <= e <= 66 else 'wide'
        if e <= 13: p = dict(b, elev=-4, flex=-10); act = 'stands; attends' if e < 8 else 'head lifts to the black edge'
        elif e <= 16: u = ease((e - 13) / 3); p = dict(b, elev=-4 - 7 * u, flex=-10 + 5 * u); act = 'anticipation: arm drops back'
        elif e <= 27:
            if e == 17: t0 = tip_of(prev)
            u = ease((e - 16) / 11); p = w.ik(b, lp(lp(t0, (380, 870), u), lp((380, 870), A[0], u), u)); act = 'raises fist'
        elif e <= 31: p = w.ik(b, lp(A[0], Aback[0], ease((e - 27) / 4))); act = 'wind-up'
        elif e == 32: p = w.ik(b, lp(Aback[0], K[0]['contact_tip'], 0.55)); act = 'strike'
        elif e <= 40: p = dict(K[0]['contact_pose'], torso=to, neck=ne); act = 'KNOCK 1: stopped at the edge' if e == 33 else 'holds on the edge'
        elif e <= 46: p = w.ik(b, lp(K[0]['contact_tip'], A[1], ease((e - 40) / 6))); act = 'draws back to another place'
        elif e <= 50: p = w.ik(b, lp(A[1], Aback[1], ease((e - 46) / 4))); act = 'wind-up (close station)'
        elif e == 51: p = w.ik(b, lp(Aback[1], K[1]['contact_tip'], 0.55)); act = 'strike'
        elif e <= 62: p = dict(K[1]['contact_pose'], torso=to, neck=ne); act = 'KNOCK 2: stopped at the edge' if e == 52 else 'holds on the edge'
        elif e <= 66: p = w.ik(b, lp(K[1]['contact_tip'], out(K[1], 14), ease((e - 62) / 4))); act = 'eases the fist off'
        elif e <= 69:
            if e == 67: t0 = tip_of(prev)
            p = w.ik(b, lp(t0, (372, 806), ease((e - 66) / 3))); act = 'draws the arm down'
        elif e == 70: p = w.ik(dict(b, profile='flat'), (452, 792)); act = 'opens the hand (replacement profile)'
        elif e <= 78:
            if e == 71: t0 = tip_of(prev)
            p = w.ik(dict(b, profile='flat'), lp(t0, A[2], ease((e - 70) / 8))); act = 'reaches with the flat hand'
        elif e <= 80: p = w.ik(dict(b, profile='flat'), lp(A[2], Aback[2], ease((e - 78) / 2))); act = 'wind-up'
        elif e == 81: p = w.ik(dict(b, profile='flat'), lp(Aback[2], K[2]['contact_tip'], 0.55)); act = 'slap'
        elif e <= 118:
            p = planted(to, ne)
            act = ('KNOCK 3: flat hand stopped at the edge' if e == 82 else 'hand stays on the edge' if e < 88 else
                   'leans his head to it' if e < 98 else 'listens; nothing' if e <= 112 else 'head comes away')
        elif e <= 121: p = w.ik(dict(b, profile='flat'), lp(K[2]['contact_tip'], out(K[2], 46), ease((e - 118) / 3))); act = 'hand comes off'
        elif e <= 128:
            if e == 122: t0 = tip_of(prev); hang = tip_of(dict(b, profile='flat', elev=-13, flex=-3))
            u = (e - 121) / 7; p = w.ik(dict(b, profile='flat'), lp(t0, hang, u * u)); act = 'arm falls'
        elif e <= 131: u = ease((e - 128) / 3); p = dict(b, profile='flat', elev=-13 + 9 * u, flex=-3 - 5 * u); act = 'settles'
        else: p = dict(b, profile='flat', elev=-4, flex=-8); act = 'holds' if e > 136 else 'head sinks'
        p['torso'] = to; p['neck'] = ne
        q, res = W.move(p)
        sheet.append({'e': e, 'cam': cam, 'pose': q, 'move': res, 'act': act}); prev = q

    # ---- render from the sheet ----
    bgs = {c: w.background(c) for c in w.CAMS}
    dms = {c: w.disc_mask(c) for c in w.CAMS}
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '960x960', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', os.path.join(SRC, 'video.mp4')], stdin=subprocess.PIPE)
    trace = []
    for s in sheet:
        img, mattes, pts, gaps = w.render(s['pose'], s['cam'], bgs[s['cam']])
        if s['cam'] == 'wide': mw = mattes
        else: mw = {k: v[..., 3] > 0 for k, v in w.layers(s['pose'], 'wide')[0].items()}
        union = np.zeros((960, 960), np.uint8)
        for m in mw.values(): union |= m.astype(np.uint8)
        ncomp = cv2.connectedComponents(union, connectivity=8)[0] - 1
        fd_cam = int((mattes['forearm'] & dms[s['cam']]).sum())
        rec = {'e': s['e'], 'frames': [2 * s['e'], 2 * s['e'] + 1], 't': round(s['e'] / 12, 4), 'camera': s['cam'], 'act': s['act'],
               'pose': {k: (round(v, 3) if not isinstance(v, str) else v) for k, v in s['pose'].items()}, 'move': s['move'],
               'forearm_matte_in_disc_px': {'wide': int((mw['forearm'] & dms['wide']).sum()), 'camera_raster': fd_cam},
               'body_matte_in_disc_px': {'wide': int(sum((m & dms['wide']).sum() for m in mw.values())),
                                         'camera_raster': int(sum((m & dms[s['cam']]).sum() for m in mattes.values()))},
               'joint_gap_px': {k: round(v, 9) for k, v in gaps.items()}, 'support_point': [round(pts['support'][0], 6), round(pts['support'][1], 6)],
               'matte_components': int(ncomp), 'forearm_matte_px_wide': int(mw['forearm'].sum())}
        trace.append(rec)
        cv2.imwrite(os.path.join(OUT, f"e_{s['e']:03d}.png"), img)
        enc.stdin.write(img.tobytes()); enc.stdin.write(img.tobytes())
    enc.stdin.close(); enc.wait()

    # reusable layers for the editor: the man alone, with alpha, in the first and last pose (wide station)
    for name, e in (('man_rest_e000', 0), ('man_hold_e143', 143), ('man_knock1_e033', 33), ('man_knock3_e082', 82), ('man_lean_e100', 100)):
        ls = w.layers(sheet[e]['pose'], 'wide')[0]
        body = np.zeros((960, 960, 4), np.float32)
        for part in ('head', 'torso', 'upper', 'forearm'):
            l = ls[part]; body = l + body * (1 - l[..., 3:4] / 255.0)
        a = np.maximum(body[..., 3:4], 1e-6) / 255.0
        cv2.imwrite(os.path.join(CELL, 'layers', name + '.png'), np.clip(np.dstack([body[..., :3] / a, body[..., 3]]), 0, 255).astype(np.uint8))

    # ---- sound, driven by the same trace ----
    sr = 48000; N = 12 * sr; rng = np.random.default_rng(1941)
    mix = np.zeros(N)
    # FORAGED bed: the quietest stretch of the optical track of Let Yourself Go (1940), clip 46874a7c, 8.00-8.75 s
    wav = os.path.join(SRC, 'src', '46874a7c.wav')
    if not os.path.exists(wav):
        os.makedirs(os.path.dirname(wav), exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/home/user/hartswf0/cineosis-lab/lab/clips/46874a7c-ade8-50d9-bc08-229951262a4b.mp4', '-ac', '1', '-ar', '48000', wav], check=True)
    f = wave.open(wav); x = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16) / 32768.0
    seg = x[int(8.0 * sr):int(8.75 * sr)]; xf = int(0.06 * sr); bed = np.zeros(N + len(seg)); pos = 0
    ramp = np.linspace(0, 1, xf); sgw = seg.copy(); sgw[:xf] *= ramp; sgw[-xf:] *= ramp[::-1]
    while pos < N: bed[pos:pos + len(seg)] += sgw; pos += len(seg) - xf
    bed = bed[:N]; hiss_src_rms = float(np.sqrt((seg ** 2).mean()))
    bed *= (10 ** (-46 / 20)) / max(1e-9, np.sqrt((bed ** 2).mean()))
    mix += bed

    def resonator(burst, f0, tau, dur=0.35):
        t = np.arange(int(dur * sr)) / sr
        return np.convolve(burst, np.exp(-t / tau) * np.sin(2 * np.pi * f0 * t))

    def knock_sound(flat=False):
        if not flat:
            n = int(0.004 * sr); b = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.0012 * sr))
            y = resonator(b, 88, 0.030) + 0.45 * resonator(b, 171, 0.014)
            tick = np.convolve(rng.standard_normal(int(0.002 * sr)), np.ones(24) / 24); y[:len(tick)] += 2.0 * tick
        else:
            n = int(0.014 * sr); b = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.004 * sr))
            y = 0.55 * resonator(b, 122, 0.020) + 0.25 * resonator(b, 260, 0.008)
            sl = np.convolve(b, np.ones(6) / 6); y[:len(sl)] += 1.6 * sl
        return y / np.abs(y).max()

    events = []
    for k, e, g in ((0, 33, 0.50), (1, 52, 0.62), (2, 82, 0.42)):
        y = knock_sound(flat=(k == 2)) * g; i0 = int(e / 12 * sr); mix[i0:i0 + len(y)] += y[:N - i0]
        events.append({'sound': 'dead knock' if k < 2 else 'flat-hand slap', 'frame': 2 * e, 't': e / 12, 'peak': g})
    # cloth: band-limited noise, one short swish per pose change, level from joint travel in that exposure
    noise = rng.standard_normal(N); F = np.fft.rfft(noise); fr = np.fft.rfftfreq(N, 1 / sr)
    F[(fr < 500) | (fr > 3200)] = 0; cloth = np.fft.irfft(F, N); cloth /= np.abs(cloth).max()
    env = np.zeros(N)
    for a, b in zip(sheet, sheet[1:]):
        pa, pb = a['pose'], b['pose']
        mv = abs(pb['elev'] - pa['elev']) + abs(pb['flex'] - pa['flex']) + 4 * abs(pb['torso'] - pa['torso']) + abs(pb['neck'] - pa['neck'])
        if mv > 0.01 and pa['profile'] == pb['profile']:
            i0 = int(b['e'] / 12 * sr); n = int(0.09 * sr); t = np.arange(n) / sr
            env[i0:i0 + n] += min(1.0, mv / 40.0) * np.exp(-t / 0.03) * (1 - np.exp(-t / 0.004))
    mix += 0.055 * cloth * env
    peak = float(np.abs(mix).max()); assert peak < 0.99
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    wf = wave.open(os.path.join(SRC, 'sound.wav'), 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(pcm.tobytes()); wf.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(SRC, 'video.mp4'), '-i', os.path.join(SRC, 'sound.wav'), '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '128k', '-ac', '2', '-shortest', '-movflags', '+faststart', os.path.join(CELL, 'scene.mp4')], check=True)
    subprocess.run(['cp', os.path.join(CELL, 'scene.mp4'), os.path.join(CELL, 'clip.mp4')], check=True)

    atlas = []
    for i, k in enumerate(K):
        atlas.append({'id': f'ENC-{i + 1}', 'world_version': W.VERSION, 'boundary': 'disc', 'boundary_hypothesis': 'the black edge is a door: a knock or a push gets a hand through',
                      'action': f"knock at rim {k['argument']['point_deg']} deg with {k['argument']['profile']}; hand driven {k['travelled_px']:.0f} px toward a point 60 px inside",
                      'collision_point': k['collision_point'], 'camera': 'close' if i == 1 else 'wide', 'exposure': [33, 52, 82][i], 'frame': [66, 104, 164][i],
                      'recorded_outcome': 'enforced: stopped at the edge, 0 px inside', 'gap_to_boundary_px': k['gap_to_boundary_px'],
                      'failed_traversal': k['failed_traversal'], 'kind': 'enforced'})
    atlas.append({'id': 'ENC-4', 'world_version': W.VERSION, 'boundary': 'disc', 'boundary_hypothesis': 'leaning in, the head can be put against or into the black',
                  'action': lean_rec['action'], 'collision_point': lean_rec['collision_point'], 'camera': 'wide', 'exposure': 97, 'frame': 194,
                  'recorded_outcome': 'enforced: head stopped at the edge', 'gap_to_boundary_px': lean_rec['gap_to_boundary_px'],
                  'failed_traversal': {'torso': lean_rec['failed_traversal_torso'], 'neck': lean_rec['failed_traversal_neck']}, 'clamped': lean_rec['clamped'], 'kind': 'enforced'})
    json.dump({'cell': 'knock', 'state_type': 'collision records (boundary atlas) + mechanic contract calls', 'world_version': W.VERSION,
               'stage': {'disc': {'c': w.DISC_C, 'r': w.DISC_R}, 'ring_apart': {'c': w.RING_APART, 'r': w.RING_R, 'stroke': w.STROKE},
                         'cameras': w.CAMS, 'puppet_scale': w.S, 'support_point_world': w.SUPPORT_W},
               'rig': {'L_upper_px': w.L1, 'L_forearm_px': w.L2, 'limits_deg': w.LIM, 'pins': w.PIN},
               'world_hash_initial': h0, 'world_hash_final': W.hash(), 'disc_mask_sha256_initial': disc_sha0, 'disc_mask_sha256_final': W.disc_sha(),
               'contract_calls': [{k: v for k, v in r.items() if k != 'failed_traversal'} for r in W.log if 'method' in r],
               'enter_call': ENTER, 'atlas': atlas, 'moves_rejected': [r for r in W.log if r.get('event') == 'move_rejected'],
               'exposure_sheet': trace,
               'sound': {'sample_rate': sr, 'events': events, 'hiss_bed': {'source': '46874a7c', 'source_clip_s': [8.0, 8.75], 'source_rms': hiss_src_rms, 'placed_rms_dbfs': -46, 'loop_crossfade_s': 0.06},
                         'cloth': 'band-limited noise 500-3200 Hz, one 90 ms swish per pose change, level from joint travel in the trace', 'mix_peak': peak}},
              open(os.path.join(CELL, 'trace.json'), 'w'), indent=1)
    print('knocks', [(k['collision_point'], round(k['gap_to_boundary_px'], 2), k['travelled_px']) for k in K])
    print('rejected at', [t['e'] for t in trace if t['move']=='rejected'], [k['result'] for k in K])
    print([(t['e'],t['pose']['elev'],t['pose']['flex']) for t in trace if t['e'] in (20,22,24,26,33,52,69,70,72,82)])
    print('lean', lean_rec['clamped'], lean_rec['collision_point'], 'enter', ENTER['result'], 'rejected moves', sum(1 for r in W.log if r.get('event') == 'move_rejected'))
    print('max forearm in disc', max(max(t['forearm_matte_in_disc_px'].values()) for t in trace), 'max body in disc', max(max(t['body_matte_in_disc_px'].values()) for t in trace))


if __name__ == '__main__':
    main()
