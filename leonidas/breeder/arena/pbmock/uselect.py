from world import W, STDIN

POLLIN = 1


class _Poll:
    def __init__(self):
        self.objs = []

    def register(self, obj, mask=POLLIN):
        self.objs.append(obj)

    def unregister(self, obj):
        self.objs.remove(obj)

    def poll(self, timeout=-1):
        W.advance(0.001)
        if W.line_ready():
            return [(STDIN, POLLIN)]
        if not W.lines and not W.pending and (W.wait_input_since is not None and W.t - W.wait_input_since > 10.0):
            raise SystemExit("stdin exhausted")
        if W.wait_input_since is None:
            W.wait_input_since = W.t
        if timeout and timeout > 0:
            W.advance(timeout / 1000.0)
        return [(STDIN, POLLIN)] if W.line_ready() else []

    def ipoll(self, timeout=-1):
        return iter(self.poll(timeout))


def poll():
    return _Poll()


def select(r, w, x, timeout=None):
    return ([STDIN] if _Poll().poll(0 if timeout is None else timeout * 1000) else [], [], [])
