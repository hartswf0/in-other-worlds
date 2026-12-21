"""Checks for the motor-21980 additions (CONTRACT_V2.md '## Motor 21980'). Run:
    /home/user/s3dvenv/bin/python tests/test_motor_21980.py        (about 1 minute; writes to tests/.out_21980/)
1. default unchanged: no META['motor'] -> sim2.motor_for returns the same cfg; the MJCF actuator is the 45603 one
2. META['motor'] = '21980' -> motor_21980.json (stall 12.39 N cm, 255 rpm); G4 limits 6.19 / 3.10 N cm
3. LDraw: ldraw_bbox finds '21980' (bare ID) and legality accepts *_21980 (24 x 22.4 x 48 mm) and *_22127
4. end stop + clutch (tests/endstop_21980.py): a timed dc pulse drives into the follower's range end through a
   2.5 N cm clutch; the drive rests at the stop (60 deg = arm 20 deg x 3), |actuator torque| <= 2.5 N cm, the
   return pulse brings it back to the drive's own 0 deg stop; command_dc labels no jam
5. G8: the DCMotor reference program passes on a 21980 machine; the Motor() program (ref_wheel_control.py) fails;
   DCMotor has no angle/run_angle/stalled (AttributeError)
"""
import json
import math
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ARENA = os.path.dirname(HERE)
sys.path.insert(0, ARENA)
import contract  # noqa: E402
import g8  # noqa: E402
import legality  # noqa: E402
import loader  # noqa: E402
import mjcf  # noqa: E402
import sim2  # noqa: E402

OUT = os.path.join(HERE, ".out_21980")
res = {}


def check(name, cond, info=""):
    res[name] = bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {info}")


# 1 default unchanged
cfg0 = sim2.cfg_v2()
check("default_cfg_identity", sim2.motor_for(cfg0, {"name": "x"}) is cfg0)
check("default_cfg_45603_identity", sim2.motor_for(cfg0, {"motor": "45603"}) is cfg0)
ref = os.path.join(ARENA, "runs", "ref_wheel_v2", "machine.json")
if os.path.exists(ref):
    m = json.load(open(ref))
    xml, _ = mjcf.build_xml(m, [], cfg0)
    check("default_actuator_xml", 'forcerange="-0.18 0.18" gainprm="0.18"' in xml and "limited=" not in xml)

# 2 motor 21980
cfg = sim2.motor_for(cfg0, {"motor": "21980"})
mot = cfg["motor"]
check("motor_21980_selected", mot["kind"] == "dc" and abs(mot["tau_stall"] - 0.12386) < 1e-6
      and abs(mot["omega0"] * 60 / (2 * math.pi) - 255.0) < 0.01, f"{mot['tau_stall']} N m, {mot['omega0']} rad/s")
P = {"dispense_attempts": 1, "unrecovered_jams": 0, "jam_ub": 1, "wilson_lb": 1, "exactly_one_rate": 1, "exactly_one": 1,
     "zeros": 0, "doubles": 0, "stranded_max": 0, "end_reasons": [], "stranded_per_seed": [], "axles": [], "gears": [],
     "max_penetration_mm": 0, "torque": {"stall_Ncm": 12.386, "peak_Ncm": 6.0, "p99_Ncm": 5, "rms_motor_on_Ncm": 3.0,
                                         "seconds_at_limit": 0}}
G = contract.physics_gates(P, "S1", 200, META={"motor": "21980"})
check("G4_uses_21980_stall", G["G4"]["limit"] == "peak <= 6.193 N cm, RMS <= 3.096 N cm" and G["G4"]["status"] == "PROVISIONAL",
      G["G4"]["limit"])
G = contract.physics_gates(P, "S1", 200)
check("G4_default_unchanged", G["G4"]["limit"] == "peak <= 9.0 N cm, RMS <= 4.5 N cm", G["G4"]["limit"])

# 3 LDraw
import importlib.util  # noqa: E402
spec = importlib.util.spec_from_file_location("ldraw_bbox", os.path.join(legality.FACTS, "tools", "ldraw_bbox.py"))
lb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lb)
lib = lb.Library(lb.DEFAULT_LIB)
r = lb.analyse(lib, "21980")
check("ldraw_bbox_bare_id", r.get("size") == [60.0, 60.0, 120.0], f"{r.get('bbox_min')} .. {r.get('bbox_max')} LDU")
tab = legality._ldraw_table()
for pid, ext in (("21980", (48.0, 24.0, 22.4)), ("22127", (72.0, 71.2, 40.0)), ("76019", (25.3626, 25.3626, 8.0))):
    e = legality._resolve(pid, tab)
    s = np.array(e["size_ldu"]) * 0.4
    cands = [np.sort(s)] + ([np.sort(s - np.array([0, 1.6, 0]))] if e.get("studs") else [])
    ok = any(np.all(np.abs(np.sort(ext) - c) <= 0.25) for c in cands)
    check(f"legality_accepts_{pid}", ok, f"{e.get('desc')}: {np.round(s, 3).tolist()} mm")

# 4 end stop + clutch
shutil.rmtree(OUT, ignore_errors=True)
mach = loader.load(os.path.join(HERE, "endstop_21980.py"), OUT)
c = sim2.motor_for(sim2.cfg_v2(), mach["META"])
check("clutch_force_limit", abs(c["motor"]["force_limit"] - 0.025) < 1e-9)
ep = sim2.Episode2(mach, c, seed=0, n_balls=1, kind="screen", ctrl="open")
check("mjcf_ranges", 'forcerange="-0.025 0.025"' in ep.xml and ep.m.jnt_limited[ep.m.joint("drive").id]
      and ep.m.jnt_limited[ep.m.joint("arm").id])
taus, qs = [], []
orig_tick = ep.tick


def tick(duty):
    ev = orig_tick(duty)
    taus.append(float(np.abs(ep.tau_chunks[-1]).max()) * 100)   # N cm
    qs.append((ep.d.time, math.degrees(ep.angle()), math.degrees(ep.d.qpos[ep.m.jnt_qposadr[ep.m.joint("arm").id]]),
               float(ep.d.ctrl[0])))
    return ev


ep.tick = tick
ep.settle(0.2)
n0 = len(qs)
r1 = ep.command_dc(0, 1.0, open_s=0.5, return_s=0.0)
on = [q for q in qs[n0:] if q[3] > 0]               # while the pulse pushes (duty > 0)
q_fwd, arm_fwd = on[-1][1], on[-1][2]               # at the end of the pulse
q_max, arm_max = max(q[1] for q in on), max(q[2] for q in on)
q_rest = math.degrees(ep.angle())                   # 0.6 s after the pulse (motor braked, no static friction)
at_stop = abs(q_fwd - 60.0) < 1.5
r2 = ep.command_dc(1, -1.0, open_s=0.5, return_s=0.0)
q_back = math.degrees(ep.angle())
check("pulse_rests_on_follower_stop", abs(q_fwd - 60.0) < 1.5 and abs(arm_fwd - 20.0) < 0.5 and arm_max < 20.5,
      f"end of pulse: drive {q_fwd:.2f} deg, arm {arm_fwd:.2f} deg; max drive {q_max:.2f}, max arm {arm_max:.2f}; "
      f"0.6 s after the pulse (braked): drive {q_rest:.2f} deg")
check("clutch_limits_torque", max(taus) <= 2.5 + 1e-6, f"max |tau| {max(taus):.3f} N cm")
check("return_pulse_to_drive_stop", abs(q_back) < 2.0, f"drive {q_back:.2f} deg")
check("no_jam_label_at_end_stop", r1["outcome"] != "jam" and r1["stalls"] == 0, f"{r1['outcome']}, blocked {r1['stalls']}")

# 5 G8
gw = os.path.join(OUT, "g8")
ok = g8.run(os.path.join(ARENA, "seeds", "ref_wheel_21980_control.py"), workdir=gw, motor_kind="dc", pulse_s=0.33, ref_duty=60)
check("G8_dcmotor_reference_passes", ok["pass"], str([(s["name"], s["replies"]) for s in ok["scenarios"]]))
bad = g8.run(os.path.join(ARENA, "seeds", "ref_wheel_control.py"), workdir=gw, motor_kind="dc", pulse_s=0.33, ref_duty=60)
check("G8_Motor_program_fails_on_21980", not bad["pass"], bad["scenarios"][0]["why"][:120])
probe = os.path.join(OUT, "probe_dcmotor.py")
open(probe, "w").write("from pybricks.pupdevices import DCMotor\nfrom pybricks.parameters import Port\nm = DCMotor(Port.A)\n"
                       "for n in ('angle', 'run_angle', 'stalled'):\n    try:\n        getattr(m, n)\n        print('OK', 'has', n)\n"
                       "    except AttributeError:\n        pass\nprint('EMPTY')\n")
pr = g8.run(probe, workdir=gw, motor_kind="dc", pulse_s=0.33)
lines = [ln for _, ln in json.load(open(os.path.join(gw, "g8_normal.json")))["lines"]]
check("DCMotor_has_no_angle_run_angle_stalled", lines == ["EMPTY"], str(lines))
print(json.dumps({"passed": sum(res.values()), "total": len(res)}))
sys.exit(0 if all(res.values()) else 1)
