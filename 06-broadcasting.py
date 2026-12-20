import numpy as np

# Broadcasting allows NumPy to perform operations on arrays
# with different shapes by virtually expanding dimensions
# so they match the larger array's shape.

# The dimensions have the same size (from right to left).
# OR
# One of the dimensions has a size of 1.

arr1 = np.array([[1, 2, 3, 4]])
arr2 = np.array([[1], [2], [3], [4]])
print(arr1.shape)
print(arr2.shape)
print(arr1 + arr2)

arr1 = np.ones((2, 3, 1))
arr2 = np.ones((3, 1))
print(arr1 + arr2)

arr1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8]])
arr2 = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
print(arr1.shape)
print(arr2.shape)
print(arr1 * arr2)
