class Circle():
    pi = 3.14
    def __init__(self,radius=1):
        self.radius = radius
        self.area = self.radius * self.radius * self.pi
    
    def get_circumference(self):
        return 2 * self.pi * self.radius
    

mycircle = Circle(10)
res = mycircle.get_circumference()
print(res)

print(mycircle.area)