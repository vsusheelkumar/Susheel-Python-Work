def hello():
    return "Hello Susheel"

def myfunc(someotherfunc):
    print("Other code runs here...")
    print(someotherfunc())

myfunc(hello)