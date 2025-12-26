def find_bestemployee(work_hours):
    max_hours = 0
    best_employee = ''
    for empname,hours in work_hours:
        if hours > max_hours:
            max_hours = hours
            best_employee = empname
        else:
            pass
    return max_hours,best_employee



work_hours = [('Tim',200),('Sam',300),('Mike',250),('Katy',880),('John',444)]
res = find_bestemployee(work_hours)
print(res)