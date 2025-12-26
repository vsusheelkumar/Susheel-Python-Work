students = [("Susheel", 100),
            ("Ravi",29),
            ("Kim",99)]

name = "Susheel"
for i in students:
    if i[0] == name:
        print("found marks:", i[1])
        break