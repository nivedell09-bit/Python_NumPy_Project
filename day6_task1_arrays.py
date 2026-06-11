import numpy as np

a = np.array([1, 2, 3, 4, 5])

zeros = np.zeros(5)

ones = np.ones((3, 3))

r = np.arange(0, 20, 2)

linsp = np.linspace(0, 1, 5)

rand = np.random.rand(4, 4)

randn = np.random.randn(4, 4)

random_int = np.random.randint(1, 101, size=(5, 5))

print("Array:", a)
print("Zeros:", zeros)
print("Ones:\n", ones)
print("Range:", r)
print("Linspace:", linsp)
print("Random Matrix:\n", rand)
print("Random Normal:\n", randn)
print("Random Integers:\n", random_int)
