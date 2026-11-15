# Basic Network Port Scanner using Nmap

import subprocess
import re

# Dictionary containing common port numbers and services
port_services = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP Proxy",
}


# Sensitive ports
sensitive_ports = [21, 23, 445, 3306, 3389, 5432]


def classify_port(port):

    if port not in port_services:
        return "Unknown"

    elif port in sensitive_ports:
        return "Sensitive"

    else:
        return "Common"


def scan_ports(target):

    try:

        print("\nScanning target:", target)

        # Execute Nmap command
        result = subprocess.run(
            ["nmap", "-sT", "-Pn", "-oN", "-", target],
            capture_output=True,
            text=True,
            timeout=120,
            check=True,
        )

        output = result.stdout

        print("\nNmap Scan Output:")
        print(output)

        print("\nOpen Port Analysis")
        print("-" * 65)

        print(f"{'Port':<12}" f"{'Service':<20}" f"{'Classification':<20}")

        print("-" * 65)

        # Extract open TCP ports from Nmap output
        pattern = r"^(\d+)/tcp\s+open\s+(\S+)"

        found_ports = re.findall(pattern, output, re.MULTILINE)

        if not found_ports:
            print("No open TCP ports found.")

        for port, detected_service in found_ports:

            port = int(port)

            service = port_services.get(port, detected_service)

            classification = classify_port(port)

            print(f"{port:<12}" f"{service:<20}" f"{classification:<20}")

    except FileNotFoundError:
        print("Error: Nmap is not installed.")

    except subprocess.TimeoutExpired:
        print("Error: Scan timed out.")

    except subprocess.CalledProcessError:
        print("Error: Nmap execution failed.")


# Main program

target = input("Enter target IP address or hostname: ").strip()

if not target:
    print("Invalid target.")

else:
    scan_ports(target)
