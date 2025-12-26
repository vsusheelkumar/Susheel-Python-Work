def myfunc(word):
    newword = []
    for i, char in enumerate(word):
        if i % 2 == 0:
            newword.append(char.upper())
        else:
            newword.append(char)
    return "".join(newword)
        
            
res = myfunc('Anthropomorphism')
print(res)
        