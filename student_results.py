import json
import os

FILE_NAME = "results.json"


# Load all student records from the JSON file
def load_data():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}


# Save student records into the JSON file
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# Return the grade based on percentage
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Add a new student
def add_student():
    data = load_data()

    roll = input("Enter Roll Number: ")

    # Check if the roll number already exists
    if roll in data:
        print("\nStudent already exists.\n")
        return

    name = input("Enter Student Name: ")

    print("\nEnter Marks (Out of 100)\n")

    maths = float(input("Maths: "))
    science = float(input("Science: "))
    english = float(input("English: "))
    history = float(input("History: "))
    computer = float(input("Computer: "))

    # Calculate total marks and percentage
    total = maths + science + english + history + computer
    percentage = total / 5

    grade = calculate_grade(percentage)

    # Store student details
    data[roll] = {
        "name": name,
        "marks": {
            "Maths": maths,
            "Science": science,
            "English": english,
            "History": history,
            "Computer": computer
        },
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    save_data(data)
    print("\nStudent added successfully!\n")


# Display all student records
def view_students():
    data = load_data()

    if len(data) == 0:
        print("\nNo records found.\n")
        return

    print("\n========== STUDENT RECORDS ==========\n")

    for roll, details in data.items():
        print(f"Roll Number : {roll}")
        print(f"Name        : {details['name']}")

        print("\nMarks:")
        for subject, mark in details["marks"].items():
            print(f"{subject:<10}: {mark}")

        print(f"\nTotal       : {details['total']}")
        print(f"Percentage  : {details['percentage']:.2f}%")
        print(f"Grade       : {details['grade']}")
        print("-" * 40)


# Search a student using roll number
def search_student():
    data = load_data()

    roll = input("Enter Roll Number: ")

    if roll not in data:
        print("\nStudent not found.\n")
        return

    student = data[roll]

    print("\nStudent Details\n")
    print(f"Roll Number : {roll}")
    print(f"Name        : {student['name']}")

    print("\nMarks:")
    for subject, mark in student["marks"].items():
        print(f"{subject:<10}: {mark}")

    print(f"\nTotal       : {student['total']}")
    print(f"Percentage  : {student['percentage']:.2f}%")
    print(f"Grade       : {student['grade']}")


# Update an existing student's marks
def update_student():
    data = load_data()

    roll = input("Enter Roll Number: ")

    if roll not in data:
        print("\nStudent not found.\n")
        return

    student = data[roll]

    print(f"\nUpdating details for {student['name']}\n")

    maths = float(input("Maths: "))
    science = float(input("Science: "))
    english = float(input("English: "))
    history = float(input("History: "))
    computer = float(input("Computer: "))

    total = maths + science + english + history + computer
    percentage = total / 5
    grade = calculate_grade(percentage)

    student["marks"] = {
        "Maths": maths,
        "Science": science,
        "English": english,
        "History": history,
        "Computer": computer
    }
    student["total"] = total
    student["percentage"] = percentage
    student["grade"] = grade

    save_data(data)
    print("\nStudent record updated successfully!\n")


# Delete a student record
def delete_student():
    data = load_data()

    roll = input("Enter Roll Number: ")

    if roll not in data:
        print("\nStudent not found.\n")
        return

    del data[roll]
    save_data(data)
    print("\nStudent record deleted successfully!\n")


# Display the student with the highest percentage
def show_topper():
    data = load_data()

    if len(data) == 0:
        print("\nNo records found.\n")
        return

    topper_roll = max(data, key=lambda roll: data[roll]["percentage"])
    topper = data[topper_roll]

    print("\n========== CLASS TOPPER ==========\n")
    print(f"Roll Number : {topper_roll}")
    print(f"Name        : {topper['name']}")
    print(f"Percentage  : {topper['percentage']:.2f}%")
    print(f"Grade       : {topper['grade']}")


# Calculate and display class average
def show_class_average():
    data = load_data()

    if len(data) == 0:
        print("\nNo records found.\n")
        return

    total_percentage = sum(student["percentage"] for student in data.values())
    average = total_percentage / len(data)

    print(f"\nClass Average Percentage : {average:.2f}%\n")


# Main menu
while True:
    print("\n==============================")
    print(" STUDENT RESULT MANAGEMENT")
    print("==============================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Show Topper")
    print("7. Show Class Average")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        show_topper()
    elif choice == "7":
        show_class_average()
    elif choice == "8":
        print("\nThank you for using the Student Result Management System!")
        break
    else:
        print("\nInvalid choice. Please try again.")