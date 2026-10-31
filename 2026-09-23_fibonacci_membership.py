# write a function fibo term to check whether the accepted number is term of fibonacci series


def fibo_term(n):
    t1 = 0
    t2 = 1
    t3 = t1 + t2

    while True:
        if n == t3:
            return True
        elif n < t3:
            return False
        else:
            t1 = t2
            t2 = t3
            t3 = t1 + t2


n = int(input("Enter the number: "))

if fibo_term(n):
    print("Number is in fibo series")
else:
    print("Number is not in fibo series")

# write a function to accept a multi word string and return the number of words, number of line, number of charaters into it
