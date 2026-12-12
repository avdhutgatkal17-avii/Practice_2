
# Parent class
class Animal:
    def eat(self):
        print("Animal is eating")

# Child class
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Create object
d = Dog()

# Calling methods
d.eat()
d.bark()
