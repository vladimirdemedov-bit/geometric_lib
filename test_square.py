import unittest
from square import area, perimeter

class SquareTestCase(unittest.TestCase):
    def test_area(self):
        res = area(4)
        self.assertEqual(res, 16)

    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)
    
    def test_area_large(self):
        res = area(10**6)
        self.assertEqual(res, 10**12)

    @unittest.expectedFailure
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            area("abc")


    def test_perimeter(self):
        res = perimeter(4)
        self.assertEqual(res, 16)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_large(self):
        res = perimeter(10**6)
        self.assertEqual(res, 4 * 10**6)

    @unittest.expectedFailure
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(-4)

    @unittest.expectedFailure
    def test_perimeter_string(self):
        res = perimeter("abc")
        self.assertIsInstance(res, (int, float))