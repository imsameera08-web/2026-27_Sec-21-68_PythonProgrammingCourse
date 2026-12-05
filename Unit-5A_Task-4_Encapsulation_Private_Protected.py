# Program to demonstrate Encapsulation using Protected and Private Attributes

class Student:
    def __init__(self, name, marks):
        self._name = name        # Protected attribute
        self.__marks = marks     # Private attribute

    def display(self):
        print("Name:", self._name)
        print("Marks:", self.__marks)

# Create object
s1 = Student("Ravi", 85)

# Access protected attribute
print("Protected Attribute:", s1._name)

# Access private attribute using method
s1.display()

# Direct access to private attribute is not allowed
# print(s1.__marks)   # This will give an error