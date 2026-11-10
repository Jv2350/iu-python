# Validate network port numbers


def parse_port(value):

    try:

        port = int(value)

    except ValueError:

        print("Invalid port: not a number")

        return None

    if port < 1 or port > 65535:

        raise ValueError("Port must be between 1 and 65535.")

    return port


# Main program

try:

    value = input("Enter port number: ")

    port = parse_port(value)

    if port is not None:

        print("Valid Port Number:", port)


except ValueError as error:

    print("Invalid port:", error)


finally:

    print("Validation complete")
