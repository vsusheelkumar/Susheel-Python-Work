def splicer(mystring):
    if len(mystring)%2 ==  0:
        return 'EVEN'
    else:
        return mystring[0]
    
names = ['Alice','Caster','Miller','Tom','Kim']
res = list(map(splicer,names))
print(res)