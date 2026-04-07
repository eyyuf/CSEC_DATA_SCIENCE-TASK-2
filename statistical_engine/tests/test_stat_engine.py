import unittest
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):
    def test_mean_odd_even(self):
        # Odd list
        engine_odd = StatEngine([1, 2, 3])
        self.assertEqual(engine_odd.get_mean(), 2.0)
        
        # Even list
        engine_even = StatEngine([1, 2, 3, 4])
        self.assertEqual(engine_even.get_mean(), 2.5)

    def test_median_odd_even(self):
        # Odd list
        engine_odd = StatEngine([1, 3, 2])
        self.assertEqual(engine_odd.get_median(), 2.0)
        
        # Even list
        engine_even = StatEngine([1, 4, 2, 3])
        self.assertEqual(engine_even.get_median(), 2.5)

    def test_empty_list_handling(self):
        engine = StatEngine([])
        with self.assertRaises(ZeroDivisionError):
            engine.get_mean()
        with self.assertRaises(ZeroDivisionError):
            engine.get_median()
        with self.assertRaises(ZeroDivisionError):
            engine.get_mode()

    def test_standard_deviation_known_outcome(self):
        # Population std dev of [1, 2, 3]
        # Mean = 2
        # Variance = ((1-2)^2 + (2-2)^2 + (3-2)^2) / 3 = (1 + 0 + 1) / 3 = 0.666...
        # Std Dev = sqrt(0.666...) = 0.81649658
        engine = StatEngine([1, 2, 3])
        std_dev = engine.get_standard_deviation(is_sample=False)
        self.assertAlmostEqual(std_dev, 0.81649658, places=7)

    def test_mixed_data_cleaning(self):
        engine = StatEngine([1, '2', 3.0, None])
        self.assertEqual(engine.data, [1.0, 2.0, 3.0])

    def test_multimodal_distribution(self):
        engine = StatEngine([1, 1, 2, 2, 3])
        self.assertEqual(set(engine.get_mode()), {1.0, 2.0})

    def test_unique_values_message(self):
        engine = StatEngine([1, 2, 3])
        self.assertEqual(engine.get_mode(), "All values are unique.")

if __name__ == '__main__':
    unittest.main()
