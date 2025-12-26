with open("myfilenew.txt","r") as f:
    content = f.read()
    print(content)

with open("testfileNEW.txt","w") as file:
    file.write("Hi, this is the new file that I am creating with Python!")
    
with open("testfileNEW.txt","r") as file:
    content = file.read()
    print(content)
    