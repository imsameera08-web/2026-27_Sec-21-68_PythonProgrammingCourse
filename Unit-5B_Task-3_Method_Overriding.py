# Program to demonstrate Method Overriding using Inheritance

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    # Overriding parent class method
    def sound(self):
        print("Dog barks")

# Create object
d = Dog()

# Calls overridden method
d.sound()