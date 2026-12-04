"""S102: declared seed sweep. The field fixes the amplitude by index; the seed draws sign, direction and size in [mag_lo,1] per launch.
Sweep seeds 1..400 and take the FIRST whose realised second moments (over the frames t0..reunion) of displacement and of rotation
both rise strictly with index. Writes score.json (the frozen parameters of this cell) and the sweep table."""
from score import *
def moments(p):
    Fr = reunion_frame(p); D = np.zeros(p['n_instances']); R = np.zeros(p['n_instances']); n = 0
    for f in range(p['t0'], Fr + 1):
        tau = (f - p['t0']) / float(p['T']); e = env(tau, p); n += 1
        for i in range(p['n_instances']):
            c, cyc = wrap(unwrapped(i, tau, p)); d = draws(i, cyc, p); a = amp(i, p)
            D[i] += (d['mag'] * a * p['D_max'] * e) ** 2; R[i] += (d['rot'] * a * p['R_max'] * e) ** 2
    return D / n, R / n
if __name__ == '__main__':
    p = dict(PARAMS); rows = []; chosen = None
    for seed in range(1, 401):
        p['field_seed'] = seed; D, R = moments(p); ok = bool(np.all(np.diff(D) > 0) and np.all(np.diff(R) > 0))
        rows.append(dict(seed=seed, disp_violations=int((np.diff(D) <= 0).sum()), rot_violations=int((np.diff(R) <= 0).sum()), monotone=ok))
        if ok and chosen is None: chosen = seed
    npass = sum(r['monotone'] for r in rows)
    if chosen is None: chosen = min(rows, key=lambda r: r['disp_violations'] + r['rot_violations'])['seed']
    p['field_seed'] = chosen
    json.dump(dict(params=p, reunion_frame=reunion_frame(p), reunion_global=G0 + reunion_frame(p),
                   seed_sweep=dict(tried=400, passing=npass, chosen=chosen, rule='first seed with strictly rising realised second moments of displacement and rotation')),
              open(os.path.join(CELL, 'score.json'), 'w'), indent=1)
    json.dump(rows, open(os.path.join(SRC, 'seed_sweep.json'), 'w'))
    print('chosen', chosen, 'passing', npass, '/ 400')
