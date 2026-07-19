import unittest
from control_sim import PIDController, SecondOrderPlant, SensorModel, SimulationConfig, run_simulation

class SimulationTests(unittest.TestCase):
    def test_tracks_setpoint(self):
        dt = 0.01
        result = run_simulation(
            PIDController(4.5, 1.8, 0.45, dt, -5, 5),
            SecondOrderPlant(), SensorModel(seed=1),
            SimulationConfig(duration=12, dt=dt, setpoint=1)
        )
        self.assertLess(abs(result.output[-1] - 1), 0.08)
    def test_lengths_match(self):
        dt = 0.02
        result = run_simulation(PIDController(2, .5, .1, dt, -5, 5),
                                SecondOrderPlant(), SensorModel(seed=1),
                                SimulationConfig(duration=1, dt=dt))
        self.assertEqual(len({len(result.time), len(result.output), len(result.control)}), 1)

if __name__ == "__main__":
    unittest.main()
