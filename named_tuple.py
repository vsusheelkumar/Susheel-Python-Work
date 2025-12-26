from collections import namedtuple
#regular tuple
mytuple = (10,20,30,40,50)
print(mytuple[0])
print(mytuple[4])

Dog = namedtuple('Dog',['age','breed','name'])
mydog = Dog(age=5,name='jimmy',breed='husky')
print(mydog)

print(mydog.age)
print(mydog.name)
print(mydog.breed)
