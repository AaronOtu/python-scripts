#Below mimics the interface concept in Java
# In Python, we can use abstract base classes (ABCs) to define an interface.
# An abstract base class can contain abstract methods that must be implemented by any subclass.
# This allows us to define a common interface for different classes, similar to how interfaces work in Java.

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass

class Dog(Animal):
    #when the method is not overridden, it will throw a type error
    def make_sound(self):
        return "Woof!"
    print(make_sound(self=None))
    
    def fetch(self):
        return "Fetching the ball!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"
    
    
class Mouse(Animal):
    def make_sound(self):
        print("sssiig")    

# Example usage: below throws a type error, when the method is not overridden
# class Dog(Animal):
#     def make_sound(self):
#         return "Woof!"
bingo = Dog()    
bingo.make_sound()


