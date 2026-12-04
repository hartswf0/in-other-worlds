#!/usr/bin/env python3
"""S217: sweep turn angle x launch speed, classify every run against the precommitted classes, flag anything OUTSIDE."""
import json, os, sys, time, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sim
CELL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
prior = json.load(open(os.path.join(CELL, 'prior_option_space.json')))
def classify(s, edge):
    """s = compressed region sequence, edge = exit edge or None."""
    if edge is None: return 'OUTSIDE', 'did not leave the frame within tmax'
    if 'L' not in s: return 'P1', ''
    nL = s.count('L'); nRP = s.count('RP')
    if re.fullmatch(r'DLD[DP]*', s): return 'P6', ''
    if re.fullmatch(r'DLR(PR)*P?', s) or re.fullmatch(r'DLRP(RP)*R?', s):
        if nRP >= 3: return 'P5', ''
        return ('P2' if edge == 'bottom' else 'P3'), ''
    if re.fullmatch(r'DLRLDP?', s): return 'P4', ''
    if 'PD' in s and nL == 1 and re.fullmatch(r'DLR[PR]*PD[DP]*', s): return 'P7', ''
    if 'PD' in s and nL > 1 and re.search(r'PD.*L', s): return 'P8', ''
    return 'OUTSIDE', 'sequence matched no precommitted rule'
if __name__ == '__main__':
    t0 = time.time(); runs = []
    for th in range(0, 360, 5):
        for sp in range(150, 451, 25):
            tr, edge = sim.run(th, sim.launch(sp)); s = sim.seq(tr); c, why = classify(s, edge)
            lens_t = sum(1 for r in tr if r[5] == 'L') * sim.DT
            runs.append({'theta': th, 'speed': sp, 'seq': s, 'exit': edge, 't_end': round(tr[-1][0], 3), 'lens_s': round(lens_t, 3), 'class': c, 'why': why})
    counts = {}
    for r in runs: counts[r['class']] = counts.get(r['class'], 0) + 1
    log = {'scion': 'S217', 'sweep_started_unix': t0, 'sweep_started_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t0)),
           'prior_sha256_of_content': prior['sha256_of_content'], 'prior_written_unix': prior['written_unix'],
           'prior_before_sweep': prior['written_unix'] < t0, 'n_runs': len(runs), 'n_classified': sum(1 for r in runs if r['class']),
           'counts': counts, 'outside': [r for r in runs if r['class'] == 'OUTSIDE'], 'runs': runs}
    json.dump(log, open(os.path.join(CELL, 'sweep_log.json'), 'w'), indent=0)
    print(counts, 'prior_before_sweep', log['prior_before_sweep'])
    seqs = {}
    for r in log['outside']: seqs.setdefault(r['seq'] + '|' + str(r['exit']), []).append((r['theta'], r['speed']))
    for k, v in seqs.items(): print(k, len(v), v[:8])
    import collections
    for sp in (275,):
        print([(r['theta'], r['class'], r['seq'], r['exit'], r['t_end']) for r in runs if r['speed'] == sp])
