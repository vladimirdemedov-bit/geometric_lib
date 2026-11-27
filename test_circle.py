import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        res = area(5)
        self.assertAlmostEqual(res, 78.5398, places=4)

    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_float(self):
        res = area(2.5)
        self.assertAlmostEqual(res, 19.6349540849, places=4)

    def test_area_large(self):
        res = area(10**6)
        self.assertAlmostEqual(res, 3141592653589.79323, places=3)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            area("abc")

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-5)

    def test_perimeter(self):
        res = perimeter(5)
        self.assertAlmostEqual(res, 31.4159, places=4)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_float(self):
        res = perimeter(2.5)
        self.assertAlmostEqual(res, 15.7079632679, places=4)

    def test_perimeter_large(self):
        res = perimeter(10**6)
        self.assertAlmostEqual(res, 6283185.30718, places=4)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(-5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            perimeter("abc")