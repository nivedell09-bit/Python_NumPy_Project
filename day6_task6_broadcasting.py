import numpy as np

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

row_vec = np.array([10, 20, 30])

result = matrix + row_vec

print("Matrix:")
print(matrix)

print("\nRow Vector:")
print(row_vec)

print("\nBroadcasting Result:")
print(result)

random_matrix = np.random.randint(1, 100, size=(4, 4))

column_mean = random_matrix.mean(axis=0)

centered_matrix = random_matrix - column_mean

print("\nRandom Matrix:")
print(random_matrix)

print("\nColumn Mean:")
print(column_mean)

print("\nMatrix After Subtracting Column Mean:")
print(centered_matrix)