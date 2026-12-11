#Thomas Sivers
#CIS261
#WK10 VIBE Coding

import os

# Store all student records
students = []

# --------------------------------------------------
# CALCULATE AVERAGE AND LETTER GRADE
# --------------------------------------------------

def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# --------------------------------------------------
# ADD A NEW STUDENT
# --------------------------------------------------

def add_student():
    print("\n--- Add New Student ---")

    name = input("Enter student name: ").strip()

    if name.upper() == "ESC":
        return False

    student_id = input("Enter student ID: ").strip()

    if student_id.upper() == "ESC":
        return False

    # Check for duplicate student ID
    for student in students:
        if student["id"] == student_id:
            print("This student ID already exists.")
            return True

    try:
        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))

        # Make sure scores are between 0 and 100
        if not all(0 <= score <= 100 for score in [test1, test2, test3]):
            print("Scores must be between 0 and 100.")
            return True

    except ValueError:
        print("Please enter valid numbers for the test scores.")
        return True

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    # Store student information
    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print("\nStudent added successfully!")
    print(f"Average: {average:.2f}")
    print(f"Letter Grade: {grade}")

    return True


# --------------------------------------------------
# DISPLAY ALL STUDENTS
# --------------------------------------------------

def display_students():
    print("\n--- Student Grade Records ---")

    if not students:
        print("No student records found.")
        return

    print("-" * 105)
    print(f"{'Name':<20}{'ID':<12}{'Test 1':<10}"
          f"{'Test 2':<10}{'Test 3':<10}"
          f"{'Average':<12}{'Grade':<10}")
    print("-" * 105)

    for student in students:
        print(f"{student['name']:<20}"
              f"{student['id']:<12}"
              f"{student['test1']:<10.2f}"
              f"{student['test2']:<10.2f}"
              f"{student['test3']:<10.2f}"
              f"{student['average']:<12.2f}"
              f"{student['grade']:<10}")

    print("-" * 105)


# --------------------------------------------------
# CLASS STATISTICS
# --------------------------------------------------

def display_statistics():
    print("\n--- Class Statistics ---")

    if not students:
        print("No student records available.")
        return

    averages = [student["average"] for student in students]

    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")
    print(f"Number of Students: {len(students)}")


# --------------------------------------------------
# SEARCH FOR A STUDENT
# --------------------------------------------------

def search_student():
    print("\n--- Search for Student ---")

    name = input("Enter student name to search: ").strip()

    found = False

    for student in students:
        if name.lower() in student["name"].lower():
            print("\nStudent Found:")
            print(f"Name: {student['name']}")
            print(f"ID: {student['id']}")
            print(f"Test 1: {student['test1']:.2f}")
            print(f"Test 2: {student['test2']:.2f}")
            print(f"Test 3: {student['test3']:.2f}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}")
            found = True

    if not found:
        print("Student not found.")


# --------------------------------------------------
# SAVE STUDENT RECORDS TO FILE
# --------------------------------------------------

def save_students():
    try:
        with open("student_grades.txt", "w") as file:
            for student in students:
                file.write(
                    f"{student['name']}|"
                    f"{student['id']}|"
                    f"{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|"
                    f"{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )

        print("Student records saved successfully.")

    except OSError as error:
        print(f"Error saving student records: {error}")


# --------------------------------------------------
# LOAD STUDENT RECORDS FROM FILE
# --------------------------------------------------

def load_students():
    try:
        if not os.path.exists("student_grades.txt"):
            print("No saved student file found. Starting new records.")
            return

        with open("student_grades.txt", "r") as file:
            for line in file:
                parts = line.strip().split("|")

                if len(parts) == 7:
                    try:
                        student = {
                            "name": parts[0],
                            "id": parts[1],
                            "test1": float(parts[2]),
                            "test2": float(parts[3]),
                            "test3": float(parts[4]),
                            "average": float(parts[5]),
                            "grade": parts[6]
                        }

                        students.append(student)

                    except ValueError:
                        print("Skipping an invalid student record.")

        print(f"Loaded {len(students)} student records.")

    except OSError as error:
        print(f"Error loading student records: {error}")


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():
    print("===================================")
    print("       STUDENT GRADE CALCULATOR")
    print("===================================")

    # Load saved records when program starts
    load_students()

    while True:
        print("\nMain Menu")
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Display Class Statistics")
        print("4. Search for Student")
        print("5. Save Student Records")
        print("Type ESC to Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice.upper() == "ESC":
            save_students()
            print("Thank you for using Student Grade Calculator!")
            break

        elif choice == "1":
            if not add_student():
                save_students()
                print("Thank you for using Student Grade Calculator!")
                break

        elif choice == "2":
            display_students()

        elif choice == "3":
            display_statistics()

        elif choice == "4":
            search_student()

        elif choice == "5":
            save_students()

        else:
            print("Invalid choice. Please try again.")


# Start the program
if __name__ == "__main__":
    main()