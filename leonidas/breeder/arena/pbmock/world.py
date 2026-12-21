"""Virtual machine + virtual clock behind the fake Pybricks API (referee gate G8).

Not physics. A scripted stub: the motor's angle integrates the commanded speed; every `deg_per_ball`
of new forward travel ejects one ball (if any are left), which crosses the exit sensor 150 ms later
for 60 ms. Scenarios:
  jam = "none"       : free running
  jam = "permanent"  : the drive cannot turn at all (stalled() after 200 ms of commanded motion)
  jam = "transient"  : the drive cannot turn forward until it has been reversed once (>= 5 deg back)
motor_kind = "dc" (21980, no rotation sensor): the drive is a DCMotor; one ball per pulse_s of dc(ref_duty).
Stdin: scripted lines; a line becomes readable 0.3 s (virtual) after the previous reply line was
printed (the first one at t = 0.5 s). When the script is exhausted and the program waits for input
for 10 s of virtual time, the run ends (SystemExit).
"""
import json
import os
import sys

CFG = json.loads(os.environ.get("PBMOCK_SCENARIO", "{}"))


class World:
    def __init__(self, cfg):
        self.t = 0.0                               # virtual seconds
        self.balls = int(cfg.get("balls", 5))
        self.deg_per_ball = float(cfg.get("deg_per_ball", 90.0))
        self.phase = float(cfg.get("first_ball_at", 0.5))   # fraction of deg_per_ball to the first ejection
        self.jam = cfg.get("jam", "none")
        self.lines = list(cfg.get("stdin", []))
        self.max_t = float(cfg.get("max_virtual_s", 180.0))
        self.angle = 0.0                           # motor degrees (true, never reset)
        self.angle_offset = 0.0                    # reset_angle() offset
        self.speed_cmd = 0.0                       # deg/s
        self.mode = "stop"                         # stop | speed | target | dc
        self.target = None
        self.max_fwd = 0.0
        self.next_eject = self.phase * self.deg_per_ball
        self.beam = []                             # (t_in, t_out)
        self.ejected = 0
        self.stall_time = 0.0
        self.reversed_deg = 0.0
        self.neg_cmds = 0
        self.reverse_cmd_s = 0.0
        self.log = []
        self.out_lines = []
        self.next_line_t = 0.5
        self.pending = ""
        self.taken_at = None
        self.wait_input_since = None
        self.max_speed = 1000.0                    # Pybricks rated max for 45603 (loads.md M8, opened)
        # motor without rotation sensor (21980, added 2026-12-21): the drive port holds a DCMotor. One ball per
        # pulse_s seconds of forward dc at ref_duty %, i.e. deg_per_ball of virtual travel per pulse.
        self.dc_machine = cfg.get("motor_kind") == "dc"
        self.dc_deg_per_pct = 10.0                 # default machine: dc(duty) -> duty x 10 deg/s (as before)
        if self.dc_machine:
            ps, rd = float(cfg.get("pulse_s") or 0.5), abs(float(cfg.get("ref_duty") or 100.0))
            self.dc_deg_per_pct = self.deg_per_ball / (ps * rd)
            self.max_speed = max(self.max_speed, 100.0 * self.dc_deg_per_pct * 1.01)

    # ---- time
    def advance(self, dt):
        steps = max(1, int(round(dt / 0.001)))
        h = dt / steps
        for _ in range(steps):
            self._step(h)
        if self.t > self.max_t:
            raise SystemExit("virtual time limit")

    def _blocked(self, v):
        if self.jam == "permanent":
            return v != 0
        if self.jam == "transient":
            return v > 0 and self.reversed_deg < 5.0
        return False

    def _step(self, h):
        self.t += h
        v = 0.0
        if self.mode == "speed":
            v = self.speed_cmd
        elif self.mode == "dc":
            v = self.speed_cmd
        elif self.mode == "target" and self.target is not None:
            err = self.target - self.angle
            v = max(-abs(self.speed_cmd), min(abs(self.speed_cmd), 20.0 * err))
            if abs(err) < 0.5:
                v = 0.0
        v = max(-self.max_speed, min(self.max_speed, v))
        if v < 0:
            self.neg_cmds += 1
            self.reverse_cmd_s += h
        if self._blocked(v):
            self.stall_time += h
            self.cur_speed = 0.0
            return
        self.stall_time = 0.0
        self.cur_speed = v
        self.angle += v * h
        if v < 0:
            self.reversed_deg += -v * h
        if self.angle > self.max_fwd:
            self.max_fwd = self.angle
            while self.max_fwd >= self.next_eject:
                if self.balls > 0:
                    self.balls -= 1
                    self.ejected += 1
                    self.beam.append((self.t + 0.15, self.t + 0.21))
                self.next_eject += self.deg_per_ball

    def in_beam(self):
        return any(a <= self.t <= b for a, b in self.beam)

    # ---- stdin
    def line_ready(self):
        if self.pending:
            return True
        if not self.lines:
            return False
        if self.t >= self.next_line_t:
            return True
        # no reply to the previous line within 40 s: release the next line anyway
        return self.taken_at is not None and self.t - self.taken_at > 40.0

    def take(self, n=None):
        if not self.pending:
            self.pending = self.lines.pop(0) + "\n"
            self.taken_at = self.t
            self.next_line_t = float("inf")
        if n is None:
            s, self.pending = self.pending, ""
        else:
            s, self.pending = self.pending[:n], self.pending[n:]
        self.wait_input_since = None
        return s

    def wait_for_input(self):
        """Block (virtually) until a line is ready; end the program when the script is exhausted."""
        t0 = self.t
        while not self.line_ready():
            if not self.lines or self.t - t0 > 60.0:
                raise SystemExit("stdin exhausted")
            self.advance(0.01)

    def on_print(self, text):
        for ln in text.splitlines():
            self.out_lines.append((round(self.t, 3), ln))
            w = ln.strip().split()
            if w and w[0] in ("OK", "EMPTY", "JAM"):
                self.next_line_t = self.t + 0.3


W = World(CFG)


class Out:
    """stdout replacement: every write goes to the world log (and to the real stderr for debugging)."""
    def __init__(self):
        self.buf = ""

    def write(self, s):
        self.buf += s
        while "\n" in self.buf:
            ln, self.buf = self.buf.split("\n", 1)
            W.on_print(ln + "\n")
        return len(s)

    def flush(self):
        pass

    def buffer(self):
        return self


class In:
    def read(self, n=1):
        W.advance(0.001)
        W.wait_for_input()
        return W.take(n)

    def readline(self):
        W.advance(0.001)
        W.wait_for_input()
        return W.take(None)

    def __iter__(self):
        while True:
            yield self.readline()


STDIN = In()
STDOUT = Out()
