import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        res = area(5)
        self.assertAlmostEqual(res, 78.5398163397)

    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        res = area(-5)
        self.assertAlmostEqual(res, 78.5398163397)

    def test_perimeter(self):
        res = perimeter(5)
        self.assertAlmostEqual(res, 31.4159265358)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_negative(self):
        res = perimeter(-5)
        self.assertAlmostEqual(res, -31.4159265358)