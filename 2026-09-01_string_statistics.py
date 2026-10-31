# write a function to accept a multi word string and return the number of words, number of line, number of charaters into it


def str_stats(str1):
    words = 0
    lines = 1
    chars = 1

    for i in str1:
        if i == " ":
            words += 1
        elif i == "\n":
            lines += 1
        else:
            chars += 1
    return words, lines, chars


s = input("Enter the string: ")
words, lines, chars = str_stats(s)
print(f"Number of words: {words}, number of lines: {lines}, number of chars: {chars}")
