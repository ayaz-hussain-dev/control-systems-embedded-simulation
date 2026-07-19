from dataclasses import dataclass
from math import sqrt
from typing import Sequence

@dataclass(frozen=True)
class ResponseMetrics:
    rise_time: float | None
    settling_time: float | None
    overshoot_percent: float
    steady_state_error: float
    rmse: float

def calculate_metrics(time: Sequence[float], setpoint: Sequence[float],
                      output: Sequence[float], settling_band: float = 0.02) -> ResponseMetrics:
    if not time or len(time) != len(setpoint) or len(time) != len(output):
        raise ValueError("arrays must be non-empty and equal length")
    target = setpoint[-1]
    scale = max(abs(target), 1e-12)
    low, high = 0.1 * target, 0.9 * target
    rise_start = rise_end = None
    for t, y in zip(time, output):
        crossed_low = y >= low if target >= 0 else y <= low
        crossed_high = y >= high if target >= 0 else y <= high
        if rise_start is None and crossed_low:
            rise_start = t
        if rise_start is not None and crossed_high:
            rise_end = t
            break
    rise_time = None if rise_start is None or rise_end is None else rise_end - rise_start
    band = settling_band * scale
    settling_time = None
    for i in range(len(output)):
        if all(abs(y - target) <= band for y in output[i:]):
            settling_time = time[i]
            break
    peak = max(output) if target >= 0 else min(output)
    overshoot = max(0.0, ((peak - target) if target >= 0 else (target - peak)) / scale * 100)
    rmse = sqrt(sum((sp - y) ** 2 for sp, y in zip(setpoint, output)) / len(output))
    return ResponseMetrics(rise_time, settling_time, overshoot, target - output[-1], rmse)
