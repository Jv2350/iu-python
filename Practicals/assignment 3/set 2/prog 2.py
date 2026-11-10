# Secure file access using pathlib

from pathlib import Path

# Define allowed directory
BASE = Path("logs").resolve()


def read_secure_file(filename):

    try:

        # Resolve the requested file path
        path = (BASE / filename).resolve()

        # Check whether the path is inside logs directory
        try:

            path.relative_to(BASE)

        except ValueError:

            print("Access denied: Invalid file path.")

            return

        # Check whether file exists
        if not path.is_file():

            print("File not found.")

            return

        # Read file
        with open(path, "r", encoding="utf-8") as file:

            content = file.read()

            print("\nFile Contents:")

            print(content)

    except FileNotFoundError:

        print("Error: File does not exist.")

    except PermissionError:

        print("Error: Permission denied.")

    except OSError:

        print("Error: Unable to access the file.")


# Main program

filename = input("Enter filename: ").strip()

read_secure_file(filename)
