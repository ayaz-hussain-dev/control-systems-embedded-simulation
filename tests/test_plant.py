import unittest
from control_sim.plant import SecondOrderPlant

class PlantTests(unittest.TestCase):
    def test_positive_input_moves_positive(self):
        plant = SecondOrderPlant()
        for _ in range(100):
            plant.step(1, 0.01)
        self.assertGreater(plant.position, 0)
    def test_reset(self):
        plant = SecondOrderPlant(position=2, velocity=3)
        plant.reset()
        self.assertEqual((plant.position, plant.velocity), (0, 0))

if __name__ == "__main__":
    unittest.main()
