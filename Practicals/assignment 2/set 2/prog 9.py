# Analyze failed login attempts using Faker

from faker import Faker
from collections import Counter

fake = Faker()

# Generate 20 IP addresses
failed_ips = []

for i in range(20):

    ip = fake.ipv4_private()

    failed_ips.append(ip)


print("Generated Failed Login IP Addresses:")

print(failed_ips)


# Count attempts using dictionary
ip_count = dict(Counter(failed_ips))


print("\nFailed Login Attempts Per IP:")

for ip, count in ip_count.items():

    print(f"{ip} : {count} attempts")


# Identify suspicious IP addresses
print("\nSuspicious IP Addresses:")

suspicious_found = False

for ip, count in ip_count.items():

    if count > 3:

        print(f"{ip} - {count} failed attempts")

        suspicious_found = True


if not suspicious_found:

    print("No suspicious IP addresses found.")
