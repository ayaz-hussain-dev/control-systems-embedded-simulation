from control_sim import PIDController, SecondOrderPlant, SensorModel, SimulationConfig, run_simulation
result = run_simulation(
    PIDController(4.5, 1.8, 0.45, 0.01, -5, 5),
    SecondOrderPlant(),
    SensorModel(noise_std=0.01, resolution=0.002, seed=7),
    SimulationConfig(duration=12, dt=0.01, setpoint=1),
)
print(result.summary())
