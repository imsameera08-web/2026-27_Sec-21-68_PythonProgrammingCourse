# Program to demonstrate Instance Method, Class Method and Static Method

class Student:
    school = "ABC School"   # Class Variable

    def __init__(self, name):
        self.name = name

    # Instance Method
    def display(self):
        print("Student Name:", self.name)

    # Class Method
    @classmethod
    def show_school(cls):
        print("School Name:", cls.school)

    # Static Method
    @staticmethod
    def greet():
        print("Welcome to Python Programming")

# Create object
s1 = Student("Ravi")

# Call Instance Method
s1.display()

# Call Class Method
Student.show_school()

# Call Static Method
Student.greet()
