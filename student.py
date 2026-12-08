def calculate_grade(marks):
    if marks>=95:
        return "A"
    elif marks>=75:
        return "B"
    elif marks>=50:
        return "C"
    else:
        return "fail"

def display_student():
    name="Sonu"
    roll_no=10

    print("student name:",name)
    print("Roll number:",roll_no)

display_student()
print("Grade:",calculate_grade(int(input("enter marks:\t"))))
