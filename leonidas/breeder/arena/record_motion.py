#!/usr/bin/env python3
"""Record a referee run as motion for the three.js viewer (viewer/).

Runs the same S1 screen episode the referee runs (sim2.Episode2, closed loop, payload P1) on a built
machine.json and writes, at FPS frames per simulated second:
  - the world pose (position, quaternion) of every link body (the parts that move: rotor, flaps, pawls...)
  - every ball's position and state (0 in play, 1 dispensed, 2 lost)
  - the motor duty and the peak motor torque (N cm) of that frame
plus the command outcomes (one / zero / double / jam) with their start and end times.

Rung: R3 simulation of the referee's box-approximated geometry, not a build. The motion is the referee's,
unedited: a jam in the referee shows as a jam here.

Usage: record_motion.py MACHINE.json OUT.json [--balls 40] [--commands 20] [--seed 0] [--fps 30]
       record_motion.py MACHINE.json OUT.json --rig [--cycles 8]
--rig (added 2026-12-21, additive): for a test rig with no hopper (tests/endstop_21980.py). Runs the rig's own test
sequence from tests/test_motor_21980.py check 4, repeated: open-loop dc pulse forward (duty +100 %, 0.5 s) into the
follower's end stop, then back (duty -100 %, 0.5 s) to the drive's own 0 deg stop. Each pulse is labelled with the
same tolerances as that test: forward "home" if at the end of the pulse the drive is within 1.5 deg of 60 and the
arm within 0.5 deg of 20 (and the arm never passed 20.5); return "home" if the drive ends within 2 deg of 0; else
"miss". The referee's scoring is not touched.
"""
import argparse
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim2  # noqa: E402


class Rec(sim2.Episode2):
    def setup_rec(self, fps, links):
        self.fps = fps
        self.rec_next = 0.0
        self.link_ids = []
        for ln in links:
            try:
                self.link_ids.append((ln, self.m.body(ln).id))
            except KeyError:
                pass
        self.frames = []
        self.cmd_marks = []
        self.tau_win = 0.0

    def tick(self, duty):
        ev = super().tick(duty)
        tmax = float(np.abs(self.tau_chunks[-1]).max()) * 100 if self.tau_chunks else 0.0
        self.tau_win = max(self.tau_win, tmax)
        if self.d.time >= self.rec_next:
            P = self.ball_pos()
            f = {"t": round(float(self.d.time), 3),
                 "L": [[round(float(v), 5) for v in self.d.xpos[b]] + [round(float(v), 5) for v in self.d.xquat[b]]
                       for _, b in self.link_ids],
                 "B": [[round(float(v), 4) for v in p] for p in P],
                 "S": [int(s) for s in self.state],
                 "u": round(float(self.d.ctrl[0]), 2),
                 "tau": round(self.tau_win, 2)}
            self.frames.append(f)
            self.tau_win = 0.0
            self.rec_next += 1.0 / self.fps
        return ev


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("machine")
    ap.add_argument("out")
    ap.add_argument("--balls", type=int, default=40)
    ap.add_argument("--commands", type=int, default=20)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--fps", type=float, default=30.0)
    ap.add_argument("--payload", default="P1", help="payload class (FITNESS G10), e.g. P2")
    ap.add_argument("--rig", action="store_true", help="test-rig mode (end-stop pulses, no balls); see the docstring")
    ap.add_argument("--cycles", type=int, default=8, help="--rig: forward + return pulse pairs")
    a = ap.parse_args()
    machine = json.load(open(a.machine))
    if a.rig:
        return rig(machine, a)
    cfg = sim2.motor_for(sim2.cfg_v2(), machine.get("META"))
    ep = Rec(machine, cfg, seed=a.seed, n_balls=a.balls, kind="screen", ctrl="closed", payload=a.payload)
    links = list(machine["links"].keys())
    ep.setup_rec(a.fps, links)
    # mark each command's start / end (wrap whichever command method this machine's controller uses)
    for meth in ("command", "command_dc", "command_stroke"):
        orig = getattr(ep, meth)

        def wrap(*args, _o=orig, **kw):
            t0 = float(ep.d.time)
            r = _o(*args, **kw)
            ep.cmd_marks.append({"t0": round(t0, 3), "t1": round(float(ep.d.time), 3), "outcome": r.get("outcome"),
                                 "stalls": r.get("stalls")})
            return r
        setattr(ep, meth, wrap)
    res = ep.run(n_commands=a.commands)
    m = ep.m
    rest = {}
    for ln, b in ep.link_ids:
        rest[ln] = machine["links"][ln].get("world_T")
    out = {
        "machine": os.path.abspath(a.machine),
        "rung": f"R3 simulation (referee sim2.Episode2, S1 screen, closed loop, {a.payload}), not a build",
        "payload": a.payload,
        "seed": a.seed, "balls": a.balls, "commands": a.commands, "fps": a.fps,
        "links": [ln for ln, _ in ep.link_ids],
        "link_rest_T": rest,
        "ball_d": [round(float(x), 5) for x in ep.diam],
        "markers": machine["markers"],
        "commands_log": ep.cmd_marks,
        "summary": {k: res.get(k) for k in ("dispense_attempts", "exactly_one", "zeros", "doubles",
                                             "unrecovered_jams", "end_reason", "balls_loaded")},
        "failures": [{k: f.get(k) for k in ("kind", "t", "cmd", "top_contact_pairs_N")} for f in res.get("failures", [])],
        "frames": ep.frames,
    }
    json.dump(out, open(a.out, "w"), separators=(",", ":"))
    print(json.dumps({"frames": len(ep.frames), "links": len(ep.link_ids), "sim_s": round(float(ep.d.time), 2),
                      **out["summary"], "cmds": [c["outcome"] for c in ep.cmd_marks]}))


def rig(machine, a):
    """Test-rig mode: see the module docstring (--rig)."""
    cfg = sim2.motor_for(sim2.cfg_v2(), machine.get("META"))
    # one ball is needed by the episode builder; it is not recorded or shown (balls = 0 in the output)
    ep = Rec(machine, cfg, seed=a.seed, n_balls=1, kind="screen", ctrl="open", payload="P1")
    ep.setup_rec(a.fps, list(machine["links"].keys()))
    ep.overlay = {"mode": "rig", "cmd": 0}
    m = ep.m
    qa_arm = m.jnt_qposadr[m.joint("arm").id]
    ticks = []
    inner = ep.tick

    def tick(duty):
        ev = inner(duty)
        ticks.append((float(ep.d.time), math.degrees(ep.angle()), math.degrees(float(ep.d.qpos[qa_arm])),
                      float(ep.d.ctrl[0]), float(np.abs(ep.tau_chunks[-1]).max()) * 100))
        return ev
    ep.tick = tick
    ep.settle(0.2)
    clutch = float(cfg["motor"].get("clutch_Ncm") or cfg["motor"].get("force_limit", 0) * 100)
    marks, rows = [], []
    for k in range(a.cycles):
        for sign in (1.0, -1.0):
            n0 = len(ticks)
            t0 = float(ep.d.time)
            ep.command_dc(len(marks), sign, open_s=0.5, return_s=0.0)
            seg = ticks[n0:]
            on = [x for x in seg if x[3] * sign > 0] or seg
            drv_end, arm_end = on[-1][1], on[-1][2]
            if sign > 0:
                ok = abs(drv_end - 60.0) < 1.5 and abs(arm_end - 20.0) < 0.5 and max(x[2] for x in on) < 20.5
            else:
                ok = abs(seg[-1][1]) < 2.0
                drv_end = seg[-1][1]
            peak = max(x[4] for x in seg)
            marks.append({"t0": round(t0, 3), "t1": round(float(ep.d.time), 3), "outcome": "home" if ok else "miss",
                          "stalls": 0, "dir": "forward" if sign > 0 else "return",
                          "drive_deg_end": round(drv_end, 2), "arm_deg_end": round(arm_end, 2) if sign > 0 else None,
                          "peak_Ncm": round(peak, 3)})
            rows.append(marks[-1])
    for f in ep.frames:       # balls are not part of this rig
        f["B"], f["S"] = [], []
    peak_all = max(x[4] for x in ticks)
    nf = sum(1 for r in rows if r["dir"] == "forward")
    hf = sum(1 for r in rows if r["dir"] == "forward" and r["outcome"] == "home")
    nr = len(rows) - nf
    hr = sum(1 for r in rows if r["dir"] == "return" and r["outcome"] == "home")
    sentence = (f"{hf} of {nf} forward pulses ended on the end stop (drive 60 deg, arm 20 deg) and {hr} of {nr} return "
                f"pulses ended on the 0 deg stop; peak motor torque {peak_all:.2f} N cm, held by the {clutch:g} N cm "
                f"clutch under the 6.19 N cm G4 limit (motor 21980 model is an ASSUMED proxy, not measured).")
    out = {
        "machine": os.path.abspath(a.machine),
        "rung": "R3 simulation (referee sim2.Episode2, open-loop dc pulses into the rig's end stops), not a build",
        "kind": "rig", "rig_result": sentence, "payload": None,
        "seed": a.seed, "balls": 0, "commands": len(marks), "fps": a.fps,
        "links": [ln for ln, _ in ep.link_ids],
        "link_rest_T": {ln: machine["links"][ln].get("world_T") for ln, _ in ep.link_ids},
        "ball_d": [],
        "markers": machine["markers"],
        "commands_log": marks,
        "summary": {"pulses": len(marks), "home": hf + hr, "miss": len(marks) - hf - hr,
                    "peak_Ncm": round(peak_all, 3), "clutch_Ncm": clutch, "g4_limit_Ncm": 6.193,
                    "end_reason": "rig sequence done"},
        "failures": [{"kind": "miss", "t": r["t1"], "cmd": i} for i, r in enumerate(marks) if r["outcome"] != "home"],
        "frames": ep.frames,
    }
    json.dump(out, open(a.out, "w"), separators=(",", ":"))
    print(json.dumps({"frames": len(ep.frames), "sim_s": round(float(ep.d.time), 2), **out["summary"],
                      "pulses": [(r["dir"], r["outcome"], r["drive_deg_end"], r["peak_Ncm"]) for r in marks]}))
    print(sentence)


if __name__ == "__main__":
    main()
