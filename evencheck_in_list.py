def even_check(testlist):
    res = []
    for i in range(len(testlist)):
        if i % 2 == 0:
            res.append(True)
        else:
            res.append(False)
    return res


list1 = [1,23,44,69,3,57,98,100]
print(even_check(list1))