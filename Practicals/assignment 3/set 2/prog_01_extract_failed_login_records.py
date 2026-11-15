# Extract failed login records from a log file

input_file = "auth.log"

output_file = "failed.txt"

try:

    failed_records = []

    # Read original log file
    with open(input_file, "r", encoding="utf-8") as file:

        for line in file:

            if "FAILED" in line.upper():

                failed_records.append(line)

    # Display failed records
    print("\nFailed Login Records:")

    if failed_records:

        for record in failed_records:

            print(record.strip())

    else:

        print("No failed login attempts found.")

    # Save failed records
    with open(output_file, "w", encoding="utf-8") as file:

        file.writelines(failed_records)

    print("\nFailed records saved to", output_file)


except FileNotFoundError:

    print("Error: Log file not found.")

except PermissionError:

    print("Error: Permission denied.")
