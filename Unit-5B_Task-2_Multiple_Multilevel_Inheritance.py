# Program to demonstrate Multiple and Multilevel Inheritance

# Multiple Inheritance
class Father:
    def father_method(self):
        print("Father Method")

class Mother:
    def mother_method(self):
        print("Mother Method")

class Child(Father, Mother):
    def child_method(self):
        print("Child Method")

print("Multiple Inheritance:")
c = Child()
c.father_method()
c.mother_method()
c.child_method()

print("\nMultilevel Inheritance:")

# Multilevel Inheritance
class Grandfather:
    def grandfather_method(self):
        print("Grandfather Method")

class Father2(Grandfather):
    def father_method(self):
        print("Father Method")

class Son(Father2):
    def son_method(self):
        print("Son Method")

s = Son()
s.grandfather_method()
s.father_method()
s.son_method()