"""Regression snapshot for the additive referee fixes (2026-12-21): proves the existing behaviour is unchanged.

    /home/user/s3dvenv/bin/python tests/regress_quick.py OUT.json          # write a snapshot
    /home/user/s3dvenv/bin/python tests/regress_quick.py OUT.json --compare BASE.json

Snapshot = (1) G8 results of ref_wheel_control.py (45603 mock) and ref_wheel_21980_control.py (dc mock, the META of
seeds/ref_wheel_21980.py); (2) MJCF sha of both machines' episodes; (3) a short closed-loop and open-loop Episode2
(seed 0, 30 balls, 8 commands) on runs/ref_wheel_v2/machine.json and runs/ref_wheel_21980_v2/machine.json: per-command
outcomes, motor_deg, torque peak and radial peak. MuJoCo is deterministic on one machine, so equal = unchanged.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARENA = os.path.dirname(HERE)
sys.path.insert(0, ARENA)
import g8  # noqa: E402
import sim2  # noqa: E402

out = {}
wd = os.path.join(HERE, ".out_regress")
r = g8.run(os.path.join(ARENA, "seeds", "ref_wheel_control.py"), deg_per_ball=90.0, workdir=wd)
out["g8_ref_wheel"] = {"pass": r["pass"], "sc": [(s["name"], s["pass"], s["replies"], s["balls_out"], s["virtual_s"]) for s in r["scenarios"]]}
M21 = json.load(open(os.path.join(ARENA, "runs", "ref_wheel_21980_v2", "machine.json")))["META"]
r = g8.run(os.path.join(ARENA, "seeds", "ref_wheel_21980_control.py"), deg_per_ball=g8.deg_per_ball(M21), workdir=wd, **g8.dc_kwargs(M21))
out["g8_ref_wheel_21980"] = {"pass": r["pass"], "sc": [(s["name"], s["pass"], s["replies"], s["balls_out"], s["virtual_s"]) for s in r["scenarios"]]}
for name in ("ref_wheel_v2", "ref_wheel_21980_v2"):
    mach = json.load(open(os.path.join(ARENA, "runs", name, "machine.json")))
    for ctrl in ("closed", "open"):
        cfg = sim2.motor_for(sim2.cfg_v2(), mach["META"])
        ep = sim2.Episode2(mach, cfg, seed=0, n_balls=30, kind="screen", ctrl=ctrl)
        met = ep.run(n_commands=8)
        out[f"{name}_{ctrl}"] = {"xml_sha": hashlib.sha256(ep.xml.encode()).hexdigest()[:16],
                                 "per_command": met["per_command"], "peak_Ncm": met["torque"]["peak_Ncm"],
                                 "rms": met["torque"]["rms_motor_on_Ncm"],
                                 "radial": [a["radial_peak_N"] for a in met["axles"]], "end": met["end_reason"],
                                 "sim_s": met["sim_seconds"]}
        print(name, ctrl, [c["outcome"] for c in met["per_command"]], met["torque"]["peak_Ncm"], flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
if "--compare" in sys.argv:
    base = json.load(open(sys.argv[sys.argv.index("--compare") + 1]))
    out = json.loads(json.dumps(out))      # tuples -> lists, as in the saved baseline
    same = {k: base.get(k) == v for k, v in out.items()}
    print(json.dumps(same))
    print("IDENTICAL" if all(same.values()) else "DIFFERENT")
    sys.exit(0 if all(same.values()) else 1)
