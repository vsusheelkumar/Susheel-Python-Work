def even_check(num):
    return num%2 == 0

mynums = [10,11,15,18,19]
res = list(filter(even_check,mynums))
print(res)