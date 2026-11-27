import unittest
from rectangle import area, perimeter

class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        res = area(5, 3)
        self.assertEqual(res, 15)

    def test_area_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_area_float(self):
        res = area(2.5, 3.5)
        self.assertAlmostEqual(res, 8.75, places=4)

    def test_area_large(self):
        res = area(10**6, 10**6)
        self.assertEqual(res, 10**12)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-5, 4)

    @unittest.expectedFailure
    def test_area_string(self):
        res = area("abc", 3)
        self.assertIsInstance(res, (int, float))

    def test_perimeter(self):
        res = perimeter(5, 3)
        self.assertEqual(res, 16)

    def test_perimeter_float(self):
        res = perimeter(2.75, 3.74)
        self.assertAlmostEqual(res, 12.98, places=4)

    def test_perimeter_large(self):
        res = perimeter(10**6, 10**6)
        self.assertEqual(res, 4 * 10**6)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(-3, 4, 5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            perimeter("abc", 3)