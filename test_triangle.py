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

    def test_area_float(self):
        res = area(3.5, 4.5)
        self.assertAlmostEqual(res, 7.875, places=4)

    def test_area_large(self):
        res = area(10**6, 10**6)
        self.assertEqual(res, 5 * 10**11)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-5, 4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            area("abc", 4)

    def test_perimeter(self):
        res = perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_zero(self):
        res = perimeter(0, 5, 5)
        self.assertEqual(res, 10)

    def test_perimeter_float(self):
        res = perimeter(3.45, 4.5, 5.5)
        self.assertAlmostEqual(res, 13.45, places=4)
        
    def test_perimeter_large(self):
        res = perimeter(10**6, 10**6, 10**6)
        self.assertEqual(res, 3 * 10**6)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(-3, 4, 5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            perimeter("abc", 4, 5)