# Demonstration of Constructor (__init__) in a Class

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Constructor is called")

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Creating object
s1 = Student("Ravi", 20)

# Calling method
s1.display()