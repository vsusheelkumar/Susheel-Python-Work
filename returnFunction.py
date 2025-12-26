def cool():

    def supercool():
        return "I am super cool!"
    
    return supercool

myfunc = cool()
print(myfunc) # output is: function cool.<locals>.supercool at 0x00000167DF8DD4E0>

print(myfunc())  # output is: I am super cool!