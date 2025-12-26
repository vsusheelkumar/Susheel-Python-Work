def myfunc(word):
    newword = ''
    for index,letter in enumerate(word):
        if index % 2 == 0:
            newword += letter.upper()
        else:
            newword += letter.lower()
    return newword

res = myfunc('INDIA')
print(res)



