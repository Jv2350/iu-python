# Demonstrate list operations with different data types

values = []

n = int(input("Enter the number of elements: "))

# Accept different data types
for i in range(n):

    value = input(f"Enter value {i + 1}: ")

    values.append(value)


print("\nOriginal List:", values)


# A) Insert element at a given position

element = input("\nEnter element to insert: ")

position = int(input("Enter position: "))

if 0 <= position <= len(values):

    values.insert(position, element)

    print("After insertion:", values)

else:

    print("Invalid position.")


# B) Generate subset using slicing

start = int(input("\nEnter starting index: "))

end = int(input("Enter ending index: "))

subset = values[start:end]

print("Generated Subset:", subset)


# C) Display values and their types

print("\nValues and Data Types:")

for item in values:

    print("Value:", item, "| Type:", type(item).__name__)
