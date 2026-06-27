import json
students = []
def add_student():
    name = input("Enter student name:")
    roll_no = input("Enter roll number:")
    subjects = ["Maths", "Science", "English"]
    marks = {}
    for subject in subjects:
        mark = int(input(f"Enter marks for {subject}:"))
        marks[subject] = mark
    student = {
        "name": name,
        "roll no": roll_no,
        "marks": marks
    }
    students.append(student)
    print(f"\n{name} added successfully!\n")
def calculate_result(student):
    marks = student["marks"]
    total = sum(marks.values())
    percentage = total/len(marks)
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"
    student ["total"] = total
    student["percentage"] = percentage
    student["grade"] = grade
def display_result(student):
    print(f"\nName: {student['name']}")
    print(f"Roll No: {student['roll no']}")
    print(f"Marks: {student['marks']}")
    print(f"Total: {student['total']}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Grade: {student['grade']}")
def main_menu():
    while True:
        print("\n----- STUDENT RESULT MANAGEMENT SYSTEM -----")
        print("1.Add Student")
        print("2.View All Results")
        print("3. Exit")
        choice = input("Enter your choice (1-3):")
        if choice == "1":
            add_student()
            save_data()
        elif choice == "2":
            if len(students) == 0:
                print("\nNo students added yet!")
            else:
                for student in students:
                    calculate_result(student)
                    display_result(student)
        elif choice == "3":
            save_data()
            print("\nExiting program.Goodbye!")
            break
        else:
            print("\nInvalid choice, please enter 1, 2, or 3.")
def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
    print("\nData saved successfully!")
def load_data():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students =[]
load_data()
main_menu()