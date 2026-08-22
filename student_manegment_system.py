print("---------------- STUDENT MANAGEMENT SYSTEM ----------------")

students = []

# ADD STUDENT
def add_student():
    print("\n------ ADD STUDENT ------")
    try:
        roll = int(input("Enter your roll number = "))

        # Check duplicate roll
        for s in students:
            if s["roll"] == roll:
                print("Error: Roll number already exists!")
                return

        name = input("Enter your name = ")
        age = int(input("Enter your age = "))
        course = input("Enter your course = ")

        python = float(input("Enter PYTHON marks = "))
        dbms = float(input("Enter DBMS marks = "))
        os = float(input("Enter OS marks = "))
        web_dev = float(input("Enter WEB marks = "))

        # Marks validation
        for m in [python, dbms, os, web_dev]:
            if m < 0 or m > 100:
                print("Error: Marks should be between 0 to 100!")
                return

        student = {
            "roll": roll,
            "name": name,
            "age": age,
            "course": course,
            "python": python,
            "dbms": dbms,
            "os": os,
            "web_dev": web_dev
        }
        students.append(student)
        print("\nStudent added successfully!")

    except ValueError:
        print("\nError: Please enter valid numbers only! (Roll, Age, Marks me number hi dalo)")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

# CALCULATE RESULT
def calculate_result(student):
    total = student["python"] + student["dbms"] + student["os"] + student["web_dev"]
    percentage = total / 4

    if student["python"] < 33 or student["dbms"] < 33 or student["os"] < 33 or student["web_dev"] < 33:
        result = "FAIL"
        grade = "E"
    else:
        result = "PASS"
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B+"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        else:
            grade = "D"

    return total, percentage, grade, result

# VIEW ALL STUDENTS
def view_student():
    print("\n------ ALL STUDENTS ------")
    if len(students) == 0:
        print("No student records found!")
        return

    for student in students:
        total, percentage, grade, result = calculate_result(student)
        print("\n----------------------------------------")
        print(f"Roll       : {student['roll']}")
        print(f"Name       : {student['name']}")
        print(f"Age        : {student['age']}")
        print(f"Course     : {student['course']}")
        print(f"Python     : {student['python']}")
        print(f"DBMS       : {student['dbms']}")
        print(f"OS         : {student['os']}")
        print(f"Web Dev    : {student['web_dev']}")
        print(f"Total      : {total}")
        print(f"Percentage : {percentage:.2f}%")
        print(f"Grade      : {grade}")
        print(f"Result     : {result}")

# SEARCH STUDENT
def search_student():
    print("\n------ SEARCH STUDENT ------")
    try:
        roll = int(input("Enter roll number = "))
        for student in students:
            if student["roll"] == roll:
                total, percentage, grade, result = calculate_result(student)
                print("\nStudent Found!")
                print("--------------------------------")
                print(f"Roll       : {student['roll']}")
                print(f"Name       : {student['name']}")
                print(f"Age        : {student['age']}")
                print(f"Course     : {student['course']}")
                print(f"Total      : {total}")
                print(f"Percentage : {percentage:.2f}%")
                print(f"Grade      : {grade}")
                print(f"Result     : {result}")
                return
        print("Student not found!")
    except ValueError:
        print("Error: Roll number must be a number!")

# DELETE STUDENT
def delete_student():
    print("\n------ DELETE STUDENT ------")
    try:
        roll = int(input("Enter roll number = "))
        for student in students:
            if student["roll"] == roll:
                students.remove(student)
                print("Student deleted successfully!")
                return
        print("Student not found!")
    except ValueError:
        print("Error: Roll number must be a number!")

# MAIN MENU
while True:
    print("\n========================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice = ")

    try:
        if choice == "1":
            add_student()
        elif choice == "2":
            view_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("\nThank You!")
            break
        else:
            print("\nInvalid Choice! 1 to 5")
    except Exception as e:
        print(f"Something went wrong: {e}")