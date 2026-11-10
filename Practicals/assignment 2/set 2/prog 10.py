# Student record management using dictionary and tuples

students = {}


# Add student record
def add_student():

    student_id = input("Enter Student ID: ").strip()

    if student_id in students:

        print("Student ID already exists.")

        return

    name = input("Enter Student Name: ").strip()

    course = input("Enter Course: ").strip()

    students[student_id] = (name, course)

    print("Student record added successfully.")


# Search student record
def search_student():

    student_id = input("Enter Student ID to search: ").strip()

    if student_id in students:

        name, course = students[student_id]

        print("\nStudent Found")

        print("ID:", student_id)

        print("Name:", name)

        print("Course:", course)

    else:

        print("Student record not found.")


# Update student record
def update_student():

    student_id = input("Enter Student ID to update: ").strip()

    if student_id in students:

        name = input("Enter New Name: ").strip()

        course = input("Enter New Course: ").strip()

        students[student_id] = (name, course)

        print("Student record updated successfully.")

    else:

        print("Student record not found.")


# Delete student record
def delete_student():

    student_id = input("Enter Student ID to delete: ").strip()

    if student_id in students:

        del students[student_id]

        print("Student record deleted successfully.")

    else:

        print("Student record not found.")


# Display all records
def display_students():

    if not students:

        print("No student records available.")

        return

    print("\nStudent Records")

    print("-" * 45)

    for student_id, details in students.items():

        name, course = details

        print("ID:", student_id)

        print("Name:", name)

        print("Course:", course)

        print("-" * 45)


# Main menu
while True:

    print("\n===== STUDENT RECORD MANAGEMENT =====")

    print("1. Add Student")

    print("2. Search Student")

    print("3. Update Student")

    print("4. Delete Student")

    print("5. Display All Students")

    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        add_student()

    elif choice == "2":

        search_student()

    elif choice == "3":

        update_student()

    elif choice == "4":

        delete_student()

    elif choice == "5":

        display_students()

    elif choice == "6":

        print("Exiting Student Management System.")

        break

    else:

        print("Invalid choice. Please try again.")
