"""Motor and sensors bound to the virtual machine (world.W). The first Motor created is the drive."""
from world import W

_motors = []


class _Control:
    def limits(self, *a, **k):
        W.log.append(("control.limits", a, k))
        return (1000, 2000, 200)

    def pid(self, *a, **k):
        return (0, 0, 0, 0, 0)

    def target_tolerances(self, *a, **k):
        return (10, 10)

    def stall_tolerances(self, *a, **k):
        return (20, 200)


class Motor:
    def __init__(self, port, positive_direction=None, gears=None, reset_angle=True, profile=None):
        if W.dc_machine and not _motors:
            # Pybricks refuses Motor() on a motor without a rotation sensor (21980): the device is not a servo
            raise OSError(19, "ENODEV: Motor() needs a motor with a rotation sensor; the drive port has a "
                              "21980 Medium Motor (no sensor): use DCMotor()")
        self.port = port
        self.drive = not _motors
        _motors.append(self)
        self.control = _Control()
        self._done = True

    # --- state
    def angle(self):
        W.advance(0.0005)
        return int(round(W.angle - W.angle_offset))

    def speed(self, window=None):
        return int(round(getattr(W, "cur_speed", 0.0)))

    def reset_angle(self, angle=None):
        W.angle_offset = W.angle - (angle or 0)

    def stalled(self):
        W.advance(0.0005)
        return W.stall_time >= 0.2

    def load(self):
        return 180 if W.stall_time >= 0.2 else 20

    def done(self):
        W.advance(0.0005)
        if W.mode == "target":
            return abs(W.target - W.angle) < 1.0 or W.stall_time >= 0.2
        return W.mode in ("stop",)

    # --- commands
    def stop(self):
        W.mode, W.speed_cmd = "stop", 0.0

    brake = stop
    hold = stop

    def run(self, speed):
        W.mode, W.speed_cmd = "speed", float(speed)

    def dc(self, duty):
        W.mode, W.speed_cmd = "dc", float(duty) * W.dc_deg_per_pct

    def track_target(self, target):
        W.mode, W.target, W.speed_cmd = "target", float(target) + W.angle_offset, 1000.0

    def run_target(self, speed, target_angle, then=None, wait=True):
        W.mode, W.speed_cmd, W.target = "target", float(speed), float(target_angle) + W.angle_offset
        if wait:
            t0 = W.t
            while not self.done():
                W.advance(0.01)
                if W.t - t0 > 30:
                    break
            if W.stall_time >= 0.2:
                self.stop()

    def run_angle(self, speed, rotation_angle, then=None, wait=True):
        tgt = W.angle - W.angle_offset + (rotation_angle if speed >= 0 else -abs(rotation_angle))
        self.run_target(abs(speed), tgt, then, wait)

    def run_time(self, speed, time, then=None, wait=True):
        self.run(speed)
        if wait:
            W.advance(time / 1000.0)
            self.stop()

    def run_until_stalled(self, speed, then=None, duty_limit=None):
        """Homing: the mock has a hard stop 30 deg away in the reverse direction (or is jammed)."""
        self.run(speed)
        travelled = 0.0
        t0 = W.t
        while W.stall_time < 0.2 and travelled < 30.0 and W.t - t0 < 10:
            a0 = W.angle
            W.advance(0.01)
            travelled += abs(W.angle - a0)
        self.stop()
        return self.angle()


class _Sensor:
    def __init__(self, port, *a, **k):
        self.port = port


class ColorSensor(_Sensor):
    def reflection(self):
        W.advance(0.0005)
        return 60 if W.in_beam() else 8

    def ambient(self):
        return 5

    def color(self, surface=True):
        W.advance(0.0005)
        return "RED" if W.in_beam() else "NONE"

    def hsv(self, surface=True):
        return (0, 80, 60) if W.in_beam() else (0, 0, 5)

    def detectable_colors(self, *a):
        return None

    @property
    def lights(self):
        return _Lights()


class _Lights:
    def on(self, *a):
        pass

    def off(self):
        pass


class UltrasonicSensor(_Sensor):
    def distance(self):
        W.advance(0.0005)
        return 40 if W.in_beam() else 2000

    def presence(self):
        return False

    @property
    def lights(self):
        return _Lights()


class ColorDistanceSensor(ColorSensor):
    def distance(self):
        return 10 if W.in_beam() else 100


class ForceSensor(_Sensor):
    def pressed(self, force=3):
        return W.in_beam()

    def touched(self):
        return W.in_beam()

    def force(self):
        return 5.0 if W.in_beam() else 0.0

    def distance(self):
        return 0.0


class DCMotor:
    """Pybricks DCMotor: a motor without a rotation sensor (e.g. 21980). Like the real class it has dc(), stop(),
    brake() and settings() only: angle(), speed(), run*(), stalled(), control ... raise AttributeError."""

    def __init__(self, port, positive_direction=None):
        self.port = port
        self.drive = not _motors
        _motors.append(self)
        self._sign = -1.0 if positive_direction == "COUNTERCLOCKWISE" else 1.0
        self._max_voltage = 9000

    def dc(self, duty):
        duty = max(-100.0, min(100.0, float(duty)))
        if self.drive:
            W.mode, W.speed_cmd = "dc", self._sign * duty * W.dc_deg_per_pct

    def stop(self):
        if self.drive:
            W.mode, W.speed_cmd = "stop", 0.0

    def brake(self):
        if self.drive:
            W.mode, W.speed_cmd = "stop", 0.0

    def settings(self, max_voltage=None):
        if max_voltage is None:
            return (self._max_voltage,)
        self._max_voltage = int(max_voltage)
