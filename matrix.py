"""
EXPERIMENT F: Implementation of Matrix Operations in Python

Operations Performed:
Matrix creation using nested lists, matrix addition, matrix subtraction, matrix multiplication, matrix transpose, accessing matrix elements using indexing, and displaying the resultant matrices.
"""

# 1. Matrix creation using nested lists
matrixA = [[1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]]
print("Matrix A:")
for row in matrixA:
    print(row)


matrixB = [[9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]]  
print("\nMatrix B:")
for row in matrixB:
    print(row)

# 2. Matrix addition
add=[[0, 0, 0],
     [0, 0, 0],
    [0, 0, 0]]
for i in range(len(matrixA)):
    for j in range(len(matrixA[0])):
        add[i][j] = matrixA[i][j] + matrixB[i][j]
print("\nMatrix Addition:")
for row in add:
    print(row)  

# 3. Matrix subtraction
sub=[[0, 0, 0],
     [0, 0, 0],
    [0, 0, 0]]
for i in range(len(matrixA)):
    for j in range(len(matrixA[0])):
        sub[i][j] = matrixA[i][j] - matrixB[i][j]
print("\nMatrix Subtraction:")
for row in sub:
    print(row)

# 4. Matrix multiplication
mul=[[0, 0, 0],
     [0, 0, 0],
    [0, 0, 0]]
for i in range(len(matrixA)):
    for j in range(len(matrixB[0])):
        for k in range(len(matrixB)):
            mul[i][j] += matrixA[i][k] * matrixB[k][j]
print("\nMatrix Multiplication:")
for row in mul:
    print(row)

# 5. Matrix transpose
transpose=[[0, 0, 0],
           [0, 0, 0],
           [0, 0, 0]]
for i in range(len(matrixA)):
    for j in range(len(matrixA[0])):
        transpose[j][i] = matrixA[i][j]
print("\nMatrix Transpose of A:")
for row in transpose:
    print(row)

# 6. Symmetric matrix check
is_symmetric = matrixA == transpose
print("\nIs Matrix A symmetric?", is_symmetric)



"""Code By Yug
Div:- A
Batch:-F(3)
Matrix A:
[1, 2, 3]
[4, 5, 6]
[7, 8, 9]

Matrix B:
[9, 8, 7]
[6, 5, 4]
[3, 2, 1]

Matrix Addition:
[10, 10, 10]
[10, 10, 10]
[10, 10, 10]

Matrix Subtraction:
[-8, -6, -4]
[-2, 0, 2]
[4, 6, 8]

Matrix Multiplication:
[30, 24, 18]
[84, 69, 54]
[138, 114, 90]

Matrix Transpose of A:
[1, 4, 7]
[2, 5, 8]
[3, 6, 9]

Is Matrix A symmetric? False"""
