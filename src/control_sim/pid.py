from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class PIDTerms:
    proportional: float
    integral: float
    derivative: float
    unclamped_output: float
    output: float

@dataclass
class PIDController:
    """Discrete PID with output saturation, derivative filtering and anti-windup."""
    kp: float
    ki: float
    kd: float
    dt: float
    output_min: float = float("-inf")
    output_max: float = float("inf")
    derivative_filter_tau: float = 0.02

    def __post_init__(self) -> None:
        if self.dt <= 0:
            raise ValueError("dt must be positive")
        if self.output_min >= self.output_max:
            raise ValueError("output_min must be smaller than output_max")
        if self.derivative_filter_tau < 0:
            raise ValueError("derivative_filter_tau cannot be negative")
        self.reset()

    def reset(self) -> None:
        self._integral = 0.0
        self._previous_measurement: Optional[float] = None
        self._filtered_derivative = 0.0

    def update(self, setpoint: float, measurement: float) -> PIDTerms:
        error = setpoint - measurement
        proportional = self.kp * error

        if self._previous_measurement is None:
            raw_derivative = 0.0
        else:
            raw_derivative = -(measurement - self._previous_measurement) / self.dt

        if self.derivative_filter_tau == 0:
            self._filtered_derivative = raw_derivative
        else:
            alpha = self.dt / (self.derivative_filter_tau + self.dt)
            self._filtered_derivative += alpha * (
                raw_derivative - self._filtered_derivative
            )
        derivative = self.kd * self._filtered_derivative

        candidate_integral = self._integral + self.ki * error * self.dt
        candidate_output = proportional + candidate_integral + derivative
        high = candidate_output > self.output_max
        low = candidate_output < self.output_min
        drives_inward = (high and error < 0) or (low and error > 0)
        if (not high and not low) or drives_inward:
            self._integral = candidate_integral

        unclamped = proportional + self._integral + derivative
        output = min(self.output_max, max(self.output_min, unclamped))
        self._previous_measurement = measurement
        return PIDTerms(proportional, self._integral, derivative, unclamped, output)
