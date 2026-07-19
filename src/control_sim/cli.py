import argparse, json
from .io import save_result
from .pid import PIDController
from .plant import SecondOrderPlant
from .sensors import SensorModel
from .simulation import SimulationConfig, run_simulation

def build_parser():
    parser = argparse.ArgumentParser(description="Run an embedded-style PID simulation.")
    parser.add_argument("--kp", type=float, default=4.5)
    parser.add_argument("--ki", type=float, default=1.8)
    parser.add_argument("--kd", type=float, default=0.45)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--duration", type=float, default=12.0)
    parser.add_argument("--setpoint", type=float, default=1.0)
    parser.add_argument("--profile", choices=("step", "ramp"), default="step")
    parser.add_argument("--ramp-duration", type=float, default=4.0)
    parser.add_argument("--noise-std", type=float, default=0.01)
    parser.add_argument("--sensor-resolution", type=float, default=0.002)
    parser.add_argument("--output-limit", type=float, default=5.0)
    parser.add_argument("--slew-rate", type=float, default=20.0)
    parser.add_argument("--mass", type=float, default=1.0)
    parser.add_argument("--damping", type=float, default=1.2)
    parser.add_argument("--stiffness", type=float, default=1.0)
    parser.add_argument("--disturbance-time", type=float)
    parser.add_argument("--disturbance-force", type=float, default=0.0)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--output-dir", default="reports")
    return parser

def main(argv=None):
    a = build_parser().parse_args(argv)
    controller = PIDController(a.kp, a.ki, a.kd, a.dt, -abs(a.output_limit), abs(a.output_limit))
    plant = SecondOrderPlant(a.mass, a.damping, a.stiffness)
    sensor = SensorModel(a.noise_std, a.sensor_resolution, seed=a.seed)
    config = SimulationConfig(a.duration, a.dt, a.setpoint, a.profile, a.ramp_duration,
                              a.slew_rate, a.disturbance_time, a.disturbance_force)
    result = run_simulation(controller, plant, sensor, config)
    paths = save_result(result, a.output_dir)
    print(json.dumps(result.summary(), indent=2))
    for name, path in paths.items():
        print(f"{name}: {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
