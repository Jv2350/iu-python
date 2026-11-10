# Matrix operations using Python


def input_matrix(rows, cols, name):

    matrix = []

    print(f"\nEnter elements of {name}:")
    for i in range(rows):
        row = []
        for j in range(cols):
            value = int(input(f"Enter element [{i}][{j}]: "))
            row.append(value)
        matrix.append(row)
    return matrix


def display_matrix(matrix):
    for row in matrix:
        print(row)


# Matrix addition
def matrix_addition(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        print("Addition is not possible.")
        return

    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        result.append(row)

    print("\nMatrix Addition:")

    display_matrix(result)


# Matrix multiplication
def matrix_multiplication(A, B):
    if len(A[0]) != len(B):
        print("\nMultiplication is not possible.")
        return

    result = []

    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            total = 0
            for k in range(len(B)):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)

    print("\nMatrix Multiplication:")
    display_matrix(result)


# Check upper triangular matrix
def is_upper_triangular(A):
    if len(A) != len(A[0]):
        return False
    for i in range(len(A)):
        for j in range(i):
            if A[i][j] != 0:
                return False

    return True


# Check lower triangular matrix
def is_lower_triangular(B):

    if len(B) != len(B[0]):
        return False

    for i in range(len(B)):
        for j in range(i + 1, len(B[0])):
            if B[i][j] != 0:
                return False

    return True


# Check symmetric matrix
def is_symmetric(A):

    if len(A) != len(A[0]):
        return False

    for i in range(len(A)):

        for j in range(len(A)):

            if A[i][j] != A[j][i]:
                return False

    return True


# Main program

rows_a = int(input("Enter rows of Matrix A: "))
cols_a = int(input("Enter columns of Matrix A: "))

rows_b = int(input("Enter rows of Matrix B: "))
cols_b = int(input("Enter columns of Matrix B: "))

A = input_matrix(rows_a, cols_a, "Matrix A")
B = input_matrix(rows_b, cols_b, "Matrix B")

print("\nMatrix A:")
display_matrix(A)

print("\nMatrix B:")
display_matrix(B)

# Perform operations
matrix_addition(A, B)

matrix_multiplication(A, B)

print("\nIs Matrix A Upper Triangular?", is_upper_triangular(A))

print("Is Matrix B Lower Triangular?", is_lower_triangular(B))

print("Is Matrix A Symmetric?", is_symmetric(A))
