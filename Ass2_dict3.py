# Write a Python program to store student/user records (id, name,age) as a dictionary of tuples. Provide a menu-driven interface to add, search, update, delete and display records using functions.

records = {}   # {id: name}  

def add_record():
    rec_id = input("Enter ID: ").strip()
    if not rec_id:
        print("ID cannot be empty.")
        return
    if rec_id in records:
        print(f"ID {rec_id} already exists. Use update instead.")
        return
    name = input("Enter name: ").strip()
    records[rec_id] = name.lower()
    print("Record added.")


def search_record():
    key = input("Search by (1) ID or (2) Name? ").strip()
    if key == "1":
        rec_id = input("Enter ID: ").strip()
        if rec_id in records:
            name = records[rec_id]
            print(f"Found -> ID: {rec_id}, Name: {name}")
        else:
            print("No record with that ID.")
    elif key == "2":
        term = input("Enter name (or part of it): ").strip().lower()
        matches = [(i, n, r) for i, (n, r) in records.items() if term in n.lower()]
        if matches:
            for i, n, r in matches:
                print(f"Found -> ID: {i}, Name: {n}")
        else:
            print("No matching records.")
    else:
        print("Invalid choice.")


def update_record():
    rec_id = input("Enter ID to update: ").strip()
    if rec_id not in records:
        print("No record with that ID.")
        return
    old_name = records[rec_id]
    print(f"Current -> Name: {old_name}")
    new_name = input("New name (press Enter to keep): ").strip() or old_name
    new_role = input("New role (press Enter to keep): ").strip() or old_role
    records[rec_id] = new_name
    print("Record updated.")


def delete_record():
    rec_id = input("Enter ID to delete: ").strip()
    if rec_id in records:
        removed = records.pop(rec_id)
        print(f"Deleted record: {rec_id} -> {removed}")
    else:
        print("No record with that ID.")


def display_records():
    if not records:
        print("No records to display.")
        return
    for rec_id, (name, role) in sorted(records.items()):
        print(f"{rec_id} --> {name}")


actions = {"1": add_record,"2": search_record,"3": update_record,"4": delete_record,"5": display_records}
while True:
	print("\n===== Record Management =====")
        print("1. Add record")
        print("2. Search record")
        print("3. Update record")
        print("4. Delete record")
        print("5. Display all records")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

