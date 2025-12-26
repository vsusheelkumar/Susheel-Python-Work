class Animal():
    def __init__(self):
        print("Animal created")
    
    def who_am_i(self):
        print("I am Animal")
    
    def eat(self):
        print("I am eating")

class Dog(Animal):
    def __init__(self):
        Animal.__init__(self)
        print("Dog Created")
    def eat(self):
        print("I eat bones!!")

#mydog = Animal()
mydog = Dog()
mydog.who_am_i()
mydog.eat()