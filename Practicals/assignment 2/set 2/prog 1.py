# Search an element in a list

n = int(input("Enter the number of elements: "))

numbers = []

for i in range(n):

    value = int(input(f"Enter element {i + 1}: "))

    numbers.append(value)


print("\nList:", numbers)

search = int(input("Enter number to search: "))

if search in numbers:

    print(search, "is present in the list.")

else:

    print(search, "is not present in the list.")
