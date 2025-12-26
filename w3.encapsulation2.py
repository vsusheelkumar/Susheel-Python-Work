class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age

  def get_age(self):
    return self.__age

  def set_age(self, age):
    if age > 18:
      self.__age = age
    else:
      print("Age must be above 18")

p1 = Person("Tobias", 25)
#print(p1.__age)

print(p1.get_age())

p1.set_age(29)
print(p1.get_age())
