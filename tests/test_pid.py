import unittest
from control_sim.pid import PIDController

class PIDTests(unittest.TestCase):
    def test_invalid_dt(self):
        with self.assertRaises(ValueError):
            PIDController(1, 0, 0, 0)
    def test_clamp(self):
        pid = PIDController(100, 0, 0, 0.1, -2, 2)
        self.assertEqual(pid.update(1, 0).output, 2)
    def test_integral_accumulates(self):
        pid = PIDController(0, 1, 0, 0.5, -100, 100)
        first = pid.update(1, 0).integral
        second = pid.update(1, 0).integral
        self.assertGreater(second, first)

if __name__ == "__main__":
    unittest.main()
