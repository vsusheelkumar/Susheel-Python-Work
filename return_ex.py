def even_check(testlist):
    for num in testlist:
        if num % 2 == 0:
            return True
        else:
            pass
    return False


list1 = [1,5,9,13,15,203,25,77,9,9]
res = even_check(list1)
print(res)