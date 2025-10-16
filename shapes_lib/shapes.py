import math
from abc import ABC, abstractmethod

class Shape(ABC):
    def area(self) -> float:
        pass

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return math.pi *self.radius ** 2
    
class Triangle(Shape):
    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c
        if not self._is_valid():
            raise ValueError("Стороны не образуют треугольник")
        
    def _is_valid(self) -> bool:
        return self.a + self.b > self.c and \
        self.a + self.c > self.b and \
        self.b + self.c > self.a

    def is_right(self) -> bool:
        if not self._is_valid():
            return False
        sides = sorted([self.a, self.b, self.c])
        return math.isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2)
        
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))