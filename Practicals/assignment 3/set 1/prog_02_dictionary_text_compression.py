# Simple text compression using dictionary

import string

filename = input("Enter filename: ")

try:

    with open(filename, "r", encoding="utf-8") as file:

        text = file.read()

    # Special symbols for replacement
    symbols = ["@", "#", "$", "%", "&", "*", "!", "^", "~", "+"]

    words = text.split()

    word_frequency = {}

    # Count word frequency
    for word in words:

        clean_word = word.strip(string.punctuation)

        word_frequency[clean_word] = word_frequency.get(clean_word, 0) + 1

    # Select duplicate words
    duplicates = [word for word, count in word_frequency.items() if count > 1 and word]

    # Create replacement dictionary
    replacement = {}

    for i, word in enumerate(duplicates):

        if i < len(symbols):

            replacement[word] = symbols[i]

    # Replace duplicate words
    compressed_words = []

    for word in words:

        clean_word = word.strip(string.punctuation)

        if clean_word in replacement:

            symbol = replacement[clean_word]

            # Preserve punctuation
            prefix = word[: len(word) - len(word.lstrip(string.punctuation))]
            suffix = word[len(word.rstrip(string.punctuation)) :]

            compressed_words.append(prefix + symbol + suffix)

        else:

            compressed_words.append(word)

    compressed_text = " ".join(compressed_words)

    # Write compressed text and dictionary
    with open("compressed.txt", "w", encoding="utf-8") as file:

        file.write(compressed_text)

        file.write("\n\n--- COMPRESSION DICTIONARY ---\n")

        for word, symbol in replacement.items():

            file.write(f"{word} : {symbol}\n")

    print("\nCompressed file created successfully.")

    print("Output file: compressed.txt")

    print("\nReplacement Dictionary:")

    for word, symbol in replacement.items():

        print(word, ":", symbol)


except FileNotFoundError:

    print("Error: Input file not found.")

except PermissionError:

    print("Error: Permission denied.")
