import cv2
import numpy as np

from config import VisionConfig


class TargetDetector:
    def __init__(self, cfg: VisionConfig):
        self.cfg = cfg

    def find_best_target(self, frame_bgr: np.ndarray):
        hsv = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(
            hsv,
            np.array(self.cfg.hsv_lower, dtype=np.uint8),
            np.array(self.cfg.hsv_upper, dtype=np.uint8),
        )

        kernel_small = np.ones((3, 3), np.uint8)
        kernel_big = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_small)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel_big)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not contours:
            return None

        h, w = frame_bgr.shape[:2]
        frame_area = h * w
        center_x = w / 2.0
        center_y = h / 2.0

        best = None
        best_score = float("inf")

        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area < self.cfg.min_area:
                continue
            if area > frame_area * self.cfg.max_area_ratio:
                continue

            x, y, bw, bh = cv2.boundingRect(cnt)
            aspect = bh / max(bw, 1)

            cx = x + bw / 2.0

            # Если объект вытянутый вертикально — вероятно тело.
            # Тогда целимся выше центра.
            if aspect > 1.4:
                cy = y + bh * (0.5 - self.cfg.aim_height_ratio)
            else:
                # Если объект почти квадратный — вероятно голова/верх модели.
                # Тогда целимся ближе к центру объекта.
                cy = y + bh * 0.35

            dist = np.hypot(cx - center_x, cy - center_y)

            # Небольшой бонус объектам, которые выше по экрану,
            # потому что в шутерах это чаще голова/верх модели.
            score = dist - y * 0.15

            if score < best_score:
                best_score = score
                best = (cx, cy, x, y, bw, bh)

        return best
