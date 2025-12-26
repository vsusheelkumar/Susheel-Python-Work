class Dog():
    def __init__(self,name):
        self.name = name
        print(f"I am dog and my name is {self.name}")
    
    def speak(self):
        print(f"My name is {self.name} and I say Woof!!")

class Cat():
    def __init__(self,name):
        self.name = name
        print(f"I am cat and my name is {self.name}")

    def speak(self):
        print(f"My name is {self.name} and I say Meow...")


mydog = Dog("Jimmy")
mycat = Cat("Pinky")

mydog.speak()
mycat.speak()

for pet in [mydog, mycat]:
    pet.speak()