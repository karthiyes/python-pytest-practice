def employee_manage (basic_salary):
    name = "Arun" 
    hra = 20/100 * basic_salary
    da = 10/100 * basic_salary
    total_salary = basic_salary + hra + da
    if total_salary >= 50000 :
        grade = "high"
    elif total_salary >= 30000 :
        grade = "medium"
    elif total_salary >= 15000 :
        grade = "low"
    else:
        grade = "very low"

    return name,hra,da,total_salary,grade
x = employee_manage(35000)
print (x)