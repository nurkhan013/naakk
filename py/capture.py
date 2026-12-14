import mss
import numpy as np


class ScreenCapture:
    def __init__(self, region_size: int):
        self.region_size = region_size
        self.sct = mss.mss()

    def grab_center(self) -> np.ndarray:
        monitor = self.sct.monitors[1]
        cx = monitor["left"] + monitor["width"] // 2
        cy = monitor["top"] + monitor["height"] // 2

        half = self.region_size // 2
        region = {
            "left": cx - half,
            "top": cy - half,
            "width": self.region_size,
            "height": self.region_size,
        }

        shot = self.sct.grab(region)
        frame = np.asarray(shot)[:, :, :3]
        return frame
