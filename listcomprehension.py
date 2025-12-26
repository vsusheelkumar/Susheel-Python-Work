word = "INDIA"
mylist = [x for x in word]
print(mylist)

mylist =[num for num in range(0,10)]
print(mylist)

mylist = [num**2 for num in range(0,11,2)]
print(mylist)

mylist = [num for num in range(0,11) if num%2==0]
print(mylist)

mycelcius = [0,10,16,34,64,100]
farenheit = [((9/5)*temp + 32) for temp in mycelcius]
print(farenheit)

word = "india"
res = [letter.upper() for letter in word]
print(res)

mylist = [1,4,10,20,32,55,4,9,0]
res_list = [x*x for x in mylist if x>=10]
print(res_list)

#If-else has different order in list comprehension
res_list = [x**2 if x%2==0 else 'ODD' for x in range(0,11)]
print(res_list)

newlist = [23,4,11,21,34,66,76,54,33,23,12,25]
res_list = ['Even' if x%2==0 else 'ODD' for x in newlist]
print(res_list)
