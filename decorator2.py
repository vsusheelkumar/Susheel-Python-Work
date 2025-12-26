def new_decorator(orig_func):
    def wrapfunc():
        print("Code before original function")
        orig_func()
        print("Code after original function")
    return wrapfunc


@new_decorator
def myfunc():
    print("I need some decoration")

myfunc()

