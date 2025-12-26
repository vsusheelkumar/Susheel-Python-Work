res = 'y' in 'susheel yadav'
print(res)

res = 10 in [23,90,1,99,100]
print(res)

res = 'mykey' in {'mykey':345}
print(res)

res = 'name' in {'name':'susheel'}
print(res)

res = 'susheel' in {'name':'susheel'}
print(res) #False, it won't work on values. It works only for keys.

mydict = {'name':'susheel','name2':'ravi','name3':'suma'}
res = 'susheel' in mydict.values()
print(res)  #True, works here.

res = 'name3' in mydict.keys()
print(res)
