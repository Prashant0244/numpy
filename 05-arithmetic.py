import numpy as np

arr = np.array([1,2,3])

## Scalar arithmetic
print(arr + 1)
print(arr - 2)
print(arr * 3)
print(arr / 4)
print(arr ** 5)


## Vectorized math fnc
print(np.sqrt(arr))
print(np.floor(np.sqrt(arr)))
print(np.ceil(np.sqrt(arr)))
print(np.round(np.sqrt(arr)))
print(np.pi)


## Exercise
radius = np.array([1,2,3])
area = np.pi * radius ** 2
print(area)


## Element wise arithmetic
arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])
print(arr1 + arr2)
print(arr1 - arr2)
print(arr1 * arr2)
print(arr1 / arr2)
print(arr1 ** arr2)


## Comparison Operator
marks = np.array([87, 64, 100, 77, 95, 98])
print(marks == 100)
print(marks >= 80)
marks[marks < 70] = 0
print(marks)