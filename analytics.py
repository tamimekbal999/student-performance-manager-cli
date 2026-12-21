from students import students
from reports import get_grade


def get_topper():
    if not students:
        return "No student found!"

    topper_name = None
    highest_average = None
    topper_total = 0
    
    for student_name, student_marks in students.items():
        if not student_marks:
            continue

        total = sum(student_marks.values())
        average = total/len(student_marks)

        if highest_average is None or average > highest_average:
            highest_average = average
            topper_name = student_name
            topper_total = total

    if topper_name is None:
        return "No marks found!"
    return {
        "name" : topper_name,
        "total"  : topper_total,
        "average" : highest_average
    }


def class_analytics():
    if not students:
        return "No student found!"

    total_students = len(students)

    class_total_marks = 0
    total_marks_count = 0
    # Count total student
    for student_name, student_marks in students.items():
        if not student_marks:
            continue

    # Count class average
        class_total_marks += sum(student_marks.values())
        total_marks_count += len(student_marks)

    if total_marks_count == 0:
        return "No marks available!"
    class_average = class_total_marks/total_marks_count

    # Find highest average and lowest average 
    highest_average = None
    highest_average_student = None

    lowest_average = None
    lowest_average_student = None

    # calculate pass rate
    passed_students = 0
    failed_students = 0
    students_with_marks = 0


    for student_name, student_marks in students.items():
        if not student_marks:
            continue

        # student average
        student_total_marks = sum(student_marks.values())
        student_average = student_total_marks/len(student_marks)

        # find highest average
        if highest_average is None or student_average > highest_average:
            highest_average = student_average
            highest_average_student = student_name

        # Find lowest average
        if lowest_average is None or student_average < lowest_average:
            lowest_average = student_average
            lowest_average_student = student_name 

        # calculate pass rate
        students_with_marks += 1

        if all(mark >= 33 for mark in student_marks.values()):
            passed_students += 1
        else:
            failed_students += 1

    pass_rate = passed_students/students_with_marks*100
 
    return {
        "total_students" : total_students,
        "class_average" : class_average,
        "highest_average" : highest_average,
        "highest_average_student" : highest_average_student,
        "lowest_average" : lowest_average,
        "lowest_average_student" : lowest_average_student,
        "pass_rate" : pass_rate,
        "passed_students" : passed_students,
        "failed_students" : failed_students,
        "students_with_marks" : students_with_marks
    }


def grade_distribution():
    if not students:
        return "No student found!"

    

    grade_dictionary = {

        "A+": 0,
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }
    student_with_marks = 0
    for student_name, student_mark in students.items():
        if not student_mark:
            continue

        average = sum(student_mark.values()) / len(student_mark)

        grade = get_grade(average)
        grade_dictionary[grade] += 1
        student_with_marks += 1

    if student_with_marks == 0:
        return "No marks available!"

    return grade_dictionary


    