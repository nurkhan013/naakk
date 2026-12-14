import time
import keyboard

from capture import ScreenCapture
from vision import TargetDetector
from controller import AimController
from input import RelativeMouse
from config import CaptureConfig, VisionConfig, AimConfig, Hotkeys


def main():
    cap_cfg = CaptureConfig()
    vis_cfg = VisionConfig()
    aim_cfg = AimConfig()
    keys = Hotkeys()

    capture = ScreenCapture(cap_cfg.region_size)
    detector = TargetDetector(vis_cfg)
    controller = AimController(aim_cfg)
    mouse = RelativeMouse()

    print("CS 1.6 head aim prototype")
    print(f"Зажми {keys.trigger} для наведения. Выход: {keys.exit_key}")

    try:
        while True:
            if keyboard.is_pressed(keys.exit_key):
                break

            active = keyboard.is_pressed(keys.trigger)
            frame = capture.grab_center()

            if active:
                target = detector.find_best_target(frame)
                move_x, move_y = controller.compute_move(target, frame.shape)
                mouse.move(move_x, move_y)

            time.sleep(0.001)
    except KeyboardInterrupt:
        pass
    finally:
        print("Выход.")


if __name__ == "__main__":
    main()
