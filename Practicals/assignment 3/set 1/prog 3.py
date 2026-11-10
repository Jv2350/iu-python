# Student record management using binary file

import pickle

filename = "students.dat"


# Add student records
def add_student():

    rollno = int(input("Enter Roll Number: "))

    name = input("Enter Student Name: ")

    marks = float(input("Enter Marks: "))

    record = {"rollno": rollno, "name": name, "marks": marks}

    # Append record in binary format
    with open(filename, "ab") as file:

        pickle.dump(record, file)

    print("Student record added successfully.")


# Display all records
def display_students():

    try:

        with open(filename, "rb") as file:

            print("\nStudent Records")
            print("-" * 40)

            while True:

                try:

                    record = pickle.load(file)

                    print("Roll Number:", record["rollno"])
                    print("Name:", record["name"])
                    print("Marks:", record["marks"])

                    print("-" * 40)

                except EOFError:

                    break

    except FileNotFoundError:

        print("No student records found.")


# Search student by roll number
def search_student():

    rollno = int(input("Enter Roll Number to search: "))

    found = False

    try:

        with open(filename, "rb") as file:

            while True:

                try:

                    record = pickle.load(file)

                    if record["rollno"] == rollno:

                        print("\nStudent Found!")

                        print("Roll Number:", record["rollno"])
                        print("Name:", record["name"])
                        print("Marks:", record["marks"])

                        found = True

                        break

                except EOFError:

                    break

        if not found:

            print("Student record not found.")

    except FileNotFoundError:

        print("Student file does not exist.")


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        search_student()

    elif choice == "3":

        display_students()

    elif choice == "4":

        print("Exiting program.")

        break

    else:

        print("Invalid choice.")
