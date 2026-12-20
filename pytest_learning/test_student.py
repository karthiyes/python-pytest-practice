
from student import student_manage


def test_student_name():
    name, average, grade = student_manage(85, 45, 78)
    assert name == "Karthik"


def test_student_average():
    name, average, grade = student_manage(85, 45, 78)
    assert average == 69


def test_grade_A():
    name, average, grade = student_manage(96, 96, 96)
    assert grade == "A"


def test_grade_B():
    name, average, grade = student_manage(85, 85, 85)
    assert grade == "B"


def test_grade_C():
    name, average, grade = student_manage(60, 60, 60)
    assert grade == "C"


def test_grade_D():
    name, average, grade = student_manage(40, 40, 40)
    assert grade == "D"


def test_grade_Fail():
    name, average, grade = student_manage(20, 20, 20)
    assert grade == "Fail"


# Boundary testing

def test_boundary_95():
    assert student_manage(95, 95, 95)[2] == "A"


def test_boundary_80():
    assert student_manage(80, 80, 80)[2] == "B"


def test_boundary_55():
    assert student_manage(55, 55, 55)[2] == "C"


def test_boundary_35():
    assert student_manage(35, 35, 35)[2] == "Fail"
