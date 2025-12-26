class Dog():
    species = "mammal"
    def __init__(self,breed,name,spots):
        self.breed =  breed
        self.name = name
        self.spots = spots
    
    def bark(self):
        print(f"WOOF! My name is {self.name}")



mydog = Dog(name="Jimmy",breed="Husky",spots=True)
print(mydog.species)
print(mydog.name,mydog.breed,mydog.species)
mydog.bark()