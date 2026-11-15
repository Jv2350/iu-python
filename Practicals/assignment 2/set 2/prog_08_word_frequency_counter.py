# Word frequency counter using dictionary

sentence = input("Enter a sentence: ")

words = sentence.lower().split()

frequency = {}

# Count word frequency
for word in words:

    frequency[word] = frequency.get(word, 0) + 1


print("\nWord Frequency:")

for word, count in frequency.items():

    print(word, ":", count)


# Find most frequent word
if frequency:

    most_frequent = max(frequency, key=frequency.get)

    print("\nMost Frequent Word:", most_frequent)

    print("Frequency:", frequency[most_frequent])

else:

    print("No words entered.")
