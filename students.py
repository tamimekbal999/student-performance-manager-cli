from validators import validate_mark, validate_name
from exceptions import StudentNotFoundError
from decorators import log_operation


students = {}

# add_students
@log_operation
def add_student(name, **marks):
    # check validate student name
    if not validate_name(name):
        return "Invalid student name!"
    
    name = name.strip()

    # check duplicate student
    if name in students:
        return "Student already exist!"
    
    # validate marks
    for subject, mark in marks.items():
        if not validate_mark(mark):
            return f"Invalid marks for: {subject}!"
    # save student
    students[name] = marks.copy()

    return "Student added successfully"

# show_students
def show_students():
    # 
    if not students:
        print("No students found!")
        return
    
    # show name  
    for name, marks in students.items():
        print(f"\nStudent: {name}")

        # show subject and mark
        for subject, mark in marks.items():
            print(f"{subject}: {mark}")

# Create custom exception for student not found
def check_student(student):
    student = student.strip()

    if student not in students:
        raise StudentNotFoundError("Student not found!")
    
    return student

## test code 
if __name__ == "__main__":
    try:
        check_student("Tamim")
        print("Good!")
    except StudentNotFoundError as error:
        print(error)

# search_student
def search_student(name):
    if not validate_name(name):
        print("Invalid student name!")
        return
    
    try:
        name = check_student(name)

    except StudentNotFoundError as error:
        print(error)
        return

    print(f"\nStudent: {name}")
    student_marks = students[name]
    for subject, mark in student_marks.items():
        print(f"{subject}: {mark}")


# update_student_marks
@log_operation
def update_student_marks(name, subject, new_mark):
    if not validate_name(name):
        return "Invalid student name!"

    name = name.strip()
    
    try:
        name = check_student(name)
    except StudentNotFoundError as error:
        return str(error)
    
    if subject not in students[name]:
        return "Subject not found!"
    
    if not validate_mark(new_mark):
       return "Invalid marks!"

    students[name][subject] = new_mark
    return "Marks updated successfully!"


# delete_student
@log_operation
def delete_student(name):
    if not validate_name(name):
        return "Invalid student name!"
    
    try:
        name = check_student(name)

    except StudentNotFoundError as error:
        return str(error)
    
    del students[name]
    return "Student deleted successfully!"