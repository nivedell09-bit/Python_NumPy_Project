import numpy as np

a = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Array:")
print(a)

print("\nElement at row 0, col 1:")
print(a[0, 1])

print("\nColumn 1:")
print(a[:, 1])

print("\nRow 1:")
print(a[1, :])

print("\nSub Matrix:")
print(a[0:2, 1:3])

print("\nValues Greater Than 50:")
print(a[a > 50])