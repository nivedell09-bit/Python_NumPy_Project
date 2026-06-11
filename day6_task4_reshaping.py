import numpy as np

a = np.arange(1, 13)

b = a.reshape(3, 4)

c = a.reshape(2, 2, 3)

d = b.flatten()

e = b.T

print("3x4 Matrix:")
print(b)

print("\n3D Array:")
print(c)

print("\nFlattened Array:")
print(d)

print("\nTranspose:")
print(e)
