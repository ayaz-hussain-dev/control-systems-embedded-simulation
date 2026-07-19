# Architecture

- `pid.py` handles controller state, anti-windup, derivative filtering and saturation.
- `plant.py` implements the second-order mass-spring-damper model.
- `sensors.py` adds noise, bias and ADC-style quantisation.
- `simulation.py` runs the fixed-step loop and applies actuator constraints.
- `metrics.py` calculates rise time, settling time, overshoot and RMSE.
- `io.py` creates CSV, JSON and optional plot outputs.

The fixed sampling interval and simple numerical integration keep the behaviour
transparent and make the model easy to test and explain.
