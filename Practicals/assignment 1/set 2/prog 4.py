# Check whether the second matrix is inverse of the first


def input_matrix(n, name):

    matrix = []

    print(f"\nEnter elements of {name}:")

    for i in range(n):
        row = []
        for j in range(n):
            value = float(input(f"Enter element [{i}][{j}]: "))
            row.append(value)
        matrix.append(row)
    return matrix


# Matrix multiplication
def multiply_matrices(A, B):
    n = len(A)
    result = []
    for i in range(n):
        row = []
        for j in range(n):
            total = 0
            for k in range(n):
                total += A[i][k] * B[k][j]
            row.append(total)
        result.append(row)
    return result


# Check identity matrix
def is_identity(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(n):
            expected = 1 if i == j else 0
            if abs(matrix[i][j] - expected) > 1e-9:
                return False
    return True


# Main program

n = int(input("Enter the order of square matrices: "))

if n <= 0:
    print("Invalid matrix order.")
else:
    A = input_matrix(n, "Matrix A")
    B = input_matrix(n, "Matrix B")
    print("\nMatrix A:")
    for row in A:
        print(row)

    print("\nMatrix B:")
    for row in B:
        print(row)

    # Calculate A x B and B x A
    AB = multiply_matrices(A, B)
    BA = multiply_matrices(B, A)

    print("\nA x B:")
    for row in AB:
        print(row)

    print("\nB x A:")
    for row in BA:
        print(row)

    # Check both products
    if is_identity(AB) and is_identity(BA):
        print("\nMatrix B is the inverse of Matrix A.")
    else:
        print("\nMatrix B is NOT the inverse of Matrix A.")
