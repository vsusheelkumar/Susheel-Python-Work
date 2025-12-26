try:
    for i in [a,b,c]:
        print(i**2)
except TypeError:
    print("This is not a number")

finally:
    print("\n End of try_except_finally")


