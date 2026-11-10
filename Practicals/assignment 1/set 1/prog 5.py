# Check filename extension

import os

filename = input("Enter filename: ").strip()

if not filename:
    print("Error: Filename cannot be empty.")

else:
    extension = os.path.splitext(filename)[1].lower()

    if extension == ".exe":
        print("Warning: Executable file detected!")

    elif extension in [".py", ".txt", ".pdf", ".jpg", ".png"]:
        print("File extension is recognized:", extension)

    elif extension in [".bat", ".cmd", ".sh", ".ps1"]:
        print("Warning: Script file detected!")

    else:
        print("Warning: Unknown or unsupported file extension!")
