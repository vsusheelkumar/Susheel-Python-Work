class Person():
    def __init__(self,age,name):
        self.age = age
        self.name = name
        self.country = "India"
    
    def interests(self,sport):
        mysport = sport
        print(f"{self.name} is interested in playing {mysport}")
        print(f"{self.name} is from {self.country}")

p1 = Person(33,"Sam")
p1.interests("cricket")