# Authentication log analyzer

import ipaddress
from datetime import datetime


def analyze_logs(filename):

    failed_attempts = {}

    malformed_lines = []

    total_lines = 0

    try:

        # Open the log file securely
        with open(filename, "r") as file:

            for line_number, line in enumerate(file, start=1):

                total_lines += 1

                line = line.strip()

                # Skip empty lines
                if not line:
                    malformed_lines.append((line_number, "Empty line"))
                    continue

                # Split the log entry
                fields = line.split(",")

                # Check number of fields
                if len(fields) != 4:

                    malformed_lines.append((line_number, "Wrong number of fields"))

                    continue

                timestamp, ip, event, username = fields

                # Validate timestamp
                try:

                    datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")

                except ValueError:

                    malformed_lines.append((line_number, "Invalid timestamp"))

                    continue

                # Validate IP address
                try:

                    ipaddress.ip_address(ip)

                except ValueError:

                    malformed_lines.append((line_number, "Invalid IP address"))

                    continue

                # Check event type
                if event == "LOGIN_FAILED":

                    failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        # Display results
        print("\nAuthentication Log Analysis")
        print("=" * 45)

        print("\nFailed Login Attempts:")

        for ip, count in failed_attempts.items():

            print(f"{ip} : {count} attempts")

        print("\nOffending IP Addresses:")

        if failed_attempts:

            for ip, count in failed_attempts.items():

                print(f"{ip} - {count} failed attempts")

        else:

            print("No failed login attempts found.")

        # Display malformed records
        print("\nMalformed Log Entries:")

        for line_number, reason in malformed_lines:

            print(f"Line {line_number}: {reason}")

        # Summary
        print("\nLog Summary")
        print("-" * 45)

        print("Total Lines:", total_lines)

        print("Skipped Lines:", len(malformed_lines))

        print("Valid Failed Login Records:", sum(failed_attempts.values()))

    except FileNotFoundError:

        print("Error: Log file does not exist.")

    except PermissionError:

        print("Error: Permission denied while accessing log file.")


# Main program

filename = input("Enter log filename: ").strip()

analyze_logs(filename)
