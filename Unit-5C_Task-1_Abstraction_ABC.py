# Program to demonstrate Abstraction using ABC Module

from abc import ABC, abstractmethod

# Abstract Class
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

# Child Class
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Area of Square =", self.side * self.side)

# Create object
s = Square(5)
s.area()