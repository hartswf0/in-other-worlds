class _Enum:
    def __init__(self, *names):
        for n in names:
            setattr(self, n, n)


Port = _Enum("A", "B", "C", "D", "E", "F", "S1", "S2", "S3", "S4")
Stop = _Enum("COAST", "COAST_SMART", "BRAKE", "HOLD", "NONE")
Direction = _Enum("CLOCKWISE", "COUNTERCLOCKWISE")
Color = _Enum("BLACK", "GRAY", "WHITE", "RED", "ORANGE", "BROWN", "YELLOW", "GREEN", "CYAN", "BLUE",
              "VIOLET", "MAGENTA", "NONE")
Button = _Enum("LEFT", "RIGHT", "CENTER", "BLUETOOTH", "UP", "DOWN")
Side = _Enum("TOP", "BOTTOM", "FRONT", "BACK", "LEFT", "RIGHT")
Axis = _Enum("X", "Y", "Z")
Icon = _Enum("HAPPY", "SAD", "HEART", "UP", "DOWN")
