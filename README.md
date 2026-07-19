# Control Systems Embedded Simulation

A discrete-time Python simulator for a PID controller driving a second-order
mass-spring-damper plant. The model includes embedded-system effects such as
sensor noise, ADC quantisation, actuator saturation, slew-rate limits and fixed
sampling time.

## Features

- PID control with filtered derivative action
- Conditional anti-windup
- Step and ramp setpoints
- Sensor noise, bias and quantisation
- Actuator output and slew-rate limits
- Optional external disturbance
- Rise time, settling time, overshoot, steady-state error and RMSE
- CSV, JSON and optional Matplotlib reports
- Unit tests and GitHub Actions CI

## Structure

```text
control-systems-embedded-simulation/
├── src/control_sim/
├── tests/
├── examples/
├── docs/
├── pyproject.toml
└── README.md
```

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[plot]"
```

## Run

```powershell
control-sim
control-sim --kp 5.0 --ki 2.0 --kd 0.5 --disturbance-time 6 --disturbance-force -0.4
control-sim --profile ramp --ramp-duration 5 --noise-std 0.03
```

Results are written to `reports/` as a time-series CSV, JSON summary and,
when Matplotlib is installed, response and control-signal plots.

## Test

```powershell
python -m unittest discover -s tests -v
```

The derivative acts on the measured signal to reduce derivative kick when the
setpoint changes. See [`docs/architecture.md`](docs/architecture.md) for the
module design.
