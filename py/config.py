from dataclasses import dataclass


@dataclass
class CaptureConfig:
    region_size: int = 260


@dataclass
class VisionConfig:
    # Стартовый HSV-подбор под CS 1.6.
    # Может потребоваться ручная подстройка под твои модели/карту/освещение.
    hsv_lower: tuple = (0, 120, 80)
    hsv_upper: tuple = (25, 255, 255)

    min_area: int = 180
    max_area_ratio: float = 0.45

    # Чем больше, тем выше точка прицеливания.
    # Для головы обычно 0.35..0.55
    aim_height_ratio: float = 0.45


@dataclass
class AimConfig:
    sensitivity_gain: float = 0.12
    deadzone_px: float = 2.5
    smoothing: float = 0.35
    max_move_px: int = 25


@dataclass
class Hotkeys:
    trigger: str = "alt"
    exit_key: str = "ctrl+q"
