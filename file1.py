with open("myfile.txt", mode="r") as f:
    print(f.read())


with open("myfile.txt", mode="w") as f:
    f.write("\n This is write line!!")
    #print(f.read())  #Throws error since file opened in write only mode.

with open("myfilenew.txt", mode="w+") as f1:
    f1.write("\n NEW WRITE LINE, NEW WRITE LINE")
    print(f1.read())