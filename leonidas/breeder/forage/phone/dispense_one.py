# Pybricks (v3.x, MicroPython) sketch: dispense exactly ONE gumball per phone command.
# Hub: Technic Hub 88012 or SPIKE Prime/Inventor hub (stdin over BLE needs "stm32-extra";
# NOT the BOOST Move Hub). Phone: Pybricks Code in Android Chrome (Web Bluetooth),
# typing "1" + Enter in the terminal = one ball. Reply lines go back over stdout.
# Mechanism ASSUMED: 4-pocket rotary metering wheel on motor port A (90 deg per pocket),
# SPIKE Color Sensor 45605 on port B looking across the exit chute at a dark backstop.
from pybricks.hubs import TechnicHub          # PrimeHub for SPIKE Prime
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port, Stop
from pybricks.tools import wait, StopWatch
from usys import stdin, stdout
from uselect import poll

POCKETS = 4                  # ASSUMED wheel geometry
STEP = 360 // POCKETS        # deg of wheel per ball
SPEED = 300                  # deg/s, under rated 1000 deg/s for M/L angular (Pybricks servo_settings.c)
DUTY = 60                    # % duty limit, so a jammed ball does not crack the wheel (ASSUMED)
SEEN_TIMEOUT = 1500          # ms for a ball to fall past the sensor (ASSUMED; tune on rig)
RETRIES = POCKETS            # one full turn of empty pockets => hopper empty
MARGIN = 15                  # reflection jump (%) over baseline that counts as a ball (ASSUMED)

wheel = Motor(Port.A)
eye = ColorSensor(Port.B)
keyboard = poll(); keyboard.register(stdin)
count = 0

wheel.run_until_stalled(-200, then=Stop.HOLD, duty_limit=30)   # home against a hard stop
wheel.reset_angle(0)
target = 0

def baseline():
    s = 0
    for _ in range(10):
        s += eye.reflection(); wait(5)
    return s // 10

def ball_seen(base, timeout):
    """Edge detector: wait for reflection to rise then fall (ball crosses beam)."""
    t = StopWatch(); high = False
    while t.time() < timeout:
        r = eye.reflection()
        if not high and r > base + MARGIN:
            high = True
        elif high and r < base + MARGIN // 2:
            return True          # full pass: exactly one ball edge pair
        wait(2)
    return high                  # ball still in beam at timeout: count it, flag slow

def dispense_one():
    global target, count
    base = baseline()
    for attempt in range(RETRIES):
        target += STEP
        wheel.run_target(SPEED, target, then=Stop.HOLD, wait=False)
        while not wheel.done():
            if wheel.stalled():                       # jam: back off and retry same pocket
                wheel.run_target(SPEED, target - STEP, then=Stop.HOLD)
                wheel.run_target(SPEED, target, then=Stop.HOLD)
            wait(10)
        if ball_seen(base, SEEN_TIMEOUT):
            count += 1
            return "OK %d" % count
    return "EMPTY"

print("READY")
while True:
    if keyboard.poll(0):
        c = stdin.read(1)
        if c == "1":
            print(dispense_one())        # phone sees "OK n" / "EMPTY"
    wait(10)
