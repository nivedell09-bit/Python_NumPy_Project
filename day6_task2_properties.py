import numpy as np

a = np.random.randint(1, 100, size=(4, 5))

print("Array:")
print(a)

print("\nShape:", a.shape)
print("Dimensions:", a.ndim)
print("Size:", a.size)
print("Data Type:", a.dtype)
print("Item Size:", a.itemsize)
