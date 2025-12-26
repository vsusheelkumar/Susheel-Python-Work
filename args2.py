def myfunc(*args):
    even_args = []
    #print(type(args))
    print(args)
    for num in args:
        if num % 2 == 0:
            even_args.append(num)
        else:
            pass
    return even_args

print(myfunc(10,20,30,40,50,11,15,17,19,18))