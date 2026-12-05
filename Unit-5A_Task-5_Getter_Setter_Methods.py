# Program to demonstrate Getter and Setter Methods

class Student:
    def __init__(self, marks):
        self.__marks = marks   # Private attribute

    # Getter Method
    def get_marks(self):
        return self.__marks

    # Setter Method
    def set_marks(self, marks):
        self.__marks = marks

# Create object
s1 = Student(80)

# Getter
print("Marks:", s1.get_marks())

# Setter
s1.set_marks(95)

# Getter after updating value
print("Updated Marks:", s1.get_marks())