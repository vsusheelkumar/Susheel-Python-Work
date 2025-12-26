class Animal():
    def __init__(self):
        print("I am an Animal")
    
    def eat(self):
        print("I am eating")
    
    def living(self):
        print("I live in the forest")
    
    def nature(self):
        print("I don't bite usually")

class Dog(Animal):
    def __init__(self):
        Animal.__init__(self)
        print("Dog created")
    # Method overriding
    def eat(self):
        print("I am from child class Dog")


mydog = Dog()
mydog.eat()
mydog.living()
mydog.nature()
    