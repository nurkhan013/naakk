import numpy as np

from config import AimConfig


class AimController:
    def __init__(self, cfg: AimConfig):
        self.cfg = cfg
        self.smooth_dx = 0.0
        self.smooth_dy = 0.0

    def _apply_deadzone(self, value: float) -> float:
        if abs(value) < self.cfg.deadzone_px:
            return 0.0
        return value

    def _scale_error(self, err: float) -> float:
        # Мягкая нелинейность:
        # большие ошибки двигают сильно, малые — аккуратно.
        sign = 1.0 if err >= 0 else -1.0
        magnitude = abs(err)
        scaled = magnitude ** 0.85
        return sign * scaled * self.cfg.sensitivity_gain

    def compute_move(self, target_point, frame_size):
        if target_point is None:
            self.smooth_dx *= 0.5
            self.smooth_dy *= 0.5
            return 0, 0

        tx, ty = target_point[:2]
        h, w = frame_size[:2]

        err_x = self._apply_deadzone(tx - w / 2.0)
        err_y = self._apply_deadzone(ty - h / 2.0)

        raw_dx = self._scale_error(err_x)
        raw_dy = self._scale_error(err_y)

        s = self.cfg.smoothing
        self.smooth_dx = self.smooth_dx * (1.0 - s) + raw_dx * s
        self.smooth_dy = self.smooth_dy * (1.0 - s) + raw_dy * s

        move_x = int(np.clip(self.smooth_dx, -self.cfg.max_move_px, self.cfg.max_move_px))
        move_y = int(np.clip(self.smooth_dy, -self.cfg.max_move_px, self.cfg.max_move_px))

        return move_x, move_y
