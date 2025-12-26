'''
In abstract class, we don't define a method in Base/Parent class and we don't define __init__() method in Derivative/Child class 
'''

class Animal():
    def __init__(self,name):
        self.name = name

    def speak(self):
        raise NotImplementedError("Subclass must implement this abstract class")

class Dog(Animal):
    def speak(self):
        return self.name + " says Woof!!"

class Cat(Animal):
    def speak(self):
        return self.name + " says Meow..."

mydog = Dog("Jimmy")
mycat = Cat("Pinky")

print(mydog.speak())
print(mycat.speak())