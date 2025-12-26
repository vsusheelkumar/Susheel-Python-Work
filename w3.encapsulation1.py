class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age
    
p1 = Person("Sam", 35)
print(p1.name)
# print(p1.__age)  throws error Attribute Error

print(p1.get_age())
