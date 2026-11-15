# Detect malicious words in a file

# List of malicious keywords
malicious_words = [
    "malware",
    "virus",
    "trojan",
    "ransomware",
    "phishing",
    "exploit",
    "backdoor",
]

filename = input("Enter filename: ")

try:

    with open(filename, "r", encoding="utf-8") as file:

        found = False

        for line_number, line in enumerate(file, start=1):

            for word in malicious_words:

                if word in line.lower():

                    print(f"Malicious word '{word}' found " f"at line {line_number}")

                    found = True

        if not found:

            print("No malicious words found.")

except FileNotFoundError:

    print("Error: File not found.")

except PermissionError:

    print("Error: Permission denied.")
