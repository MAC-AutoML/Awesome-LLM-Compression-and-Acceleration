import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import model
import analyze


class SurveyChecks(unittest.TestCase):
    def test_data(self):
        analyze.check()

    def test_retention(self):
        self.assertEqual([round(x, 1) for _, x in analyze.gains()], [65.4, 17.5, 6.1, 3.8])

    def test_request(self):
        self.assertEqual(model.request_ms(2, 10, 4, 1, 2, 3), 15)
        self.assertEqual(model.request_ms(2, 10, 4, 7, 2, 3), 27)

    def test_memory(self):
        self.assertAlmostEqual(model.memory_gb(16.06, 32, 4096, 128), 33.239869184)

    def test_limit(self):
        batch, limit = model.crossover(0)
        self.assertAlmostEqual(batch, 31.2)
        self.assertEqual(round(limit), 3927)
        self.assertTrue(math.isinf(model.crossover(4096)[0]))
        self.assertGreater(model.crossover(2048)[0], batch)

    def test_fraction(self):
        self.assertAlmostEqual(model.stage_speedup(0.5, 2), 4/3)
        with self.assertRaises(ValueError):
            model.stage_speedup(1.1, 2)
        with self.assertRaises(ValueError):
            model.crossover(-1)
