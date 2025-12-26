mynums = [1,2,3,4,5,6,7,8,9,10]
res = list(map(lambda num:num ** 2, mynums))
print(res)

res1 = list(map(lambda num:num + 100, mynums))
print(res1)

mynames = ['Susheel','Samuel','Ratna','Mike']
res = list(map(lambda x:x[0],mynames))
print(res)

res = list(map(lambda x:x[::-1],mynames))
print(res)