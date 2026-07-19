from dataclasses import dataclass

@dataclass
class SecondOrderPlant:
    """Mass-spring-damper plant integrated with semi-implicit Euler."""
    mass: float = 1.0
    damping: float = 1.2
    stiffness: float = 1.0
    input_gain: float = 1.0
    position: float = 0.0
    velocity: float = 0.0

    def __post_init__(self) -> None:
        if self.mass <= 0:
            raise ValueError("mass must be positive")
        if self.damping < 0 or self.stiffness < 0:
            raise ValueError("damping and stiffness cannot be negative")

    def reset(self, position: float = 0.0, velocity: float = 0.0) -> None:
        self.position = position
        self.velocity = velocity

    def step(self, control_input: float, dt: float, disturbance: float = 0.0) -> float:
        if dt <= 0:
            raise ValueError("dt must be positive")
        force = self.input_gain * control_input + disturbance
        acceleration = (
            force - self.damping * self.velocity - self.stiffness * self.position
        ) / self.mass
        self.velocity += acceleration * dt
        self.position += self.velocity * dt
        return self.position
