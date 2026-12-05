# Create a class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

# Create an object
s1 = Student("Ravi", 20)

# Access attributes
print("Student Name:", s1.name)
print("Student Age:", s1.age)

# Call method
s1.display()
