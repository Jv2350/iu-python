# Beginner-friendly program to check if an IP address is private or public
# No library is used.


def is_valid_ipv4(ip):
    # IP must have 4 parts separated by dots
    parts = ip.split('.')
    if len(parts) != 4:
        return False

    # Each part must be a number between 0 and 255
    for part in parts:
        if not part or not part.isdigit():
            return False
        value = int(part)
        if value < 0 or value > 255:
            return False

    return True


def is_private_ipv4(ip):
    # Common private IPv4 ranges
    parts = ip.split('.')
    first = int(parts[0])
    second = int(parts[1])

    if first == 10:
        return True
    if first == 172 and 16 <= second <= 31:
        return True
    if first == 192 and second == 168:
        return True
    if first == 127:
        return True
    if first == 169 and second == 254:
        return True

    return False


ip = input("Enter an IP address: ").strip()

if is_valid_ipv4(ip):
    if is_private_ipv4(ip):
        print(ip, "is a Private IP address.")
    else:
        print(ip, "is a Public IP address.")
else:
    print("Invalid IP address. Please enter a valid IPv4 address.")
