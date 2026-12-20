# g0u01 control program - Pybricks (v3.x MicroPython) on a SPIKE Prime hub 45601c01.
# NOT RUN ON HARDWARE. Written for the arena machine in candidate.py (simulation only, rung R3 at most).
#
# Phone: Pybricks Code (code.pybricks.com) in Android Chrome or desktop Chrome/Edge (Web Bluetooth).
# iOS Safari has no Web Bluetooth: use a Web-Bluetooth browser app (e.g. WebBLE) instead.
# Typed lines reach usys.stdin; print() lines come back to the phone terminal.
#
# Protocol (one line each, newline-terminated):
#   phone -> hub   "CONSENT YES"            opt-in: nothing is dispensed before this line
#                  "CONSENT NO"             opt-out: forget consent, refuse further commands
#                  "E <id> <emotion>"       one emotion event; <id> is a unique event id from the phone
#   hub -> phone   "READY ..." / "CONSENT?" / "CONSENT OK" / "CONSENT OFF"
#                  "OK <emotion> <n>"       exactly one ball seen by the exit sensor; n = balls since power-on
#                  "DUP <id>"               id already paid: no ball (exactly one payout per emotion event)
#                  "EMPTY"                  one full rotor turn (6 pockets) without a ball at the sensor
#                  "JAM"                    stalled again after REV_TRIES reversals
#                  "ERR <text>"             malformed line / unknown emotion / no consent
#
# Mechanism: motor (port A) -> 8t -> 24t clutch gear -> 6-pocket rotor (3 motor turns per rotor turn,
# 180 motor deg per pocket). Colour Sensor (port B) looks across the 20 mm exit chute.
# Lanes: every emotion maps to lane A (the only modelled exit). Lane B (reverse turning) is R0, not built.
#
# All constants marked ASSUMED were not measured on a rig.

from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.parameters import Port, Color, Direction, Stop
from pybricks.tools import wait, StopWatch
from usys import stdin
from uselect import poll

GEAR = 3                    # motor turns per rotor turn (8t -> 24t)
POCKETS = 6
STEP = 360 * GEAR // POCKETS          # 180 motor deg per pocket
SPEED = 360                 # motor deg/s (= META run_speed_dps); rotor 120 deg/s
DRY_TURN = 360 * GEAR + STEP // 2     # motor deg without a ball before "EMPTY" (one rotor turn + half a pocket)
REV_DEG = 108               # motor deg backed off on a stall (0.3 s at 360 deg/s, like the arena)
REV_TRIES = 3               # stalls per command before "JAM"
EDGE_MARGIN = 15            # reflection % above the empty-chute baseline that counts as a ball (ASSUMED)
SEEN_HOLD_MS = 600          # keep watching this long after braking (stragglers are reported, not hidden)
MAX_IDS = 64                # remembered event ids (oldest dropped)

# Emotion -> (lane, light colour, 5x5 icon rows as strings: '#' = full pixel). Bold, one per emotion.
EMOTIONS = {
    "happy":  ("A", Color.YELLOW, [".....", ".#.#.", ".....", "#...#", ".###."]),
    "sad":    ("A", Color.BLUE,   [".....", ".#.#.", ".....", ".###.", "#...#"]),
    "angry":  ("A", Color.RED,    ["#...#", ".#.#.", ".....", ".###.", "#...#"]),
    "calm":   ("A", Color.GREEN,  [".....", "##.##", ".....", ".###.", "....."]),
    "surprised": ("A", Color.MAGENTA, [".#.#.", ".....", ".###.", ".#.#.", ".###."]),
}

hub = PrimeHub()
rotor = Motor(Port.A, Direction.CLOCKWISE)
eye = ColorSensor(Port.B)
keys = poll()
keys.register(stdin)

consent = False
paid = []                   # event ids already paid
count = 0


def show(emotion):
    lane, colour, rows = EMOTIONS[emotion]
    hub.light.on(colour)
    hub.display.off()
    for r in range(5):
        for c in range(5):
            if rows[r][c] == "#":
                hub.display.pixel(r, c, 100)


def baseline():
    s = 0
    for _ in range(10):
        s += eye.reflection()
        wait(5)
    return s // 10


def dispense_one():
    """Run the rotor until the exit sensor sees a rising edge (one ball), then brake.
    Returns 'OK', 'EMPTY' or 'JAM'."""
    base = baseline()
    above = False            # sensor state, for edge detection
    start = rotor.angle()
    stalls = 0
    rotor.run(SPEED)
    while True:
        r = eye.reflection()
        if not above and r > base + EDGE_MARGIN:
            rotor.brake()                       # rising edge: one ball crossed the beam
            return "OK"
        above = r > base + EDGE_MARGIN // 2
        if rotor.stalled():
            stalls += 1
            if stalls > REV_TRIES:
                rotor.brake()
                return "JAM"
            rotor.run_angle(SPEED, -REV_DEG, then=Stop.BRAKE)   # back off: free the wedged ball
            rotor.run(SPEED)
        if rotor.angle() - start > DRY_TURN:     # a whole dry rotor turn: no ball in any pocket
            rotor.brake()
            return "EMPTY"
        wait(2)


def watch_stragglers(ms):
    """After braking, count further rising edges (a double would show here). Report, never hide."""
    base_hi = baseline() + EDGE_MARGIN
    t = StopWatch()
    extra = 0
    above = True
    while t.time() < ms:
        r = eye.reflection()
        if not above and r > base_hi:
            extra += 1
        above = r > base_hi - EDGE_MARGIN // 2
        wait(2)
    return extra


def handle(line):
    global consent, count
    parts = line.split()
    if not parts:
        return
    if parts[0] == "CONSENT" and len(parts) == 2:
        consent = parts[1] == "YES"
        print("CONSENT OK" if consent else "CONSENT OFF")
        if not consent:
            hub.light.off()
            hub.display.off()
        return
    if parts[0] != "E" or len(parts) != 3:
        print("ERR expected 'E <id> <emotion>'")
        return
    if not consent:
        print("ERR no consent: send 'CONSENT YES' first")
        return
    eid, emo = parts[1], parts[2].lower()
    if emo not in EMOTIONS:
        print("ERR unknown emotion " + emo)
        return
    if eid in paid:
        print("DUP " + eid)
        return
    paid.append(eid)                 # an id is spent even if the hopper is empty or jammed: no retry payout
    if len(paid) > MAX_IDS:
        paid.pop(0)
    show(emo)
    res = dispense_one()
    if res == "OK":
        count += 1
        extra = watch_stragglers(SEEN_HOLD_MS)
        print("OK %s %d" % (emo, count) + (" EXTRA %d" % extra if extra else ""))
    else:
        print(res)


print("READY g0u01: emotions " + " ".join(sorted(EMOTIONS)))
print("CONSENT? send 'CONSENT YES' to opt in")
buf = ""
while True:
    if keys.poll(0):
        ch = stdin.read(1)
        if ch in ("\n", "\r"):
            handle(buf.strip())
            buf = ""
        else:
            buf += ch
    wait(5)
