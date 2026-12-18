import numpy as np

# 0 dimensional array
array = np.array("A")
print(array.ndim)

# 1 dimensional array
array = np.array(["A", "B", "C"])
print(array.ndim)

# 2 dimensional array
array = np.array([["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]])
print(array.ndim)
print(array.shape)

# 3 dimensional array
array = np.array(
    [
        [["A", "B", "C"], ["D", "E", "F"]],
        [["J", "K", "L"], ["M", "N", "O"]],
        [["S", "T", "U"], ["V", "W", "X"]],
        [["A", "B", "C"], ["D", "E", "F"]],
    ]
)
print(array.ndim)
print(
    array.shape
)  # 4 layer, 2 rows, 3 column; 1st dimension: 4 array, 2nd dimension: 2 array, 3rd dimension: 3 array
print(array.size)

"""
- ndim → How many dimensions?
- shape → How many elements along each dimension?
- size → How many total elements?
"""

# python chain indexing
print(array[0][0][0])

# numpy multidimensional indexing
print(array[0, 0, 0])
print(array[2, 1, 1])

word = array[0, 0, 1] + array[1, 1, 2] + array[2, 1, 2]
print(word)
