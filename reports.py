from students import students


def get_grade(mark):
    if mark >= 80:
        return "A+"
    elif mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    elif mark >= 33:
        return "D"
    else:
        return "F"

def student_report(name):
    
    # check student
    if name not in students:
        return "Student not found!"
    
    # Find to total marks
    marks = students[name]

    subject_grades = {}

    for subject, mark in marks.items():
        subject_grades[subject] = get_grade(mark)

    grades_text = ""

    for subject, grade in subject_grades.items():
        grades_text += f"{subject}: {grade}\n"

    total_marks = 0
    for subject, mark in marks.items():
        total_marks += mark

    # find average marks
    if not marks:
        return "No marks available for this student!"
    
    avg = total_marks/len(students[name])

    # highest subject and marks
    highest_subject = None
    highest_marks = None

    for subject, mark in marks.items():
        if highest_subject is None or mark > highest_marks:
            highest_marks = mark
            highest_subject = subject

    # lowest subject and marks
    lowest_subject = None
    lowest_marks = None

    for subject, mark in marks.items():
        if lowest_subject is None or mark < lowest_marks:
            lowest_subject = subject
            lowest_marks = mark

    result = f"""
Student: {name}
Total Marks: {total_marks}
Average Marks: {avg:.2f}
Highest Subject: {highest_subject}
Highest Marks: {highest_marks}
Lowest Subject: {lowest_subject}
Lowest Marks: {lowest_marks}
Subject Grades:
{grades_text}
    """
    return result


