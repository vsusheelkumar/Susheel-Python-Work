mydict = {"name" : "Susheel", "age" : 33, "city" : "Fremont"}

print(mydict.keys())
print(mydict.values())

print(mydict["age"])

print(mydict.get("name"))
print(mydict.get("city"))



for value in mydict.values():
    print(value)