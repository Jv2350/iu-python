"""
write the python script to accept the 2 matrix and perform follow operations
1. addition
2. multiplication
3. check whether the first matrix is upper triangular
4. check whether the second matrix is lower triangular

use matchcase and menudriven
"""

import numpy as np


def read_matrix(name, dimension):
    """Read a square matrix from one line of space-separated values."""
    size = dimension * dimension

    while True:
        values = input(f"Enter {size} values for {name} separated by spaces: ")
        matrix_values = np.fromstring(values, dtype=float, sep=" ")

        if matrix_values.size == size:
            return matrix_values.reshape((dimension, dimension))

        print(f"Please enter exactly {size} values.")


def is_upper_triangular(matrix):
    return np.allclose(matrix, np.tril(matrix))


def is_lower_triangular(matrix):
    return np.allclose(matrix, np.triu(matrix))


dimension = int(input("Enter the dimension of the square matrices: "))
if dimension <= 0:
    raise ValueError("The dimension must be positive.")

matrix1 = read_matrix("the first matrix", dimension)
matrix2 = read_matrix("the second matrix", dimension)

while True:
    print("\n1. Addition")
    print("2. Multiplication")
    print("3. Check whether the first matrix is upper triangular")
    print("4. Check whether the second matrix is lower triangular")
    print("5. Exit")

    choice = input("Enter your choice: ")

    match choice:
        case "1":
            print("Result of addition:\n", matrix1 + matrix2)
        case "2":
            print("Result of multiplication:\n", matrix1 @ matrix2)
        case "3":
            print(
                "The first matrix is upper triangular."
                if is_upper_triangular(matrix1)
                else "The first matrix is not upper triangular."
            )
        case "4":
            print(
                "The second matrix is lower triangular."
                if is_lower_triangular(matrix2)
                else "The second matrix is not lower triangular."
            )
        case "5":
            print("Program ended.")
            break
        case _:
            print("Invalid choice. Please select an option from 1 to 5.")
