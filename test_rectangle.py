import unittest
from rectangle import area, perimeter

class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        res = area(5, 3)
        self.assertEqual(res, 15)

    def test_area_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_perimeter_normal(self):
        res = perimeter(5, 3)
        self.assertEqual(res, 16)