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
    a = ap.parse_args()
    machine = json.load(open(a.machine))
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


if __name__ == "__main__":
    main()
