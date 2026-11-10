# Demonstrate list operations

numbers = [45, 12, 89, 34, 67, 23, 90, 11, 56, 78]

print("Original List:", numbers)

# Append operation
numbers.append(100)
print("\nAfter append(100):", numbers)

# Insert operation
numbers.insert(2, 50)
print("\nAfter insert(2, 50):", numbers)

# Remove operation
numbers.remove(34)
print("\nAfter remove(34):", numbers)

# Sort operation
numbers.sort()
print("\nAfter sort():", numbers)

# Reverse operation
numbers.reverse()
print("\nAfter reverse():", numbers)
