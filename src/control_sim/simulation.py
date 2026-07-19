from dataclasses import asdict, dataclass
from .metrics import ResponseMetrics, calculate_metrics
from .pid import PIDController
from .plant import SecondOrderPlant
from .sensors import SensorModel

@dataclass(frozen=True)
class SimulationConfig:
    duration: float = 12.0
    dt: float = 0.01
    setpoint: float = 1.0
    setpoint_profile: str = "step"
    ramp_duration: float = 4.0
    actuator_slew_rate: float | None = None
    disturbance_time: float | None = None
    disturbance_force: float = 0.0

    def __post_init__(self) -> None:
        if self.duration <= 0 or self.dt <= 0:
            raise ValueError("duration and dt must be positive")
        if self.setpoint_profile not in {"step", "ramp"}:
            raise ValueError("profile must be step or ramp")
        if self.ramp_duration <= 0:
            raise ValueError("ramp_duration must be positive")

@dataclass(frozen=True)
class SimulationResult:
    time: list[float]
    setpoint: list[float]
    output: list[float]
    measured_output: list[float]
    control: list[float]
    proportional: list[float]
    integral: list[float]
    derivative: list[float]
    metrics: ResponseMetrics

    def summary(self):
        return asdict(self.metrics)

def _setpoint(config: SimulationConfig, t: float) -> float:
    if config.setpoint_profile == "step":
        return config.setpoint
    return config.setpoint * min(1.0, max(0.0, t / config.ramp_duration))

def run_simulation(controller: PIDController, plant: SecondOrderPlant,
                   sensor: SensorModel, config: SimulationConfig) -> SimulationResult:
    controller.reset()
    plant.reset()
    series = {k: [] for k in (
        "time", "setpoint", "output", "measured_output", "control",
        "proportional", "integral", "derivative"
    )}
    control = 0.0
    for index in range(int(round(config.duration / config.dt)) + 1):
        t = index * config.dt
        target = _setpoint(config, t)
        measurement = sensor.read(plant.position)
        terms = controller.update(target, measurement)
        requested = terms.output
        if config.actuator_slew_rate is not None:
            change = config.actuator_slew_rate * config.dt
            requested = min(control + change, max(control - change, requested))
        control = requested
        disturbance = 0.0
        if config.disturbance_time is not None and t >= config.disturbance_time:
            disturbance = config.disturbance_force
        series["time"].append(t)
        series["setpoint"].append(target)
        series["output"].append(plant.position)
        series["measured_output"].append(measurement)
        series["control"].append(control)
        series["proportional"].append(terms.proportional)
        series["integral"].append(terms.integral)
        series["derivative"].append(terms.derivative)
        plant.step(control, config.dt, disturbance)
    metrics = calculate_metrics(series["time"], series["setpoint"], series["output"])
    return SimulationResult(**series, metrics=metrics)
