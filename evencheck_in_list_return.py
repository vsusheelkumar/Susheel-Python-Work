def even_check(mylist):
    even_num = []

    for number in mylist:
        if number % 2 == 0:
            even_num.append(number)
        else:
            pass
    return even_num


list1 = [1,2,30,44,23,79,93,100]
print(even_check(list1))
#print(even_check([1,2,30,44,23,79,93,100]))