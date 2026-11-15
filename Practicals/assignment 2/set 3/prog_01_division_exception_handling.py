# Division program using exception handling

try:

    num1 = float(input("Enter first number: "))

    num2 = float(input("Enter second number: "))

    result = num1 / num2

    print("Division Result:", result)


except ValueError:

    print("Error: Please enter valid numeric values.")


except ZeroDivisionError:

    print("Error: Division by zero is not allowed.")


finally:

    print("Program execution completed.")
