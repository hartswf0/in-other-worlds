from world import W


def wait(ms):
    W.advance(max(0.0, ms) / 1000.0)


class StopWatch:
    def __init__(self):
        self.t0 = W.t
        self.paused_at = None

    def time(self):
        W.advance(0.0005)
        return int(((self.paused_at if self.paused_at is not None else W.t) - self.t0) * 1000)

    def reset(self):
        self.t0 = W.t

    def pause(self):
        self.paused_at = W.t

    def resume(self):
        if self.paused_at is not None:
            self.t0 += W.t - self.paused_at
            self.paused_at = None


def multitask(*a, **k):
    raise NotImplementedError("multitask is not mocked")


def run_task(*a, **k):
    raise NotImplementedError("run_task is not mocked")
