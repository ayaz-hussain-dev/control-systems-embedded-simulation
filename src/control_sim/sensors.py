from dataclasses import dataclass
import random

@dataclass
class SensorModel:
    noise_std: float = 0.0
    resolution: float = 0.0
    bias: float = 0.0
    seed: int | None = None

    def __post_init__(self) -> None:
        if self.noise_std < 0 or self.resolution < 0:
            raise ValueError("noise and resolution cannot be negative")
        self._rng = random.Random(self.seed)

    def read(self, true_value: float) -> float:
        measured = true_value + self.bias
        if self.noise_std:
            measured += self._rng.gauss(0.0, self.noise_std)
        if self.resolution:
            measured = round(measured / self.resolution) * self.resolution
        return measured
