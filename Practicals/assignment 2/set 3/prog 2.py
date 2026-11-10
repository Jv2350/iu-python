# List element access using exception handling

numbers = []

print("Enter 5 integers:")

# Accept five integers

for i in range(5):

    while True:

        try:

            value = int(input(f"Enter number {i + 1}: "))

            numbers.append(value)

            break

        except ValueError:

            print("Invalid input! Please enter an integer.")


print("\nStored List:", numbers)


# Access an element using index

try:

    position = int(input("\nEnter index to access (0-4): "))

    print("Element at index", position, "is:", numbers[position])


except ValueError:

    print("Error: Please enter a valid integer index.")


except IndexError:

    print("Error: Index is outside the list range.")
