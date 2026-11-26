import unittest
from triangle import area, perimeter

class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        res = area(6, 4)
        self.assertEqual(res, 12)

    def test_area_zero_a(self):
        res = area(0, 10)
        self.assertEqual(res, 0)

    def test_area_zero_h(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_area_negative(self):
        res = area(-5, 4)
        self.assertEqual(res, -10)

    def test_perimeter(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_zero_side(self):
        res = perimeter(0, 5, 5)
        self.assertEqual(res, 10)

    def test_perimeter_negative(self):
        res = perimeter(-3, 4, 5)
        self.assertEqual(res, 6)