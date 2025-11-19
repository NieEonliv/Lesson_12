import random

def print_matrix(matrix):
    print("--------------")
    for row in matrix:
        print(row)

def get_random_matrix(y, x):
    return [[random.randint(0,4) for _ in range(x)] for _ in range(y)]


y = 3
x = 5

matrix_a = get_random_matrix(y, x)
matrix_b = get_random_matrix(y, x)
matrix_sum = []

for i in range(y):
    row = list()
    for j in range(x):
        row.append(matrix_a[i][j] + matrix_b[i][j])

    matrix_sum.append(row)

print_matrix(matrix_a)
print_matrix(matrix_b)
print_matrix(matrix_sum)