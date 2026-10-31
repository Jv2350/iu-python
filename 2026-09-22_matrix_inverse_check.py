import numpy as np

d = int(input("Enter the dimension of the square matrix: "))
print("Enter first matrix", d * d, "values separated by space:")
input_str1 = input()

arr = np.fromstring(input_str1, dtype=float, sep=" ")

if len(arr) != d * d:
    print("Error: Number of values entered does not match the specified dimension.")
else:
    print("Enter the second matrix", d * d, "values separated by space: ")
    input_str2 = input()
    arr1 = np.fromstring(input_str2, dtype=float, sep=" ")

    if len(arr1) != (d * d):
        print("Wrong no. of values of second matrix")
    else:
        mat1 = arr.reshape((d, d))
        mat2 = arr1.reshape((d, d))

        print("Matrix 1: \n", mat1)
        print("\nMatrix 2: \n", mat2)

        iden = np.identity(d)

        if np.allclose(mat1 @ mat2, iden):
            print("Second matrix is inverse of first")
        else:
            print("Second matrix is not inverse of first")
