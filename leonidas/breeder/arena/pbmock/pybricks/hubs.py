from world import W


class _Any:
    def __getattr__(self, name):
        def f(*a, **k):
            W.log.append(("hub", name))
            return 0
        return f


class _Hub:
    def __init__(self, *a, **k):
        self.light = _Any()
        self.display = _Any()
        self.speaker = _Any()
        self.imu = _Any()
        self.buttons = _Any()
        self.battery = _Any()
        self.system = _Any()
        self.ble = _Any()


PrimeHub = InventorHub = EssentialHub = TechnicHub = CityHub = MoveHub = ThisHub = _Hub
