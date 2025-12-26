mylist1 = [10,20,30,40,50]
mylist2 = ['a','b','c','d','e']
mylist3 = ['A','B','C']

for num in zip(mylist1,mylist2):
    print(num)

for num in zip(mylist1,mylist2,mylist3):
    print(num)  #Only first 3 items will be zipped since mylist3 has only 3 elements.

for x,y in zip(mylist1,mylist2):
    print(x) #prints only mylist1 elements.