# Demonstrate tuple operations

numbers = (50, 20, 80, 10, 40, 60)

print("Original Tuple:", numbers)


# A) Iterate tuple values

print("\nTuple Elements:")

for item in numbers:

    print(item)


# B) Insert an element at a given index

element = int(input("\nEnter element to insert: "))

position = int(input("Enter position: "))

if 0 <= position <= len(numbers):

    temp = list(numbers)

    temp.insert(position, element)

    numbers = tuple(temp)

    print("Tuple after insertion:", numbers)

else:

    print("Invalid position.")


# C) Sort tuple values

numbers = tuple(sorted(numbers))

print("\nSorted Tuple:", numbers)
