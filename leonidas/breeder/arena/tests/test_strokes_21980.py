"""Checks for the referee fixes 'Strokes, index models, change parts' (CONTRACT_V2.md '## Motor 21980', 2026-12-21).

    /home/user/s3dvenv/bin/python tests/test_strokes_21980.py          # about 1-2 min on a shared 4-core machine

Uses the shuttle harness build in runs/shuttle_21980_v2_final/machine.json (tests/shuttle_21980.py, made by
evaluate_v2.py) and its control program tests/shuttle_21980_control.py. Rung R3 (simulation); nothing is built.
  1. G8 index model: the shuttle (DCMotor stroke) program passes under META['index'] = 'endstop_cycle', fails under
     the old 'rotary' mock; a forward-only program (seeds/ref_wheel_21980_control.py) fails under 'endstop_cycle';
     without META['stroke'] the stop timing falls back to open_loop_s.
  2. stroke_spec: defaults and refusals; no 'stroke' -> None (command_dc as before).
  3. clutch 76019 / 60c01: per-seed slip in U(2.5, 5) N cm, own RNG stream, follower ratio, clutch_Ncm override skips
     the draw, unknown part refused, no clutch -> the same cfg object.
  4. G9 open loop with META['stroke']: exactly one cycle per command (8 commands, seed 0).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARENA = os.path.dirname(HERE)
sys.path.insert(0, ARENA)
import g8  # noqa: E402
import sim2  # noqa: E402

RES = []


def check(name, ok, info=""):
    RES.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ("  " + str(info) if info else ""), flush=True)


mach = json.load(open(os.path.join(ARENA, "runs", "shuttle_21980_v2_final", "machine.json")))
M = mach["META"]
wd = os.path.join(HERE, ".out_strokes")
ctl = os.path.join(HERE, "shuttle_21980_control.py")
fwd_only = os.path.join(ARENA, "seeds", "ref_wheel_21980_control.py")


def g8run(control, META, tag, index=True):
    ix = g8.index_kwargs(META) if index else {}
    return g8.run(control, deg_per_ball=g8.deg_per_ball(META), workdir=os.path.join(wd, tag), **g8.dc_kwargs(META), **ix)


def replies(r):
    return [(s["name"], s["replies"]) for s in r.get("scenarios", [])]


# 1. G8 index model
check("index_kwargs_rotary_default_empty", g8.index_kwargs({"motor": "21980"}) == {} and g8.index_kwargs({}) == {})
r = g8run(ctl, M, "endstop")
check("G8_shuttle_program_endstop_cycle_passes", r["pass"], replies(r))
r = g8run(ctl, M, "rotary", index=False)
check("G8_shuttle_program_rotary_mock_fails", not r["pass"], replies(r))
r = g8run(fwd_only, M, "fwdonly")
check("G8_forward_only_program_endstop_cycle_fails", not r["pass"], replies(r))
M2 = {k: v for k, v in M.items() if k != "stroke"}
M2.update({"open_loop_s": 0.9, "open_loop_return_s": 0.9})
ix2 = g8.index_kwargs(M2)
r = g8run(ctl, M2, "fallback")
check("G8_endstop_cycle_timing_from_open_loop_s", r["pass"] and ix2["stroke"]["fwd_s"] == 0.9, ix2)
r = g8.run(ctl, deg_per_ball=90.0, workdir=os.path.join(wd, "bad"), motor_kind="dc", pulse_s=0.9, index="verge_x")
check("G8_unknown_index_refused", not r["pass"] and "unknown" in r.get("reason", ""), r.get("reason"))

# 2. stroke_spec
s = sim2.stroke_spec({"stroke": {"fwd_s": 0.9, "ret_s": 0.8}, "open_loop_duty": 40})
check("stroke_spec_defaults", {k: round(v, 9) for k, v in s.items()} == {
    "fwd_s": 0.9, "ret_s": 0.8, "duty_fwd": 40.0, "duty_ret": 40.0, "dwell_s": 0.0, "cycle_s": 1.7}, s)
check("stroke_spec_none_without_stroke", sim2.stroke_spec({"motor": "21980"}) is None)
try:
    sim2.stroke_spec({"stroke": {"fwd_s": 0.9, "ret_s": 0.0}})
    check("stroke_spec_refuses_zero_return", False)
except ValueError as e:
    check("stroke_spec_refuses_zero_return", True, str(e)[:80])

# 3. clutch
cfg = sim2.motor_for(sim2.cfg_v2(), M)
check("clutch_none_same_object", sim2.clutch_for_seed(cfg, mach, 0) is cfg)
mc = dict(mach, META=dict(M, clutch="76019"))
slips = [sim2.clutch_for_seed(cfg, mc, k)["motor"]["clutch_slip_Ncm"] for k in range(10)]
check("clutch_76019_slip_in_U(2.5,5)", all(2.5 <= v <= 5.0 for v in slips) and len(set(slips)) == 10, slips)
c3 = sim2.clutch_for_seed(cfg, dict(mach, META=dict(M, clutch="60c01")), 3)["motor"]
check("clutch_60c01_alias", c3["clutch_part"] == "76019" and c3["clutch_slip_Ncm"] == slips[3], c3["clutch_slip_Ncm"])
cf = sim2.clutch_for_seed(cfg, dict(mach, META=dict(M, clutch={"part": "76019", "joint": "rotor"})), 3)["motor"]
check("clutch_on_follower_scaled_by_ratio", abs(cf["force_limit"] - slips[3] / 3 / 100) < 1e-5, cf["force_limit"])
mo = dict(mach, META=dict(M, clutch="76019", clutch_Ncm=3.0))
check("clutch_Ncm_override_skips_draw", sim2.clutch_for_seed(cfg, mo, 0) is cfg)
try:
    sim2.clutch_spec({"clutch": "3648"})
    check("clutch_unknown_part_refused", False)
except ValueError:
    check("clutch_unknown_part_refused", True)

# 4. G9 open loop: one stroke cycle per command
ep = sim2.Episode2(mach, cfg, seed=0, n_balls=8, kind="screen", ctrl="open")
met = ep.run(n_commands=8)
pc = met["per_command"]
check("G9_open_loop_one_cycle_per_command", pc and all(c.get("cycles") == 1 for c in pc) and met.get("cycles_max") == 1,
      [(c["outcome"], c["cycles"], c["duration"]) for c in pc])
check("G9_open_loop_no_jam_outcome", all(c["outcome"] != "jam" for c in pc))
print(json.dumps({"passed": sum(ok for _, ok in RES), "total": len(RES)}))
sys.exit(0 if all(ok for _, ok in RES) else 1)
