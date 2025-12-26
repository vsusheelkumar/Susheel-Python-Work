my_employees = [('SAM',40),('RAM',100),('John',120),('Mike',25),('Mary',150)]

def employee_check(my_employees):
    current_max=0
    employee_of_month = ""

    for employee,hours in my_employees:
     if hours > current_max:
        current_max = hours
        employee_of_month = employee
    else:
        pass
    return (employee_of_month, current_max)

result = employee_check(my_employees)
print(result)