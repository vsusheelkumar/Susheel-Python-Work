def new_decorator(original_func):
    
    def wrap_func():
        print("Some code before calling orig function")

        original_func()

        print("Some code after calling the orig function")
    
    return wrap_func

def want_decorator():
    print("I want some decorator!")

decorated_func = new_decorator(want_decorator)
print(decorated_func())


     

