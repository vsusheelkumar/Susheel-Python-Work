def lesser_of_two_evens(a,b):
    if a % 2 == 0 and b % 2 == 0:
        while a < b:
            return a
        else:
            return b
    else:
        while a < b:
            return b
        else:
            return a
    
res = lesser_of_two_evens(2,4)
res = lesser_of_two_evens(2,5)
print(res)
