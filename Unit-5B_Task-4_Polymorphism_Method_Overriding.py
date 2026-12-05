# Program to demonstrate Polymorphism using Method Overriding

class Shape:
    def draw(self):
        print("Drawing a Shape")

class Circle(Shape):
    def draw(self):
        print("Drawing a Circle")

class Rectangle(Shape):
    def draw(self):
        print("Drawing a Rectangle")

# Polymorphism
shapes = [Circle(), Rectangle()]

for s in shapes:
    s.draw()