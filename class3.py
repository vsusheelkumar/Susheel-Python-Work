class Dog():
    species = "Mammal"
    def __init__(self,breed,name,spots):
        self.breed = breed
        self.name = name
        self.spots = spots
        print(f"Attributes are: {breed}, {name}, {spots}")
    
    def bark(self,number):
        print(f"Woof! My name is {self.breed} and my age is {number}")

    
mydog = Dog(breed='German Shephard',name="Jack",spots='True')
mydog.bark(11)
