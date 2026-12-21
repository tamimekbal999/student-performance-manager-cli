from students import add_student, show_students, search_student, update_student_marks, delete_student
from reports import student_report
from analytics import get_topper, class_analytics, grade_distribution
from storage import save_students, load_students


# show_menu
def show_menu():
    print("""
    ================================
    STUDENT PERFORMANCE MANAGER
    ================================

    1. Add Student
    2. View Students
    3. Search Student
    4. Update Marks
    5. Delete Student
    6. Generate Report
    7. View Topper
    8. Class Analytics
    9. Save Data
    10. Load Data
    0. Exit

    ================================""")

# main()
def main():
    print(load_students())
    
    while True:
        show_menu()

        # user input
        try:
            user = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid menu number!")
            continue
        # add students
        if user == 1:
            try:
                name = input("Enter student name: ")
                math = int(input("Enter math marks: "))
                english = int(input("Enter english marks: "))
                science = int(input("Enter science marks: "))
            except ValueError:
                print("Marks must be valid numbers!")
            
            else:
                result = add_student(
                    name, 
                    math=math, 
                    english=english, 
                    science=science
                )

                print(result)

        # show students 
        elif user == 2:
            show_students()

        # search student 
        elif user == 3:
            name = input("Enter student name: ")
            search_student(name)

        # update student marks
        elif user == 4:
            try: 
                name = input("Enter student name: ")
                subject = input("Enter subject name: ")
                new_marks = int(input("Enter new marks: "))
            except ValueError:
                print("Marks must be valid numbers!")

            else:
                result = update_student_marks(name, subject, new_marks)
                print(result)

        # delete student
        elif user == 5:
            name = input("Enter student name: ")
            result = delete_student(name)
            print(result)
        
        # student reports
        elif user == 6:
            name = input("Enter student name: ")
            result = student_report(name)
            print(result)
        elif user == 7:
            result = get_topper()

            if isinstance(result, dict):
                print("\n========== CLASS TOPPER ==========")
                print(f"Name: {result["name"]}")
                print(f"Total Marks: {result["total"]}")
                print(f"Average: {result["average"]:.2f}")
                print("====================================")
            else:
                print(result)
        elif user == 8:
            result = class_analytics()

            if isinstance(result, dict):
                print("\n============== CLASS ANALYTICS =============")
                print(f"Total students: {result["total_students"]}")
                print(f"Class average: {result["class_average"]:.2f}")
                print(f"\nHighest average: \nstudent name: {result["highest_average_student"]}")
                print(f"Average: {result["highest_average"]:.2f}")
                print(f"\nLowest average: \nStudent name: {result["lowest_average_student"]}")
                print(f"Average: {result["lowest_average"]:.2f}")
                print(f"\nStudent with marks: {result["students_with_marks"]}")
                print(f"Passed students: {result["passed_students"]}")
                print(f"Failed students: {result["failed_students"]}")
                print(f"Pass rate: {result["pass_rate"]:.2f}%")

                grade_count_show = grade_distribution()

                if isinstance(grade_count_show, dict):
                    print("\nGrade Distribution:")
                    print(f"A+: {grade_count_show["A+"]}")
                    print(f"A: {grade_count_show["A"]}")
                    print(f"B: {grade_count_show["B"]}")
                    print(f"C: {grade_count_show["C"]}")
                    print(f"D: {grade_count_show["D"]}")
                    print(f"F: {grade_count_show["F"]}")
                    print("==============================================")
                else:
                    print(grade_count_show)
            else:
                print(result)

        elif user == 9:
            print(save_students())

        elif user == 10:
            print(load_students())

        elif user == 0:
            print("Goodbye!")
            break
        else:
            print(f"You selected: {user}")
            
main() 