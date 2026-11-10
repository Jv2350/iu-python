# Calculate factorial and sum of digits

num = int(input("Enter a non-negative number: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")

else:
    # Calculate factorial
    factorial = 1

    for i in range(1, num + 1):
        factorial *= i

    # Calculate sum of digits
    temp = num
    digit_sum = 0

    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        temp //= 10

    print("Factorial of", num, "is:", factorial)
    print("Sum of digits is:", digit_sum)
