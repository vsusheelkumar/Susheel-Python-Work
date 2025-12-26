def square(num):
    return num**2


mynums = [1,2,3,4,5]
# The below for loop will return results as seperately and not as a list
for item in map(square,mynums):
    print(item)
    
#The below code will return result in list
for item in list(map(square,mynums)):
    print(item)


