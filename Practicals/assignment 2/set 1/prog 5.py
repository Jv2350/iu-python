# Find minimum, maximum and average using a function


def calculate_statistics(numbers):

    if not numbers:
        raise ValueError("The list cannot be empty.")

    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    return minimum, maximum, average


# Main program

n = int(input("How many numbers do you want to enter? "))

if n <= 0:

    print("Please enter a positive number.")

else:

    numbers = []

    for i in range(n):

        value = float(input(f"Enter number {i + 1}: "))
        numbers.append(value)

    minimum, maximum, average = calculate_statistics(numbers)

    print("\nStatistical Results")
    print("-------------------")
    print("Minimum:", minimum)
    print("Maximum:", maximum)
    print("Average:", average)
