import numpy as np

a = np.random.rand(6, 6)

print("6x6 Random Array:")
print(a)

print("\nValues Greater Than 0.5:")
print(a[a > 0.5])
