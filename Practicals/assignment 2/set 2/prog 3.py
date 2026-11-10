# Display unique strings having even length

n = int(input("Enter the number of strings: "))

strings = []

for i in range(n):

    value = input(f"Enter string {i + 1}: ").strip()

    if value in strings:

        print("Duplicate string! Enter another string.")
        continue

    strings.append(value)


print("\nUnique Strings:", strings)

print("\nStrings having even length:")

for word in strings:

    if len(word) % 2 == 0:

        print(word)
