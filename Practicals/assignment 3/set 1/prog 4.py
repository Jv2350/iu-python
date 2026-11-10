# Fixed-size binary student records

import struct

filename = "student_records.dat"

# Record format:
# Integer roll number, 20-byte name, float marks

record_format = "i20sf"

record_size = struct.calcsize(record_format)


# Add student records
def add_student():

    rollno = int(input("Enter Roll Number: "))

    name = input("Enter Name: ").encode("utf-8")

    name = name[:20].ljust(20, b"\x00")

    marks = float(input("Enter Marks: "))

    record = struct.pack(record_format, rollno, name, marks)

    with open(filename, "ab") as file:

        file.write(record)

    print("Record added successfully.")


# Find total number of records
def count_records():

    try:

        with open(filename, "rb") as file:

            file.seek(0, 2)

            total_bytes = file.tell()

            total_records = total_bytes // record_size

            print("Total Records:", total_records)

            return total_records

    except FileNotFoundError:

        print("File not found.")

        return 0


# Display a particular record
def search_record():

    total = count_records()

    if total == 0:
        return

    record_no = int(input("Enter record number to display (1-based): "))

    if record_no < 1 or record_no > total:

        print("Invalid record number.")

        return

    with open(filename, "rb") as file:

        # Calculate byte position
        position = (record_no - 1) * record_size

        file.seek(position)

        data = file.read(record_size)

        rollno, name, marks = struct.unpack(record_format, data)

        name = name.decode("utf-8").rstrip("\x00")

        print("\nStudent Record")

        print("Roll Number:", rollno)

        print("Name:", name)

        print("Marks:", marks)


# Display all records
def display_all():

    try:

        with open(filename, "rb") as file:

            print("\nAll Student Records")

            while True:

                data = file.read(record_size)

                if not data:
                    break

                rollno, name, marks = struct.unpack(record_format, data)

                name = name.decode("utf-8").rstrip("\x00")

                print(rollno, name, marks)

    except FileNotFoundError:

        print("File not found.")


# Main menu
while True:

    print("\n===== FIXED SIZE RECORD SYSTEM =====")

    print("1. Add Record")
    print("2. Count Records")
    print("3. Search Record by Position")
    print("4. Display All Records")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        count_records()

    elif choice == "3":

        search_record()

    elif choice == "4":

        display_all()

    elif choice == "5":

        break

    else:

        print("Invalid choice.")
