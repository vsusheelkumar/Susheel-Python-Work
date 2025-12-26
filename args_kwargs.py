def myfunc(*args,**kwargs):
    print(f"args are: {args}")
    print(f"keyword args are: {kwargs}")
    for item in kwargs:
        print(f"My keys are: {kwargs.keys()}")
        print(f"My values are: {kwargs.values()}")
        print(f"My favourite food is: {kwargs['food']}")

myfunc(10,20,30,50,food='noodles',juice='orange juice',fruit='grapes',city='Fremont')