# Pybricks (v3.x MicroPython) control program for tests/shuttle_21980.py -- the reference DCMotor program for a
# RECIPROCATING (end-stop) machine on the LEGO Powered Up / WeDo 2.0 Medium Motor 21980 (no rotation sensor).
# Phone protocol (CONTRACT_V2.md): one stdin line per command = an emotion label. Replies, one line per command:
#   "OK <emotion> <n>"  (n = balls dispensed since start)     "JAM"  (no ball after CYCLES stroke cycles)
# One stroke CYCLE = dc(+DUTY) for FWD_MS (the rotor runs onto its drop stop and stays there: the stop, not the clock,
# sets the dose), brake for DWELL_MS, dc(-DUTY) for RET_MS (back onto the fill stop, where the pocket refills).
# The exit sensor is watched during the whole cycle; the cycle is always completed, so the machine always ends a
# command on its fill stop. No ball after CYCLES cycles -> JAM (a sensorless program cannot tell empty from blocked).
# = the referee's stroke controller (sim2.Episode2.command_stroke, META['stroke']): cycles = min(4, floor(6 s / 1.9 s)).
# Ports and the sensor threshold are ASSUMED (not built). Hub: Control+ Hub 22127 (Pybricks TechnicHub).
from pybricks.hubs import TechnicHub
from pybricks.pupdevices import DCMotor, ColorDistanceSensor
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch
from usys import stdin
from uselect import poll

DUTY = 35              # % (META stroke duty_fwd / duty_ret)
FWD_MS = 900           # META stroke fwd_s
DWELL_MS = 100         # META stroke dwell_s
RET_MS = 900           # META stroke ret_s
CYCLES = 3             # floor(6000 / (900 + 100 + 900))
BEAM = 30              # reflection % above which the exit sensor sees a ball (ASSUMED; tune on the rig)

hub = TechnicHub()
rotor = DCMotor(Port.A)
eye = ColorDistanceSensor(Port.B)
keys = poll()
keys.register(stdin)
count = 0


def phase(duty, ms, seen):
    """Run one phase (duty 0 = brake) for ms milliseconds; return True if the sensor saw a ball."""
    if duty:
        rotor.dc(duty)
    else:
        rotor.brake()
    clock = StopWatch()
    while clock.time() < ms:
        if eye.reflection() > BEAM:
            seen = True
        wait(5)
    return seen


def dispense():
    for c in range(CYCLES):
        seen = phase(DUTY, FWD_MS, False)
        seen = phase(0, DWELL_MS, seen)
        seen = phase(-DUTY, RET_MS, seen)
        rotor.brake()
        if seen:
            return "ball"
    return "none"


def read_line():
    s = ""
    while True:
        ch = stdin.read(1)
        if ch in ("\n", "\r"):
            return s.strip()
        s += ch


print("READY")
while True:
    if keys.poll(0):
        label = read_line()
        if not label:
            continue
        if dispense() == "ball":
            count += 1
            print("OK", label, count)
        else:
            print("JAM")
    wait(10)
