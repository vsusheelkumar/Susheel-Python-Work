myset1 = {1, "susheel", 1983}
myset1.add(1)
myset1.add("January")
print(myset1)

print(set([1,1,2,2,3,4,5,5,5,5,]))


s = set()
s.add(1)
s.add(2)
s.add(2) # duplicate values will not be added
s.add(3)

print(f"set s is: {s}") # {1,2,3}

sc = s.copy()
sc.add(4)
print(f"set sc is: {sc}") # {1,2,3,4}

print(f"set difference is: {sc.difference(s)}")  # output {4}

print(f"set difference is: {s.difference(sc)}")  # output set() since all elements of s are in sc set.
s.add(5)
s.add(6)  #set s is {1,2,3,5,6} and sc is {1,2,3,4}
print(f"set difference is: {sc.difference(s)}")  # w.r.t sc difference is output {4}
print(f"set difference is: {s.difference(sc)}")  # w.r.t s difference is output {5,6}

s1 = {1,2,3}
s2 = {1,4,5}
print(f"Difference update is: {s1.difference_update(s2)}")  # output {5,6}
print(f"set s1 is {s1}")


s1 = {1,2,3}
s1.discard(3) # For deleting 3 element. If it is not there, no error thrown.
print(s1)

s1 = {1,2,3}
s2 = {1,2,4}
res = s1.intersection(s2)
print(res) #{1,2}

#s1.intersection_update(s2) will update s1 with the intersection/common values of s1 and s2.
s1.intersection_update(s2) #{1,2}
