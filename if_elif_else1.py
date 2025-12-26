mylist = [1,3,4,9,2,32,11,10]

def find_even(mylist):
    myresult = []
    for num in mylist:
        if num % 2 == 0:
            myresult.append(num)
        else:
            pass
    return myresult

result = find_even(mylist)
print(result)


