def myfunc(**kwargs):
    print(kwargs)
    if 'fruit' in kwargs:
        print(f"My choice is {kwargs['fruit']}")
    else:
        print("There is no fruit here.")



myfunc(fruit='mango', vegetables='lettuce', juice='beetroot-juice')