def student_manage(mark1, mark2, mark3):

    name = "Karthik"

    total_mark = mark1 + mark2 + mark3
    average = total_mark // 3

    if average >= 95:
        grade = "A"

    elif average >= 80:
        grade = "B"

    elif average >= 55:
        grade = "C"

    elif average > 35:
        grade = "D"

    else:
        grade = "Fail"

    return name, average, grade
    

    