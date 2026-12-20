#!/usr/bin/env python3
"""R3: N independent dispense cycles of model/first-fight.mpd.

Episode = fresh scene with its own seed: jittered parts, random frictions, a
column of 5 balls (diameters U[14, 16] mm) dropped into the pocket and feed
tube; settle 1.0 s with the rotor held; one crank cycle = rotor +90 deg at
90 deg/s under the torque cap; hold 1.5 s; count balls out of the chute.
Outcome per cycle: OK (exactly 1 out), ZERO, DOUBLE (>= 2), JAM (rotor did not
finish 90 deg within 3 s under the cap).  Seeds: BASE + i, published in the log.
"""
import sys, os, json, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scene as S

def wilson(k, n, z=1.959964):
    if n == 0: return (0.0, 1.0)
    p = k / n; den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))

def episode(mpd_path, seed, nballs=5, extra_rotor=(), cap=None):
    cap = S.T_JAM if cap is None else cap
    rng = np.random.default_rng(seed)
    ds = rng.uniform(14.0, 16.0, nballs)
    balls, y_up = [], 18.0
    for d in ds:
        dl = d / 0.4
        y_up += dl / 2 + 1.0
        balls.append((d, (50 + rng.uniform(-3, 3), -y_up, 15 + rng.uniform(-3, 3))))
        y_up += dl / 2 + 1.0
    sc = S.Scene(mpd_path, rng, balls, extra_rotor)
    sc.lock(-0.001, 0.001); sc.drive(0, cap); sc.step(2000)   # settle 1.0 s, rotor locked (worm)
    out0 = [i for i in range(nballs) if sc.ball_ldu(i)[0] > 100]
    start_out = len(out0)
    sc.lock(-0.001, math.pi / 2 + 0.02); sc.drive(S.OMEGA, cap)   # ratchet: no way back
    t, jam, first_load, vmax = 0, False, None, 0.0
    target = math.pi / 2
    while sc.angle() < target - 1e-3:
        sc.step(1); t += 1
        if t % 50 == 0: vmax = max(vmax, sc.ball_speed_max())
        if t > 6000:                                          # 3 s at 0.5 ms
            jam = True
            first_load = sc.loads()[:4]
            break
    a_end = sc.angle()
    sc.lock(a_end - 0.0005, a_end + 0.0005); sc.drive(0, cap)
    for _ in range(30):                                       # hold 1.5 s
        sc.step(100); vmax = max(vmax, sc.ball_speed_max())
    pos = [sc.ball_ldu(i) for i in range(nballs)]
    out = sum(1 for i in range(nballs) if pos[i][0] > 100 and i not in out0)
    lost = sum(1 for p in pos if p[1] > 200 or abs(p[2] - 15) > 80)
    fault = vmax > 3.0 or not (-0.01 <= a_end <= math.pi / 2 + 0.03)   # a ball faster than 3 m/s = numerical blow-up
    res = "SIMFAULT" if fault else ("JAM" if jam else ("OK" if out == 1 else ("ZERO" if out == 0 else "DOUBLE")))
    return dict(seed=int(seed), result=res, out=int(out), start_out=int(start_out), angle_deg=round(math.degrees(a_end), 2),
                t_ms=t // 2, lost_below_base=int(lost), vmax_m_s=round(vmax, 3), diam_mm=[round(float(d), 3) for d in ds],
                first_load=[(round(f, 4), a, b) for f, a, b in (first_load or [])])

if __name__ == "__main__":
    mpd_path, n, base, log = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    counts = {"OK": 0, "ZERO": 0, "DOUBLE": 0, "JAM": 0, "SIMFAULT": 0}
    t0 = time.time()
    with open(log, "w") as f:
        for i in range(n):
            r = episode(mpd_path, base + i)
            counts[r["result"]] += 1
            f.write(json.dumps(r) + "\n"); f.flush()
    summary = {k: dict(count=v, rate=round(v / n, 4), ci95=[round(x, 4) for x in wilson(v, n)]) for k, v in counts.items()}
    summary.update(n=n, seeds="%d..%d" % (base, base + n - 1), wall_s=round(time.time() - t0, 1),
                   T_JAM_Nm=S.T_JAM, omega_rad_s=S.OMEGA)
    print(json.dumps(summary, indent=1))
    with open(log.replace(".jsonl", "-summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
