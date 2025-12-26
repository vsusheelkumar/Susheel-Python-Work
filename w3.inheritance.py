class Person():
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname
    
    def printname(self):
        print(f"My details are: {self.fname},{self.lname}")

    
class PersonalDetails(Person):
    def __init__(self,fname,lname,city,state,country):
        Person.__init__(self, fname, lname)
        self.city = city
        self.state = state
        self.country = country
    
    def printdetails(self):
        print(f"My details are: {self.fname} {self.lname} of city {self.city} and state is {self.state}")

p1 = PersonalDetails("Susheel","Kumar","SecBad","Telangana","India")
p1.printdetails()
