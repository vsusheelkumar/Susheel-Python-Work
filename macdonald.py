def capfour(name):
    newname = []
    for i,char in enumerate(name):
        if i == 0 or i == 3:
            newname.append(char.upper())
        else:
            newname.append(char)
    return "".join(newname)


print(capfour("macdonald"))