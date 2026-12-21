# Pybricks (v3.x MicroPython) control program for seeds/first_fight.py (copy of the reference ref_wheel_control.py, SPEED 90).
# Phone protocol (CONTRACT_V2.md): one stdin line per command = an emotion label, e.g. "happy".
# Replies, one line per command:  "OK <emotion> <n>"  (n = balls dispensed since start)
#                                 "EMPTY"             (drive turned freely, no ball within 6 s)
#                                 "JAM"               (stalled; reversed and retried 3 times; still stalled)
# Controller = the FITNESS.md referee controller: run the wheel until the exit sensor sees one ball or 6 s;
# on a stall > 0.5 s reverse 0.3 s and retry, up to 3 retries.
# Ports and sensor thresholds are ASSUMED (not built). Hub: any hub with stdin (not the BOOST Move Hub).
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch
from usys import stdin
from uselect import poll

SPEED = 90             # deg/s, = META run_speed_dps (FORGE cycle speed)
TIMEOUT = 6000         # ms per command (FITNESS)
STALL_MS = 500         # stall longer than this = jam event (FITNESS)
REVERSE_MS = 300       # back-off time (FITNESS)
RETRIES = 3            # (FITNESS)
BEAM = 30              # reflection % above which the exit beam sees a ball (ASSUMED; tune on the rig)

hub = PrimeHub()
wheel = Motor(Port.A)
eye = ColorSensor(Port.B)
wheel.control.limits(torque=90)   # mN m = 9 N cm, the G4 peak limit (Pybricks API: control.limits)
keys = poll()
keys.register(stdin)
count = 0


def dispense():
    """Return 'ball', 'empty' or 'jam'."""
    clock = StopWatch()
    stall = StopWatch()
    stalled_since = None
    retries = 0
    wheel.run(SPEED)
    while clock.time() < TIMEOUT:
        if eye.reflection() > BEAM:
            wheel.brake()
            while eye.reflection() > BEAM:   # let the ball clear the beam
                wait(5)
            return "ball"
        if wheel.stalled():
            if stalled_since is None:
                stalled_since = stall.time()
            elif stall.time() - stalled_since > STALL_MS:
                if retries >= RETRIES:
                    wheel.brake()
                    return "jam"
                retries += 1
                wheel.run(-SPEED)
                wait(REVERSE_MS)
                wheel.run(SPEED)
                stalled_since = None
        else:
            stalled_since = None
        wait(10)
    wheel.brake()
    return "empty"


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
        r = dispense()
        if r == "ball":
            count += 1
            print("OK", label, count)
        elif r == "jam":
            print("JAM")
        else:
            print("EMPTY")
    wait(10)
