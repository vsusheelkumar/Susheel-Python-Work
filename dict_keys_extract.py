mydict = {"name" : "Susheel", "age" : 33, "city" : "Fremont"}

print(mydict.keys())
print(mydict.values())

keys_list = list(mydict.keys())
print(keys_list)

for key in mydict:
  print(key)

keycomprehension = [key for key in mydict]
print(keycomprehension)

for key in mydict.keys():
  print(key)

keys_unpacked = [*mydict]
print(keys_unpacked)

