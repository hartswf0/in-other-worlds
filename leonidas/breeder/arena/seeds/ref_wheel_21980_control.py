# Pybricks (v3.x MicroPython) control program for seeds/ref_wheel_21980.py -- the REFERENCE control.py for gate G8
# on a machine whose drive is the LEGO Powered Up / WeDo 2.0 Medium Motor 21980. That motor has NO rotation sensor:
# Pybricks drives it as DCMotor (dc / stop / brake / settings only), so nothing here reads an angle or a stall.
# Phone protocol (CONTRACT_V2.md): one stdin line per command = an emotion label, e.g. "happy".
# Replies, one line per command:  "OK <emotion> <n>"  (n = balls dispensed since start)
#                                 "JAM"               (no ball after 4 attempts with 3 reverse pulses between them)
# A program without a rotation sensor cannot tell an empty hopper from a blocked drive, so it never says EMPTY:
# the phone must read JAM as "no ball: empty or jammed, look at the machine" (CONTRACT_V2.md, Motor 21980).
# Controller = the referee's 21980 controller (sim2.Episode2.command_dc): run at DUTY until the exit sensor sees a
# ball or ATTEMPT_MS pass; then reverse REVERSE_MS and retry, up to RETRIES; 4 x 1275 + 3 x 300 ms = 6 s (FITNESS).
# Ports and the sensor threshold are ASSUMED (not built). Hub: Control+ Hub 22127 (Pybricks TechnicHub).
from pybricks.hubs import TechnicHub
from pybricks.pupdevices import DCMotor, ColorDistanceSensor
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch
from usys import stdin
from uselect import poll

DUTY = 60              # %, = META run_duty / open_loop_duty (ASSUMED design choice, see ref_wheel_21980.py)
ATTEMPT_MS = 1275      # ms per attempt (referee: (6000 - 3 x 300) / 4)
REVERSE_MS = 300       # back-off pulse (FITNESS)
RETRIES = 3            # (FITNESS)
BEAM = 30              # reflection % above which the exit sensor sees a ball (ASSUMED; tune on the rig)

hub = TechnicHub()
wheel = DCMotor(Port.A)
eye = ColorDistanceSensor(Port.B)
keys = poll()
keys.register(stdin)
count = 0


def dispense():
    """Return 'ball' or 'none' (no ball after every retry)."""
    for attempt in range(RETRIES + 1):
        clock = StopWatch()
        wheel.dc(DUTY)
        while clock.time() < ATTEMPT_MS:
            if eye.reflection() > BEAM:
                wheel.brake()
                while eye.reflection() > BEAM:   # let the ball clear the beam
                    wait(5)
                return "ball"
            wait(10)
        if attempt < RETRIES:
            wheel.dc(-DUTY)                       # reverse pulse, then try again
            wait(REVERSE_MS)
    wheel.brake()
    return "none"


def read_line():
    s = ""
    while True:
        c = stdin.read(1)
        if c in ("\n", "\r"):
            return s.strip()
        s += c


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
