# Program to demonstrate Single Inheritance

# Parent Class
class Person:
    def show_name(self):
        print("Name: Ravi")

# Child Class
class Student(Person):
    def show_course(self):
        print("Course: Python")

# Create object of child class
s = Student()

# Access parent class method
s.show_name()

# Access child class method
s.show_course()