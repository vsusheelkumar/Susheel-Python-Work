def hello(name="susheel"):
    print("Hello function is called.")
    
    def inhello1():
        return "Its inhello1 function"
    
    def inhello2():
        return "Its inhello2 function"
    
    if name == 'susheel':
        return inhello1
    else:
        return inhello2
    
myfunc = hello("kumar")
print(myfunc)
print(myfunc())


