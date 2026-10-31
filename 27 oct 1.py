fname = input("Enter file name: ")

try:
    with open(fname, 'r') as f:
        lcnt= 0
        ccnt=0
        wcnt=0
        scnt=0

        while True:
            ch = f.read(1)
            if not ch:
                break
            ccnt +=1

            if ch == '\n':
                lcnt+=1
                wcnt+=1

            if ch in (' ',"t"):
                scnt += 1
                wcnt += 1

    print(f"No. of lines = {lcnt}")
    print(f"No. of words = {wcnt}")
    print(f"No. of characters = {ccnt}")
    print(f"No. of whitespaces = {scnt}")

except FileNotFoundError:
    print("File does not exists")