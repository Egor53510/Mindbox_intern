import unittest
from shapes import Circle, Triangle
import math

class TestShapes(unittest.TestCase):

    def test_circle(self):
        c = Circle(1)
        self.assertAlmostEqual(c.area(), math.pi)

    def test_triangle(self):
        t = Triangle(3, 4, 5)
        self.assertAlmostEqual(t.area(), 6)

    def triangle_is_right(self):
        t = Triangle(3,4,5)
        self.assertAlmostEqual(t.is_right())

    def test_triangle_invalid(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 3)

    def test_polymorphism(self):
        shapes = [Circle(2), Triangle(3, 4, 5)]
        areas = [s.area() for s in shapes]
        self.assertAlmostEqual(areas[0], math.pi * 4)
        self.assertAlmostEqual(areas[1], 6)

if __name__ == "__main__":
    unittest.main()