import ctypes
import time

MOUSEEVENTF_MOVE = 0x0001


class RelativeMouse:
    def __init__(self, cooldown_s: float = 0.001):
        self.cooldown_s = cooldown_s
        self._last = 0.0

    def move(self, dx: int, dy: int):
        now = time.perf_counter()
        if now - self._last < self.cooldown_s:
            return
        if dx == 0 and dy == 0:
            return

        ctypes.windll.user32.mouse_event(MOUSEEVENTF_MOVE, dx, dy, 0, 0)
        self._last = now
