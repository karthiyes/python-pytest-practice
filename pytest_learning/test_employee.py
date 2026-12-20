from employee import employee_manage
def test_employee_name():
    name ,hra , da, total_salary , grade = employee_manage(35000)
    assert name == "Arun"
def test_total ():
    name ,hra , da, total_salary , grade = employee_manage(35000)
    assert total_salary == 45500
def test_da():
    name ,hra , da, total_salary , grade = employee_manage(35000)
    assert da == 3500
def test_hra():
    name ,hra , da, total_salary , grade = employee_manage(35000)
    assert hra == 7000 


#boundaries 

def test_grade_high():
    name ,hra , da, total_salary , grade = employee_manage(50000)
    assert grade == "high"
def test_grade_medium():
    name ,hra , da, total_salary , grade = employee_manage(30000)
    assert grade == "medium"  
def test_grade_low():
    name ,hra , da, total_salary , grade = employee_manage(18000)
    assert grade == "low"  
def test_grade_verylow():
    name ,hra , da, total_salary , grade = employee_manage(2000)
    assert grade == "very low"            






