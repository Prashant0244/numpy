import numpy as np

array = np.array([[1, 2, 3, 4], 
                  [5, 6, 7, 8], 
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

## array[rows, columns]
## [start:end:step, start:end:ste]

print(array[0:4])
print()
print(array[2:4])

print()
print(array[1:4:2])
print()
print(array[::2])
print()
print(array[1:])
print()
print(array[::-1])

print(array[2, 2])
print(array[:2, 0])
print(array[:, -1])
print(array[:, -2])
print(array[:, :3])
print(array[:, 1:4])
print(array[:, ::2])
print(array[:,1::2])
print(array[:,::-1])
print(array[:,::-2])
print(array[0:2,:])
print(array[0:2,:2])
print(array[0:2,2:])
print(array[2:4, 0:2])
print(array[2:, :])