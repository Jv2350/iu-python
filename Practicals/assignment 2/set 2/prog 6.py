# Demonstrate set operations

numbers = {10, 20, 30, 40, 50}

print("Original Set:", numbers)


# Add a new element
numbers.add(60)

print("\nAfter adding 60:", numbers)


# Remove an element
numbers.remove(30)

print("\nAfter removing 30:", numbers)


# Pop an element
removed = numbers.pop()

print("\nPopped Element:", removed)

print("Set after pop():", numbers)
