#!/usr/bin/env python3
"""Sound bed: classify cache clip sound for speech and choose a bed with none.
No trained speech detector is installed here (webrtcvad, torch, whisper absent; installing one was not permitted in this session),
so this is a handmade classifier on two classic speech features (Scheirer & Slaney 1997 family):
  voiced: share of 25 ms frames (among non-quiet ones) with a normalised autocorrelation peak >= 0.5 at a lag of 80-350 Hz, after 60-1000 Hz band-limiting
  syll:   share of the level envelope's modulation energy (0.5-20 Hz) that lies in 2-8 Hz (the syllable rate)
  runs:   number of separate voiced runs of 40-600 ms per second (speech alternates voiced/unvoiced a few times a second)
speech_score = voiced runs per second. Calibrated against the cache index's own 'speech' / 'sound' / 'music' labels, which are index heuristics, not ground truth.
Decoding with ffmpeg only. Writes sources/round/bed_choice.json. Run: python3 build/bed.py"""
import os, sys, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = os.path.dirname(HERE); CARD = os.path.dirname(os.path.dirname(CELL))
SRC = os.path.join(CARD, 'sources', 'round'); SR = 16000

def decode(path, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss)]
    if t is not None: cmd += ['-t', str(t)]
    cmd += ['-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).astype(np.float64)

def features(x):
    if len(x) < SR * 2: return None
    # band-limit 60-1000 Hz by FFT mask (pitch range and first harmonics)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1.0 / SR); X[(fr < 60) | (fr > 1000)] = 0; xb = np.fft.irfft(X, len(x))
    n = int(0.025 * SR); hop = int(0.010 * SR); lo = SR // 350; hi = SR // 80
    idx = np.arange(0, len(x) - 2 * n, hop)
    en = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in idx]); db = 20 * np.log10(np.maximum(en, 1e-7))
    loud = db > max(db.max() - 35, -60)
    voiced = np.zeros(len(idx), bool); f0 = np.zeros(len(idx))
    for k, i in enumerate(idx):
        if not loud[k]: continue
        a = xb[i:i + n]; e0 = (a * a).sum()
        if e0 < 1e-10: continue
        best = 0; bl = 0
        for lag in range(lo, hi):
            b = xb[i + lag:i + lag + n]; c = (a * b).sum() / np.sqrt(e0 * (b * b).sum() + 1e-12)
            if c > best: best = c; bl = lag
        if best >= 0.5: voiced[k] = True; f0[k] = SR / bl
    # voiced runs
    runs = []; r = 0
    for v in voiced:
        if v: r += 1
        else:
            if r: runs.append(r)
            r = 0
    if r: runs.append(r)
    dur = len(x) / SR
    speechlike = sum(1 for r in runs if 4 <= r <= 60) / dur
    env = db - db.mean(); E = np.abs(np.fft.rfft(env * np.hanning(len(env)))) ** 2; ef = np.fft.rfftfreq(len(env), 0.010)
    syll = float(E[(ef >= 2) & (ef <= 8)].sum() / max(1e-12, E[(ef >= 0.5) & (ef <= 20)].sum()))
    return dict(voiced=float(voiced.sum() / max(1, loud.sum())), voiced_runs_per_s=float(speechlike), longest_voiced_run_s=float(max(runs) * 0.010) if runs else 0.0,
                syll=syll, rms_db=float(20 * np.log10(max(1e-9, np.sqrt((x ** 2).mean())))), quiet_share=float(1 - loud.mean()),
                level_range_db=float(np.percentile(db, 95) - np.percentile(db, 5)))

def main():
    index = json.load(open('/home/user/bolas/tools/allways-forage/index.json'))
    clips = [i for i in index if (i.get('media') or {}).get('clip') and (i.get('audio') or {}).get('has_audio') and i['audio'].get('kind') in ('speech', 'sound', 'music')]
    out_path = os.path.join(SRC, 'bed_choice.json'); rows = []
    if os.path.exists(out_path) and '--rescan' not in sys.argv: rows = json.load(open(out_path))['all']     # the scan takes about 80 s; reuse unless --rescan
    for it in ([] if rows else clips):
        x = decode(it['media']['clip'], 3, 11.2)
        f = features(x)
        if f: rows.append(dict(id=it['id'], title=it.get('title'), year=it.get('year'), page=it.get('page'), start=it.get('start'), end=it.get('end'), kind=it['audio']['kind'], path=it['media']['clip'], **f))
    sp = [r['voiced_runs_per_s'] for r in rows if r['kind'] == 'speech']; ns = [r['voiced_runs_per_s'] for r in rows if r['kind'] != 'speech']
    calib = dict(n_speech_labelled=len(sp), n_other=len(ns), speech_median=float(np.median(sp)), speech_p10=float(np.percentile(sp, 10)), other_median=float(np.median(ns)), other_p90=float(np.percentile(ns, 90)),
                 threshold=0.5, speech_labelled_over_threshold=float(np.mean(np.array(sp) > 0.5)), other_over_threshold=float(np.mean(np.array(ns) > 0.5)))
    old = next(r for r in rows if r['id'].startswith('e3bb83b5'))
    hand = features(decode([i for i in index if i['id'].startswith('c3c494ef')][0]['media']['clip'], 0, 11.2))
    # bed rule: long enough for 11 s from 3 s in; almost no voiced frames; under one speech-like voiced run per 5 s; steady level. Least voiced wins.
    cand = [r for r in rows if (r['end'] - r['start']) >= 14.5 and r['voiced'] < 0.10 and r['voiced_runs_per_s'] < 0.2 and r['level_range_db'] < 10]
    cand.sort(key=lambda r: r['voiced'])
    calib['note'] = 'the feature does not separate the index labels (most cache clips carry narration or music whatever their label); the bed is chosen on the absolute values, not on the threshold'
    json.dump(dict(method=__doc__, calibration=calib, previous_bed=old, caught_mapping_own_track=hand, candidates=cand[:12], chosen=cand[0] if cand else None, all=rows),
              open(os.path.join(SRC, 'bed_choice.json'), 'w'), indent=1)
    print(json.dumps(calib, indent=1)); print('old', old); print('hand', hand)
    for c in cand[:12]: print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items() if k not in ('path', 'page')})

if __name__ == '__main__':
    main()
