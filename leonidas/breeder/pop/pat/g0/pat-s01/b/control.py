# Pybricks (v3.x MicroPython) control program for pat-s01 variant b (mirror image, clockwise ring): PA1 vertical-axis pocket ring with a ONE-WAY
# HOME pawl, driven by ONE LEGO Powered Up / WeDo 2.0 Medium Motor 21980 (no rotation sensor: DCMotor only).
# Hub: Control+ Hub 22127 running Pybricks (TechnicHub). Ports and thresholds are ASSUMED (nothing was built).
#
# Phone protocol (CONTRACT_V2.md): one stdin line per command over Pybricks Code Web Bluetooth = an emotion label
# (also accepted: "E <id> <emotion>"). Exactly one reply line per command:
#   "OK <emotion> <n>"   n = units counted by the exit sensor since start (every arrival counted)
#   "EMPTY"              no unit after 4 profiles and the drive ran free (low battery current)
#   "JAM"                no unit after 4 profiles and the drive was loaded (or the hub gave no current reading)
#
# ONE COMMAND = the timed profile, never "run until the sensor sees a unit":
#   dc(+DUTY) for FWD_MS (aims at 1.4 pocket pitches: the next pocket crosses the aperture once and drops its unit),
#   dc(-DUTY) for RET_MS (the ring turns back until the next index lug lands on the one-way HOME pawl; the rest of
#   the pulse is a stall on the pawl through the 76019 slip clutch), then brake().
# WHY ONE: the pocket holds one (a second ball fits on no chord of the 20 mm well); the strike-off flaps and the roof
# keep every unseated ball off the aperture; the forward pulse only has to land anywhere between 1.05 and 1.75
# pitch, because the return always ends with the next lug against the pawl, i.e. exactly one pitch on. The motor
# speed (+-25 %) and the pulse length are absorbed by that hard stop, not measured: there is no encoder. The exit
# sensor only CONFIRMS and counts.
# Jam / empty (US 9,980,463: reverse and retry; US 6,008,597: motor current tells sold-out from jam): if a profile
# ends with no unit seen, reverse REV_MS (about 45 deg of ring) and run the profile again, up to 3 retries.
from pybricks.hubs import TechnicHub
from pybricks.pupdevices import DCMotor, ColorSensor
from pybricks.parameters import Port
from pybricks.tools import wait, StopWatch
from usys import stdin
from uselect import poll

DUTY = 50              # % (META open_loop_duty / run_duty)
FWD_MS = 1800          # META open_loop_s = 1.4 x 900 motor deg / 700 deg/s (ASSUMED w_nom)
RET_MS = 1290          # META open_loop_return_s = 900 / 700
REV_MS = 480           # META t_rev_s: back-off before a retry (about 45 deg of the pocket ring)
RETRIES = 3            # FITNESS: up to 3 retries
AFTER_MS = 600         # keep counting arrivals 0.6 s after the profile
BEAM = 30              # reflection % above which the exit sensor sees a unit (ASSUMED: dark chute vs unit)
I_FREE = 0             # mA: idle current + half the gap to the clutch-slip current, measured once on the bench
                       # (ASSUMED until measured; 0 = not measured -> never claims EMPTY, says JAM)

hub = TechnicHub()
drive = DCMotor(Port.A)          # the 21980; Motor() would raise on it (no rotation sensor)
eye = ColorSensor(Port.B)        # Powered Up Colour Sensor 37308 in the exit chute
keys = poll()
keys.register(stdin)
count = 0
last_free = [True]               # free-running verdict of the last forward pulse


def current_ma():
    try:
        return hub.battery.current()
    except Exception:
        return 0


class Eye:
    """Rising-edge counter on the exit sensor."""
    def __init__(self):
        self.high = eye.reflection() > BEAM
        self.n = 0

    def poll(self):
        h = eye.reflection() > BEAM
        if h and not self.high:
            self.n += 1
        self.high = h


def phase(e, duty, ms, watch_current=False):
    """Run one phase (duty 0 = brake) for ms milliseconds while counting arrivals."""
    if duty:
        drive.dc(duty)
    else:
        drive.brake()
    clock = StopWatch()
    peak = 0
    while clock.time() < ms:
        e.poll()
        if watch_current and clock.time() < 0.6 * ms:      # free-travel part of the forward pulse
            i = current_ma()
            if i > peak:
                peak = i
        wait(5)
    if watch_current:
        last_free[0] = (peak > 0) and (peak < I_FREE)
        if peak <= 0:
            last_free[0] = None                             # no current reading from the hub
    return e.n


def profile(e):
    phase(e, DUTY, FWD_MS, watch_current=True)
    phase(e, -DUTY, RET_MS)
    drive.brake()
    phase(e, 0, AFTER_MS)
    return e.n


def dispense():
    """Return the number of units that arrived (0 = none after every retry)."""
    e = Eye()
    for attempt in range(RETRIES + 1):
        if profile(e) > 0:
            return e.n
        if attempt < RETRIES:
            phase(e, -DUTY, REV_MS)                         # reverse, then run the profile again
            drive.brake()
            if e.n > 0:
                return e.n
    return 0


def read_line():
    s = ""
    while True:
        c = stdin.read(1)
        if c in ("\n", "\r"):
            return s.strip()
        s += c
        wait(1)


def label_of(line):
    w = line.split()
    if len(w) >= 3 and w[0] == "E":
        return w[2]
    return w[0] if w else ""


print("READY")
while True:
    if keys.poll(0):
        label = label_of(read_line())
        if not label:
            wait(10)
            continue
        n = dispense()
        if n > 0:
            count += n
            print("OK", label, count)
        elif last_free[0] is True:
            print("EMPTY")
        else:
            print("JAM")
    wait(10)
