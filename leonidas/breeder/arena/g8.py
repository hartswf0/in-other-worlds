"""Gate G8 (phone loop): run a candidate's control.py against the referee's fake Pybricks API.

    /home/user/s3dvenv/bin/python g8.py CONTROL.py [--deg-per-ball 90] [--json]

Each scenario runs in a fresh subprocess (`g8.py --child`) with arena/pbmock first on sys.path, scripted
stdin lines (emotion labels) and a virtual clock. The reply lines the program prints are checked:

  normal    : 5 balls, free drive; stdin happy, sad, angry  -> OK happy 1 / OK sad 2 / OK angry 3, 3 balls out
  empty     : 1 ball;  stdin calm, calm                     -> OK calm 1 / EMPTY, 1 ball out
  jam       : drive blocked for good; stdin joy             -> JAM (and the program must have reversed)
  transient : drive blocked until reversed once; stdin joy  -> OK joy 1 (informative: shows jam recovery)

A reply line is any printed line whose first word is OK, EMPTY or JAM; other lines are ignored.
`OK <emotion> n`: n is the running count of balls dispensed since start (1, 2, 3...).
G8 passes when normal, empty and jam all match. 'transient' is reported, not gated (FITNESS lists OK/EMPTY/JAM).

Motor 21980 (META['motor'] == '21980', no rotation sensor; `--dc PULSE_S [--duty D]` on the command line): the
drive port holds a DCMotor. Motor() on it raises OSError (ENODEV), so a program that uses Motor() fails G8;
DCMotor has dc/stop/brake/settings only (angle, run_angle, stalled... raise AttributeError). The machine ejects one
ball per open_loop_s seconds of forward dc(open_loop_duty), the first at half a pulse. In 'empty', JAM is accepted
in place of EMPTY (a sensorless program cannot tell an empty hopper from a blocked drive).
"""
import argparse
import json
import os
import runpy
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MOCK = os.path.join(HERE, "pbmock")

SCENARIOS = [
    {"name": "normal", "balls": 5, "jam": "none", "stdin": ["happy", "sad", "angry"],
     "expect": ["OK happy 1", "OK sad 2", "OK angry 3"], "expect_out": 3, "gated": True},
    {"name": "empty", "balls": 1, "jam": "none", "stdin": ["calm", "calm"],
     "expect": ["OK calm 1", "EMPTY"], "expect_out": 1, "gated": True},
    {"name": "jam", "balls": 5, "jam": "permanent", "stdin": ["joy"],
     "expect": ["JAM"], "expect_out": 0, "must_reverse": True, "gated": True},
    {"name": "transient", "balls": 5, "jam": "transient", "stdin": ["joy"],
     "expect": ["OK joy 1"], "expect_out": 1, "gated": False},
]


def child(control, out_json):
    sys.path.insert(0, MOCK)
    import builtins
    import world  # noqa: E402  (pbmock/world.py)
    W = world.W
    real_stdout = sys.stdout
    sys.stdout = world.STDOUT
    sys.stdin = world.STDIN
    builtins.input = lambda prompt="": world.STDIN.readline().rstrip("\n")
    err = None
    t0 = time.time()
    try:
        runpy.run_path(control, run_name="__main__")
        err = "program returned"
    except SystemExit as e:
        err = f"SystemExit: {e}"
    except Exception as e:  # the program crashed
        import traceback
        err = "EXCEPTION: " + "".join(traceback.format_exception_only(type(e), e)).strip()
        err += " | " + traceback.format_exc()[-600:]
    sys.stdout = real_stdout
    json.dump({"lines": W.out_lines, "ejected": W.ejected, "balls_left": W.balls, "virtual_s": round(W.t, 3),
               "reversed_deg": round(W.reversed_deg, 1), "reverse_cmd_s": round(W.reverse_cmd_s, 3), "end": err, "wall_s": round(time.time() - t0, 3),
               "unconsumed_stdin": W.lines, "pending_stdin": W.pending}, open(out_json, "w"))


# Motor without rotation sensor (META['motor'] == '21980', added 2026-12-21). The mock machine has a DCMotor on
# the drive port: Motor() on it raises OSError (as Pybricks does for a motor without a rotation sensor), DCMotor
# offers dc/stop/brake/settings only. One ball per open_loop_s of forward dc time at open_loop_duty (faster or
# slower in proportion to the duty), the first at half a pulse. A sensorless program cannot tell an empty hopper
# from a blocked drive, so in the 'empty' scenario JAM is accepted in place of EMPTY.
DC_ALT = {"empty": [["OK calm 1", "JAM"]]}


def is_dc(META):
    return str((META or {}).get("motor") or "").strip() == "21980"


def dc_kwargs(META):
    return {"motor_kind": "dc", "pulse_s": float(META.get("open_loop_s") or 0.5),
            "ref_duty": abs(float(META.get("open_loop_duty", 100.0))) or 100.0}


def run(control, deg_per_ball=90.0, first_ball_at=0.5, wall_timeout=60, workdir=None, motor_kind=None,
        pulse_s=None, ref_duty=100.0):
    workdir = workdir or os.path.join(os.path.dirname(os.path.abspath(control)), ".g8")
    os.makedirs(workdir, exist_ok=True)
    out = {"control": os.path.abspath(control), "deg_per_ball": deg_per_ball, "scenarios": []}
    if motor_kind == "dc":
        out.update({"motor_kind": "dc", "pulse_s": pulse_s, "ref_duty": ref_duty})
    if not os.path.exists(control):
        out.update({"pass": False, "reason": f"no control program at {control}"})
        return out
    ok_all = True
    for sc in SCENARIOS:
        cfg = dict(sc, deg_per_ball=deg_per_ball, first_ball_at=first_ball_at)
        if motor_kind == "dc":
            cfg.update({"motor_kind": "dc", "pulse_s": pulse_s, "ref_duty": ref_duty, "deg_per_ball": 90.0})
            sc = dict(sc, expect_alt=DC_ALT.get(sc["name"], []))
        env = dict(os.environ, PBMOCK_SCENARIO=json.dumps(cfg))
        jpath = os.path.join(workdir, f"g8_{sc['name']}.json")
        if os.path.exists(jpath):
            os.remove(jpath)
        t0 = time.time()
        try:
            p = subprocess.run([sys.executable, os.path.abspath(__file__), "--child", os.path.abspath(control), jpath],
                               env=env, capture_output=True, text=True, timeout=wall_timeout, cwd=workdir)
            stderr = p.stderr[-800:]
        except subprocess.TimeoutExpired:
            stderr = f"wall timeout {wall_timeout}s (busy loop without wait()?)"
        res = json.load(open(jpath)) if os.path.exists(jpath) else {"lines": [], "end": "no result: " + stderr}
        replies = [ln.strip() for _, ln in res["lines"] if ln.strip().split()[:1] and ln.strip().split()[0] in ("OK", "EMPTY", "JAM")]
        replies = [" ".join(r.split()) for r in replies]
        rep_ok = replies == sc["expect"] or replies in sc.get("expect_alt", [])
        good = rep_ok and res.get("ejected") == sc["expect_out"]
        why = []
        if not rep_ok:
            why.append(f"replies {replies} != expected {sc['expect']}" + (f" (or {sc['expect_alt']})" if sc.get("expect_alt") else ""))
        if res.get("ejected") != sc["expect_out"]:
            why.append(f"balls out {res.get('ejected')} != {sc['expect_out']}")
        if sc.get("must_reverse") and res.get("reverse_cmd_s", 0) < 0.05:
            good = False
            why.append("the program never reversed the drive on a stall (FITNESS: reverse 0.3 s and retry)")
        if res.get("end", "").startswith("EXCEPTION"):
            why.append(res["end"][:300])
        if sc["gated"] and not good:
            ok_all = False
        out["scenarios"].append({"name": sc["name"], "gated": sc["gated"], "pass": good, "replies": replies,
                                 "expected": sc["expect"], **({"also_accepted": sc["expect_alt"]} if sc.get("expect_alt") else {}), "balls_out": res.get("ejected"),
                                 "virtual_s": res.get("virtual_s"), "reversed_deg": res.get("reversed_deg"), "reverse_cmd_s": res.get("reverse_cmd_s"),
                                 "end": res.get("end"), "why": "; ".join(why),
                                 "all_lines": res["lines"][:20], "wall_s": round(time.time() - t0, 2),
                                 "stderr_tail": stderr[-300:] if not good else ""})
    out["pass"] = ok_all
    return out


def find_control(candidate, META):
    """control program for a candidate: META['control'] (path relative to the candidate),
    else <stem>_control.py next to it, else control.py in the same folder."""
    base = os.path.dirname(os.path.abspath(candidate))
    stem = os.path.splitext(os.path.basename(candidate))[0]
    if META.get("control"):
        return os.path.join(base, META["control"])
    for p in (os.path.join(base, stem + "_control.py"), os.path.join(base, "control.py")):
        if os.path.exists(p):
            return p
    return os.path.join(base, stem + "_control.py")


def deg_per_ball(META):
    if META.get("open_loop_deg"):
        return float(META["open_loop_deg"])
    return 360.0 * float(META.get("gear_ratio", 1.0)) / float(META.get("pockets_per_rev", 1))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        child(sys.argv[2], sys.argv[3])
        sys.exit(0)
    ap = argparse.ArgumentParser()
    ap.add_argument("control")
    ap.add_argument("--deg-per-ball", type=float, default=90.0)
    ap.add_argument("--dc", type=float, default=None, metavar="PULSE_S",
                    help="motor without rotation sensor (21980): one ball per PULSE_S seconds of dc(--duty)")
    ap.add_argument("--duty", type=float, default=100.0)
    a = ap.parse_args()
    if a.dc is not None:
        print(json.dumps(run(a.control, a.deg_per_ball, motor_kind="dc", pulse_s=a.dc, ref_duty=a.duty), indent=1))
    else:
        print(json.dumps(run(a.control, a.deg_per_ball), indent=1))
