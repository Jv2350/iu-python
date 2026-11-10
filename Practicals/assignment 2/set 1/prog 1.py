# Check prime numbers between 1 and 100


def is_prime(number):
    """Check whether a number is prime."""

    if number <= 1:
        return False

    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False

    return True


print("Prime numbers between 1 and 100:")

for num in range(1, 101):
    if is_prime(num):
        print(num, end=" ")
