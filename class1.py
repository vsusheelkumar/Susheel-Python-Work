class Dog():
    def __init__(self,breed,name,spots):
        self.breed = breed
        self.name = name
        self.spots = spots


mydog = Dog(breed="German Shepherd",name="Rocky",spots=False)
print(mydog.breed)
print(f"Dog's name is: {mydog.name}")
print(f"Dog has spot?: {mydog.spots}")