def employee_check(work_hours):
    current_max = 0
    employee_of_month = ''
    for employee,hours in work_hours:
        if hours > current_max:
            current_max = hours
            employee_of_month = employee
        else:
            pass
    print(f"{employee_of_month}:{current_max}")
    return(employee_of_month,current_max)

work_hours = [('Susheel',450), ('Ram',330), ('Vijay',2900)]
res = employee_check(work_hours)
print(res)